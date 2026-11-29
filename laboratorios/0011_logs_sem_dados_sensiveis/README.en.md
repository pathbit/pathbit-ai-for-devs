# Tool logs with restricted fields

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Project local events to JSON Lines with the fields and values needed to operate and diagnose a tool.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/). It is the only required installation. For a new installation, use the latest maintenance release in the 3.14 series.

## Quick start

Run the command from the repository root.

```sh
python3 laboratorios/0011_logs_sem_dados_sensiveis/src/project_events.py 0011_logs_sem_dados_sensiveis/examples/events.json.example
```

The output has three records. The first two preserve operation, outcome, and duration. The third reports which fields were invalid through `invalid_fields`.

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
python3 tools/test_engineering_articles.py SafeLogTests -v
```

[Full article](article/ARTICLE.en.md) · [Practical example](examples/README.en.md) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
