"""Record, mirror, inspect and replay Destiny shadow sessions."""

import argparse
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

from .capture import FORMAT, Writer, compare, read, scenario
from .contract import VERSION, ContractError, encode, require, response
from .transport import Http, Process


def timeout_arg(value):
    number = float(value)
    if not math.isfinite(number) or not 0 < number <= 120:
        raise argparse.ArgumentTypeError("timeout must be in (0, 120] seconds")
    return number


def argv_arg(value):
    try:
        args = json.loads(value)
    except json.JSONDecodeError as error:
        raise argparse.ArgumentTypeError("expected JSON argument array") from error
    if not isinstance(args, list) or not args or not all(isinstance(part, str) and part for part in args):
        raise argparse.ArgumentTypeError("expected nonempty JSON string argument array")
    return args


def candidate_args(parser):
    endpoints = parser.add_mutually_exclusive_group(required=True)
    endpoints.add_argument("--candidate-http", help="isolated shadow HTTP step endpoint")
    endpoints.add_argument("--candidate-command", type=argv_arg, help="candidate process argv as JSON")


def candidate(args):
    if args.candidate_http:
        return Http(args.candidate_http, args.timeout, "candidate")
    return Process(args.candidate_command, args.timeout, "candidate")


def report(result, path=None):
    raw = encode({"format": FORMAT, "version": VERSION, **result})
    if path:
        with Path(path).open("xb") as stream:
            stream.write(raw)
    sys.stdout.buffer.write(raw)


def record(args, mirror=False):
    name, steps = scenario(args.scenario)
    with Writer(args.capture, name, args.reference_revision, "fixture") as writer:
        if mirror:
            with candidate(args) as dry_run:
                record_steps(args, steps, writer, dry_run)
        else:
            record_steps(args, steps, writer)
        return writer.seal()


def record_steps(args, steps, writer, dry_run=None):
    with Process(args.reference_command, args.timeout, "reference") as reference:
        for index, step in enumerate(steps):
            observed = reference.step(step)
            writer.append(step, observed)
            if dry_run:
                records = response(observed, index, len(step.get("commands", [])), "reference")
                compare(dry_run.step(step), observed, records, index, "candidate")


def replay(args):
    header, steps, digest, coverage = read(args.capture)
    if args.scenario:
        name, declared = scenario(args.scenario)
        require(header["name"] == name, "capture scenario", "name differs from declared scenario")
        require(len(steps) == len(declared), "capture scenario", "step count differs from declared scenario")
        for index, (sealed, intended) in enumerate(zip(steps, declared)):
            require(sealed[0] == intended, "capture scenario", f"request differs at step {index}")
    if args.require_source:
        require(header["source"] == args.require_source, "capture source",
                f"expected {args.require_source}, received {header['source']}")
    if args.capture_sha256:
        require(digest == args.capture_sha256, "capture checksum", "approved digest differs")
    for _ in range(args.repeat):
        if args.reference_command:
            with Process(args.reference_command, args.timeout, "reference replay") as reference:
                replay_steps(steps, reference)
        with candidate(args) as dry_run:
            replay_steps(steps, dry_run)
    return {
        "result": "pass", "capture_sha256": digest, "capture": header,
        "coverage": coverage, "runs": args.repeat,
        "reference_rerun": bool(args.reference_command),
        "candidate_identity": args.candidate_identity,
    }


def replay_steps(steps, adapter):
    for index, (step, expected, records) in enumerate(steps):
        compare(adapter.step(step), expected, records, index, adapter.label)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="action", required=True)
    for action in ("record", "mirror"):
        command = subcommands.add_parser(action)
        command.add_argument("scenario", type=Path)
        command.add_argument("capture", type=Path)
        command.add_argument("--reference-command", type=argv_arg, required=True)
        command.add_argument("--reference-revision", required=True)
        command.add_argument("--timeout", type=timeout_arg, default=10.0)
        if action == "mirror":
            candidate_args(command)

    check = subcommands.add_parser("replay")
    check.add_argument("capture", type=Path)
    check.add_argument("--reference-command", type=argv_arg)
    check.add_argument("--timeout", type=timeout_arg, default=10.0)
    check.add_argument("--repeat", type=int, choices=range(1, 21), default=2)
    check.add_argument("--require-source", choices=("fixture", "live"))
    check.add_argument("--capture-sha256")
    check.add_argument("--scenario", type=Path, help="verify the capture contains this exact scenario")
    check.add_argument("--candidate-identity")
    check.add_argument("--report", type=Path)
    candidate_args(check)

    inspect = subcommands.add_parser("inspect")
    inspect.add_argument("capture", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.action == "inspect":
            header, _, digest, coverage = read(args.capture)
            report({"capture": header, "capture_sha256": digest, "coverage": coverage})
        elif args.action == "replay":
            report(replay(args), args.report)
        else:
            coverage = record(args, mirror=args.action == "mirror")
            with args.capture.open("rb") as stream:
                digest = hashlib.file_digest(stream, "sha256").hexdigest()
            report({"result": args.action, "capture_sha256": digest, "coverage": coverage})
    except (ContractError, OSError, subprocess.SubprocessError) as error:
        print(f"shadow: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
