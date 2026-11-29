# Practical example

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/) to run the gate.
- [Node.js 22 with npm](https://nodejs.org/en/download) to install and start the News Aggregator.

## Quick start

Run `npm ci` in the article 0005 directory of the candidate checkout. From the root of this repository, run the command below and replace the example path. In PowerShell, create the output directory with `New-Item -ItemType Directory -Force tmp` and use a single-line command with `py -3`.

```sh
mkdir -p tmp
python3 laboratorios/0006_gate_de_release_de_contratos/src/verificar_release.py \
  --app "/path/to/candidate/0005_sdd_do_vibe_coding_a_engenharia_deterministica" \
  --relatorio tmp/candidate-gate.json
```

Read `aprovado` and the results in `contratos` in the JSON. If a process or response was missing, check `erro` when present. Automation uses the command's exit code and keeps the report with the candidate commit and run ID.

[Module guide](../README.en.md) · [Full article](../article/ARTICLE.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
