# Isolated scenario

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

The scenario has three synthetic events, one with an invalid operation and duration. Read each output line and look for the approved fields.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/). It is the only required installation. For a new installation, use the latest maintenance release in the 3.14 series.
- [Module guide](../README.en.md).

## Lab inputs

[Synthetic events](events.json.example), including headers, a fictional address, and sample text that should stay out of the output.

## Quick start

Run the command from the repository root.

```sh
python3 laboratorios/0011_logs_sem_dados_sensiveis/src/project_events.py 0011_logs_sem_dados_sensiveis/examples/events.json.example
```

In PowerShell, use `py -3` in place of `python3`. If you activate the virtual environment, use `python`.

## What to look for

All three lines are JSON objects. The last keeps `outcome` as `skipped` and lists `operation` and `duration_ms` under `invalid_fields`. See the excluded values in the input file, keeping that file out of diagnostic artifacts. Invalid JSON or a batch with a record outside the supported shape exits with `2` and emits zero lines.

[Module guide](../README.en.md) · [Full article](../article/ARTICLE.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
