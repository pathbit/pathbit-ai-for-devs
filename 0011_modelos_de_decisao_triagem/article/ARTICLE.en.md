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

Run from the repository root with Python 3.10 or later.

```bash
python3 tools/decision_labs.py issue --case stale-search
python3 tools/decision_labs.py issue --case no-reproduction
```

The first result proposes and selects `frontend`. The second proposes `frontend` and selects `human-review` with `low_score_or_margin`. Both commands replay controlled answers. The [examples](../examples/cases.json) also cover a bad API filter, missing RSS items, and explicit abstention.

For the first case, compare the API response with the rendered results before debugging the browser. For the second, ask for one query and the expected and observed results. Reproduce those observations on the disposable Aggregator using [article 0010's walkthrough in Portuguese](../../0010_playwright_mcp_agregador/examples/scenario.md).

## Run the same question with a model

```bash
python3 -m venv .venv
.venv/bin/python -m pip install 'laya==0.5.6'
.venv/bin/python tools/decision_labs.py issue --backend laya --case stale-search
python3 tools/decision_labs.py issue --backend jev --case stale-search
```

The first Laya run downloads multilingual weights. Set `TYPESAFE_API_KEY` for Jev. Begin with synthetic examples and send only descriptions your team has approved for the hosted service. Compare the proposal, action, and reason. Live inference can differ from the replay.

In a local run with Laya 0.5.6, `stale-search` proposed `frontend` and ended in `human-review` under the score policy. `no-reproduction` proposed `api` and also went to review. These fictional cases show how to distinguish the proposal from the action.

To try your own case, copy a sample `input` object and replace its `title` and `description` with an anonymized report. Use `--input case.json --backend laya`. Compare suggestions alongside human triage, then count wrong labels, review cases, and reassignments. The CLI prints a JSON preview that you can map to the repository's actual labels. [GitHub label documentation](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels)

[Academy AI 0022](https://github.com/pathbit/pathbit-academy-ai/tree/master/0022_avaliacao_decisoes) demonstrates evaluation on held-out cases. Continue with [0012 and test selection for pull requests](../../0012_modelos_de_decisao_testes_pr/article/ARTICLE.en.md).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
