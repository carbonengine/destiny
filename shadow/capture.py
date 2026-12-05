"""Sealed NDJSON capture files and semantic comparison."""

import hashlib
import math
import os
import tempfile
from pathlib import Path

from .contract import (
    ACTIONS, MAX_CAPTURE, MAX_LINE, MAX_TICKS, VERSION, ContractError,
    decode, encode, integer, obj, request, require, response, text,
)

FORMAT = "destiny-shadow"

# Absolute error is expressed in the field's SI unit. The relative term
# accommodates representable rounding at astronomical position magnitudes.
TOLERANCE = {
    "positionM": (1e-6, 1e-15),
    "velocityMps": (1e-6, 1e-10),
    "radiusM": (1e-6, 1e-7),
    "orientation": (1e-6, 1e-7),
    "angularVelocityRadS": (1e-6, 1e-7),
}


def lines(stream):
    offset = 0
    while raw := stream.readline(MAX_LINE + 1):
        require(len(raw) <= MAX_LINE, "capture", "line size limit exceeded")
        require(raw.endswith(b"\n"), "capture", "unterminated line")
        offset += len(raw)
        require(offset <= MAX_CAPTURE, "capture", "size limit exceeded")
        yield raw, decode(raw)


def scenario(path):
    with Path(path).open("rb") as stream:
        iterator = lines(stream)
        require(bool(first := next(iterator, None)), "scenario", "empty file")
        header = first[1]
        obj(header, "scenario header", ("format", "version", "kind", "name"))
        schema(header, "scenario")
        name = text(header["name"], "scenario name")
        steps = []
        for index, (_, step) in enumerate(iterator):
            require(index <= MAX_TICKS, "scenario", "tick limit exceeded")
            steps.append(request(step, index, steps[0]["solar_system_id"] if steps else None))
        require(len(steps) > 1, "scenario", "missing reset or ticks")
        return name, steps


def schema(header, kind):
    require(header["format"] == FORMAT, "header.format", "unsupported format")
    integer(header["version"], "header.version", VERSION, VERSION)
    require(header["kind"] == kind, "header.kind", f"expected {kind}")


class Coverage:
    def __init__(self):
        self.ticks = 0
        self.commands = 0
        self.successes = 0
        self.rejections = 0
        self.same_tick_batches = 0
        self.same_tick_successes = 0
        self.ball_observations = 0
        self.movement_ticks = 0
        self.operations = set()
        self.previous = {}

    def add(self, step, result, records):
        if step["op"] == "reset":
            return
        self.ticks += 1
        commands = step["commands"]
        self.commands += len(commands)
        successes = sum("ball" in entry for entry in result["outcomes"])
        self.successes += successes
        self.rejections += sum("code" in entry for entry in result["outcomes"])
        self.same_tick_batches += len(commands) > 1
        applied_ids = {command["commandId"] for command, outcome in zip(commands, result["outcomes"])
                       if "ball" in outcome}
        self.same_tick_successes += len(applied_ids) > 1
        self.ball_observations += len(records)
        moved = False
        for key in records.keys() & self.previous.keys():
            old = self.previous[key]["state"]["positionM"]
            new = records[key]["state"]["positionM"]
            moved |= any(not math.isclose(old[axis], new[axis], rel_tol=TOLERANCE["positionM"][1],
                                          abs_tol=TOLERANCE["positionM"][0]) for axis in old)
        self.movement_ticks += moved
        self.previous = records
        for command, outcome in zip(commands, result["outcomes"]):
            if "ball" not in outcome:
                continue
            if "spawn" in command:
                self.operations.add("spawn")
            else:
                self.operations.update(ACTIONS.keys() & command["control"].keys())

    def check(self):
        require(
            self.ticks >= 3 and self.same_tick_successes > 0 and self.movement_ticks > 0
            and "spawn" in self.operations and len(self.operations) >= 2,
            "capture coverage",
            "requires at least three ticks, a same-tick batch with multiple successes, observed movement, "
            "and successful spawn and control",
        )

    def summary(self):
        return {
            "ticks": self.ticks,
            "commands": self.commands,
            "successes": self.successes,
            "rejections": self.rejections,
            "same_tick_batches": self.same_tick_batches,
            "same_tick_successes": self.same_tick_successes,
            "ball_observations": self.ball_observations,
            "movement_ticks": self.movement_ticks,
            "operations": sorted(self.operations),
        }


class Writer:
    def __init__(self, path, name, revision, source):
        self.path = Path(path)
        self.header = {
            "format": FORMAT, "version": VERSION, "kind": "capture",
            "name": name, "reference_revision": revision, "source": source,
        }
        validate_header(self.header)
        self.stream = None
        self.temporary = None
        self.digest = hashlib.sha256()
        self.coverage = Coverage()
        self.sequence = 0
        self.size = 0
        self.system = None

    def __enter__(self):
        require(not self.path.exists(), "capture output", f"already exists: {self.path}")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.stream = tempfile.NamedTemporaryFile(
            mode="wb", prefix=".destiny-", suffix=".partial", delete=False, dir=self.path.parent,
        )
        self.temporary = Path(self.stream.name)
        try:
            self.write(self.header)
        except Exception:
            self.__exit__()
            raise
        return self

    def write(self, entry, hash_line=True):
        raw = encode(entry)
        self.size += len(raw)
        require(len(raw) <= MAX_LINE and self.size <= MAX_CAPTURE, "capture", "size limit exceeded")
        self.stream.write(raw)
        if hash_line:
            self.digest.update(raw)

    def append(self, step, result):
        index = self.sequence
        require(index <= MAX_TICKS, "capture", "tick limit exceeded")
        request(step, index, self.system)
        records = response(result, index, len(step.get("commands", [])), "reference")
        if index == 0:
            self.system = step["solar_system_id"]
        self.coverage.add(step, result, records)
        self.write({"type": "step", "sequence": index, "request": step, "response": result})
        self.sequence += 1

    def seal(self, publish=None):
        self.coverage.check()
        self.write({"type": "seal", "steps": self.sequence, "sha256": self.digest.hexdigest()},
                   hash_line=False)
        self.stream.flush()
        os.fsync(self.stream.fileno())
        self.stream.close()
        # Publish once, only after an explicit seal, without replacing an earlier artifact.
        write_link = lambda: os.link(self.temporary, self.path)
        coverage = self.coverage.summary()
        if publish is None:
            write_link()
        else:
            publish(write_link, coverage)
        return coverage

    def __exit__(self, *_):
        if self.stream is not None:
            self.stream.close()
        if self.temporary is not None:
            self.temporary.unlink(missing_ok=True)


def validate_header(header):
    obj(header, "capture header", ("format", "version", "kind", "name",
                                 "reference_revision", "source"))
    schema(header, "capture")
    text(header["name"], "capture name")
    text(header["reference_revision"], "reference revision")
    require(header["source"] in ("fixture", "live"), "capture source", "expected fixture or live")


def read(path):
    capture_digest = hashlib.sha256()
    content_digest = hashlib.sha256()
    coverage = Coverage()
    steps = []
    sealed = False
    with Path(path).open("rb") as stream:
        iterator = lines(stream)
        require(bool(first := next(iterator, None)), "capture", "empty file")
        header_line, header = first
        validate_header(header)
        content_digest.update(header_line)
        capture_digest.update(header_line)
        for raw, frame in iterator:
            require(not sealed, "capture", "data after final seal")
            capture_digest.update(raw)
            index = len(steps)
            if isinstance(frame, dict) and frame.get("type") == "seal":
                obj(frame, "seal", ("type", "steps", "sha256"))
                integer(frame["steps"], "seal.steps", 0, MAX_TICKS + 1)
                require(frame["steps"] == index, "seal", "step count differs")
                require(frame["sha256"] == content_digest.hexdigest(), "seal", "checksum differs")
                sealed = True
                continue
            obj(frame, "frame", ("type", "sequence", "request", "response"))
            require(frame["type"] == "step", "frame.type", "expected step")
            require(index <= MAX_TICKS, "capture", "tick limit exceeded")
            integer(frame["sequence"], "frame.sequence", index, index)
            step = request(frame["request"], index, steps[0][0]["solar_system_id"] if steps else None)
            result = frame["response"]
            records = response(result, index, len(step.get("commands", [])), "reference")
            coverage.add(step, result, records)
            steps.append((step, result, records))
            content_digest.update(raw)
    require(sealed, "capture", "missing final seal")
    coverage.check()
    return header, steps, capture_digest.hexdigest(), coverage.summary()


class Difference(ContractError):
    pass


def equal(actual, expected, path):
    if actual != expected:
        raise Difference(f"{path}: expected {expected!r}, received {actual!r}")


def close(actual, expected, field, path):
    absolute, relative = TOLERANCE[field]
    if not math.isclose(actual, expected, abs_tol=absolute, rel_tol=relative):
        raise Difference(
            f"{path}: expected {expected!r}, received {actual!r} "
            f"(absolute tolerance {absolute}, relative tolerance {relative})"
        )


def compare(actual, expected, expected_records, index, source):
    path = f"{source} tick {index}"
    records = response(actual, index, len(expected["outcomes"]), source)
    equal(actual["live_ball_count"], expected["live_ball_count"], f"{path}.live_ball_count")
    for offset, (given, wanted) in enumerate(zip(actual["outcomes"], expected["outcomes"])):
        # API status and output identity are contractual. Diagnostic text can differ.
        given = {k: v for k, v in given.items() if k != "message"}
        wanted = {k: v for k, v in wanted.items() if k != "message"}
        equal(given, wanted, f"{path}.outcomes[{offset}]")
    if records.keys() != expected_records.keys():
        missing = sorted(expected_records.keys() - records.keys())
        extra = sorted(records.keys() - expected_records.keys())
        raise Difference(f"{path}.records: missing={missing[:10]}, unexpected={extra[:10]}")
    for key in sorted(expected_records):
        given = records[key]
        wanted = expected_records[key]
        ball_path = f"{path}.ball[{key[0]}:{key[1]}]"
        for field in ("bubbleId", "isGlobal", "isCloaked"):
            equal(given.get(field), wanted.get(field), f"{ball_path}.{field}")
        given = given["state"]
        wanted = wanted["state"]
        equal(sorted(given), sorted(wanted), ball_path)
        equal(given["mode"], wanted["mode"], f"{ball_path}.mode")
        for field in TOLERANCE:
            if field not in given:
                continue
            slot = f"{ball_path}.{field}"
            if field == "radiusM":
                close(given[field], wanted[field], field, slot)
                continue
            actual_axes = given[field]
            expected_axes = wanted[field]
            sign = 1
            if field == "orientation" and sum(
                actual_axes[axis] * expected_axes[axis] for axis in expected_axes
            ) < 0:
                sign = -1
            for axis, value in expected_axes.items():
                close(sign * actual_axes[axis], value, field, f"{slot}.{axis}")
