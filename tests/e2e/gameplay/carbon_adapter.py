"""Translate the gameplay NDJSON protocol to public Carbon Blue host/game APIs."""

import base64
import datetime
import time
import json
import math
import os
import sys

import blue
import destiny
import scheduler
from destiny.net.server import Actions, BubbleUpdater


PARK_METHODS = frozenset(
    """
    AddMushroom AddProximitySensor AdjustTimes CheckVisibility ClearAll CloakBall
    ConfigureFixedTicks EntityWarpIn FollowBall FormationFollow GetAccuracy GetBallBoxKeys
    GetBallIdsAndDistInRange GetBallIdsInCapsule GetBallIdsInCone GetBallIdsInRange
    GetBallIdsInRangeOfTriangle GetBoxKey GetCenterDist GetCurrentEgoPos GetFollowers
    GetRemoteFollowers GetSurfaceDist GotoDirection GotoPoint InitializeBubbles
    LaunchMissile LoadFormations MissileFollow Orbit Pause RemoveBall RemoveProximitySensor
    ScanCone SetBallAgility SetBallAngularVelocity SetBallFormation SetBallFree
    SetBallInteractive SetBallMass SetBallMassive SetBallPosition SetBallRadius SetBallRigid
    SetBallRotation SetBallTroll SetBallVelocity SetBoid SetMaxSpeed SetNotificationRange
    SetSpeedFraction SetTargetTracking Start Stop UncloakBall WarpTo
""".split()
)
BALL_METHODS = frozenset(
    """
    AddMiniBall AddMiniBox AddMiniCapsule ApplyImpulsiveForceAtPosition FreeFormationSlot
    GetRotatedVector ReserveFormationSlot
""".split()
)
ACTIONS = {
    "set_ball_harmonic",
    "set_ball_angular_agility",
    "set_ball_angular_velocity",
    "set_ball_rotation",
}
FIELDS = frozenset(
    """
    id x y z vx vy vz wx wy wz rx ry rz rw mass radius Agility isFree isMassive isGlobal
    isInteractive isMoribund isCloaked maxVelocity mode followId followRange ownerId effectStamp
    oldBubbleId newBubbleId ego formationID gotoX gotoY gotoZ speedFraction harmonic corporationID
    allianceID miniBalls miniBoxes miniCapsules currentTime time tickInterval isRunning bubbles
    maxAngle minimumAngularVelocity maxAngularVelocity
""".split()
)
SETTINGS = {
    "useIterativeCollision",
    "useNewOrbit",
    "useDynamicalOrientation",
    "collisionMaxIterations",
    "disableDynamicalOrientationForMissiles",
}


class ObserverUnavailable(RuntimeError):
    """The host cannot provide a requested observation."""


def supported(values, allowed):
    unknown = set(values) - allowed
    if unknown:
        raise ValueError(f"unknown public names: {sorted(unknown)}")


def wire(value):
    if isinstance(value, dict):
        return {str(k): wire(v) for k, v in value.items()}
    if isinstance(value, (tuple, list, set)):
        return [wire(x) for x in value]
    if hasattr(value, "id"):
        return value.id
    if isinstance(value, float) and not math.isfinite(value):
        return {"number": str(value)}
    if not isinstance(value, (str, bool, int, float, type(None))):
        return [wire(x) for x in value]
    return value


def native(value):
    if isinstance(value, list):
        return tuple(native(x) for x in value)
    if isinstance(value, dict) and set(value) == {"number"}:
        return float(value["number"])
    return value


parks = {}
events = {}
hooks = {}
held = {}
clock = blue.os.GetSimTime()
blue.os.advanceTimeInPump = False


def record(park, owner, name, args):
    label = park.label
    events[label].append([park.currentTime, owner, name, wire(args)])
    action = hooks.pop((label, owner, name), None)
    if action is not None:
        try:
            if action.get("op") == "raise":
                raise ValueError("observer failure")
            result = dispatch({**action, "park": label})
            events[label].append([park.currentTime, owner, "callback_result", [name, wire(result)]])
        except Exception as exc:
            events[label].append([park.currentTime, owner, "callback_error", [type(exc).__name__]])
            if action.get("op") == "raise":
                raise


def ball_callback(name):
    def callback(self, *args):
        record(self.ballpark, self.id, name, args)

    return callback


def park_callback(name):
    def callback(self, *args):
        record(self, None, name, args)

    return callback


class BallObserver(destiny.Ball):
    DoProximity = ball_callback("DoProximity")
    DoRange = ball_callback("DoRange")
    DoTargetTracking = ball_callback("DoTargetTracking")
    DoCollision = ball_callback("DoCollision")
    DoModeChange = ball_callback("DoModeChange")


class ParkObserver(destiny.Ballpark):
    DoPreTick = park_callback("DoPreTick")
    DoPostTick = park_callback("DoPostTick")
    DoBubbleTransitions = park_callback("DoBubbleTransitions")
    OnActivatingWarp = park_callback("OnActivatingWarp")
    OnDeactivatingWarp = park_callback("OnDeactivatingWarp")
    OnExitWarp = park_callback("OnExitWarp")


def dispatch(q):
    global clock
    op = q["op"]
    name = q.get("park", "main")
    if op == "new":
        if name in parks:
            dispatch({"op": "release", "park": name})
        events[name] = []
        p = parks[name] = ParkObserver()
        p.label = name
        p.host_actions = Actions(p)
        p.observer_bubbles = BubbleUpdater(p)
        p.isMaster = q.get("master", False)
        if "interval" in q:
            p.ConfigureFixedTicks(q["interval"])
        return None
    if op == "settings":
        if q.get("reset", False):
            destiny.settings.Reset()
        config = destiny.settings.Get()
        supported(q.get("values", {}), SETTINGS)
        supported(q.get("fields", []), SETTINGS)
        for key, value in q.get("values", {}).items():
            setattr(config, key, value)
        destiny.settings.Apply(config)
        return {key: getattr(config, key) for key in q.get("fields", [])}
    p = parks[name]
    if op == "release":
        p.Pause()
        scheduler.run()
        p.ClearAll()
        scheduler.run()
        p.host_actions = None
        p.observer_bubbles = None
        del parks[name]
        for key in list(held):
            if key[0] == name:
                del held[key]
        for key in list(hooks):
            if key[0] == name:
                del hooks[key]
        return None
    if op == "spawn":
        spin = (
            (q.get("max_spin", 2.0), q.get("angular_agility", 1.0))
            if destiny.settings.Get().useDynamicalOrientation
            else ()
        )
        b = p.AddBall(
            q["id"],
            q.get("mass", 1e6),
            q.get("radius", 2.0),
            q.get("speed", 100.0),
            q.get("free", True),
            q.get("global", False),
            q.get("massive", False),
            q.get("interactive", True),
            q.get("junk", False),
            *q.get("pos", (0, 0, 0)),
            *q.get("vel", (0, 0, 0)),
            q.get("agility", 1.0),
            q.get("fraction", 1.0),
            *spin,
        )
        BallObserver(b)
        return b.id
    if op == "membership":
        p.observer_bubbles.additions_and_deletions()
        return None
    if op == "memory_budget":
        import resource

        with open("/proc/self/statm", encoding="ascii") as status:
            virtual = int(status.read().split()[0]) * os.sysconf("SC_PAGE_SIZE")
        _, hard = resource.getrlimit(resource.RLIMIT_AS)
        limit = virtual + q["additional_bytes"]
        resource.setrlimit(resource.RLIMIT_AS, (limit, hard))
        return resource.getrlimit(resource.RLIMIT_AS)[0] - virtual
    if op == "action":
        supported([q["method"]], ACTIONS)
        getattr(p.host_actions, q["method"])(*native(q["args"]))
        for _, _, event in p.host_actions.flush_history():
            getattr(p, event[0])(*event[1])
        return None
    if op == "host_time":
        if "timezone" in q:
            os.environ["TZ"] = q["timezone"]
            time.tzset()
        if "unix_seconds" in q:
            clock = (q["unix_seconds"] + 11644473600) * 10000000
            blue.os.SetTime(clock)
        stamp = blue.os.GetSimTime() / 10000000 - 11644473600
        local = datetime.datetime.fromtimestamp(stamp).astimezone()
        return [local.date().isoformat(), int(local.utcoffset().total_seconds())]
    if op == "clock":
        clock += q["milliseconds"] * 10000
        blue.os.SetTime(clock)
        blue.os.Pump()
        return p.currentTime
    if op == "watch":
        hooks[name, q.get("ball"), q["event"]] = q["action"]
        return None
    if op == "events":
        scheduler.run()
        rows, events[name] = events[name], []
        return rows
    if op == "ids":
        return sorted(p.balls)
    if op == "retain":
        held[name, q["handle"]] = p.balls[q["ball"]]
        return None
    if op == "detached":
        held[name, q["handle"]] = destiny.Ball()

        def missing(ball):
            record(p, ball.id, "BallNotInPark", ())

        p.SetBallNotInParkCallback(missing)
        return None
    if op == "save":
        stream = blue.MemStream()
        p.WriteFullStateToStream(stream)
        return base64.b64encode(stream.Read()).decode("ascii")
    if op == "load":
        stream = blue.MemStream()
        stream.Write(base64.b64decode(q["bytes"], validate=True))
        stream.Seek(0, 0)
        p.ReadFullStateFromStream(stream)
        return None
    if op == "step":
        for _ in range(q.get("count", 1)):
            p.StepFixedTick()
        return p.currentTime
    if op == "trace":
        supported(q["fields"], FIELDS)
        rows = []
        for _ in range(q["count"]):
            p.StepFixedTick()
            rows.append(
                [
                    [getattr(p.balls[i], k) for k in q["fields"]] if i in p.balls else None
                    for i in q["ids"]
                ]
            )
        return rows
    target = held[name, q["handle"]] if "handle" in q else p.balls[q["ball"]] if "ball" in q else p
    if op == "get":
        supported(q["fields"], FIELDS)
        return [getattr(target, k) for k in q["fields"]]
    if op == "set":
        supported(q["values"], FIELDS)
        for field, value in q["values"].items():
            setattr(target, field, native(value))
        return None
    if op == "call":
        method = q["method"]
        supported([method], PARK_METHODS if target is p else BALL_METHODS)
        args = native(q.get("args", []))
        if method == "GetRotatedVector":
            (vector,) = args
            if len(vector) != 3:
                raise ValueError("GetRotatedVector requires three coordinates")
            args = ([float(x) for x in vector],)
        return getattr(target, method)(*args)
    if op == "sample":
        import ctypes

        # The optional observer uses the public Trinity curve interfaces.
        path = os.environ.get("DESTINY_E2E_CURVE_OBSERVER")
        if not path:
            raise ObserverUnavailable(
                "set DESTINY_E2E_CURVE_OBSERVER to the built public curve observer"
            )
        try:
            observer = ctypes.PyDLL(path)
        except OSError as exc:
            raise ObserverUnavailable(f"cannot load public curve observer: {exc}") from exc
        sample = observer.destiny_e2e_sample
        sample.argtypes = [ctypes.py_object, ctypes.c_longlong]
        sample.restype = ctypes.py_object
        return sample(target, q["timestamp"])
    raise ValueError("unknown gameplay operation " + op)


def main():
    sink = os.fdopen(3, "w", 1)
    for line in sys.stdin:
        try:
            response = {"result": wire(dispatch(json.loads(line)))}
        except Exception as exc:
            response = {"error": {"code": type(exc).__name__, "message": str(exc)}}
        print(json.dumps(response, allow_nan=False, separators=(",", ":")), file=sink, flush=True)
    os._exit(0)


if __name__ == "__main__":
    main()
