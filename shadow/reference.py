"""Serve ordered commands using the monolith's public Carbon Blue Ballpark API."""

import math
import os
import sys
from collections import Counter

# Running as a script under the Carbon interpreter makes this available even
# when the caller uses a different working directory.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shadow.contract import ContractError, decode, encode, number, request
from shadow.native_state import Observation, ball_ref


class Rejected(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def necessary(condition, message, code="INVALID_ARGUMENT"):
    if not condition:
        raise Rejected(code, message)


def vector(value):
    return tuple(number(value.get(axis, 0), axis) for axis in "xyz")


class Monolith:
    """Authoritative single-park ingress for the migrated command vocabulary."""

    def __init__(self, destiny, reset):
        self.destiny = destiny
        self.park = destiny.Ballpark()
        self.generations = Counter()
        self.commands = {}
        self.tick = 0
        self.system = reset["solar_system_id"]
        self.authority = {"solarSystemId": self.system, "matchId": "shadow", "epoch": "1"}
        self.affinities = set(reset.get("affinity_keys", ["migration"]))
        config = destiny.settings.GetDefault()
        destiny.settings.Apply(config)
        self.orientation = config.useDynamicalOrientation
        self.observation = Observation(destiny, self.park, self.generations, self.orientation)
        if reset["tick_interval_ms"] != 1000:
            raise ContractError("legacy monolith reference requires 1000 ms steps")
        self.park.solarsystemID = int(self.system)
        self.park.isMaster = True

    def close(self):
        self.park.ClearAll()

    def create(self, data):
        key = int(data["objectId"])
        if key > 0 and key in self.park.balls:
            necessary(self.park.balls[key].isMoribund, "requested ID is live", "ALREADY_EXISTS")
        values = {name: float(data.get(name, default)) for name, default in {
            "massKg": 0, "radiusM": 0, "maxSpeedMps": 0, "agility": 1,
            "speedFraction": 0, "maxAngularSpeedRadS": 0, "angularAgility": 1,
        }.items()}
        free = data.get("isFree", False)
        necessary(values["massKg"] >= 0 and (not free or values["massKg"] > 0), "invalid mass")
        necessary(values["radiusM"] >= 0 and values["maxSpeedMps"] >= 0
                  and values["agility"] > 0 and 0 <= values["speedFraction"] <= 1
                  and values["maxAngularSpeedRadS"] >= 0 and values["angularAgility"] > 0,
                  "invalid movement parameter")
        flags = tuple(data.get(flag, False) for flag in (
            "isFree", "isGlobal", "isMassive", "isInteractive", "isSpaceJunk",
        ))
        spin = (values["maxAngularSpeedRadS"], values["angularAgility"]) if self.orientation else ()
        if key > 0 and key in self.park.balls:
            self.park.RemoveBall(key)
        ball = self.park.AddBall(
            key, values["massKg"], values["radiusM"], values["maxSpeedMps"], *flags,
            *vector(data["positionM"]), *vector(data.get("velocityMps", {})),
            values["agility"], values["speedFraction"], *spin,
        )
        self.generations[ball.id] += 1
        return ball_ref(ball.id, self.generations[ball.id])

    def resolve(self, reference):
        key = int(reference["ballId"])
        ball = self.park.balls.get(key)
        necessary(ball is not None and not ball.isMoribund
                  and self.generations[key] == int(reference["generation"]),
                  "ball lifetime is absent", "NOT_FOUND")
        return ball

    def track(self, handler, ball, data):
        other = self.resolve(data["target"])
        necessary(other.id > 0 and ball.id != other.id and not other.isCloaked
                  and ball.newBubbleId == other.newBubbleId and ball.newBubbleId != -1,
                  "target cannot be tracked in this bubble", "FAILED_PRECONDITION")
        distance = float(data.get("surfaceRangeM", 1))
        necessary(distance >= 0, "negative tracking range")
        handler(ball.id, other.id, distance)

    def control(self, data):
        park = self.park
        ball = self.resolve(data["subject"])
        key = ball.id
        action, item = next((name, value) for name, value in data.items() if name != "subject")
        simple = {"remove": park.RemoveBall, "stop": park.Stop, "uncloak": park.UncloakBall}
        if action in simple:
            simple[action](key)
        elif action == "setGlobal":
            park.SetBallGlobal(key, item)
        elif action == "setSpeedFraction":
            necessary(0 <= item <= 1, "invalid speed fraction")
            park.SetSpeedFraction(key, float(item))
        elif action == "gotoPointM":
            park.GotoPoint(key, *vector(item))
        elif action == "gotoDirection":
            direction = vector(item)
            necessary(abs(math.hypot(*direction) - 1) <= 1e-6, "direction must be normalized")
            park.GotoDirection(key, *direction)
        elif action == "follow":
            self.track(park.FollowBall, ball, item)
        elif action == "orbit":
            self.track(park.Orbit, ball, item)
        elif action == "warpTo":
            distance, speed = float(item.get("minRangeM", 20000)), item.get("warpFactor", 20)
            necessary(distance >= 0 and speed > 0, "invalid warp parameters")
            park.WarpTo(key, *vector(item["destinationM"]), distance, speed)
        elif action == "cloak":
            modes = {
                "CLOAK_MODE_NORMAL": self.destiny.DSTNORMALCLOAK,
                "CLOAK_MODE_RESTORE": self.destiny.DSTRESTORECLOAK,
                "CLOAK_MODE_GM": self.destiny.DSTGMCLOAK,
            }
            proximity = float(item.get("uncloakRangeM", 0))
            necessary(item["mode"] in modes and proximity >= 0, "invalid cloak parameters")
            park.CloakBall(key, modes[item["mode"]], proximity)
        else:
            raise ContractError(f"unobserved monolith action {action}")
        return data["subject"]

    def dispatch(self, entry):
        key = entry["commandId"]
        try:
            necessary(entry["authority"] == self.authority, "authority differs", "FAILED_PRECONDITION")
            if key in self.commands:
                previous, response = self.commands[key]
                necessary(previous == entry, "command ID already used", "ALREADY_EXISTS")
                return response
            if "spawn" in entry:
                necessary(entry["spawn"]["affinityKey"] in self.affinities,
                          "affinity is not admitted", "FAILED_PRECONDITION")
        except Rejected as error:
            return {"code": error.code, "message": str(error)}
        try:
            result = self.create(entry["spawn"]) if "spawn" in entry else self.control(entry["control"])
            outcome = {"ball": result}
        except Rejected as error:
            outcome = {"code": error.code, "message": str(error)}
        self.commands[key] = (entry, outcome)
        return outcome

    def advance(self, step):
        outcomes = [self.dispatch(entry) for entry in step["commands"]]
        self.park.Evolve()
        self.park.CopyBubbles()
        self.tick += 1
        if self.park.currentTime != self.tick:
            raise ContractError("the monolith did not advance one tick")
        return self.observe(outcomes)

    def observe(self, outcomes):
        return self.observation.state(self.tick, outcomes)


def main():
    # Native runtime diagnostics may write to stdout. Only the reserved original
    # descriptor carries the protocol to the caller.
    stdout = os.fdopen(os.dup(sys.stdout.fileno()), "wb")
    os.dup2(sys.stderr.fileno(), sys.stdout.fileno())
    import destiny

    monolith = None
    try:
        for line in sys.stdin.buffer:
            step = decode(line)
            if monolith is None:
                request(step, 0)
                monolith = Monolith(destiny, step)
                result = monolith.observe([])
            else:
                request(step, monolith.tick + 1, monolith.system)
                result = monolith.advance(step)
            stdout.write(encode(result))
            stdout.flush()
    finally:
        if monolith:
            monolith.close()
        stdout.close()


if __name__ == "__main__":
    main()
