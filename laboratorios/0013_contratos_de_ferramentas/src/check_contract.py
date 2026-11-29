"""Check captured tool calls against a consumer version."""

import argparse
import json
from pathlib import Path

CONTRACTS = {
    "v1": {"sku": str, "quantity": int},
    "v2": {"sku": str, "quantity": int, "warehouse": str},
}
FIXTURE = Path(__file__).resolve().parents[1] / "examples" / "compatible.json"


def check_call(call, consumer):
    if not isinstance(call, dict) or not isinstance(call.get("arguments"), dict):
        raise ValueError("Expected a call with an arguments object")
    if call.get("version") != consumer:
        return ["unsupported_version"]
    expected = CONTRACTS[consumer]
    arguments = call["arguments"]
    reasons = []
    if expected.keys() - arguments.keys():
        reasons.append("missing_field")
    if arguments.keys() - expected.keys():
        reasons.append("unknown_field")
    for field in expected.keys() & arguments.keys():
        value = arguments[field]
        if type(value) is not expected[field] or (isinstance(value, str) and not value.strip()) or (
            type(value) is int and value < 1
        ):
            reasons.append("invalid_field_value")
            break
    return reasons


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--consumer", choices=CONTRACTS, default="v1")
    parser.add_argument("--input", default=FIXTURE, type=Path)
    args = parser.parse_args()
    try:
        calls = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(calls, list) or not calls:
            raise ValueError("Expected a nonempty list of calls")
        results = [{"case": index, "reasons": check_call(call, args.consumer)}
                   for index, call in enumerate(calls, 1)]
    except (OSError, ValueError, TypeError) as error:
        parser.error(str(error))
    passed = all(not row["reasons"] for row in results)
    print(json.dumps({"consumer": args.consumer, "decision": "pass" if passed else "hold", "cases": results}, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
