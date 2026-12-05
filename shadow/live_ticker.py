"""Observe an opted-in, existing Destiny server Ticker and native Ballpark."""

import base64
from collections import Counter

from .contract import require
from .native_state import Observation, ball_ref, coordinates
from .observer import LiveCapture

NATIVE_ACTIONS = {
    "AddBall", "RemoveBall", "SetBallGlobal", "GotoPoint", "GotoDirection", "FollowBall",
    "Orbit", "Stop", "WarpTo", "SetSpeedFraction", "CloakBall", "UncloakBall",
}

# Include native movement controls as well as exposed replication state.
BALL_PROPERTIES = (
    "x", "y", "z", "vx", "vy", "vz", "rx", "ry", "rz", "rw", "wx", "wy", "wz",
    "isFree", "isGlobal", "isMassive", "isInteractive", "isCloaked", "isMoribund",
    "mass", "radius", "maxVelocity", "maxAngularVelocity", "Agility", "RotationalAgility",
    "speedFraction", "mode", "gotoX", "gotoY", "gotoZ", "followId", "followRange",
    "effectStamp", "newBubbleId", "harmonic", "corporationID", "allianceID", "formationID",
    "ownerId", "maxAngle", "speedModifier", "minimumAngularVelocity",
)
PARK_PROPERTIES = ("solarsystemID", "isMaster", "tickInterval", "friction", "lagDamping")
SETTINGS = (
    "collisionMaxIterations", "useIterativeCollision", "useDynamicalOrientation",
    "disableDynamicalOrientationForMissiles", "useNewOrbit",
)
NOTIFICATION_ONLY = {"AddBallsToPark", "BallNotGlobal", "RemoveGlobalBall"}
MAX_OBSERVED_BALLS = 4096


class TickerCapture:
    """Translate real native calls after they return on the existing server path."""

    def __init__(self, path, name, reference_revision, park):
        import destiny

        self.park = park
        self.destiny = destiny
        self.pending = []
        self.prepared = False
        self.generations = Counter()
        self.serial = 0
        self.tick = 0
        self.stamp = park.currentTime
        self.system = str(park.solarsystemID)
        settings = destiny.settings.Get()
        default = destiny.settings.GetDefault()
        require(all(getattr(settings, key) == getattr(default, key) for key in SETTINGS),
                "live capture", "requires default Ballpark settings")
        require(park.isMaster and park.tickInterval == 1000 and not park.balls
                and 0 <= self.stamp <= 1, "live capture",
                "requires a new empty master park at its initial 1000 ms boundary")
        self.observation = Observation(destiny, park, self.generations, settings.useDynamicalOrientation)
        self.fingerprint = self.snapshot()
        self.capture = LiveCapture(path, name, reference_revision)
        self.capture.committed(
            {"op": "reset", "solar_system_id": self.system, "tick_interval_ms": park.tickInterval},
            self.observation.state(0, []),
        )

    def active(self):
        return not self.capture.failed.is_set() and self.capture.result is None

    def invalidate(self, reason):
        self.capture.invalidate(reason)

    def snapshot(self):
        balls = self.park.balls
        require(len(balls) <= MAX_OBSERVED_BALLS, "live capture", "park observation limit exceeded")
        config = self.destiny.settings.Get()
        state = {}
        for ball_id, ball in balls.items():
            if ball.isMoribund:
                # The native scheduler drains deferred deletions between ticks.
                continue
            require(not (ball.miniBalls or ball.miniBoxes or ball.miniCapsules),
                    "live capture", f"unsupported attached collision geometry on ball {ball_id}")
            state[ball_id] = tuple(getattr(ball, key, None) for key in BALL_PROPERTIES)
        return (tuple(getattr(config, key) for key in SETTINGS),
                tuple(getattr(self.park, key) for key in PARK_PROPERTIES), state)

    def check_boundary(self):
        require(not self.prepared and self.park.currentTime == self.stamp,
                "live capture", "missing post-tick observation or action during native evolution")
        require(self.snapshot() == self.fingerprint, "live capture",
                "native park mutated outside the observed action boundary")

    def before_action(self, action, args):
        if self.active():
            require(action in NATIVE_ACTIONS, "live capture", f"unsupported native action {action}")
            self.check_boundary()

    def skipped_action(self, action, args):
        if not self.active() or action in NOTIFICATION_ONLY:
            return
        if action == "RemoveBall" and any(
            "remove" in entry.get("control", {}) and result["ball"]["ballId"] == str(args[0])
            for entry, result in self.pending
        ):
            return
        self.invalidate(f"unobserved ticker action {action}")

    def after_action(self, action, args, result):
        if not self.active():
            return
        self.serial += 1
        entry = {
            "authority": {"solarSystemId": self.system, "matchId": "shadow", "epoch": "1"},
            "commandId": base64.b64encode(self.serial.to_bytes(16, "big")).decode("ascii"),
        }
        if action == "AddBall":
            entry["spawn"] = self.spawn(args)
            self.generations[result.id] += 1
            subject = self.ref(result.id)
        else:
            subject = self.ref(args[0])
            entry["control"] = {"subject": subject, **self.control(action, args[1:])}
        self.pending.append((entry, {"ball": subject}))
        self.fingerprint = self.snapshot()

    def ref(self, ball_id):
        require(bool(self.generations[ball_id]), "live capture",
                f"unobserved native ball lifetime for {ball_id}")
        return ball_ref(ball_id, self.generations[ball_id])

    @staticmethod
    def spawn(args):
        (ball_id, mass, radius, max_speed, free, global_, massive, interactive, junk,
         x, y, z, vx, vy, vz, agility, fraction, *extras) = args
        require(not extras, "live capture", "unsupported AddBall arguments")
        return {
            "objectId": str(ball_id), "affinityKey": "migration", "massKg": mass,
            "radiusM": radius, "maxSpeedMps": max_speed, "isFree": bool(free),
            "isGlobal": bool(global_), "isMassive": bool(massive), "isInteractive": bool(interactive),
            "isSpaceJunk": bool(junk), "positionM": coordinates(x, y, z),
            "velocityMps": coordinates(vx, vy, vz), "agility": agility, "speedFraction": fraction,
        }

    def control(self, action, args):
        if action == "RemoveBall":
            require(not args or args == (0,), "live capture", "unsupported delayed removal")
            return {"remove": {}}
        if action in ("Stop", "UncloakBall"):
            require(not args, "live capture", f"unexpected arguments to {action}")
            return {"stop" if action == "Stop" else "uncloak": {}}
        if action in ("SetSpeedFraction", "SetBallGlobal"):
            (value,) = args
            return ({"setSpeedFraction": value} if action == "SetSpeedFraction"
                    else {"setGlobal": bool(value)})
        if action in ("GotoPoint", "GotoDirection"):
            x, y, z = args
            return {"gotoPointM" if action == "GotoPoint" else "gotoDirection": coordinates(x, y, z)}
        if action in ("FollowBall", "Orbit"):
            target, range_ = args
            return {"follow" if action == "FollowBall" else "orbit": {
                "target": self.ref(target), "surfaceRangeM": range_,
            }}
        if action == "WarpTo":
            x, y, z, range_, factor = args
            return {"warpTo": {"destinationM": coordinates(x, y, z),
                               "minRangeM": range_, "warpFactor": factor}}
        mode, range_ = args  # CloakBall
        modes = {
            self.destiny.DSTNORMALCLOAK: "CLOAK_MODE_NORMAL",
            self.destiny.DSTRESTORECLOAK: "CLOAK_MODE_RESTORE",
            self.destiny.DSTGMCLOAK: "CLOAK_MODE_GM",
        }
        return {"cloak": {"mode": modes[mode], "uncloakRangeM": range_}}

    def prepare_tick(self):
        if self.active():
            self.check_boundary()
            self.prepared = True

    def commit_tick(self):
        if not self.active():
            return
        require(self.prepared and self.park.currentTime == self.stamp + 1,
                "live capture", "expected exactly one prepared and completed native tick")
        self.tick += 1
        self.stamp = self.park.currentTime
        self.prepared = False
        commands, outcomes = zip(*self.pending) if self.pending else ((), ())
        self.pending.clear()
        self.fingerprint = self.snapshot()
        self.capture.committed({"op": "tick", "commands": list(commands)},
                               self.observation.state(self.tick, list(outcomes)))

    def seal(self):
        if self.active():
            try:
                self.check_boundary()
                require(not self.pending, "live capture", "pending native commands at seal")
            except Exception as error:
                self.invalidate(str(error))
        return self.capture.seal()
