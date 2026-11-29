# Tool logs with restricted fields

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

![Projection preserves operation, outcome and duration from a tool event](../assets/en/00_cover_safe_tool_logs.png)

A lookup tool fails. The team needs to know which operation failed and how long it took. To investigate that signal, record the outcome and duration in a fixed format. Raw inputs, responses, and exceptions can carry customer data, prompt text, or credentials.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/). It is the only required installation. For a new installation, use the latest maintenance release in the 3.14 series.
- [Module guide](../README.en.md#prerequisites).

## Choose fields by the decisions they support

Use the operation name to locate whether a problem occurred during lookup or summarization. Use outcome and duration to distinguish failed from slow operations. Authorization headers, email addresses, and free text from responses or exceptions stay out of this event. Define fields according to how the record will be used and review each addition before collecting it. [OWASP Logging Cheat Sheet, data to exclude](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html#data-to-exclude).

| Output field | Lab values |
| --- | --- |
| `event` | Fixed value `tool_completed` |
| `operation` | `lookup` or `summarize` |
| `outcome` | `ok`, `failed`, or `skipped` |
| `duration_ms` | Integer from 0 to 600000 |
| `invalid_fields` | Fixed names of required fields that were missing or invalid |

In production, define each measurement's unit and range, and verify that the values come from the intended instrumentation. Diagnostic fields that need free text call for a separate workflow with access and retention controls.

## Build a new event before logging

The [lab script](../src/project_events.py) creates a new dictionary with the structure in the table. It drops values the schema rejects and records the names of invalid fields. The last event still reports `skipped` despite an unknown operation and a boolean duration. Each object is serialized as one JSON line.

Apply the projection before the first telemetry destination, including debug logs and exporters. Review libraries that may automatically capture inputs or responses. Keep the lab's raw data out of collection when reproducing the example.

## Test what appears and what stays out

The tests compare the full output and look for synthetic markers that should remain in the input. When extending the schema, include a valid event, unexpected values, and a fictional value that may exist only in the input. Check the error output with the same care. The lab validates the batch shape before printing the first line and uses a fixed message if it cannot read the batch.

## Show-Me-The-Code

### Option 1. Project events in your environment

The [module guide](../README.en.md) runs the example file and shows how to repeat the tests.

### Option 2. Inspect the three lines in the isolated lab

The [practical example](../examples/README.en.md) explains which values were kept and which invalid fields the third line lists.

### How to verify the result

The test passes an event containing synthetic sensitive data. The output should show the allowed operation, outcome and duration while omitting private fields. An invalid batch must be rejected before any partial event is emitted.

[Test source](../../../tools/test_engineering_articles.py)

Run from the repository root.

```bash
python3 tools/test_engineering_articles.py SafeLogTests -v
```

## Continue the review

Apply [minimal context](../../0010_contexto_minimo/article/ARTICLE.en.md) before sending data to the agent. To reproduce a sequence of calls, create [a synthetic replay fixture](../../0012_replay_de_ferramentas/article/ARTICLE.en.md) apart from the operational logs.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
