# 0013 - Tool contract compatibility

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

An inventory replay works again after the team replaces its recording with the new format. An existing consumer that knows only `sku` and `quantity` now gets an unexpected argument. Keeping recordings by version exposes that break ahead of integration.

## Required software

Install [Python 3.10 or later](https://www.python.org/downloads/). The CLI uses the standard library and works offline. On Windows, use `py -3` instead of `python3`.

## Quick start

Run from the lab directory.

```bash
python3 src/check_contract.py
python3 src/check_contract.py --consumer v2 --input examples/compatible-v2.json
```

The failure cases below intentionally return exit code 1.

```bash
python3 src/check_contract.py --consumer v1 --input examples/breaking.json
```

Matching recordings pass for v1 and v2. Checked against v1, the breaking batch reports an unsupported version, an unknown field and an invalid value.

## How to verify the result

Read the breaking recording in order. The first case changes the version. The second declares the old version but adds a field. The third keeps the names and changes the type. Each failure should identify a different cause.

Run from the repository root.

```bash
python3 tools/test_reliability_articles.py -k contract
```

[Full article](article/ARTICLE.en.md) · [Lab source](src/check_contract.py) · [Practical example](examples/README.en.md) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
