# 0014 - Retries without duplicate effects

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

An agent requests an inventory reservation and gets a timeout. The reservation may already exist. If the agent generates a new ID when retrying, the tool may count the same intent twice.

## Required software

Install [Python 3.10 or later](https://www.python.org/downloads/). The CLI uses the standard library and works offline. On Windows, use `py -3` instead of `python3`.

## Quick start

Run from the lab directory.

```bash
python3 src/retry_tool.py
```

The failure cases below intentionally return exit code 1.

```bash
python3 src/retry_tool.py --attempts 1
python3 src/retry_tool.py --scenario unavailable
```

The default scenario confirms after two attempts with one reservation. With one attempt it returns `unconfirmed` even though there is one effect. With `unavailable` the status is also `unconfirmed` and the simulator records zero effects.

## How to verify the result

Compare those two inconclusive outputs. The fixture knows how many writes occurred. In production, decide using the receipt or stored state and keep the same ID throughout.

Run from the repository root.

```bash
python3 tools/test_reliability_articles.py -k retry -k unconfirmed -k idempotency
```

[Full article](article/ARTICLE.en.md) · [Lab source](src/retry_tool.py) · [Practical example](examples/README.en.md) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
