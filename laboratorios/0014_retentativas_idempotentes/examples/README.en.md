# Practical example - Retries without duplicate effects

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Run from the lab directory.

```bash
python3 src/retry_tool.py
```

The failure cases below intentionally return exit code 1.

```bash
python3 src/retry_tool.py --attempts 1
python3 src/retry_tool.py --scenario unavailable
```

The default scenario confirms after two attempts with one reservation. With one attempt it returns `unconfirmed` even though there is one effect. With `unavailable` the status is also `unconfirmed` and the simulator records zero effects.

Compare those two inconclusive outputs. The fixture knows how many writes occurred. In production, decide using the receipt or stored state and keep the same ID throughout.

[Lab guide](../README.en.md) · [Full article](../article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
