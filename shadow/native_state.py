"""Read a committed state directly from the monolith's public Ballpark API."""

from .contract import MODES, ContractError


def ball_ref(ball_id, generation):
    return {"ballId": str(ball_id), "generation": str(generation)}


def coordinates(*axes):
    return dict(zip("xyzw", axes))


class Observation:
    def __init__(self, destiny, park, generations, orientation):
        self.park = park
        self.generations = generations
        self.orientation = orientation
        self.private_id_limit = destiny.DSTLOCALBALLS
        self.modes = {getattr(destiny, "DSTBALL_" + mode): "BALL_MODE_" + mode for mode in MODES}

    def state(self, tick, outcomes):
        records = []
        live_count = 0
        for ball in self.park.balls.values():
            if ball.isMoribund:
                continue
            live_count += 1
            if not self.generations.get(ball.id):
                raise ContractError(f"unobserved ball lifetime for {ball.id}")
            if ball.id < self.private_id_limit:
                continue
            state = {
                "ball": ball_ref(ball.id, self.generations[ball.id]),
                "positionM": coordinates(ball.x, ball.y, ball.z),
                "velocityMps": coordinates(ball.vx, ball.vy, ball.vz),
                "radiusM": ball.radius,
                "mode": self.modes[ball.mode],
            }
            if self.orientation:
                state["orientation"] = coordinates(ball.rx, ball.ry, ball.rz, ball.rw)
                state["angularVelocityRadS"] = coordinates(ball.wx, ball.wy, ball.wz)
            observation = {"state": state, "isGlobal": bool(ball.isGlobal),
                           "isCloaked": bool(ball.isCloaked)}
            if ball.newBubbleId != -1:
                observation["bubbleId"] = str(ball.newBubbleId)
            records.append(observation)
        return {
            "tick": str(tick), "outcomes": outcomes, "records": records,
            "live_ball_count": str(live_count),
        }
