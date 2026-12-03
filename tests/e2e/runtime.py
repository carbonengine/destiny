"""Transport for externally driven acceptance tests. No game runtime dependencies."""

import json
import math
import os
import queue
import signal
import subprocess
import threading
import urllib.request
from pathlib import Path


SUITE = Path(__file__).resolve().parent
REPO = SUITE.parent.parent
MAX_REPLY = 32 * 1024 * 1024


class Unavailable(RuntimeError):
    """A required test environment or instrument is missing."""


class ProtocolError(RuntimeError):
    """A peer failed to deliver a complete result for this operation."""


class RemoteError(Exception):
    def __init__(self, code, message):
        self.code, self.message = code, message
        super().__init__(f"{code}: {message}")


def decode(raw):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate key {key!r}")
            result[key] = value
        return result

    def invalid(value):
        raise ValueError(f"invalid JSON number {value}")

    if not raw or len(raw) > MAX_REPLY:
        raise ProtocolError("empty or oversized adapter response")
    try:
        data = json.loads(
            raw.decode("utf-8"), object_pairs_hook=unique, parse_constant=invalid
        )
    except (ValueError, RecursionError) as exc:
        raise ProtocolError(f"invalid adapter JSON: {exc}") from exc
    if isinstance(data, dict):
        if set(data) == {"result"}:
            return data["result"]
        if set(data) == {"error"} and isinstance(data["error"], dict):
            error = data["error"]
            if all(isinstance(error.get(k), str) for k in ("code", "message")):
                raise RemoteError(error["code"], error["message"])
    raise ProtocolError("expected exactly one result or a structured error")


class Process:
    def __init__(self, settings, ctx):
        argv = settings.get("argv")
        if (
            not isinstance(argv, list)
            or not argv
            or not all(isinstance(v, str) and v for v in argv)
        ):
            raise ValueError("adapter argv must be a nonempty array of strings")
        self.dead = False
        self.lock = threading.Lock()
        self.requests = queue.Queue()
        self.timeout = deadline(settings)
        self.close_timeout = float(settings.get("shutdownSeconds", 5))
        if not math.isfinite(self.close_timeout) or self.close_timeout <= 0:
            raise ValueError("shutdownSeconds must be positive and finite")
        try:
            self.peer = subprocess.Popen(
                [ctx.expand(v) for v in argv],
                cwd=ctx.expand(settings.get("cwd", "{repo}")),
                env={
                    **os.environ,
                    **{k: ctx.expand(v) for k, v in settings.get("env", {}).items()},
                },
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                start_new_session=os.name == "posix",
            )
        except OSError as exc:
            raise Unavailable(f"cannot launch {argv[0]}: {exc}") from exc
        self.thread = threading.Thread(target=self.exchange, daemon=True)
        self.thread.start()

    def exchange(self):
        while (item := self.requests.get()) is not None:
            payload, reply = item
            try:
                self.peer.stdin.write(payload + b"\n")
                self.peer.stdin.flush()
                raw = self.peer.stdout.readline(MAX_REPLY + 1)
                if not raw.endswith(b"\n"):
                    raise ProtocolError("adapter ended without a complete line")
                reply.put(raw)
            except Exception as exc:
                reply.put(exc)
                return

    def call(self, payload):
        with self.lock:
            if self.dead:
                raise ProtocolError("adapter connection is closed")
            reply = queue.Queue(maxsize=1)
            self.requests.put((payload, reply))
            try:
                value = reply.get(timeout=self.timeout)
                if isinstance(value, Exception):
                    raise ProtocolError(str(value)) from value
                return decode(value)
            except (queue.Empty, ProtocolError) as exc:
                self.dead = True
                self.terminate()
                if isinstance(exc, queue.Empty):
                    raise ProtocolError(
                        f"no response in {self.timeout:g} seconds"
                    ) from exc
                raise

    def terminate(self):
        if self.peer.poll() is None:
            try:
                if os.name == "posix":
                    os.killpg(self.peer.pid, signal.SIGKILL)
                else:
                    self.peer.kill()
            except ProcessLookupError:
                pass
        self.peer.wait(timeout=5)

    def close(self):
        already_failed = self.dead
        self.requests.put(None)
        try:
            self.peer.stdin.close()
        except BrokenPipeError:
            pass
        timed_out = False
        try:
            self.peer.wait(timeout=self.close_timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            self.terminate()
        self.peer.stdout.close()
        self.thread.join(timeout=1)
        self.dead = True
        if not already_failed:
            if timed_out:
                raise ProtocolError(f"adapter shutdown exceeded {self.close_timeout:g} seconds")
            if self.peer.returncode:
                raise ProtocolError(f"adapter exited with status {self.peer.returncode}")


def deadline(settings):
    value = float(settings.get("timeoutSeconds", 30))
    if not math.isfinite(value) or value <= 0:
        raise ValueError("timeoutSeconds must be positive and finite")
    return value


class Context:
    def __init__(self, config, tmp):
        self.config, self.tmp = config, Path(tmp)
        self.processes = {}
        self.lock = threading.Lock()

    def expand(self, value):
        for key, path in (("{repo}", REPO), ("{suite}", SUITE), ("{tmp}", self.tmp)):
            value = value.replace(key, str(path))
        return value

    def call(self, channel, op, **args):
        settings = self.config.get("channels", {}).get(channel)
        if settings is None:
            raise Unavailable(f"profile has no {channel!r} channel")
        if not isinstance(settings, dict) or ("url" in settings) == (
            "argv" in settings
        ):
            raise ValueError(f"{channel}: configure exactly one url or argv")
        payload = json.dumps({"op": op, **args}, allow_nan=False).encode("utf-8")
        if "url" in settings:
            req = urllib.request.Request(
                settings["url"],
                data=payload,
                headers={"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=deadline(settings)) as response:
                return decode(response.read(MAX_REPLY + 1))
        with self.lock:
            if channel not in self.processes:
                self.processes[channel] = Process(settings, self)
            process = self.processes[channel]
        return process.call(payload)

    def close(self):
        processes, self.processes = self.processes, {}
        failures = []
        for name, process in processes.items():
            try:
                process.close()
            except Exception as error:
                failures.append(f"{name}: {error}")
        if failures:
            raise ProtocolError(", ".join(failures))
