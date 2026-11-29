# Release gate with executable acceptance criteria

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

The lab starts the News Aggregator from article 0005 and verifies its HTTP contracts. The RSS feed, port, and SQLite database are local and disposable. Summarization uses the app's local fallback.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/) to run the gate.
- [Node.js 22 with npm](https://nodejs.org/en/download) to install and start the News Aggregator.

## Quick start

From the repository root, install the application dependencies and run the gate.

```sh
npm ci --prefix 0005_sdd_do_vibe_coding_a_engenharia_deterministica
python3 laboratorios/0006_gate_de_release_de_contratos/src/verificar_release.py
```

A passing run prints nine `OK` results and exits with code `0`. If a contract fails or the application is unavailable, the process exits with `1`. On Windows, use `py -3` where the example uses `python3`.

Save a JSON report from the same run.

```sh
mkdir -p tmp
python3 laboratorios/0006_gate_de_release_de_contratos/src/verificar_release.py --relatorio tmp/gate-release.json
```

[Full article](article/ARTICLE.en.md) · [Practical example](examples/README.en.md) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
