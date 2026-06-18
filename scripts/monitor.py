#!/usr/bin/env python3
"""
AI Status Light - Agent Monitor Daemon
Watches workspace for file changes.
- Files changing → Running
- Activity stopped → Done (persists until cleared)
"""
import sys
import os
import json
import time
import threading
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

STATUS_DIR = Path.home() / ".ai-status-light" / "status"
AGENT_NAME = sys.argv[1] if len(sys.argv) > 1 else "mimo"
WORKSPACE = sys.argv[2] if len(sys.argv) > 2 else str(Path.home())
DONE_DELAY = 2
CODE_EXTS = {'.py', '.js', '.ts', '.tsx', '.jsx', '.go', '.rs', '.java', '.c', '.cpp', '.h',
             '.rb', '.php', '.swift', '.kt', '.scala', '.sh', '.bat', '.ps1', '.yaml', '.yml',
             '.json', '.toml', '.xml', '.sql', '.md', '.txt', '.css', '.scss', '.html'}


class ActivityMonitor(FileSystemEventHandler):
    def __init__(self):
        self.last_change = 0
        self.timer = None
        self.status_file = STATUS_DIR / f"{AGENT_NAME}.json"

    def on_modified(self, event):
        if not event.is_directory:
            ext = Path(event.src_path).suffix.lower()
            if ext in CODE_EXTS:
                self._set_running(f"Editing {Path(event.src_path).name}")

    def on_created(self, event):
        if not event.is_directory:
            self._set_running(f"Creating {Path(event.src_path).name}")

    def _set_running(self, message):
        STATUS_DIR.mkdir(parents=True, exist_ok=True)
        self.last_change = time.time()
        data = {"state": "running", "message": message, "updated_at": time.time()}
        self.status_file.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        self._reset_timer()

    def _reset_timer(self):
        if self.timer:
            self.timer.cancel()
        self.timer = threading.Timer(DONE_DELAY, self._set_done)
        self.timer.daemon = True
        self.timer.start()

    def _set_done(self):
        if time.time() - self.last_change >= DONE_DELAY:
            if self.status_file.exists():
                try:
                    d = json.loads(self.status_file.read_text("utf-8"))
                    if d.get("state") == "running":
                        d["state"] = "done"
                        d["updated_at"] = time.time()
                        self.status_file.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
                except:
                    pass


def main():
    if not os.path.isdir(WORKSPACE):
        print(f"Workspace not found: {WORKSPACE}")
        sys.exit(1)

    monitor = ActivityMonitor()
    observer = Observer()
    observer.schedule(monitor, WORKSPACE, recursive=True)
    observer.start()
    print(f"Monitoring {AGENT_NAME} in {WORKSPACE}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        if monitor.timer:
            monitor.timer.cancel()
        observer.stop()
    observer.join()


if __name__ == "__main__":
    main()
