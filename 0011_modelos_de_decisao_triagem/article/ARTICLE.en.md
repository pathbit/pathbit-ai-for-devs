# The bug landed on the wrong team. Triage issues with a decision model

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

The News Aggregator dashboard keeps four results from the previous search. The API already returned the correct two articles for the new query. A rule that sends every issue mentioning HTTP to the API team makes someone repeat a check the reporter already did.

The useful question is **who should inspect the first concrete evidence?** This exercise uses the [News Aggregator from article 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.en.md). The result is a suggested queue that a person can confirm in the issue.

| Choice | Evidence to look for |
| --- | --- |
| `frontend` | The API returns the expected data, and the dashboard shows stale or incorrect results. |
| `api` | A direct HTTP request reproduces a status, filter, or format problem. |
| `feed-ingestion` | The expected RSS items exist at the source but are missing after import. |
| `human-review` | Reproduction steps are missing or the evidence conflicts. |

The same words can appear in issues about different layers. A typed decision model receives a question, the report, and descriptions of the allowed choices. The [question file](../examples/choice.json) holds that contract. The program validates the distribution, then accepts a top score of at least 0.70 with a lead of at least 0.15. Low separation, abstention, and invalid responses lead to human review. Tune the example's values against your own errors and triage workload. [Laya](https://github.com/NandhaKishorM/laya) · [TypeSafe Choice](https://docs.typesafe.ai/primitives/choice)

## Show-Me-The-Code

### 1. Check the controlled example

Run from the repository root with Python 3.10 or later.

```bash
python3 tools/decision_labs.py issue --case stale-search
python3 tools/decision_labs.py issue --case no-reproduction
```

The first result proposes and selects `frontend`. The second proposes `frontend` and selects `human-review` with `low_score_or_margin`. Both commands replay controlled answers. The [examples](../examples/cases.json) also cover a bad API filter, missing RSS items, and explicit abstention.

For the first case, compare the API response with the rendered results before debugging the browser. For the second, ask for one query and the expected and observed results. Reproduce those observations on the disposable Aggregator using [article 0010's walkthrough in Portuguese](../../0010_playwright_mcp_agregador/examples/scenario.md).

### 2. Run Laya on your machine

Use [uv](https://docs.astral.sh/uv/getting-started/installation/) and Python 3.10 or later. The first run downloads the multilingual weights. These commands use Bash or Zsh. If you already have a compatible `.venv`, skip creating it.

```bash
uv venv --python "$(command -v python3)" .venv
uv pip install --python .venv/bin/python 'laya==0.5.6'
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py issue --case stale-search --backend laya --require-inference
```

Check that the output has `backend: laya` and a `proposal` from the allowed list. Compare `proposal`, `action`, and `reason`. A `human-review` result with a valid proposal is a decision that went through the policy.

In a local run with Laya 0.5.6, `stale-search` proposed `frontend` and ended in `human-review` under the score policy. `no-reproduction` proposed `api` and also went to review. These fictional cases show how to distinguish the proposal from the action.

### 3. Run Ollama and Qwen

Install [Ollama](https://docs.ollama.com/quickstart). Open the app or run `ollama serve` in another terminal if the service is not running. From the repository root, pull the model and run the triage.

```bash
ollama pull qwen2.5:1.5b
ollama list
python3 tools/decision_labs.py issue --case stale-search --backend ollama --require-inference
```

Check for `backend: ollama`, a `proposal` from the allowed list, and `reason: unscored_local_choice`. The action remains `human-review` because Qwen generates a schema-constrained choice and the adapter supplies no scores. `--require-inference` exits with code 1 on call failure. If `inference_error` appears, check that the service is on `127.0.0.1:11434` and `ollama list` contains `qwen2.5:1.5b`. [Structured output in Ollama](https://docs.ollama.com/capabilities/structured-outputs)

In the local Qwen 2.5 1.5B run, `stale-search` proposed `human-review`. Laya proposed `frontend` for the same report.

### 4. Jev through the hosted API

Use this option when your TypeSafe account can access `jev-1.14.0` and `TYPESAFE_API_KEY` is available in the terminal environment. Start with the fictional case. Exit code 2 indicates a missing key. Code 1 with `inference_error` indicates a call or contract failure.

```bash
python3 tools/decision_labs.py issue --case stale-search --backend jev --require-inference
```

To try your own case, copy a sample `input` object and replace its `title` and `description` with an anonymized report. Use `--input case.json --backend laya`. Compare suggestions alongside human triage, then count wrong labels, review cases, and reassignments. The CLI prints a JSON preview that you can map to the repository's actual labels. [GitHub label documentation](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels)

[Academy AI 0022](https://github.com/pathbit/pathbit-academy-ai/tree/master/0022_avaliacao_decisoes) demonstrates evaluation on held-out cases. Continue with [0012 and test selection for pull requests](../../0012_modelos_de_decisao_testes_pr/article/ARTICLE.en.md).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
