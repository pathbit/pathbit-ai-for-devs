"""Exercise the decision articles with reproducible, credential-free cases."""

from contextlib import redirect_stdout
import io
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

import decision_labs as labs


class DecisionLabsTests(unittest.TestCase):
    def cli(self, *args, status=0, env=None):
        run = subprocess.run(
            [sys.executable, str(labs.ROOT / "tools" / "decision_labs.py"), *args],
            text=True, capture_output=True, env=env, timeout=10,
        )
        self.assertEqual(run.returncode, status, run.stderr or run.stdout)
        return json.loads(run.stdout) if run.stdout else run.stderr

    def test_offline_cases_match_their_expected_outputs(self):
        for task, directory in labs.MODULES.items():
            cases = labs.read_json(labs.ROOT / directory / "examples" / "cases.json")
            for case_id, case in cases.items():
                with self.subTest(task=task, case=case_id):
                    output = self.cli(task, "--case", case_id)
                    self.assertEqual(output["proposal"], case["response"]["choice"])
                    for key, value in case["expected"].items():
                        self.assertEqual(output[key], value, key)
                    self.assertNotIn("input", output)
                    self.assertNotIn("expected", output)

    def test_invalid_model_response_and_close_choices(self):
        options = ("api", "ui", "review")
        with self.assertRaises(ValueError):
            labs.valid_choice({"choice": "ui", "probabilities": {"ui": 1.0}}, options)
        with self.assertRaises(ValueError):
            labs.valid_choice({"choice": "ui", "probabilities": {"api": 0.8, "ui": 0.15, "review": 0.05}}, options)
        with self.assertRaises(ValueError):
            labs.valid_choice({"choice": "review", "probabilities": {"api": 0.0, "ui": 0.0, "review": True}}, options)
        response = {"choice": "ui", "probabilities": {"api": 0.268, "ui": 0.732, "review": 0.0}, "abstain": True}
        self.assertEqual(labs.valid_choice(response, options), ("ui", None, "model_abstained"))

    def test_jev_contract_sends_only_input_and_question(self):
        choice = {"type": "choice", "criteria": {"api": "HTTP", "ui": "Browser"}, "instructions": "Which layer?"}
        data = {"title": "A bug", "description": "Fictional HTTP response"}
        fields = labs.input_fields("issue", {**data, "expected": "api", "token": "unused"})
        answer = {"choice": "api", "probabilities": {"api": 0.8, "ui": 0.2}}
        opener = Mock()
        opener.open.return_value = io.StringIO(json.dumps({"answers": {"decision": answer}}))
        with patch.dict(os.environ, {"TYPESAFE_API_KEY": "fixture-key"}), patch.object(
            labs, "build_opener", return_value=opener
        ):
            self.assertEqual(labs.infer("jev", json.dumps(fields), choice), answer)
        request = opener.open.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.typesafe.ai/v1/systemone")
        body = json.loads(request.data)
        self.assertEqual(set(body), {"state", "model", "questions"})
        self.assertEqual(json.loads(body["state"]), data)
        self.assertEqual(body["questions"], {"decision": choice})
        self.assertEqual(request.get_header("Authorization"), "Bearer fixture-key")

    def test_ollama_uses_a_local_endpoint_and_a_choice_enum(self):
        opener = Mock()
        opener.open.return_value = io.StringIO(json.dumps({
            "done_reason": "stop", "message": {"content": '{"choice":"api"}'},
        }))
        question = {"instructions": "Which layer?", "criteria": {"api": "HTTP", "ui": "Browser"}}
        with patch.object(labs, "build_opener", return_value=opener):
            self.assertEqual(labs.ollama_choice("A fictional bug", question), "api")
        request = opener.open.call_args.args[0]
        body = json.loads(request.data)
        self.assertEqual(request.full_url, "http://127.0.0.1:11434/api/chat")
        self.assertEqual(body["format"]["properties"]["choice"]["enum"], ["api", "ui"])
        self.assertNotIn("probabilities", body["format"]["properties"])

    def test_ollama_issue_remains_advisory(self):
        args = ["decision_labs.py", "issue", "--case", "stale-search", "--backend", "ollama", "--require-inference"]
        with patch.object(sys, "argv", args), patch.object(
            labs, "ollama_choice", return_value="frontend"
        ), redirect_stdout(io.StringIO()) as output:
            self.assertEqual(labs.main(), 0)
        row = json.loads(output.getvalue())
        self.assertEqual((row["proposal"], row["action"], row["reason"]),
                         ("frontend", "human-review", "unscored_local_choice"))

    def test_backend_failure_keeps_the_safe_next_step(self):
        for task, case, key, expected in (
            ("issue", "stale-search", "action", "human-review"),
            ("pr", "favorite-route", "coverage", "full"),
            ("spec", "ambiguous-export", "action", "clarify"),
        ):
            with self.subTest(task=task):
                args = ["decision_labs.py", task, "--case", case, "--backend", "laya", "--require-inference"]
                with patch.object(sys, "argv", args), patch.object(
                    labs, "infer", side_effect=TimeoutError("timed out")
                ), redirect_stdout(io.StringIO()) as output:
                    self.assertEqual(labs.main(), 1)
                row = json.loads(output.getvalue())
                self.assertEqual(row[key], expected)
                self.assertEqual(row["inference_error"], "TimeoutError")

    def test_rules_cannot_lose_required_checks(self):
        cases = (
            (labs.APP + "src/routes/favoritos.js", "api-tests", {"api-tests", "browser-smoke"}),
            (labs.APP + "src/public/index.html", "browser-smoke", {"api-tests", "browser-smoke"}),
        )
        for path, expected, checks in cases:
            with self.subTest(path=path):
                extra = next(iter(checks - {expected}))
                result = labs.next_step("pr", {"paths": [path]}, extra, "choice_accepted")
                self.assertEqual(result["required"], [expected])
                self.assertEqual(set(result["checks"]), checks)

    def test_git_renames_expose_both_paths_for_check_selection(self):
        with TemporaryDirectory() as location:
            work = Path(location)

            def git(*args):
                return subprocess.check_output(["git", *args], cwd=work, stderr=subprocess.PIPE, timeout=10)

            git("init", "--quiet")
            api = labs.APP + "src/routes/with space.js"
            ui = labs.APP + "src/public/with space.js"
            for path in (api, ui):
                (work / path).parent.mkdir(parents=True)
            (work / api).write_text("module.exports = {}\n")
            git("add", ".")
            git("-c", "user.name=Example", "-c", "user.email=fixture@example.invalid",
                "-c", "commit.gpgsign=false", "commit", "--quiet", "-m", "Add a fixture")
            git("mv", api, ui)
            git("-c", "user.name=Example", "-c", "user.email=fixture@example.invalid",
                "-c", "commit.gpgsign=false", "commit", "--quiet", "-m", "Move the fixture")
            with patch.object(labs, "ROOT", work):
                paths = labs.git_paths("HEAD~1", "HEAD")
            self.assertEqual(set(paths), {api, ui})
            self.assertEqual(labs.required_checks(paths), {"api-tests", "browser-smoke"})

    def test_missing_jev_credential_is_reported(self):
        output = self.cli("issue", "--case", "stale-search", "--backend", "jev",
                          status=2, env={**os.environ, "TYPESAFE_API_KEY": ""})
        self.assertIn("TYPESAFE_API_KEY", output)

    def test_bad_input_exits_before_inference(self):
        with TemporaryDirectory() as location:
            file = Path(location) / "input.json"
            file.write_text(json.dumps({"summary": "A change", "paths": ["../src/file"]}))
            self.assertIn("relative", self.cli("pr", "--input", str(file), status=2))


if __name__ == "__main__":
    unittest.main()
