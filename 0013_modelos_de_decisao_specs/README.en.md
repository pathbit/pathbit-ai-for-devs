# 0013 · Plan, reproduce, or ask?

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Choose the coding agent's first step from the request and evidence behind the specification.

## Quick start

Use [Python 3.10 or later](https://www.python.org/downloads/) from the repository root. On Windows, use `py -3` in place of `python3`. These commands replay controlled answers and use the standard library.

```bash
python3 tools/decision_labs.py spec --case ambiguous-export
python3 tools/decision_labs.py spec --case export-ready
python3 tools/decision_labs.py spec --case unconfirmed-bug
python3 tools/decision_labs.py spec --case storage-migration
```

The four actions are `clarify`, `draft-plan`, `reproduce`, and `human-review`, in that order.

## Live models

Follow the [Laya, Ollama, and Jev setup in 0011](../0011_modelos_de_decisao_triagem/README.en.md).

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py spec --case ambiguous-export --backend laya --require-inference
python3 tools/decision_labs.py spec --case ambiguous-export --backend ollama --require-inference
python3 tools/decision_labs.py spec --case ambiguous-export --backend jev --require-inference
```

## Module materials

- [Full article](article/ARTICLE.en.md)
- [Question and allowed choices](examples/choice.json)
- [Inputs, controlled answers, and expected results](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
