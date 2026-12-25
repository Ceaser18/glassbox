import json
import time


class Trace:
    """Appends one JSON line per event, so every run can be replayed."""

    def __init__(self, path=None):
        self.path = path

    def log(self, event, **data):
        if self.path is None:
            return
        record = {"time": round(time.time(), 3), "event": event, **data}
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, default=str) + "\n")
