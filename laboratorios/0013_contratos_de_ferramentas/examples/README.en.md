# Practical example - Tool contract compatibility

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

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

Read the breaking recording in order. The first case changes the version. The second declares the old version but adds a field. The third keeps the names and changes the type. Each failure should identify a different cause.

[Lab guide](../README.en.md) · [Full article](../article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
