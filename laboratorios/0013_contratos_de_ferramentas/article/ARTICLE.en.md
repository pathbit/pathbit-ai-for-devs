# Tool contract compatibility

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

An inventory replay works again after the team replaces its recording with the new format. An existing consumer that knows only `sku` and `quantity` now gets an unexpected argument. Keeping recordings by version exposes that break ahead of integration.

## Required software

Install [Python 3.10 or later](https://www.python.org/downloads/). The CLI uses the standard library and works offline. On Windows, use `py -3` instead of `python3`.

## Choose the consumer’s point of view

The lab has two closed-schema consumers. A v1 call carries `sku` and `quantity`. A v2 call also requires `warehouse`. Each consumer checks version, missing fields, unknown fields and values. A Boolean in `quantity` fails even though Python implements `bool` as an `int` subclass.

## Verify the contract before replaying the workflow

Check calls produced by the new version against every consumer you support. If the earlier contract rejects extra fields, even adding an optional field can break it. Choose versioning or an explicit adapter before replacing recordings. Replay still checks order and expected effects afterwards.

## Run the change through two consumers

Version `v2` includes `warehouse`. The `v1` consumer has a closed field list and rejects that payload even if the producer still declares `v1`. Run the same intent through the `v2` consumer with the matching version and field. If both consumers are still in service, preserve the old route while testing the migration through the new one.

## Show-Me-The-Code

### Option 1. Run from the lab guide

[Lab guide](../README.en.md)

Matching recordings pass for v1 and v2. Checked against v1, the breaking batch reports an unsupported version, an unknown field and an invalid value.

### Option 2. Check the isolated case

Run from the repository root.

```bash
python3 tools/test_reliability_articles.py -k contract
```

[Lab source](../src/check_contract.py) · [Automated tests](../../../tools/test_reliability_articles.py) · [Practical example](../examples/README.en.md)

### How to verify the result

Read the breaking recording in order. The first case changes the version. The second declares the old version but adds a field. The third keeps the names and changes the type. Each failure should identify a different cause.

## References and next steps

[Previous chapter](../../0012_replay_de_ferramentas/article/ARTICLE.en.md) · [JSON Schema · additionalProperties](https://json-schema.org/understanding-json-schema/reference/object#additionalproperties) · [Continue in the series catalog](../../../README.en.md)

Next article · [Retries without duplicate effects](../../0014_retentativas_idempotentes/article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
