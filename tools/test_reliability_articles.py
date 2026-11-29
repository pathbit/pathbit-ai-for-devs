import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "laboratorios" / "0013_contratos_de_ferramentas" / "src/check_contract.py"
RETRY = ROOT / "laboratorios" / "0014_retentativas_idempotentes" / "src/retry_tool.py"
SHADOW = ROOT / "laboratorios" / "0015_execucao_em_sombra" / "src/compare_decisions.py"


class ReliabilityArticlesTests(unittest.TestCase):
    def run_lab(self, script, *args, code=0):
        completed = subprocess.run(
            [sys.executable, str(script), *map(str, args)],
            cwd=script.parents[1], capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(completed.returncode, code, completed.stderr)
        if code == 2:
            self.assertEqual(completed.stdout, "")
            return completed.stderr
        return json.loads(completed.stdout)

    def test_contract_distinguishes_version_fields_and_value_failures(self):
        self.assertEqual(self.run_lab(CONTRACT)["decision"], "pass")
        self.assertEqual(self.run_lab(CONTRACT, "--consumer", "v2", "--input", "examples/compatible-v2.json")["decision"], "pass")
        result = self.run_lab(CONTRACT, "--input", "examples/breaking.json", code=1)
        self.assertEqual([row["reasons"] for row in result["cases"]],
                         [["unsupported_version"], ["unknown_field"], ["invalid_field_value"]])
        self.assertNotIn("BOOK", json.dumps(result))

    def test_retry_after_lost_receipt_has_one_effect(self):
        report = self.run_lab(RETRY)
        self.assertEqual((report["status"], report["attempts"], report["effects"]), ("confirmed", 2, 1))
        self.assertTrue(report["replayed"])
        self.assertEqual(report["receipt"]["reservation_id"], "reservation-1")

    def test_unconfirmed_does_not_assert_the_operation_failed(self):
        after_write = self.run_lab(RETRY, "--attempts", 1, code=1)
        not_available = self.run_lab(RETRY, "--scenario", "unavailable", code=1)
        self.assertEqual((after_write["status"], after_write["effects"]), ("unconfirmed", 1))
        self.assertEqual((not_available["status"], not_available["effects"]), ("unconfirmed", 0))
        self.assertIsNone(after_write["receipt"])

    def test_idempotency_key_cannot_change_quantity(self):
        spec = importlib.util.spec_from_file_location("retry_tool", RETRY)
        tool = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tool)
        target = tool.ReservationTool("normal")
        target.reserve("fixture-id", 2)
        with self.assertRaisesRegex(ValueError, "different reservation"):
            target.reserve("fixture-id", 3)
        self.assertEqual(len(target.receipts), 1)

    def test_shadow_separates_missing_and_different_decisions(self):
        report = self.run_lab(SHADOW)
        self.assertEqual(report["primary_cases"], 4)
        self.assertEqual(report["compared"], 3)
        self.assertAlmostEqual(report["agreement_rate"], 1 / 3)
        self.assertEqual(report["missing"], ["pending"])
        self.assertEqual([case["reason"] for case in report["differences"]], ["action_changed", "target_changed"])
        self.assertNotIn("inventory-review", json.dumps(report))

    def test_shadow_with_no_pairs_has_undefined_agreement(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "shadow.json"
            path.write_text("[]")
            result = self.run_lab(SHADOW, "--shadow", path)
            self.assertIsNone(result["agreement_rate"])
            self.assertEqual(result["compared"], 0)
            self.assertEqual(len(result["missing"]), 4)


if __name__ == "__main__":
    unittest.main()
