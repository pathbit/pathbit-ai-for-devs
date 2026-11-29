# Plan, reproduce, or ask? Decide before asking a coding agent to write code

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

“Export favorites the way people use them in the spreadsheet.” A coding agent might assume CSV, choose columns, and start implementing. Which favorites belong in the file, how should they be ordered, and which header lets the team import it without adjustments? The answers belong in the specification.

The series explains executable specifications in [0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.en.md) and [0006 in Portuguese](../../0006_openspec_claude_code/article/ARTICLE.md). This exercise helps choose **the next step that reduces uncertainty**.

| Choice | First step |
| --- | --- |
| `draft-plan` | Draft a reviewable plan from recorded scope and criteria. |
| `clarify` | Ask about a missing rule, scope limit, or expected result. |
| `reproduce` | Build a minimal reproduction of an unverified regression. |
| `human-review` | Ask the person responsible to review the impact. |

Alongside the request, record whether it is a feature or bug, whether it was reproduced, its acceptance criteria, and whether existing data must migrate. The model sees those facts and suggests a choice. The application sends data migrations to review, sends unconfirmed bugs to reproduction, and requests clarification when acceptance criteria are empty, in that order. Otherwise it can use the validated model proposal. The policy checks for the presence of criteria. A person still needs to review whether they are testable.

## Show-Me-The-Code

### 1. Compare the four controlled cases

From the repository root, use Python 3.10 or later.

```bash
python3 tools/decision_labs.py spec --case ambiguous-export
python3 tools/decision_labs.py spec --case export-ready
python3 tools/decision_labs.py spec --case unconfirmed-bug
python3 tools/decision_labs.py spec --case storage-migration
```

| Case | `proposal` | `action` |
| --- | --- | --- |
| `ambiguous-export` | `draft-plan` | `clarify` |
| `export-ready` | `draft-plan` | `draft-plan` |
| `unconfirmed-bug` | `draft-plan` | `reproduce` |
| `storage-migration` | `draft-plan` | `human-review` |

The same controlled choice has an adequate score in all four cases. The evidence changes. `export-ready` uses a `title,url` header and keeps the displayed order. These criteria belong to the fictional example. If you are working on the series' Aggregator, consult the [current 0006 specification in Portuguese](../../0006_openspec_claude_code/README.md).

### 2. Test the same request with a live model

After setting up the models in [0011](../../0011_modelos_de_decisao_triagem/README.en.md), run either or both commands. The output should show an allowed `proposal`, no `inference_error`, and `action: clarify`.

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py spec --case ambiguous-export --backend laya --require-inference
python3 tools/decision_labs.py spec --case ambiguous-export --backend ollama --require-inference
```

In a live run of `ambiguous-export`, Laya 0.5.6 proposed `reproduce`. The application kept `clarify` because the request lacked acceptance criteria. The same rule explains the controlled result.

### 3. Run with editable input

This creates an editable copy of the `input` object. The unchanged copy keeps `action: clarify`. If you add a testable criterion, check the new proposal and review the next step.

```bash
lab="$(mktemp -d)"
python3 - "$lab/request.json" <<'PY'
import json
from pathlib import Path
import sys

fixtures = Path("0013_modelos_de_decisao_specs/examples/cases.json")
request = json.loads(fixtures.read_text(encoding="utf-8"))["ambiguous-export"]["input"]
Path(sys.argv[1]).write_text(json.dumps(request, ensure_ascii=False), encoding="utf-8")
PY
.venv/bin/python tools/decision_labs.py spec --input "$lab/request.json" --backend laya --require-inference
```

## Turn the selected action into a reviewable task

For `clarify`, ask for two example outputs and the exact set of favorites. For `reproduce`, record the smallest sequence with expected and observed results, and link a failing check when you have one. For `draft-plan`, ask for likely files and a verification step per acceptance criterion. For `human-review`, send the context to the person who owns the data or product rule.

The CLI prints a next-step preview. Use it in an issue, a requirements review, or just before opening a coding session.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
