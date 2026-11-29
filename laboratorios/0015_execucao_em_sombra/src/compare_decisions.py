"""Compare recorded decisions from a primary and a shadow run."""

import argparse
import json
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def decisions(path):
    rows = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        raise ValueError("Expected a list of recorded decisions")
    entries = {}
    for row in rows:
        case_id, action = row["id"], row["action"]
        if not isinstance(case_id, str) or not case_id or case_id in entries:
            raise ValueError("Case IDs must be nonempty and unique")
        if action not in ("abstain", "answer", "propose"):
            raise ValueError("Invalid recorded action")
        target = row.get("target")
        if action == "propose":
            if not isinstance(target, str) or not target.strip():
                raise ValueError("A proposal requires a target")
        elif target is not None:
            raise ValueError("Only proposals may declare a target")
        entries[case_id] = (action, target)
    return entries


def compare(primary, shadow):
    if not primary or shadow.keys() - primary.keys():
        raise ValueError("Expected primary cases and no unknown shadow IDs")
    differences, missing = [], []
    for case_id, expected in primary.items():
        if case_id not in shadow:
            missing.append(case_id)
        elif shadow[case_id] != expected:
            reason = "action_changed" if shadow[case_id][0] != expected[0] else "target_changed"
            differences.append({"id": case_id, "reason": reason})
    compared = len(primary) - len(missing)
    return {"primary_cases": len(primary), "compared": compared,
            "agreement_rate": (compared - len(differences)) / compared if compared else None,
            "differences": differences, "missing": missing}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primary", default=EXAMPLES / "primary.json", type=Path)
    parser.add_argument("--shadow", default=EXAMPLES / "shadow.json", type=Path)
    args = parser.parse_args()
    try:
        result = compare(decisions(args.primary), decisions(args.shadow))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
