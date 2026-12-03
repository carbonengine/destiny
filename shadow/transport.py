"""Adapters for the process and HTTP forms of the same step protocol."""

import http.client
import queue
import subprocess
import threading
from urllib.parse import urlsplit

from .contract import MAX_LINE, ContractError, decode, encode, require


def bounded(call, timeout, label):
    results = queue.Queue(maxsize=1)

    def run():
        try:
            results.put((True, call()))
        except Exception as error:
            results.put((False, error))

    threading.Thread(target=run, daemon=True).start()
    try:
        success, value = results.get(timeout=timeout)
    except queue.Empty as error:
        raise ContractError(f"{label}: timed out after {timeout:g}s") from error
    if not success:
        raise ContractError(f"{label}: {value}") from value
    return value


class Process:
    def __init__(self, argv, timeout, label):
        require(isinstance(argv, list) and bool(argv)
                and all(isinstance(part, str) and part for part in argv), label,
                "expected nonempty process argument vector")
        self.argv = argv
        self.label = label
        self.timeout = timeout
        self.process = None

    def __enter__(self):
        self.process = subprocess.Popen(
            self.argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        )
        return self

    def step(self, payload):
        def exchange():
            raw = encode(payload)
            require(len(raw) <= MAX_LINE, self.label, "request size limit exceeded")
            self.process.stdin.write(raw)
            self.process.stdin.flush()
            return self.process.stdout.readline(MAX_LINE + 1)

        raw = bounded(exchange, self.timeout, self.label)
        require(raw.endswith(b"\n"), self.label, "missing or unterminated response")
        return decode(raw)

    def __exit__(self, exc_type, *_):
        process = self.process
        try:
            if exc_type is None:
                # Reject extra events and a process that fails after its last response.
                process.stdin.close()
                extra = bounded(lambda: process.stdout.read(1), self.timeout, self.label)
                require(not extra, self.label, "unexpected response after the final step")
                require(process.wait(timeout=self.timeout) == 0, self.label,
                        f"adapter exited with status {process.returncode}")
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
            process.stdin.close()
            process.stdout.close()


class Http:
    def __init__(self, endpoint, timeout, label):
        self.url = urlsplit(endpoint)
        self.timeout = timeout
        self.label = label
        require(
            self.url.scheme in ("http", "https") and bool(self.url.hostname)
            and self.url.username is None and not self.url.query and not self.url.fragment
            and self.url.path == "/shadow/v1/step",
            label, "expected http(s)://host[:port]/shadow/v1/step",
        )

    def __enter__(self):
        return self

    def __exit__(self, *_):
        pass

    def step(self, payload):
        def exchange():
            raw = encode(payload)
            require(len(raw) <= MAX_LINE, self.label, "request size limit exceeded")
            connection_type = (
                http.client.HTTPSConnection if self.url.scheme == "https"
                else http.client.HTTPConnection
            )
            connection = connection_type(self.url.hostname, self.url.port, timeout=self.timeout)
            try:
                connection.request("POST", self.url.path, body=raw, headers={
                    "Content-Type": "application/json",
                    "Accept": "application/json",
                })
                reply = connection.getresponse()
                require(reply.status == 200, self.label, f"HTTP status {reply.status}")
                require(reply.headers.get_content_type() == "application/json",
                        self.label, "expected JSON response")
                lengths = reply.headers.get_all("Content-Length", [])
                if lengths:
                    values = {part.strip() for header in lengths for part in header.split(",")}
                    require(len(values) == 1 and not reply.chunked, self.label, "ambiguous HTTP response length")
                    length = values.pop()
                    require(length.isascii() and length.isdecimal() and len(length) <= 19,
                            self.label, "invalid HTTP response length")
                    expected = int(length)
                    require(expected <= MAX_LINE, self.label, "response size limit exceeded")
                raw = reply.read(MAX_LINE + 1)
                require(len(raw) <= MAX_LINE, self.label, "response size limit exceeded")
                if lengths:
                    require(len(raw) == expected, self.label, "incomplete HTTP response body")
                return raw
            finally:
                connection.close()

        return decode(bounded(exchange, self.timeout, self.label))
