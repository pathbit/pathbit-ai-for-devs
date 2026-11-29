"""Retry a simulated inventory reservation after an ambiguous timeout."""

import argparse
import json


class ReservationTool:
    def __init__(self, scenario):
        self.scenario = scenario
        self.receipts = {}

    def reserve(self, operation_id, quantity):
        existing = self.receipts.get(operation_id)
        if existing is not None:
            if existing["quantity"] != quantity:
                raise ValueError("Operation ID belongs to a different reservation")
            return existing, True

        if self.scenario == "unavailable":
            raise TimeoutError("No receipt arrived")
        receipt = {"reservation_id": f"reservation-{len(self.receipts) + 1}", "quantity": quantity}
        self.receipts[operation_id] = receipt
        if self.scenario == "timeout-after-write":
            raise TimeoutError("The receipt was lost after the write")
        return receipt, False


def reserve_with_retry(tool, operation_id, quantity, attempts):
    for attempt in range(1, attempts + 1):
        try:
            receipt, replayed = tool.reserve(operation_id, quantity)
        except TimeoutError:
            continue
        return {"status": "confirmed", "attempts": attempt, "receipt": receipt,
                "replayed": replayed, "effects": len(tool.receipts)}
    return {"status": "unconfirmed", "attempts": attempts, "receipt": None, "effects": len(tool.receipts)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenario", choices=["normal", "timeout-after-write", "unavailable"],
                        default="timeout-after-write")
    parser.add_argument("--attempts", type=int, choices=range(1, 6), default=2)
    args = parser.parse_args()
    result = reserve_with_retry(ReservationTool(args.scenario), "operation-42", 2, args.attempts)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "confirmed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
