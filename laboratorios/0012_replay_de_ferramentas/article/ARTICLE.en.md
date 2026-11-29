# Replaying tool calls

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

![A synthetic scenario makes tool names, arguments and call order comparable](../assets/en/00_cover_tool_replay.png)

In an inventory workflow, the warehouse used in the second call comes from the first response. When the final result changes, replay the sequence with fixed inputs and responses. You can then find whether the workflow requested the wrong tool, changed an argument, or finished too early.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/). It is the only required installation. For a new installation, use the latest maintenance release in the 3.14 series.
- [Module guide](../README.en.md#prerequisites).

## Pass the tool boundary into the workflow

The [lab script](../src/replay_tools.py) accepts a callable where the workflow consults its tools. The workflow requests `lookup_product` with the SKU and then calls `count_available` with the SKU and the returned warehouse. The replay object responds with the next step in the local fixture.

A version `1` fixture describes the name, arguments, and result for each step. The design follows the same idea as replacing a dependency during a test and checking the arguments passed to it. [Python's `unittest.mock` library](https://docs.python.org/3/library/unittest.mock.html).

## Compare each call and check the end

Replay compares the tool name and the argument dictionary at the current position. JSON object key order does not affect the comparison. The order of tool calls is part of the test. At the end, `finish()` requires every recorded step to have been consumed.

| Result | Meaning | Exit code |
| --- | --- | --- |
| `matched` | Calls match and the entire fixture was consumed | `0` |
| `unexpected-call` | The name or arguments differ at the indicated position | `1` |
| `extra-call` | The workflow made a call after the end of the fixture | `1` |
| `unused-step` | The workflow finished before the next expected step | `1` |
| Fixed diagnostic on stderr | The recording or data consumed by the workflow is invalid | `2` |

## Change one response to observe a mismatch

The first example returns `lab-west` from the product lookup, uses the warehouse in the second step, and reports seven units. The second fixture returns `lab-east` from the first step and keeps `lab-west` in the argument expected by the second. Replay stops at call 2 and emits only the status, position, and reason.

Check the final result as well. If the recorded count changes from seven to eight, the calls can still match. The count assertion in [`ToolReplayTests`](../../../tools/test_engineering_articles.py) covers that contract. Keep dedicated integration tests for availability, latency, and effects on the real service.

## Show-Me-The-Code

### Option 1. Replay in your environment

The [module guide](../README.en.md) uses the matching sequence and shows how to run the tests.

### Option 2. Reproduce a mismatch in the isolated lab

In the [practical example](../examples/README.en.md), compare the two files and reproduce the warehouse mismatch. To exercise a mismatch on the first call, change `--sku BOOK` to `--sku PEN` in the matching sequence.

### How to verify the result

The matching recording returns quantity 7. Changing the returned warehouse makes the second call diverge, and the report identifies that call’s position. The test distinguishes a different sequence from an invalid result.

[Test source](../../../tools/test_engineering_articles.py)

Run from the repository root.

```bash
python3 tools/test_engineering_articles.py ToolReplayTests -v
```

## Continue the review

Start with [reproducible fixtures](../../0008_fixtures_reproduziveis/article/ARTICLE.en.md) to keep inputs stable. Use [logs with restricted fields](../../0011_logs_sem_dados_sensiveis/article/ARTICLE.en.md) to keep operational evidence separate from the synthetic fixture.

---

Next article · [Tool contract compatibility](../../0013_contratos_de_ferramentas/article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
