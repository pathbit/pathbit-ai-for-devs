# Retries without duplicate effects

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/ARTICLE_LINKEDIN.es.md)

An agent requests an inventory reservation and gets a timeout. The reservation may already exist. If the agent generates a new ID when retrying, the tool may count the same intent twice.

## Required software

Install [Python 3.10 or later](https://www.python.org/downloads/). The CLI uses the standard library and works offline. On Windows, use `py -3` instead of `python3`.

## Keep the operation ID across retries

The caller chooses one ID per intent and reuses it while seeking confirmation. In the default case the tool writes one reservation and loses the receipt. The second call retrieves the stored ID. Using that ID for a different quantity is a conflict.

## Keep unconfirmed operations open

The example bounds calls and returns `unconfirmed` when the budget runs out. Compare a lost reply after a write with an unavailable tool before a write. Both are inconclusive for the caller. A production service can query recorded state by the same ID and apply deadlines and a retry budget.

## The same timeout can hide two states

With `--attempts 1`, the tool records the reservation and the confirmation is lost. With `--scenario unavailable`, the reservation is never written. Both paths return `unconfirmed`. The `effects` field exposes the difference in the simulation. In production, look up an authoritative receipt by the same key before telling the user the reservation exists or initiating it as a new operation.

## Show-Me-The-Code

### Option 1. Run from the lab guide

[Lab guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/README.en.md)

The default scenario confirms after two attempts with one reservation. With one attempt it returns `unconfirmed` even though there is one effect. With `unavailable` the status is also `unconfirmed` and the simulator records zero effects.

### Option 2. Check the isolated case

Run this test from the repository root.

```bash
python3 tools/test_reliability_articles.py -k retry -k unconfirmed -k idempotency
```

[Automated tests](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/tools/test_reliability_articles.py)

### How to verify the result

Compare those two inconclusive outputs. The fixture knows how many writes occurred. In production, decide using the receipt or stored state and keep the same ID throughout.

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
