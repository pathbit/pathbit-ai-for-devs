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

### Local Laya

Use [uv](https://docs.astral.sh/uv/getting-started/installation/) and Python 3.10 or later. The first run downloads the multilingual weights. These commands use Bash or Zsh. If you already have a compatible `.venv`, skip creating it.

```bash
uv venv --python "$(command -v python3)" .venv
uv pip install --python .venv/bin/python 'laya==0.5.6'
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py issue --case stale-search --backend laya --require-inference
```

### Hosted Jev

With `TYPESAFE_API_KEY` in the environment, use the fictional case to check the API.

```bash
python3 tools/decision_labs.py issue --case stale-search --backend jev --require-inference
```

### Local Ollama

Install [Ollama](https://docs.ollama.com/quickstart). Open the app or run `ollama serve` in another terminal if the service is not running. From the repository root, pull the model and run the triage.

```bash
ollama pull qwen2.5:1.5b
python3 tools/decision_labs.py issue --case stale-search --backend ollama --require-inference
```

Check for `backend: ollama`, a `proposal` from the allowed list, and `reason: unscored_local_choice`. The action remains `human-review` because Qwen generates a schema-constrained choice and the adapter supplies no scores. `--require-inference` exits with code 1 on call failure. If `inference_error` appears, check that the service is on `127.0.0.1:11434` and `ollama list` contains `qwen2.5:1.5b`.

## Module materials

- [Full article](article/ARTICLE.en.md)
- [Question and allowed choices](examples/choice.json)
- [Inputs, controlled answers, and expected results](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
