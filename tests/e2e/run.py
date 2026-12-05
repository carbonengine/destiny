#!/usr/bin/env python3
"""Run the roadmap through public client and environment interfaces."""

import argparse
import fnmatch
import importlib
import json
import re
import sys
import tempfile
import time
import traceback
from pathlib import Path

from runtime import Context, RemoteError, REPO, SUITE, Unavailable


def catalog():
    cases = {}
    for path in sorted((REPO / "roadmaps/test_suite").glob("*.md")):
        for line in path.read_text().splitlines():
            match = re.fullmatch(r"- (test_[a-z][a-z0-9]*(?:_[a-z0-9]+)*)", line)
            if not match or match[1] in cases:
                raise ValueError(f"{path}: invalid or duplicate entry: {line}")
            cases[match[1]] = path.stem
    if not cases:
        raise ValueError("the roadmap is empty")
    return cases


def implementations(roadmap):
    results = {}
    for path in sorted(SUITE.rglob("cases_*.py")):
        module = ".".join(path.relative_to(SUITE).with_suffix("").parts)
        bindings = importlib.import_module(module).CASES
        if not isinstance(bindings, dict):
            raise TypeError(f"{module}.CASES must be a mapping")
        for name, run in bindings.items():
            if name in results or name not in roadmap or not callable(run):
                raise ValueError(f"{module}: invalid or duplicate case {name!r}")
            results[name] = run
    return results


def execute(run, config, verbose):
    start = time.monotonic()
    try:
        with tempfile.TemporaryDirectory(prefix="destiny-e2e-") as directory:
            ctx = Context(config, directory)
            try:
                run(ctx)
            except BaseException as error:
                try:
                    ctx.close()
                except Exception as cleanup:
                    raise RuntimeError(f"{error}; fixture cleanup failed: {cleanup}") from error
                raise
            else:
                ctx.close()
        status, detail = "pass", None
    except Unavailable as exc:
        status, detail = "unavailable", str(exc)
    except RemoteError as exc:
        if exc.code == "UNSUPPORTED_CAPABILITY":
            status, detail = "unavailable", exc.message
        else:
            status, detail = "fail", str(exc)
            if verbose: traceback.print_exc()
    except Exception as exc:
        status, detail = "fail", f"{type(exc).__name__}: {exc}"
        if verbose:
            traceback.print_exc()
    return {
        "status": status,
        "seconds": round(time.monotonic() - start, 3),
        "detail": detail,
    }


def load_profiles(paths):
    def merge(target, source):
        for key, value in source.items():
            if isinstance(target.get(key), dict) and isinstance(value, dict):
                merge(target[key], value)
            else:
                target[key] = value
    result = {}
    for path in paths:
        layer = json.loads(path.read_text())
        if not isinstance(layer, dict):
            raise ValueError(f"{path}: profile must be an object")
        for channel, settings in layer.get("channels", {}).items():
            previous = result.get("channels", {}).get(channel, {})
            if "url" in settings: previous.pop("argv",None)
            if "argv" in settings: previous.pop("url",None)
        merge(result, layer)
    return result


def report(path, results, total):
    with tempfile.NamedTemporaryFile(mode="w",dir=path.parent,delete=False) as handle:
        pending=Path(handle.name)
        try:
            json.dump({"version":1,"selected":total,"complete":len(results)==total,"results":results},handle,indent=2)
            handle.write("\n")
        except BaseException:
            pending.unlink(missing_ok=True)
            raise
    try:
        pending.replace(path)
    finally:
        pending.unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, action="append", default=[], help="test environment JSON, later profiles override earlier settings")
    parser.add_argument(
        "--category",
        action="append",
        default=[],
        help="exact roadmap filename stem, repeatable",
    )
    parser.add_argument(
        "--name",
        action="append",
        default=[],
        help="shell glob on full case name, repeatable",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--list",
        action="store_true",
        help="list selected catalog entries and registration state",
    )
    mode.add_argument(
        "--audit",
        action="store_true",
        help="check exact catalog registration without launching a target",
    )
    parser.add_argument("--report", type=Path, help="write the per-case result as JSON")
    parser.add_argument(
        "--verbose", action="store_true", help="include exception tracebacks"
    )
    args = parser.parse_args(argv)
    if not __debug__:
        parser.error("this suite requires Python assertions; run without -O")
    roadmap = catalog()
    bindings = implementations(roadmap)
    unknown = set(args.category) - set(roadmap.values())
    if unknown:
        parser.error(f"unknown categories: {sorted(unknown)}")
    selected = [
        name
        for name, category in roadmap.items()
        if (not args.category or category in args.category)
        and (
            not args.name
            or any(fnmatch.fnmatchcase(name, pattern) for pattern in args.name)
        )
    ]
    if not selected:
        parser.error("selection matches no catalog entries")
    missing = [name for name in selected if name not in bindings]
    if args.list:
        for name in selected:
            print(roadmap[name], "registered" if name in bindings else "missing", name)
        return 0
    if args.audit:
        for name in missing:
            print("missing", roadmap[name], name)
        print(
            f"{len(selected) - len(missing)}/{len(selected)} selected entries registered"
        )
        return int(bool(missing))
    config = load_profiles(args.profile)
    results = {}
    if args.report:
        report(args.report,results,len(selected))
    for name in selected:
        result = (
            execute(bindings[name], config, args.verbose)
            if name in bindings
            else {
                "status": "missing",
                "detail": "no implementation registered",
                "seconds": 0,
            }
        )
        results[name] = {"category": roadmap[name], **result}
        if args.report:
            report(args.report,results,len(selected))
        print(result["status"].upper(), name, result["detail"] or "", flush=True)
    counts = {
        status: sum(item["status"] == status for item in results.values())
        for status in ("pass", "fail", "unavailable", "missing")
    }
    print(", ".join(f"{count} {status}" for status, count in counts.items()))
    return int(counts["pass"] != len(selected))


if __name__ == "__main__":
    sys.exit(main())
