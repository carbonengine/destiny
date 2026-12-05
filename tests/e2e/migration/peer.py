"""A request-checking process peer for the shadow CLI's public v1 protocol."""

import json
import sys
import time
from pathlib import Path


def main():
    script, journal, behavior = sys.argv[1:]
    exchanges = json.loads(Path(script).read_text(encoding="utf-8"))
    output = sys.stdout.buffer
    with Path(journal).open("a", encoding="utf-8") as log:
        for index, raw in enumerate(sys.stdin.buffer):
            request = json.loads(raw)
            log.write(json.dumps(request) + "\n")
            log.flush()
            wanted, response = exchanges[index]
            if request != wanted:
                print("unexpected step request", file=sys.stderr)
                return 3
            data = (json.dumps(response, ensure_ascii=False) + "\n").encode()
            if behavior == "stderr":
                print(f"observed request {index}", file=sys.stderr, flush=True)
            if index == 2:
                if behavior == "truncated":
                    output.write(data[:len(data) // 2])
                    output.flush()
                    return 2
                if behavior == "timeout":
                    time.sleep(8)
                if behavior == "stdout":
                    output.write(b"diagnostic on wrong stream\n")
            output.write(data)
            output.flush()
        if behavior == "extra":
            output.write(b'{"tick":"0"}\n')
            output.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
