"""Client-side fixtures for the language-neutral gameplay endpoint."""

import math


POS = ("x", "y", "z")
VEL = ("vx", "vy", "vz")
MOTION = POS + VEL
ROT = ("rx", "ry", "rz", "rw")
GOTO, FOLLOW, STOP, WARP, ORBIT, MISSILE, MUSHROOM, BOID, TROLL, RIGID, FORMATION = (
    0,
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    11,
    12,
)


class World:
    def __init__(self, ctx, label="main", **options):
        self.ctx = ctx
        self.label = label
        self.request("new", **options)

    def request(self, op, **args):
        from runtime import RemoteError, Unavailable

        try:
            return self.ctx.call("gameplay", op, park=self.label, **args)
        except RemoteError as exc:
            if op == "sample" and exc.code == "ObserverUnavailable":
                raise Unavailable(exc.message) from exc
            raise

    def ship(self, i=1, **properties):
        return self.request("spawn", id=i, **properties)

    def call(self, method, *args, ball=None, **options):
        if ball is not None:
            options["ball"] = ball
        return self.request("call", method=method, args=list(args), **options)

    def get(self, i, *fields, **opts):
        if i is not None:
            opts["ball"] = i
        return self.request("get", fields=fields, **opts)

    def set(self, ball=None, **values):
        return self.request("set", values=values, **({"ball": ball} if ball is not None else {}))

    def step(self, n=1):
        return self.request("step", count=n)

    def trace(self, n=1, ids=(1,), fields=MOTION):
        return self.request("trace", count=n, ids=list(ids), fields=list(fields))

    def events(self, event, owner=None):
        rows = self.request("events")
        return [r for r in rows if r[2] == event and (owner is None or r[1] == owner)]

    def motion(self, ball=1):
        return self.get(ball, *MOTION)

    def place(self, i, x, y=0, z=0):
        self.call("SetBallPosition", i, x, y, z)

    def goto(self, i=1, direction=(1, 0, 0)):
        self.call("GotoDirection", i, *direction)

    def members(self, i=None):
        self.call("InitializeBubbles", *(() if i is None else (i,)))

    def settings(self, **values):
        return self.request("settings", values=values)


def near(actual, expected, *, abs_tol=1e-6, rel_tol=1e-7):
    if isinstance(expected, (list, tuple)):
        assert isinstance(actual, (list, tuple)) and len(actual) == len(expected), (
            actual,
            expected,
        )
        for a, b in zip(actual, expected):
            near(a, b, abs_tol=abs_tol, rel_tol=rel_tol)
    else:
        assert math.isclose(actual, expected, abs_tol=abs_tol, rel_tol=rel_tol), (actual, expected)


def finite(rows):
    for row in rows:
        for ball in row:
            assert ball is not None and all(math.isfinite(x) for x in ball), row


def rejected(
    f,
    codes=(
        "ValueError",
        "RuntimeError",
        "OverflowError",
        "INVALID_ARGUMENT",
        "FAILED_PRECONDITION",
    ),
):
    from runtime import RemoteError

    try:
        f()
    except RemoteError as error:
        assert error.code in codes, (error.code, error.message)
    else:
        raise AssertionError("operation unexpectedly accepted")


def catalog(namespace):
    return {
        key: value
        for key, value in namespace.items()
        if key.startswith("test_") and callable(value)
    }
