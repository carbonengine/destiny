"""Translate the worker's tick protocol to the native Carbon Blue Ballpark."""

import json
import math
import os
import struct
import sys

# The launcher reserves this descriptor for the parent's NDJSON protocol.
protocol = os.fdopen(3, "w", encoding="utf-8")

import destiny


NATIVE_TO_WIRE_MODE = {
    getattr(destiny, "DSTBALL_" + name): "BALL_MODE_" + name
    for name in (
        "GOTO", "FOLLOW", "STOP", "WARP", "ORBIT", "MISSILE", "MUSHROOM",
        "BOID", "TROLL", "MINIBALL", "FIELD", "RIGID", "FORMATION",
    )
}
CLOAK_MODE = {
    "CLOAK_MODE_NORMAL": destiny.DSTNORMALCLOAK,
    "CLOAK_MODE_RESTORE": destiny.DSTRESTORECLOAK,
    "CLOAK_MODE_GM": destiny.DSTGMCLOAK,
    1: destiny.DSTNORMALCLOAK,
    2: destiny.DSTRESTORECLOAK,
    3: destiny.DSTGMCLOAK,
}


class CommandRejected(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def require(condition, message, code="INVALID_ARGUMENT"):
    if not condition:
        raise CommandRejected(code, message)


def finite_number(value, name, *, single=False):
    require(type(value) in (float, int), f"{name} must be a number")
    try:
        value = float(value)
        if single:
            value = struct.unpack("f", struct.pack("f", value))[0]
    except (OverflowError, struct.error):
        raise CommandRejected("INVALID_ARGUMENT", f"{name} exceeds the native numeric range") from None
    require(math.isfinite(value), f"{name} must be finite")
    return value


def bounded_number(message, name, *, default=0.0, single=False, positive=False, ceiling=math.inf):
    value = finite_number(message.get(name, default), name, single=single)
    lower_bound_met = value > 0 if positive else value >= 0
    require(lower_bound_met and value <= ceiling, f"{name} outside the allowed range")
    return value


def int64(value, name, *, unsigned=False):
    if isinstance(value, str):
        try:
            value = int(value)
        except ValueError:
            pass
    minimum, maximum = (0, (1 << 64) - 1) if unsigned else (-(1 << 63), (1 << 63) - 1)
    require(type(value) is int and minimum <= value <= maximum, f"{name} outside the allowed range")
    return value


def vec(value, name):
    require(isinstance(value, dict), f"{name} is required")
    return tuple(finite_number(value.get(axis, 0), name + "." + axis) for axis in "xyz")


def xyz(x, y, z):
    return {"x": x, "y": y, "z": z}


def ball_ref(ball_id, generation):
    return {"ballId": str(ball_id), "generation": str(generation)}


class Timeline:
    def __init__(self, solar_system_id, tick_interval_ms):
        self.park = destiny.Ballpark()
        self.park.isMaster = True
        self.park.solarsystemID = solar_system_id
        self.park.ConfigureFixedTicks(tick_interval_ms)
        config = destiny.settings.GetDefault()
        destiny.settings.Apply(config)
        self.dynamical_orientation = config.useDynamicalOrientation
        self.generations = {}
        self.tick = 0

    def close(self):
        self.park.ClearAll()

    def spawn(self, spawn):
        requested_id = int64(spawn.get("objectId"), "spawn.objectId")
        if requested_id > 0:
            existing = self.park.balls.get(requested_id)
            if existing is not None and not existing.isMoribund:
                raise CommandRejected("ALREADY_EXISTS", "ball ID already exists")
        else:
            existing = None

        position = vec(spawn.get("positionM"), "spawn.positionM")
        velocity = vec(spawn.get("velocityMps", {}), "spawn.velocityMps")
        is_free = spawn.get("isFree", False)
        arguments = [
            requested_id,
            bounded_number(spawn, "massKg", positive=is_free),
            bounded_number(spawn, "radiusM", single=True),
            bounded_number(spawn, "maxSpeedMps", single=True),
            is_free,
            spawn.get("isGlobal", False),
            spawn.get("isMassive", False),
            spawn.get("isInteractive", False),
            spawn.get("isSpaceJunk", False),
            *position,
            *velocity,
            bounded_number(spawn, "agility", default=1.0, single=True, positive=True),
            bounded_number(spawn, "speedFraction", single=True, ceiling=1.0),
        ]
        angular_speed = bounded_number(spawn, "maxAngularSpeedRadS", single=True)
        angular_agility = bounded_number(spawn, "angularAgility", default=1.0, single=True, positive=True)
        if self.dynamical_orientation:
            arguments.extend((angular_speed, angular_agility))

        if existing is not None:
            # Native AddBall can reuse a moribund object in place. A new lifetime needs
            # a clean object, including its sensors, orientation and cloak state.
            self.park.RemoveBall(requested_id, 0)
        ball = self.park.AddBall(*arguments)
        generation = self.generations.get(ball.id, 0) + 1
        self.generations[ball.id] = generation
        return ball_ref(ball.id, generation)

    def resolve(self, reference):
        require(isinstance(reference, dict), "ball reference is required")
        ball_id = int64(reference.get("ballId", 0), "ballRef.ballId")
        generation = int64(reference.get("generation", 0), "ballRef.generation", unsigned=True)
        require(ball_id != 0 and generation != 0, "ball reference requires a nonzero ID and generation")
        ball = self.park.balls.get(ball_id)
        require(
            ball is not None and not ball.isMoribund and self.generations.get(ball_id) == generation,
            "ball reference is not live",
            "NOT_FOUND",
        )
        return ball

    def control(self, control):
        ball = self.resolve(control.get("subject"))
        result = ball_ref(ball.id, self.generations[ball.id])
        park = self.park

        if "remove" in control:
            park.RemoveBall(ball.id, 0)
        elif "stop" in control:
            park.Stop(ball.id)
        elif "gotoPointM" in control:
            park.GotoPoint(ball.id, *vec(control["gotoPointM"], "gotoPointM"))
        elif "gotoDirection" in control:
            direction = vec(control["gotoDirection"], "gotoDirection")
            require(math.isclose(math.hypot(*direction), 1.0, rel_tol=1e-6), "gotoDirection must be a unit vector")
            park.GotoDirection(ball.id, *direction)
        elif "follow" in control or "orbit" in control:
            is_follow = "follow" in control
            target_range = control["follow" if is_follow else "orbit"]
            target = self.resolve(target_range.get("target"))
            require(
                target.id > 0 and target.id != ball.id and not target.isCloaked and
                ball.newBubbleId != -1 and ball.newBubbleId == target.newBubbleId,
                "target must be distinct, positive, uncloaked and in the subject's bubble",
                "FAILED_PRECONDITION",
            )
            surface_range = bounded_number(target_range, "surfaceRangeM", default=1.0, single=True)
            action = park.FollowBall if is_follow else park.Orbit
            action(ball.id, target.id, surface_range)
        elif "warpTo" in control:
            warp = control["warpTo"]
            warp_factor = warp.get("warpFactor", 20)
            require(type(warp_factor) is int and 0 < warp_factor <= (1 << 31) - 1, "warpFactor must be positive")
            park.WarpTo(
                ball.id,
                *vec(warp.get("destinationM"), "warpTo.destinationM"),
                bounded_number(warp, "minRangeM", default=20000.0),
                warp_factor,
            )
        elif "setSpeedFraction" in control:
            fraction = bounded_number(control, "setSpeedFraction", single=True, ceiling=1.0)
            park.SetSpeedFraction(ball.id, fraction)
        elif "setGlobal" in control:
            park.SetBallGlobal(ball.id, control["setGlobal"])
        elif "cloak" in control:
            cloak = control["cloak"]
            mode = CLOAK_MODE.get(cloak.get("mode"))
            require(mode is not None, "cloak mode is required")
            park.CloakBall(ball.id, mode, bounded_number(cloak, "uncloakRangeM", single=True))
        elif "uncloak" in control:
            park.UncloakBall(ball.id)
        else:
            raise CommandRejected("INVALID_ARGUMENT", "ball control action is required")
        return result

    def evolve(self, commands):
        outcomes = []
        for command in commands:
            try:
                if "spawn" in command:
                    ball = self.spawn(command["spawn"])
                elif "control" in command:
                    ball = self.control(command["control"])
                else:
                    raise CommandRejected("INVALID_ARGUMENT", "command is required")
            except CommandRejected as rejected:
                outcomes.append({"code": rejected.code, "message": str(rejected)})
            else:
                outcomes.append({"ball": ball})

        self.park.StepFixedTick()
        self.park.CopyBubbles()
        self.tick += 1
        if self.park.currentTime != self.tick:
            raise RuntimeError("native Ballpark did not advance exactly one tick")
        return self.observe(outcomes)

    def observe(self, outcomes):
        records = []
        live_ball_count = 0
        for ball_id, ball in sorted(self.park.balls.items()):
            if ball.isMoribund:
                continue
            live_ball_count += 1
            if ball_id < destiny.DSTLOCALBALLS:
                continue
            state = {
                "ball": ball_ref(ball_id, self.generations[ball_id]),
                "positionM": xyz(ball.x, ball.y, ball.z),
                "velocityMps": xyz(ball.vx, ball.vy, ball.vz),
                "radiusM": ball.radius,
                "mode": NATIVE_TO_WIRE_MODE[ball.mode],
            }
            if self.dynamical_orientation:
                state["orientation"] = {**xyz(ball.rx, ball.ry, ball.rz), "w": ball.rw}
                state["angularVelocityRadS"] = xyz(ball.wx, ball.wy, ball.wz)
            record = {"state": state, "isGlobal": bool(ball.isGlobal), "isCloaked": bool(ball.isCloaked)}
            if ball.newBubbleId != -1:
                record["bubbleId"] = str(ball.newBubbleId)
            records.append(record)
        return {"tick": str(self.tick), "outcomes": outcomes, "records": records, "live_ball_count": live_ball_count}


def main():
    timeline = None
    try:
        for line in sys.stdin:
            request = json.loads(line)
            if request["op"] == "reset":
                solar_system_id = int64(request["solar_system_id"], "solar_system_id")
                if solar_system_id <= 0:
                    raise ValueError("solar_system_id must be positive")
                replacement = Timeline(solar_system_id, request["tick_interval_ms"])
                if timeline is not None:
                    timeline.close()
                timeline = replacement
                result = timeline.observe([])
            elif request["op"] == "tick" and timeline is not None:
                result = timeline.evolve(request["commands"])
            else:
                raise ValueError("a reset must precede any tick")
            print(json.dumps(result, allow_nan=False, separators=(",", ":")), file=protocol, flush=True)
    finally:
        if timeline is not None:
            timeline.close()


if __name__ == "__main__":
    with protocol:
        main()
