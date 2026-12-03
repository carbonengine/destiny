"""Small collision scenes, independently replayable through the adapter."""

from .world import World


def body(pos, vel=(0, 0, 0), **params):
    return {"pos": pos, "vel": vel, **params}


def arena(ctx, objects, *, interval=1000, iterative=True, order=None):
    p = World(ctx, interval=interval)
    p.settings(useIterativeCollision=iterative)
    ids = list(objects) if order is None else order
    for i in ids:
        props = {"mass": 1e7, "massive": True, **objects[i]}
        p.ship(i, **props)
    return p


def pair(ctx, **opts):
    return arena(ctx, {1: body((-10, 0, 0), (40, 0, 0)), 2: body((10, 0, 0), (-40, 0, 0))}, **opts)


def three(ctx, **options):
    return arena(
        ctx, {1: body((-20, 0, 0), (100, 0, 0)), 2: body((0, 0, 0)), 3: body((16, 0, 0))}, **options
    )
