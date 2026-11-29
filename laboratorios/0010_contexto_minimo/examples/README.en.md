# Isolated scenario

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Compare the same synthetic ticket under three limits. Keep the input file and change only `--max-bytes`.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/). It is the only required installation. For a new installation, use the latest maintenance release in the 3.14 series.
- [Module guide](../README.en.md).

## Lab inputs

[Synthetic ticket](ticket.json.example), with required fields, optional items, and fictional internal data.

## Quick start

Run the command from the repository root.

```sh
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 200
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 300
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 140
```

In PowerShell, use `py -3` in place of `python3`. If you activate the virtual environment, use `python`.

## What to look for

At 300 bytes, the output includes both optional fields. At 140, the command exits with `1` and leaves standard output empty because the required fields need 141 bytes. A malformed ticket exits with `2`. Check the code immediately with `echo $?` on macOS or Linux or `$LASTEXITCODE` in PowerShell.

[Module guide](../README.en.md) · [Full article](../article/ARTICLE.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
