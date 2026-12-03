"""Operator actions change a disposable environment. Only public clients judge play."""

import time
from contextlib import contextmanager

from runtime import RemoteError, Unavailable
from serving.client import (
    RpcError,
    Serving,
    expect,
    receipt_order,
    record_state,
    refkey,
    vector,
)


TRANSIENT = {"UNAVAILABLE", "DEADLINE_EXCEEDED", "CANCELLED", "ABORTED"}
FENCED = TRANSIENT | {"NOT_FOUND", "FAILED_PRECONDITION"}


class Operator:
    def __init__(self, ctx, client, environment="active"):
        self.ctx = ctx
        self.client = client
        self.environment = environment
        self.config = ctx.config.get("operations", {})

    def run(self, operation, **args):
        args.setdefault("environment", self.environment)
        if "authority" in args and "placement" not in args:
            placement = self.client.placements.get(args["authority"]["matchId"])
            if placement and placement["authority"] == args["authority"]:
                args["placement"] = placement
        try:
            return self.ctx.call("ops", operation, **args)
        except RemoteError as error:
            if error.code == "UNSUPPORTED_CAPABILITY":
                raise Unavailable(error.message) from None
            raise

    def setting(self, key):
        if key not in self.config:
            raise Unavailable(
                f"operations.{key} must supply the deployment's declared value"
            )
        return self.config[key]

    @contextmanager
    def fault(self, kind, **target):
        lease = self.run("fault", kind=kind, **target)
        try:
            yield lease
        finally:
            self.run("heal", lease=lease)

    @contextmanager
    def policy(self, **changes):
        lease = self.run("configure", changes=changes)
        try:
            yield
        finally:
            self.run("revert", lease=lease)

    @contextmanager
    def sandbox(self, name):
        profile = self.ctx.config.get("environments", {}).get(name)
        if profile is None:
            raise Unavailable(
                f"environments.{name} must identify a separate disposable deployment"
            )

        class Scoped:
            config = {**self.ctx.config, "serving": profile}
            tmp = self.ctx.tmp
            call = self.ctx.call

        with Serving(Scoped()) as client:
            yield client

    def eventually(self, function, seconds=None):
        seconds = float(seconds or self.config.get("recovery_timeout_seconds", 90))
        end = time.monotonic() + seconds
        last = None
        while True:
            try:
                observation = function()
                if observation:
                    return observation
                last = observation
            except RpcError as error:
                if error.code not in FENCED | {"RESOURCE_EXHAUSTED"}:
                    raise
                last = error
            except (TimeoutError, ConnectionError) as error:
                last = error
            if time.monotonic() >= end:
                raise AssertionError(
                    f"condition unmet after {seconds:g} seconds, last observation {last!r}"
                )
            time.sleep(0.1)


def register(s, placement):
    s.placements[placement["authority"]["matchId"]] = placement
    return placement


def resolved(s, key, previous):
    placement = s.resolve(key, system=previous["authority"]["solarSystemId"])
    assert placement["authority"]["matchId"] == previous["authority"]["matchId"]
    return register(s, placement)


def reroute(request, placement):
    return {**request, "authority": placement["authority"]}


def denied(operation, *args, codes=FENCED, **kwargs):
    try:
        return expect(codes, operation, *args, **kwargs)
    except (TimeoutError, ConnectionError):
        assert "UNAVAILABLE" in codes


def uncertain(operation, *args, **kwargs):
    try:
        return operation(*args, **kwargs)
    except RpcError as error:
        assert error.code in FENCED, error
    except (TimeoutError, ConnectionError):
        pass


def admit(s, key="fleet", number=801):
    placement = s.place(key)
    request = s.spawn_request(placement, number, key, speedFraction=1, agility=0.25)
    return placement, request, s.apply(placement, request)


def playable(s, placement, ball):
    receipt = s.control(placement, ball, gotoDirection={"x": 1})
    assert receipt["ball"] == ball
    with s.watch(placement, ego=ball) as view:
        first = view.frame()
        current = first.install()
        for _ in range(5):
            ship = record_state(current[refkey(ball)])
            if vector(ship["velocityMps"])[0] > 0 and ship["mode"] == "BALL_MODE_GOTO":
                assert first.tick >= receipt_order(receipt)[0]
                return receipt
            frame = view.frame()
            current = frame.install(current)
            first = frame
    raise AssertionError(f"ship {ball} did not steer after a committed command")


def resumed(s, ops, key, previous, ball):
    def probe():
        placement = resolved(s, key, previous)
        if refkey(ball) in s.snapshot(placement).records:
            return placement

    return ops.eventually(probe)


def assert_one(s, placement, ball):
    assert set(s.snapshot(placement).records) == {refkey(ball)}


def cases(namespace):
    def bind(function):
        def case(ctx):
            with Serving(ctx) as client:
                function(client, Operator(ctx, client))

        return case

    return {
        name: bind(function)
        for name, function in namespace.items()
        if name.startswith("test_")
    }
