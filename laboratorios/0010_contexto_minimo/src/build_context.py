"""Build a deterministic, size-limited packet from curated ticket data."""

import argparse
import json
from pathlib import Path
import sys


REQUIRED = ("task", "acceptance_criteria")
OPTIONAL = ("implementation_note", "reference")


def encode(packet):
    return (json.dumps(packet, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")


def build_context(ticket, max_bytes):
    if not isinstance(ticket, dict):
        raise ValueError("Expected a JSON object")
    if not isinstance(ticket.get("task"), str) or not ticket["task"].strip():
        raise ValueError("Expected a non-empty task")
    criteria = ticket.get("acceptance_criteria")
    if not isinstance(criteria, list) or not criteria or not all(
        isinstance(item, str) and item.strip() for item in criteria
    ):
        raise ValueError("Expected a list of non-empty acceptance criteria")
    for field in OPTIONAL:
        if field in ticket and (not isinstance(ticket[field], str) or not ticket[field].strip()):
            raise ValueError(f"Expected non-empty text for {field}")

    packet = {field: ticket[field] for field in REQUIRED}
    if len(encode(packet)) > max_bytes:
        return None
    for field in OPTIONAL:
        if field in ticket:
            candidate = dict(packet, **{field: ticket[field]})
            if len(encode(candidate)) <= max_bytes:
                packet = candidate
    return encode(packet)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ticket", type=Path)
    parser.add_argument("--max-bytes", type=int, required=True)
    args = parser.parse_args()
    if args.max_bytes < 1:
        parser.error("--max-bytes must be positive")
    try:
        ticket = json.loads(args.ticket.read_text(encoding="utf-8"))
        packet = build_context(ticket, args.max_bytes)
    except (OSError, ValueError, RecursionError):
        print("Invalid ticket input", file=sys.stderr)
        return 2
    if packet is None:
        print("Required context exceeds the byte budget", file=sys.stderr)
        return 1
    sys.stdout.buffer.write(packet)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
