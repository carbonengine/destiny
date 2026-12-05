"""Publish committed observations from the authoritative monolith boundary."""

import queue
import threading

from .capture import Writer
from .contract import ContractError, decode, encode

SEAL = object()


class LiveCapture:
    """Best-effort observation for a single park, from reset through an explicit seal.

    The producer owns the park. It publishes only completed native ticks, never
    waits for disk or the candidate, and may invalidate a session if any mutation
    happens outside the captured ingress.
    """

    def __init__(self, path, name, reference_revision, capacity=64):
        self.frames = queue.Queue(maxsize=capacity)
        self.failed = threading.Event()
        self.lock = threading.Lock()
        self.failure = None
        self.result = None
        self.thread = threading.Thread(
            target=self.write, args=(path, name, reference_revision), daemon=True,
        )
        self.thread.start()

    def invalidate(self, reason):
        with self.lock:
            if self.result is None and not self.failed.is_set():
                self.failure = reason
                self.failed.set()

    def committed(self, step, result):
        """Snapshot the in-order data before handing it to the capture thread."""
        if self.failed.is_set():
            return
        try:
            self.frames.put_nowait(encode([step, result]))
        except queue.Full:
            self.invalidate("capture fell behind the live tick stream")
        except (ContractError, ValueError, RecursionError, TypeError) as error:
            self.invalidate(f"capture cannot encode an authoritative step: {error}")

    def write(self, path, name, reference_revision):
        try:
            with Writer(path, name, reference_revision, "live") as writer:
                while not self.failed.is_set():
                    try:
                        frame = self.frames.get(timeout=0.1)
                    except queue.Empty:
                        continue
                    if self.failed.is_set():
                        return
                    if frame is SEAL:
                        writer.seal(self.publish)
                        return
                    writer.append(*decode(frame))
        except Exception as error:
            self.invalidate(f"live capture failed: {error}")

    def publish(self, write_link, coverage):
        with self.lock:
            if not self.failed.is_set():
                write_link()
                self.result = coverage

    def seal(self, timeout=10.0):
        """Called after the final committed tick while ingress is quiescent."""
        if self.failed.is_set():
            raise ContractError(self.failure)
        try:
            self.frames.put(SEAL, timeout=timeout)
        except queue.Full as error:
            self.invalidate("capture did not drain before seal")
            raise ContractError(self.failure) from error
        self.thread.join(timeout)
        if self.result is None:
            self.invalidate("live capture did not finish sealing")
        if self.failed.is_set():
            raise ContractError(self.failure)
        return self.result

    def abort(self):
        if self.result is None and not self.failed.is_set():
            self.invalidate("capture ended before its explicit seal")
