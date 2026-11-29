# Ejemplo práctico - Compatibilidad de contratos de herramientas

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Ejecuta desde la carpeta del laboratorio.

```bash
python3 src/check_contract.py
python3 src/check_contract.py --consumer v2 --input examples/compatible-v2.json
```

Los casos de fallo siguientes devuelven el código 1 de forma intencionada.

```bash
python3 src/check_contract.py --consumer v1 --input examples/breaking.json
```

Las grabaciones correspondientes pasan con v1 y v2. Al comprobar el lote incompatible con v1, el informe indica versión incompatible, campo desconocido y valor inválido.

Lee la grabación de ruptura en orden. El primero cambia la versión. El segundo declara la antigua y añade un campo. El tercero conserva los nombres y cambia el tipo. Cada fallo debe indicar una causa distinta.

[Guía del laboratorio](../README.es.md) · [Artículo completo](../article/ARTICLE.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
