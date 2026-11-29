# Minimal context for agent tasks

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Build a task-specific context packet using selected fields and a byte limit. The lab excludes example data marked as internal and measures the UTF-8 output.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/). It is the only required installation. For a new installation, use the latest maintenance release in the 3.14 series.

## Quick start

Run the command from the repository root.

```sh
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 200
```

The packet is 171 bytes. It includes `task`, `acceptance_criteria`, and `reference`. The implementation note exceeds the 200-byte budget.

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
python3 tools/test_engineering_articles.py ContextPacketTests -v
```

[Full article](article/ARTICLE.en.md) · [Practical example](examples/README.en.md) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
