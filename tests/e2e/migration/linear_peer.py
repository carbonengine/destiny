"""Independent v1 process implementation for the constant-velocity fixture only."""

import json
import sys


def main():
    bodies = {}
    tick = 0
    for raw in sys.stdin.buffer:
        step = json.loads(raw)
        outcomes = []
        if step["op"] == "reset":
            bodies.clear()
            tick = 0
            dt = step["tick_interval_ms"] / 1000
        else:
            tick += 1
            for entry in step["commands"]:
                if "spawn" in entry:
                    spawn = entry["spawn"]
                    key = spawn["objectId"]
                    ref = {"ballId": key, "generation": "1"}
                    bodies[key] = {"ball": ref, "positionM": spawn["positionM"].copy(),
                                   "velocityMps": spawn["velocityMps"], "mode": "BALL_MODE_STOP"}
                else:
                    control = entry["control"]
                    ref = control["subject"]
                    assert control["gotoDirection"] == {"x": 1}
                    bodies[ref["ballId"]]["mode"] = "BALL_MODE_GOTO"
                outcomes.append({"ball": ref})
            for body in bodies.values():
                for axis, velocity in body["velocityMps"].items():
                    body["positionM"][axis] = body["positionM"].get(axis, 0) + dt * velocity
        records = [{"state": state, "isCloaked": False} for state in bodies.values()]
        print(json.dumps({"tick": str(tick), "outcomes": outcomes, "records": records,
                          "live_ball_count": str(len(bodies))}), flush=True)


if __name__ == "__main__":
    main()
