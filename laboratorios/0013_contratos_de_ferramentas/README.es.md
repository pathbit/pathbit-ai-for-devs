# 0013 - Compatibilidad de contratos de herramientas

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Un replay de inventario vuelve a funcionar al sustituir su grabación por el formato nuevo. Un consumidor existente que conoce solo `sku` y `quantity` recibe ahora un argumento inesperado. Conservar grabaciones por versión permite detectar la ruptura antes de integrar.

## Requisitos obligatorios

Instala [Python 3.10 o posterior](https://www.python.org/downloads/). La CLI usa la biblioteca estándar y funciona sin conexión. En Windows, usa `py -3` en lugar de `python3`.

## Inicio rápido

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

## Cómo comprobar el resultado

Lee la grabación de ruptura en orden. El primero cambia la versión. El segundo declara la antigua y añade un campo. El tercero conserva los nombres y cambia el tipo. Cada fallo debe indicar una causa distinta.

Ejecuta desde la raíz del repositorio.

```bash
python3 tools/test_reliability_articles.py -k contract
```

[Artículo completo](article/ARTICLE.es.md) · [Código del laboratorio](src/check_contract.py) · [Ejemplo práctico](examples/README.es.md) · [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
