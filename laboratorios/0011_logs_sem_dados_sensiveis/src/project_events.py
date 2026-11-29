"""Project sample tool events to a restricted JSON Lines schema."""

import argparse
import json
from pathlib import Path
import sys


OPERATIONS = ("lookup", "summarize")
OUTCOMES = ("ok", "failed", "skipped")
MAX_DURATION_MS = 600_000


def project_event(event):
    if not isinstance(event, dict):
        raise ValueError("Expected an event object")
    projected = {"event": "tool_completed"}
    invalid = []
    for field, allowed in (("operation", OPERATIONS), ("outcome", OUTCOMES)):
        value = event.get(field)
        if value in allowed:
            projected[field] = value
        else:
            invalid.append(field)

    duration = event.get("duration_ms")
    if type(duration) is int and 0 <= duration <= MAX_DURATION_MS:
        projected["duration_ms"] = duration
    else:
        invalid.append("duration_ms")
    if invalid:
        projected["invalid_fields"] = invalid
    return projected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("events", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.events.read_text(encoding="utf-8"))
        if not isinstance(payload, list):
            raise ValueError("Expected an array of tool completion events")
        events = [project_event(event) for event in payload]
    except (OSError, ValueError, RecursionError):
        print("Invalid event input", file=sys.stderr)
        return 2
    for event in events:
        print(json.dumps(event, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
