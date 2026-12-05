import base64
import math
from pathlib import Path

from runtime import RemoteError


FIXTURES = Path(__file__).with_name("fixtures")


class Park:
    def __init__(self, ctx, name, role="park", channel="legacy"):
        self.ctx, self.name, self.channel = ctx, name, channel
        self.call("open", role=role)

    def call(self, operation, **fields):
        return self.ctx.call(self.channel, operation, park=self.name, **fields)

    def spawn(self, key, **values):
        return self.call("spawn", id=str(key), **values)

    def cmd(self, name, *args):
        return self.call("command", method=name, args=args)

    def tick(self, count=1):
        return self.call("tick", count=count)

    def balls(self):
        return {b["id"]: b for b in self.call("state")["balls"]}

    def packet(self, ids=None):
        return self.call(
            "export", **({} if ids is None else {"ids": list(map(str, ids))})
        )

    def load(self, packet, partial=False):
        return self.call("import", packet=packet, partial=partial)

    def deliver(self, *events, wait=False):
        return self.call("deliver", events=events, wait=wait)


def event(tick, name, *args):
    return [tick, [name, list(args)]]


def close_vector(a, b, tol=1e-5):
    assert len(a) == len(b)
    for left, right in zip(a, b):
        assert math.isclose(left, right, rel_tol=1e-12, abs_tol=tol), (a, b)


def same_balls(left, right):
    assert set(left) == set(right), (set(left), set(right))
    for key in left:
        for field in ("mode", "target", "radius"):
            assert left[key][field] == right[key][field], (
                key,
                field,
                left[key],
                right[key],
            )
        for field in ("position", "velocity"):
            close_vector(left[key][field], right[key][field])


def altered(packet, transform):
    raw = base64.b64decode(packet["bytes"], validate=True)
    return {"bytes": base64.b64encode(transform(raw)).decode("ascii")}


def try_load(park, packet, partial=False):
    try:
        park.load(packet, partial)
    except RemoteError:
        return False
    return True
