# 0012 · Which tests should this pull request run?

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Use Git paths to keep required checks and a typed choice to suggest additional coverage.

## Quick start

Use [Python 3.10 or later](https://www.python.org/downloads/) from the repository root. On Windows, use `py -3` in place of `python3`. These commands replay controlled answers and use the standard library.

```bash
python3 tools/decision_labs.py pr --case favorite-route
python3 tools/decision_labs.py pr --case persisted-data
```

The first plan combines `api-tests` and `browser-smoke`. The database path in the second case requires `full`.

To run the proposed checks, follow the [Aggregator setup](../0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.en.md) and the [disposable browser fixture guide in Portuguese](../0010_playwright_mcp_agregador/README.md).

## Live models

Follow the [Laya, Ollama, and Jev setup in 0011](../0011_modelos_de_decisao_triagem/README.en.md).

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py pr --case favorite-route --backend laya --require-inference
python3 tools/decision_labs.py pr --case favorite-route --backend ollama --require-inference
python3 tools/decision_labs.py pr --case favorite-route --backend jev --require-inference
```

## Module materials

- [Full article](article/ARTICLE.en.md)
- [Question and allowed choices](examples/choice.json)
- [Inputs, controlled answers, and expected results](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
