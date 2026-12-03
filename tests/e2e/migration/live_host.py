"""NDJSON host for a packaged monolith, using its documented gameplay and capture APIs."""

import base64
import json
import os
import sys
import threading
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
output = os.fdopen(os.dup(sys.stdout.fileno()), "wb")
os.dup2(sys.stderr.fileno(), sys.stdout.fileno())

import destiny
from destiny.net.server import Actions, BubbleUpdater, ParkUpdateBatcher, Ticker
from shadow.live_ticker import TickerCapture


class NoSubscribers:
    def singlecast(self, updates):
        pass

    def narrowcast(self, updates):
        pass

    def get_character_for_ball(self, item):
        return None

    def get_characters_for_ball(self, item):
        return []

    def get_interested_client_ids_for_ball(self, item):
        return []

    def get_interested_character_ids_for_ball(self, item):
        return []

    def get_client_id_for_character(self, character):
        return None


class Park:
    def __init__(self, system):
        self.park = destiny.Ballpark()
        self.park.solarsystemID = int(system)
        self.park.isMaster = True
        empty = NoSubscribers()
        self.actions = Actions(self.park)
        self.updates = ParkUpdateBatcher(self.park, empty, empty, empty, BubbleUpdater(self.park))
        self.ticker = Ticker(self.park, empty, self.actions, self.updates)
        self.capture = None

    def snapshot(self):
        modes = {getattr(destiny, name): "BALL_MODE_" + name[8:]
                 for name in dir(destiny) if name.startswith("DSTBALL_")}
        balls = {}
        for item, body in self.park.balls.items():
            if not body.isMoribund:
                balls[str(item)] = {
                    "positionM": dict(x=body.x, y=body.y, z=body.z),
                    "velocityMps": dict(x=body.vx, y=body.vy, z=body.vz),
                    "mode": modes[body.mode], "radiusM": body.radius, "massKg": body.mass,
                    "isCloaked": bool(body.isCloaked), "isGlobal": bool(body.isGlobal),
                }
                if body.newBubbleId != -1:
                    balls[str(item)]["bubbleId"] = str(body.newBubbleId)
        return {"tick": str(self.park.currentTime), "balls": balls}

    def action(self, request):
        method, args = request["method"], request["args"].copy()
        if method == "AddBall":
            args[0] = int(args[0])
            body = self.ticker.shadow_native_call(method, self.park.AddBall, *args)
            return str(body.id)
        args[0] = int(args[0])
        if method == "raw_position":
            return self.park.SetBallPosition(*args)
        if method == "follow_ball":
            args[1] = int(args[1])
        if method == "cloak_ball":
            args[1] = destiny.DSTGMCLOAK
        if method not in {"go_to_direction", "set_speed_fraction", "stop", "remove_ball",
                          "follow_ball", "set_ball_mass", "cloak_ball", "uncloak_ball"}:
            raise ValueError(f"unknown gameplay method {method}")
        return getattr(self.actions, method)(*args)


def artifact_path(root, key):
    if not key.isalnum():
        raise ValueError("use an alphanumeric capture key")
    return root / "captures" / key / "live.ndjson"


def main():
    root = Path(sys.argv[1]).resolve()
    (root / "live-host.pid").write_text(str(os.getpid()))
    parks = {}
    destiny.settings.Reset()
    for raw in sys.stdin.buffer:
        cmd = json.loads(raw)
        op = cmd["op"]
        try:
            if op == "open":
                park = Park(cmd["system"])
                parks[cmd["park"]] = park
                result = park.snapshot()
            elif op == "artifact":
                path = artifact_path(root, cmd["output"])
                result = base64.b64encode(path.read_bytes()).decode() if path.exists() else None
            else:
                park = parks[cmd["park"]]
                result = None
                if op == "physics":
                    config = destiny.settings.Get()
                    config.useNewOrbit = cmd["useNewOrbit"]
                    destiny.settings.Apply(config)
                    result = {"useNewOrbit": destiny.settings.Get().useNewOrbit}
                elif op == "attach":
                    path = artifact_path(root, cmd["output"])
                    path.parent.mkdir(parents=True, exist_ok=True)
                    capture = TickerCapture(path, "public gameplay acceptance", cmd["revision"], park.park)
                    park.ticker.attach_shadow_observer(capture)
                    park.capture = capture
                elif op == "detach":
                    park.ticker.detach_shadow_observer()
                elif op == "command":
                    result = park.action(cmd)
                elif op == "tick":
                    start = time.monotonic_ns()
                    park.ticker.tick()
                    park.park.Evolve()
                    park.updates.send_batch()
                    elapsed = time.monotonic_ns() - start
                    result = {**park.snapshot(), "elapsed_ns": elapsed}
                elif op == "snapshot":
                    result = park.snapshot()
                elif op == "pre":
                    park.ticker.tick()
                elif op == "evolve":
                    park.park.Evolve()
                elif op == "post":
                    park.updates.send_batch()
                elif op == "seal":
                    park.capture.seal()
                elif op == "begin_seal":
                    threading.Thread(target=park.capture.seal, daemon=True).start()
                else:
                    raise ValueError(f"unknown host operation {op}")
            envelope = {"result": result}
        except Exception as exc:
            code = "CAPTURE_REJECTED" if op in {"attach", "seal"} else type(exc).__name__
            envelope = {"error": {"code": code, "message": str(exc)}}
        output.write((json.dumps(envelope, allow_nan=False) + "\n").encode())
        output.flush()
    for park in parks.values():
        park.ticker.detach_shadow_observer()
        park.park.ClearAll()
    destiny.settings.Reset()


if __name__ == "__main__":
    try:
        main()
    finally:
        output.close()
