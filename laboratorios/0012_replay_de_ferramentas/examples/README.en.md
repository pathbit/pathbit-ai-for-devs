# Isolated scenario

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Run both scenarios. The second changes the warehouse returned by the first tool and keeps the expected argument on the second call.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/). It is the only required installation. For a new installation, use the latest maintenance release in the 3.14 series.
- [Module guide](../README.en.md).

## Lab inputs

[Matching sequence](inventory.json.example) and [mismatching sequence](warehouse_changed.json.example). Both use synthetic records.

## Quick start

Run the command from the repository root.

```sh
python3 laboratorios/0012_replay_de_ferramentas/src/replay_tools.py 0012_replay_de_ferramentas/examples/inventory.json.example --sku BOOK
python3 laboratorios/0012_replay_de_ferramentas/src/replay_tools.py 0012_replay_de_ferramentas/examples/warehouse_changed.json.example --sku BOOK
```

In PowerShell, use `py -3` in place of `python3`. If you activate the virtual environment, use `python`.

## What to look for

The first command exits with `0`. The second exits with `1`, `reason` equal to `unexpected-call`, and `call` equal to `2`. The message shows the mismatch position and omits arguments. A malformed file exits with `2`.

[Module guide](../README.en.md) · [Full article](../article/ARTICLE.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
