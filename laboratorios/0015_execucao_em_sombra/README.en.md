# 0015 - Shadow runs for comparing agent decisions

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

A new version continues to answer many queries, but now proposes an action where the current version waits for review. Before exposing its decisions, measure which behaviors differ, on which cases, and with how much evidence.

## Required software

Install [Python 3.10 or later](https://www.python.org/downloads/). The CLI uses the standard library and works offline. On Windows, use `py -3` instead of `python3`.

## Quick start

Run from the lab directory.

```bash
python3 src/compare_decisions.py
```

The primary has four cases and three pairs. One agrees, two differ and `pending` is missing. The agreement denominator is three.

## How to verify the result

Make a copy of the shadow recording empty. Agreement should be `null` and every case should be listed as missing. That is the expected result when the sample provides no comparison.

Run from the repository root.

```bash
python3 tools/test_reliability_articles.py -k shadow
```

[Full article](article/ARTICLE.en.md) · [Lab source](src/compare_decisions.py) · [Practical example](examples/README.en.md) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
