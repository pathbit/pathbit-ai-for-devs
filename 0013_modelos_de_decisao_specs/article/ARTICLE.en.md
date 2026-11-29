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

Follow the [0011 setup](../../0011_modelos_de_decisao_triagem/README.en.md) and add `--backend laya` to use live inference, or select `--backend jev` with the key configured. Application checks still govern the next step when the proposal changes. [Choice API](https://docs.typesafe.ai/primitives/choice)

In a live run of `ambiguous-export`, Laya 0.5.6 proposed `reproduce`. The application kept `clarify` because the request lacked acceptance criteria. The same rule explains the controlled result.

## Turn the selected action into a reviewable task

For `clarify`, ask for two example outputs and the exact set of favorites. For `reproduce`, record the smallest sequence with expected and observed results, and link a failing check when you have one. For `draft-plan`, ask for likely files and a verification step per acceptance criterion. For `human-review`, send the context to the person who owns the data or product rule.

The CLI prints a next-step preview. Use it in an issue, a requirements review, or just before opening a coding session.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
