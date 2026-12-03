"""Reference host for the classic ball stream, network deliveries and client clock."""

import base64
import json
import os
import sys

import blue
import destiny
from destiny.net.client import Ticker as ClientTicker
from destiny.net.server import Actions, BubbleUpdater, ParkUpdateBatcher, Ticker


def binary(data):
    return {"bytes": base64.b64encode(data).decode("ascii")}


def unbinary(data):
    return base64.b64decode(data["bytes"], validate=True)


def encode(value):
    if isinstance(value, bytes):
        return binary(value)
    if isinstance(value, (tuple, list)):
        return [encode(item) for item in value]
    return value


def unpack(value):
    if isinstance(value, dict) and set(value) == {"bytes"}:
        return unbinary(value)
    if isinstance(value, list):
        return tuple(unpack(item) for item in value)
    return value


class ClientHost:
    def __init__(self):
        self.events = []

    def set_ballpark(self, park):
        pass

    def on_set_state(self):
        self.events.append(["set_state"])

    def on_ballpark_local_action(self, name, args):
        self.events.append(["action", name, encode(args)])

    def should_log_actions(self):
        return False

    def get_ball_destruction_delay(self, ball, is_terminal=False):
        return 0

    def get_ball_destruction_delays(self, ids, is_release=False):
        return {key: 0 for key in ids}

    def clean_up_after_ball_removal(self, key, ball, is_terminal=False):
        self.events.append(["removed", str(key), bool(is_terminal)])

    def clean_up_after_multiple_ball_removal(self, ids, is_release=False):
        self.events.append(["removed_many", [str(i) for i in ids], bool(is_release)])

    def on_fatal_desync(self):
        self.events.append(["fatal_desync"])

    def on_recoverable_desync(self):
        self.events.append(["recoverable_desync"])


class Network:
    def __init__(self):
        self.interests = {}
        self.packets = []

    def get_interested_character_ids_for_ball(self, ball):
        return [char for char, (key, _) in self.interests.items() if key == ball]

    get_characters_for_ball = get_interested_character_ids_for_ball

    def get_character_for_ball(self, ball):
        return next(iter(self.get_characters_for_ball(ball)), None)

    def get_all_interested_ball_ids(self):
        return {key for key, client in self.interests.values() if client is not None}

    def get_interested_client_ids_for_ball(self, ball):
        return {
            client
            for key, client in self.interests.values()
            if key == ball and client is not None
        }

    def get_client_id_for_character(self, char):
        return self.interests.get(char, (None, None))[1]

    def packet(self, clients, method, states, wait, count):
        events = []
        for stamp, (name, args) in states:
            if name == "PackagedAction":
                events.extend(blue.marshal.Load(args))
            else:
                events.append((stamp, (name, args)))
        self.packets.append(
            {
                "clients": list(clients),
                "method": method,
                "events": encode(events),
                "count": int(count),
                "wait": bool(wait),
            }
        )

    def narrowcast(self, batch):
        for ids, method, states, wait, count in batch:
            self.packet(ids, method, states, wait, count)

    def singlecast(self, batch):
        for key, method, states, wait, count in batch:
            self.packet([key], method, states, wait, count)


MODES = {
    getattr(destiny, name): name.removeprefix("DSTBALL_")
    for name in dir(destiny)
    if name.startswith("DSTBALL_") and not name.startswith("DSTBALL_IS")
}
PARK_METHODS = {
    "GotoDirection",
    "GotoPoint",
    "Orbit",
    "FollowBall",
    "WarpTo",
    "Stop",
    "SetBallVelocity",
    "SetBallPosition",
    "SetBallFormation",
    "LoadFormations",
    "FormationFollow",
    "RemoveBall",
    "CloakBall",
    "UncloakBall",
    "SetBallGlobal",
    "SetSpeedFraction",
    "InitializeBubbles",
}
HOST_ACTIONS = {
    "go_to_point",
    "go_to_direction",
    "set_ball_position",
    "set_speed_fraction",
    "remove_ball",
    "cloak_ball",
    "uncloak_ball",
    "undo_pending_cloak",
    "make_ball_global",
    "make_ball_local",
    "stop",
    "follow_ball",
}


class Session:
    def __init__(self, role):
        self.role = role
        self.park = destiny.Ballpark()
        self.park.isMaster = role != "client"
        self.host = ClientHost()
        self.network = Network()
        self.actions = Actions(self.park)
        if role == "server":
            self.batcher = ParkUpdateBatcher(
                self.park,
                self.network,
                self.network,
                self.network,
                BubbleUpdater(self.park),
            )
            self.ticker = Ticker(self.park, self.network, self.actions, self.batcher)
        if role == "client":
            self.ticker = ClientTicker(self.host, self.host)
            self.ticker.set_ballpark(self.park)

    def state(self):
        records = []
        for key in sorted(self.park.balls):
            ball = self.park.balls[key]
            records.append(
                {
                    "id": str(key),
                    "mode": MODES[ball.mode],
                    "radius": ball.radius,
                    "position": [ball.x, ball.y, ball.z],
                    "velocity": [ball.vx, ball.vy, ball.vz],
                    "rotation": [ball.yaw, ball.pitch, ball.roll],
                    "target": str(ball.followId),
                    "cloaked": bool(ball.isCloaked),
                    "global": bool(ball.isGlobal),
                    "bubble": ball.newBubbleId,
                }
            )
        return {
            "tick": self.park.currentTime,
            "ego": str(self.park.ego),
            "balls": records,
        }

    def handle(self, op, q):
        p = self.park
        if op == "state":
            return self.state()
        if op == "spawn":
            ball = p.AddBall(
                int(q["id"]),
                q.get("mass", 1e6),
                q.get("radius", 2),
                q.get("speed", 50),
                q.get("free", True),
                q.get("global", False),
                q.get("massive", False),
                q.get("interactive", True),
                False,
                *q.get("position", [0, 0, 0]),
                *q.get("velocity", [0, 0, 0]),
                q.get("agility", 1),
                q.get("fraction", 1),
            )
            return str(ball.id)
        if op == "command" and q["method"] in PARK_METHODS:
            getattr(p, q["method"])(*unpack(q["args"]))
        elif op == "shape" and q["kind"] in {"sphere", "capsule", "box"}:
            method = {
                "sphere": "AddMiniBall",
                "capsule": "AddMiniCapsule",
                "box": "AddMiniBox",
            }[q["kind"]]
            getattr(p.balls[int(q["id"])], method)(*q["args"])
        elif op in ("tick", "trace"):
            frames = []
            for _ in range(q.get("count", 1)):
                if self.role == "server":
                    self.ticker.tick()
                if self.role == "client":
                    self.ticker.do_pre_tick()
                p.Evolve()
                if self.role == "server":
                    self.batcher.send_batch()
                if self.role == "client":
                    self.ticker.do_post_tick(p.currentTime)
                if op == "trace":
                    frames.append(self.state())
            return frames if op == "trace" else self.state()
        elif op == "export":
            stream = blue.MemStream()
            if "ids" in q:
                p.WriteBallsToStream([int(k) for k in q["ids"]], stream)
            elif "ego" in q:
                p.WriteFullStateToStream(stream, int(q["ego"]))
            else:
                p.WriteFullStateToStream(stream)
            return binary(stream.Read())
        elif op == "import":
            stream = blue.MemStream()
            stream.Write(unbinary(q["packet"]))
            if not q.get("partial", False):
                p.ClearAll()
            p.ReadFullStateFromStream(stream, 2 if q.get("partial", False) else 0)
        elif op == "deliver":
            self.ticker.update(list(unpack(q["events"])), q.get("wait", False))
        elif op == "flush":
            self.ticker.do_pre_tick()
        elif op == "release":
            self.ticker.release()
            self.ticker.set_ballpark(None)
        elif op == "invalidate":
            self.ticker.invalidate_state()
        elif op == "events":
            events, self.host.events = self.host.events, []
            return events
        elif op == "subscribe":
            self.network.interests[q["character"]] = (int(q["ball"]), q.get("client"))
        elif op == "full_for":
            self.batcher.send_full_state_update(q["character"], int(q["ball"]))
        elif op == "action" and q["method"] in HOST_ACTIONS:
            getattr(self.actions, q["method"])(*unpack(q["args"]))
        elif op == "announce":
            badge = (p.currentTime, (q["method"], unpack(q["args"])))
            if "character" in q:
                self.batcher.add_to_character_history(q["character"], badge)
            else:
                self.batcher.add_to_bubble_history(
                    p.balls[int(q["source"])].newBubbleId, badge
                )
        elif op == "publish":
            self.batcher.send_batch()
        elif op == "packets":
            packets, self.network.packets = self.network.packets, []
            return packets
        else:
            raise ValueError(f"unknown operation {op!r}")


def main():
    output = os.fdopen(os.dup(sys.stdout.fileno()), "wb")
    os.dup2(sys.stderr.fileno(), sys.stdout.fileno())
    sessions = {}
    for line in sys.stdin.buffer:
        try:
            query = json.loads(line)
            key, op = query.get("park", "default"), query["op"]
            if op == "open":
                if key in sessions:
                    sessions[key].park.ClearAll()
                sessions[key] = Session(query.get("role", "park"))
                value = None
            else:
                value = sessions[key].handle(op, query)
            reply = {"result": value}
        except Exception as exc:
            reply = {"error": {"code": type(exc).__name__, "message": str(exc)}}
        output.write(json.dumps(reply, allow_nan=False).encode("utf-8") + b"\n")
        output.flush()
    for session in sessions.values():
        session.park.Pause()
        session.park.ClearAll()
    output.close()


if __name__ == "__main__":
    main()
