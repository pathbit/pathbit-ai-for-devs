# Replaying tool calls

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Run an inventory workflow with synthetic responses and check whether the observed calls match the sequence in a local scenario.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/). It is the only required installation. For a new installation, use the latest maintenance release in the 3.14 series.

## Quick start

Run the command from the repository root.

```sh
python3 laboratorios/0012_replay_de_ferramentas/src/replay_tools.py 0012_replay_de_ferramentas/examples/inventory.json.example --sku BOOK
```

The output reports `status` as `matched`, SKU `BOOK`, and `available` as `7`.

In PowerShell, use `py -3` in place of `python3`. If you activate the virtual environment, use `python`.

## Optional virtual environment

The lab uses the standard library. A virtual environment is optional. To create one at the repository root, use the commands for your system.

macOS or Linux

```sh
python3 -m venv .venv
. .venv/bin/activate
```

Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Verify the lab

Run the tests for this module from the repository root.

```sh
python3 tools/test_engineering_articles.py ToolReplayTests -v
```

[Full article](article/ARTICLE.en.md) · [Practical example](examples/README.en.md) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
