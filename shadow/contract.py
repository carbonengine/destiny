"""Validation and canonicalization for the v1 shadow wire format."""

import base64
import binascii
import json
import math
import re
from decimal import Decimal

VERSION = 1
MAX_LINE = 4 * 1024 * 1024
MAX_CAPTURE = 64 * 1024 * 1024
MAX_COMMANDS = 256
MAX_TICKS = 10000

MODES = {
    "GOTO", "FOLLOW", "STOP", "WARP", "ORBIT", "MISSILE", "MUSHROOM",
    "BOID", "TROLL", "MINIBALL", "FIELD", "RIGID", "FORMATION",
}
ERROR_CODES = {
    "CANCELLED", "UNKNOWN", "INVALID_ARGUMENT", "DEADLINE_EXCEEDED", "NOT_FOUND",
    "ALREADY_EXISTS", "PERMISSION_DENIED", "RESOURCE_EXHAUSTED", "FAILED_PRECONDITION",
    "ABORTED", "OUT_OF_RANGE", "UNIMPLEMENTED", "INTERNAL", "UNAVAILABLE", "DATA_LOSS",
    "UNAUTHENTICATED",
}


class ContractError(ValueError):
    pass


def require(condition, path, detail):
    if not condition:
        raise ContractError(f"{path}: {detail}")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, key, "duplicate JSON key")
        result[key] = value
    return result


def reject_constant(value):
    raise ContractError(f"non-finite JSON value: {value}")


def decode(data):
    require(len(data) <= MAX_LINE, "JSON line", "size limit exceeded")
    try:
        return json.loads(
            data.decode("utf-8"), object_pairs_hook=unique_object,
            parse_constant=reject_constant, parse_float=Decimal,
        )
    except (UnicodeDecodeError, ValueError, RecursionError) as error:
        raise ContractError(f"invalid JSON: {error}") from error


def encode(value):
    # Keep protobuf numeric lexemes lossless until the comparison boundary.
    def render(item):
        if isinstance(item, Decimal):
            require(item.is_finite(), "JSON number", "expected finite number")
            return str(item)
        if isinstance(item, dict):
            return "{" + ",".join(
                json.dumps(key) + ":" + render(child) for key, child in sorted(item.items())
            ) + "}"
        if isinstance(item, list):
            return "[" + ",".join(map(render, item)) + "]"
        return json.dumps(item, allow_nan=False)

    return (render(value) + "\n").encode("utf-8")


def obj(value, path, required=(), optional=()):
    require(isinstance(value, dict), path, "expected object")
    missing = set(required) - value.keys()
    extra = value.keys() - set(required) - set(optional)
    require(not missing, path, f"missing fields {sorted(missing)}")
    require(not extra, path, f"unknown fields {sorted(extra)}")
    return value


def text(value, path):
    require(isinstance(value, str) and bool(value.strip()), path, "expected nonempty text")
    try:
        value.encode("utf-8")
    except UnicodeEncodeError as error:
        raise ContractError(f"{path}: invalid Unicode text") from error
    return value


def integer(value, path, minimum, maximum):
    require(type(value) is int and minimum <= value <= maximum, path, "integer out of range")
    return value


def decimal64(value, path, *, signed, minimum=None):
    require(
        isinstance(value, str) and re.fullmatch(r"0|-?[1-9][0-9]{0,19}", value),
        path, "expected canonical 64-bit decimal string",
    )
    lower = -(2**63) if signed else 0
    upper = 2 ** (63 if signed else 64) - 1
    number = int(value)
    require(lower <= number <= upper and (minimum is None or minimum <= number),
            path, "64-bit integer out of range")
    return number


def number(value, path):
    require(type(value) in (int, float, Decimal), path, "expected JSON number")
    try:
        finite = math.isfinite(value)
    except OverflowError:
        finite = False
    require(finite, path, "number outside finite double range")
    return float(value)


def boolean(value, path):
    require(type(value) is bool, path, "expected Boolean")
    return value


def vector(value, path, axes="xyz"):
    obj(value, path, optional=axes)
    return {axis: number(value.get(axis, 0), f"{path}.{axis}") for axis in axes}


def ball_ref(value, path):
    obj(value, path, ("ballId", "generation"))
    ball_id = decimal64(value["ballId"], f"{path}.ballId", signed=True)
    require(ball_id != 0, path, "ball ID must be nonzero")
    decimal64(value["generation"], f"{path}.generation", signed=False, minimum=1)
    return (value["ballId"], value["generation"])


def authority(value, path, system):
    obj(value, path, ("solarSystemId", "matchId", "epoch"))
    decimal64(value["solarSystemId"], f"{path}.solarSystemId", signed=True, minimum=1)
    require(value["solarSystemId"] == system, path, "solar system differs from reset")
    text(value["matchId"], f"{path}.matchId")
    decimal64(value["epoch"], f"{path}.epoch", signed=False, minimum=1)


def command_id(value, path):
    try:
        raw = base64.b64decode(value, validate=True)
    except (TypeError, ValueError, binascii.Error) as error:
        raise ContractError(f"{path}: invalid base64") from error
    require(len(raw) == 16 and base64.b64encode(raw).decode() == value,
            path, "expected canonical base64 for 16 bytes")


def command(value, path, system):
    obj(value, path, ("authority", "commandId"), ("spawn", "control"))
    authority(value["authority"], f"{path}.authority", system)
    command_id(value["commandId"], f"{path}.commandId")
    require(("spawn" in value) != ("control" in value), path, "expected one command")
    if "spawn" in value:
        spawn(value["spawn"], f"{path}.spawn")
    else:
        control(value["control"], f"{path}.control")


SPAWN_FLAGS = ("isFree", "isGlobal", "isMassive", "isInteractive", "isSpaceJunk")
SPAWN_NUMBERS = ("massKg", "radiusM", "maxSpeedMps", "agility", "speedFraction",
                 "maxAngularSpeedRadS", "angularAgility")


def spawn(value, path):
    obj(value, path, ("objectId", "affinityKey", "positionM"),
        ("velocityMps", *SPAWN_FLAGS, *SPAWN_NUMBERS))
    decimal64(value["objectId"], f"{path}.objectId", signed=True)
    text(value["affinityKey"], f"{path}.affinityKey")
    for field in ("positionM", "velocityMps"):
        if field in value:
            vector(value[field], f"{path}.{field}")
    for field in SPAWN_FLAGS:
        if field in value:
            boolean(value[field], f"{path}.{field}")
    for field in SPAWN_NUMBERS:
        if field in value:
            number(value[field], f"{path}.{field}")


def target_range(value, path):
    obj(value, path, ("target",), ("surfaceRangeM",))
    ball_ref(value["target"], f"{path}.target")
    if "surfaceRangeM" in value:
        number(value["surfaceRangeM"], f"{path}.surfaceRangeM")


def warp(value, path):
    obj(value, path, ("destinationM",), ("minRangeM", "warpFactor"))
    vector(value["destinationM"], f"{path}.destinationM")
    if "minRangeM" in value:
        number(value["minRangeM"], f"{path}.minRangeM")
    if "warpFactor" in value:
        integer(value["warpFactor"], f"{path}.warpFactor", -(2**31), 2**31 - 1)


def cloak(value, path):
    obj(value, path, ("mode",), ("uncloakRangeM",))
    require(value["mode"] in ("CLOAK_MODE_NORMAL", "CLOAK_MODE_RESTORE", "CLOAK_MODE_GM",
                              "CLOAK_MODE_UNSPECIFIED"), f"{path}.mode", "invalid cloak mode")
    if "uncloakRangeM" in value:
        number(value["uncloakRangeM"], f"{path}.uncloakRangeM")


ACTIONS = {
    "remove": obj, "stop": obj, "gotoPointM": vector, "gotoDirection": vector,
    "follow": target_range, "orbit": target_range, "warpTo": warp,
    "setSpeedFraction": number, "setGlobal": boolean, "cloak": cloak, "uncloak": obj,
}


def control(value, path):
    obj(value, path, ("subject",), ACTIONS)
    ball_ref(value["subject"], f"{path}.subject")
    require(len(value) == 2, path, "expected one action")
    action = next(name for name in value if name != "subject")
    ACTIONS[action](value[action], f"{path}.{action}")


def request(value, index, system=None):
    path = f"step[{index}]"
    if index == 0:
        obj(value, path, ("op", "solar_system_id", "tick_interval_ms"), ("affinity_keys",))
        require(value["op"] == "reset", path, "first step must reset an empty park")
        decimal64(value["solar_system_id"], f"{path}.solar_system_id", signed=True, minimum=1)
        integer(value["tick_interval_ms"], f"{path}.tick_interval_ms", 1, 214748)
        if "affinity_keys" in value:
            keys = value["affinity_keys"]
            require(isinstance(keys, list) and bool(keys), f"{path}.affinity_keys",
                    "expected nonempty affinity array")
            for key in keys:
                text(key, f"{path}.affinity_keys")
                require("\x00" not in key and len(key.encode("utf-8")) <= 1024,
                        f"{path}.affinity_keys", "invalid affinity key")
    else:
        obj(value, path, ("op", "commands"))
        require(value["op"] == "tick", path, "expected tick")
        commands = value["commands"]
        require(isinstance(commands, list) and len(commands) <= MAX_COMMANDS,
                f"{path}.commands", "expected bounded command array")
        for offset, entry in enumerate(commands):
            command(entry, f"{path}.commands[{offset}]", system)
    return value


def outcome(value, path):
    obj(value, path, optional=("ball", "code", "message"))
    if "ball" in value:
        obj(value, path, ("ball",))
        ball_ref(value["ball"], f"{path}.ball")
    else:
        obj(value, path, ("code", "message"))
        require(isinstance(value["code"], str) and value["code"] in ERROR_CODES,
                f"{path}.code", "expected a named gRPC error status")
        require(isinstance(value["message"], str), f"{path}.message", "expected error text")
    return value


def record(value, path):
    obj(value, path, ("state",), ("bubbleId", "isGlobal", "isCloaked"))
    state = value["state"]
    obj(state, f"{path}.state", ("ball", "positionM", "velocityMps", "mode"),
        ("radiusM", "orientation", "angularVelocityRadS"))
    key = ball_ref(state["ball"], f"{path}.state.ball")
    mode = state["mode"]
    require(isinstance(mode, str) and mode.startswith("BALL_MODE_") and mode[10:] in MODES,
            f"{path}.state.mode", "expected a named native ball mode")
    simplified = {
        "state": {
            "positionM": vector(state["positionM"], f"{path}.state.positionM"),
            "velocityMps": vector(state["velocityMps"], f"{path}.state.velocityMps"),
            "mode": mode,
            "radiusM": number(state.get("radiusM", 0), f"{path}.state.radiusM"),
        },
        "isGlobal": boolean(value.get("isGlobal", False), f"{path}.isGlobal"),
        "isCloaked": boolean(value.get("isCloaked", False), f"{path}.isCloaked"),
    }
    if "bubbleId" in value:
        decimal64(value["bubbleId"], f"{path}.bubbleId", signed=True)
        simplified["bubbleId"] = value["bubbleId"]
    for field, axes in (("orientation", "xyzw"), ("angularVelocityRadS", "xyz")):
        if field in state:
            simplified["state"][field] = vector(state[field], f"{path}.state.{field}", axes)
    return key, simplified


def response(value, index, expected_commands, source):
    path = f"{source} tick {index}"
    obj(value, path, ("tick", "outcomes", "records", "live_ball_count"))
    tick = decimal64(value["tick"], f"{path}.tick", signed=False)
    require(tick == index, path, f"received tick {tick}")
    outcomes = value["outcomes"]
    require(isinstance(outcomes, list) and len(outcomes) == expected_commands, f"{path}.outcomes",
            f"expected {expected_commands} ordered command outcomes")
    for offset, result in enumerate(outcomes):
        outcome(result, f"{path}.outcomes[{offset}]")
    records = value["records"]
    require(isinstance(records, list), f"{path}.records", "expected complete record array")
    live_count = decimal64(value["live_ball_count"], f"{path}.live_ball_count", signed=False)
    require(len(records) <= live_count, f"{path}.live_ball_count", "smaller than the replicated set")
    require(index > 0 or live_count == 0, f"{path}.records", "reset park must be empty")
    normalized = {}
    ids = set()
    for offset, entry in enumerate(records):
        key, simplified = record(entry, f"{path}.records[{offset}]")
        require(key[0] not in ids, f"{path}.records[{offset}]", "duplicate live ball ID")
        ids.add(key[0])
        normalized[key] = simplified
    return normalized
