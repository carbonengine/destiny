import contextlib
import json
import math
import secrets
import time
import urllib.request

from runtime import Unavailable
from serving.client import Serving, refkey, record_state, vector


class World:
    """Reconstruct only fully delivered frames, including empty committed ticks."""
    def __init__(self, service, placement, ego=None, **options):
        self.stream = service.watch(placement, ego, **options)
        first = self.stream.frame()
        self.tick, self.balls = first.tick, first.install()

    def advance(self):
        frame = self.stream.frame()
        assert frame.tick == self.tick + 1
        self.tick, self.balls = frame.tick, frame.install(self.balls)
        return frame

    def through(self, tick):
        while self.tick < tick:
            self.advance()
        assert self.tick == tick
        return self.balls

    def close(self):
        self.stream.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()


def align(*worlds):
    tick = max(w.tick for w in worlds)
    for w in worlds:
        w.through(tick)
    return tick


def state(world, ball):
    return record_state(world[refkey(ball)])


def vec(record, field="positionM"):
    return vector(record.get(field, {}))


def same_motion(a, b, offset=(0, 0, 0)):
    assert a["mode"] == b["mode"] and a.get("radiusM", 0) == b.get("radiusM", 0)
    for key in ("positionM", "velocityMps"):
        shift = offset if key == "positionM" else (0, 0, 0)
        for x, y, d in zip(vec(a, key), vec(b, key), shift):
            assert math.isclose(x + d, y, rel_tol=1e-14, abs_tol=1e-6), (key, x, y, d)


def shadow_frames(ctx, commands, *, system=43, interval=1000, endpoint=None, affinities=None):
    url = endpoint or ctx.config.get("shadow_candidate_http")
    if not url:
        raise Unavailable("shadow_candidate_http must address an isolated manually clocked instance")
    def step(body):
        req=urllib.request.Request(url, data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=15) as result:
            return json.load(result)
    request = {"op":"reset","solar_system_id":str(system),"tick_interval_ms":interval}
    if affinities is not None:
        request["affinity_keys"] = list(affinities)
    reset = step(request)
    assert reset["tick"]=="0" and reset["live_ball_count"]=="0" and not reset["records"]
    frames=[]
    for n, batch in enumerate(commands,1):
        frame=step({"op":"tick","commands":batch})
        assert int(frame["tick"])==n and len(frame["outcomes"])==len(batch)
        frames.append(frame)
    return frames


def command(n, action, data, system=43):
    import base64
    return {"authority":{"solarSystemId":str(system),"matchId":"shadow","epoch":"1"},
            "commandId":base64.b64encode(n.to_bytes(16,"big")).decode(),action:data}


def spawn(n, key, position=(0,0,0), velocity=(0,0,0), massive=False):
    return command(n,"spawn",{"affinityKey":"migration","objectId":str(key),
        "positionM":dict(zip("xyz",position)), "velocityMps":dict(zip("xyz",velocity)),
        "isFree":True,"isInteractive":True,"isMassive":massive,"massKg":13_000_000,
        "radiusM":5,"maxSpeedMps":100,"agility":0.9,"speedFraction":0.8})


def control(n,key,**action):
    return command(n,"control",{"subject":{"ballId":str(key),"generation":"1"},**action})


def states(frame):
    return {int(r["state"]["ball"]["ballId"]):r["state"] for r in frame["records"]}


def flight(keys=(71,72), offset=(0,0,0), extra=False):
    a,b=keys
    def move(point):
        return tuple(v+d for v,d in zip(point,offset))
    batch=[spawn(1,a,move((0,0,0))),spawn(2,b,move((260,45,20))),
           control(3,a,gotoPointM=dict(zip("xyz",move((800,330,170))))),
           control(4,b,gotoDirection={"z":-1})]
    if extra:
        batch.append(spawn(5,99,(4e8,8e8,0),(40,0,0)))
    return [batch]+[[] for _ in range(12)]


def unique_ids():
    low=2**53+secrets.randbelow(2**30)*4+1
    return low,low+1


def cluster(ctx, name):
    config=ctx.config.get("environments",{}).get(name)
    if config is None:
        raise Unavailable(f"profile has no isolated {name!r} serving environment")
    channel = config.get("fixture_channel", "serving_fixture")
    class Scoped:
        tmp=ctx.tmp
        def call(self, endpoint, operation, **args):
            return ctx.call(channel if endpoint == "serving_fixture" else endpoint, operation, **args)
    scoped=Scoped()
    channels=dict(ctx.config.get("channels", {}))
    if channel in channels:
        channels["serving_fixture"]=channels[channel]
    scoped.config={**ctx.config,"serving":config,"channels":channels}
    return Serving(scoped)


@contextlib.contextmanager
def fault(ctx, kind, **target):
    lease=ctx.call("ops","fault",kind=kind,**target)
    try:
        yield lease
    finally:
        ctx.call("ops","heal",lease=lease)


def until(operation, seconds=30):
    end=time.monotonic()+seconds
    while True:
        observed=operation()
        if observed:
            return observed
        if time.monotonic()>=end:
            raise AssertionError(f"condition did not become true in {seconds:g} seconds")
        time.sleep(0.1)
