# Minimal context for agent tasks

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

![A ticket becomes a packet with the task, criteria and optional fields within a budget](../assets/en/00_cover_minimal_context.png)

A support ticket can contain a bug description, internal conversations, notes, and acceptance criteria. To ask an agent to fix an invoice list, send the task and the conditions the test must demonstrate. A small, reviewable packet makes the context handed to the agent explicit.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/). It is the only required installation. For a new installation, use the latest maintenance release in the 3.14 series.
- [Module guide](../README.en.md#prerequisites).

## Define the content that must arrive intact

The [lab script](../src/build_context.py) keeps `task` and `acceptance_criteria` in every packet. The criteria are a list of strings describing observable behavior. For example, duplicate invoices collapse to one row and the filter still accepts the word `região`. The example uses a synthetic ticket prepared for sharing. Before sending a real ticket, review the content of approved fields and replace identifiers or customer data with approved examples.

The `implementation_note` and `reference` fields are optional. The script tries the note first. If it exceeds the limit, the script still tries the smaller reference. Any new ticket fields stay out of the packet until the team adds them to the list.

## Measure what the consumer receives

The script produces compact JSON and serializes it in UTF-8, including the trailing newline. It measures the encoded bytes because characters such as `ã` take more than one byte. Compare any request limit expressed in bytes with the actual output. For a token budget, also measure the full prompt with the chosen model's counting tool. [RFC 8259, JSON encoding](https://www.rfc-editor.org/rfc/rfc8259.html#section-8.1).

| Limit | Observed output |
| --- | --- |
| 300 bytes | Task, criteria, note and reference |
| 200 bytes | Task, criteria and reference, in 171 bytes |
| 140 bytes | Empty packet output and exit code `1` |

An insufficient limit leaves standard output empty. Truncating the criteria could produce valid JSON while dropping a condition the test needs to verify.

## Review the packet before using it

Save the acceptance criteria before requesting the change and use them again during patch review. If a failure calls for more detail, add a synthetic reproduction step to an approved field and compare the two outputs. Revisit the field list when the data destination changes.

## Show-Me-The-Code

### Option 1. Build the packet in your environment

The [module guide](../README.en.md) uses a 200-byte limit and shows how to run the tests.

### Option 2. Vary the limit in the isolated lab

In the [practical example](../examples/README.en.md), compare 300, 200, and 140 bytes. Identify the first optional field omitted and check the exit code when the packet exceeds the limit.

### How to verify the result

At 200 bytes, the packet keeps the task, acceptance criteria and reference. The optional note is dropped, and the test checks the UTF-8 count including the newline. When the required fields do not fit, the CLI must exit without emitting a partial packet.

[Test source](../../../tools/test_engineering_articles.py)

Run from the repository root.

```bash
python3 tools/test_engineering_articles.py ContextPacketTests -v
```

## Continue the review

The packet defines what the agent receives. After execution, use [the Git scope criteria](../../0007_revisao_git_com_escopo/article/ARTICLE.en.md) to check the patch and [the logging schema](../../0011_logs_sem_dados_sensiveis/article/ARTICLE.en.md) to limit what enters the logs.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
