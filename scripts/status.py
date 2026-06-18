#!/usr/bin/env python3
"""Report agent status to AI Status Light."""
import sys
import json
import time
from pathlib import Path

STATUS_DIR = Path.home() / ".ai-status-light" / "status"
VALID_STATES = ["running", "waiting", "done", "error", "idle"]


def main():
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} <agent> <state> [-m message]")
        print(f"States: {', '.join(VALID_STATES)}")
        sys.exit(1)

    agent = sys.argv[1]
    state = sys.argv[2]

    if state not in VALID_STATES:
        print(f"Invalid state: {state}. Use: {', '.join(VALID_STATES)}")
        sys.exit(1)

    message = ""
    if "-m" in sys.argv:
        idx = sys.argv.index("-m")
        if idx + 1 < len(sys.argv):
            message = sys.argv[idx + 1]

    STATUS_DIR.mkdir(parents=True, exist_ok=True)

    if state == "idle":
        f = STATUS_DIR / f"{agent}.json"
        if f.exists():
            f.unlink()
        print(f"{agent} -> idle (cleared)")
    else:
        prev_msg = ""
        status_file = STATUS_DIR / f"{agent}.json"
        if status_file.exists():
            try:
                prev = json.loads(status_file.read_text("utf-8"))
                prev_msg = prev.get("message", "")
            except:
                pass

        if not message and prev_msg:
            message = prev_msg

        data = {"state": state, "message": message, "updated_at": time.time()}
        status_file.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        print(f"{agent} -> {state}" + (f" ({message})" if message else ""))


if __name__ == "__main__":
    main()
