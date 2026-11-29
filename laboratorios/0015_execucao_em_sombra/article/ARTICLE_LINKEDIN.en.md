# Shadow runs for comparing agent decisions

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0015_execucao_em_sombra/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0015_execucao_em_sombra/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0015_execucao_em_sombra/article/ARTICLE_LINKEDIN.es.md)

A new version continues to answer many queries, but now proposes an action where the current version waits for review. Before exposing its decisions, measure which behaviors differ, on which cases, and with how much evidence.

## Required software

Install [Python 3.10 or later](https://www.python.org/downloads/). The CLI uses the standard library and works offline. On Windows, use `py -3` instead of `python3`.

## Pair the primary and candidate decisions

The lab uses two recordings with shared case IDs. It compares the action and the target of each proposal. The report exposes only synthetic IDs and difference reasons. In production, use approved inputs for the sample. Send the primary decision to the live flow and keep the candidate in an environment that only records intents.

## Measure missing and different separately

Agreement uses paired cases. Missing decisions are reported in their own list. With no pairs, agreement is undefined. Review differences against labeled criteria, since the primary behavior is a reference that can also be wrong.

## Inspect disagreements before deciding to release

In `requires-review`, the candidate switches from abstaining to proposing an action. In `inventory`, both propose an action, but the destination changes. If the first case requires human review, that change has a different effect from routing an action to another team in the second case. Before choosing a release threshold, decide which disagreements require individual review and how much coverage makes the sample interpretable.

## Show-Me-The-Code

### Option 1. Run from the lab guide

[Lab guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0015_execucao_em_sombra/README.en.md)

The primary has four cases and three pairs. One agrees, two differ and `pending` is missing. The agreement denominator is three.

### Option 2. Check the isolated case

Run this test from the repository root.

```bash
python3 tools/test_reliability_articles.py -k shadow
```

[Automated tests](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/tools/test_reliability_articles.py)

### How to verify the result

Make a copy of the shadow recording empty. Agreement should be `null` and every case should be listed as missing. That is the expected result when the sample provides no comparison.

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0015_execucao_em_sombra/article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
