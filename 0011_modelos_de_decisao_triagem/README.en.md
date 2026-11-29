# 0011 · Bug triage with Laya and Jev

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Use a typed choice to suggest the first team to investigate a bug.

## Quick start

Use [Python 3.10 or later](https://www.python.org/downloads/) from the repository root. On Windows, use `py -3` in place of `python3`. These commands replay controlled answers and use the standard library.

```bash
python3 tools/decision_labs.py issue --case stale-search
python3 tools/decision_labs.py issue --case no-reproduction
```

The first case proposes and selects `frontend`. The second ends in `human-review`.

## Live models

Laya downloads multilingual weights on first use. Set `TYPESAFE_API_KEY` in the environment for Jev. Start with synthetic data. In PowerShell, use `.venv\Scripts\python.exe` in place of `.venv/bin/python`.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install 'laya==0.5.6'
.venv/bin/python tools/decision_labs.py issue --case stale-search --backend laya
python3 tools/decision_labs.py issue --case stale-search --backend jev
```

## Module materials

- [Full article](article/ARTICLE.en.md)
- [Question and allowed choices](examples/choice.json)
- [Inputs, controlled answers, and expected results](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
