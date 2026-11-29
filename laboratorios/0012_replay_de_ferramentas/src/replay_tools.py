"""Replay the tool boundary of a local sample inventory workflow."""

import argparse
import json
from pathlib import Path
import re
import sys


TOOLS = ("lookup_product", "count_available")


class ReplayMismatch(Exception):
    def __init__(self, reason, call):
        self.reason = reason
        self.call = call


class Replay:
    def __init__(self, steps):
        self.steps = steps
        self.position = 0

    def __call__(self, tool, arguments):
        if self.position == len(self.steps):
            raise ReplayMismatch("extra-call", self.position + 1)
        step = self.steps[self.position]
        if tool != step["tool"] or arguments != step["arguments"]:
            raise ReplayMismatch("unexpected-call", self.position + 1)
        self.position += 1
        return step["result"]

    def finish(self):
        if self.position != len(self.steps):
            raise ReplayMismatch("unused-step", self.position + 1)


def load_steps(recording):
    if (
        not isinstance(recording, dict)
        or type(recording.get("version")) is not int
        or recording["version"] != 1
        or not isinstance(recording.get("steps"), list)
    ):
        raise ValueError("Expected a version 1 recording")
    for step in recording["steps"]:
        if (
            not isinstance(step, dict)
            or set(step) != {"tool", "arguments", "result"}
            or step["tool"] not in TOOLS
            or not isinstance(step["arguments"], dict)
            or not isinstance(step["result"], dict)
        ):
            raise ValueError("Invalid recorded step")
    return recording["steps"]


def inventory_report(sku, call):
    product = call("lookup_product", {"sku": sku})
    warehouse = product.get("warehouse")
    if not isinstance(warehouse, str) or not re.fullmatch(r"[a-z][a-z0-9-]{0,23}", warehouse):
        raise ValueError("Invalid recorded warehouse")
    inventory = call("count_available", {"sku": sku, "warehouse": warehouse})
    available = inventory.get("available")
    if type(available) is not int or available < 0:
        raise ValueError("Invalid recorded stock count")
    return {"status": "matched", "sku": sku, "available": available}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recording", type=Path)
    parser.add_argument("--sku", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Z][A-Z0-9-]{0,23}", args.sku):
        parser.error("--sku must contain an uppercase synthetic inventory ID")
    try:
        recording = json.loads(args.recording.read_text(encoding="utf-8"))
        replay = Replay(load_steps(recording))
        summary = inventory_report(args.sku, replay)
        replay.finish()
    except ReplayMismatch as exc:
        print(json.dumps({"status": "mismatch", "reason": exc.reason, "call": exc.call}))
        return 1
    except (OSError, ValueError, RecursionError):
        print("Invalid replay data", file=sys.stderr)
        return 2
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
