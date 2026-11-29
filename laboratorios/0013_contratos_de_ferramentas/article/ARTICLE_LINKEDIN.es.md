# Compatibilidad de contratos de herramientas

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0013_contratos_de_ferramentas/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0013_contratos_de_ferramentas/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0013_contratos_de_ferramentas/article/ARTICLE_LINKEDIN.es.md)

Un replay de inventario vuelve a funcionar al sustituir su grabación por el formato nuevo. Un consumidor existente que conoce solo `sku` y `quantity` recibe ahora un argumento inesperado. Conservar grabaciones por versión permite detectar la ruptura antes de integrar.

## Requisitos obligatorios

Instala [Python 3.10 o posterior](https://www.python.org/downloads/). La CLI usa la biblioteca estándar y funciona sin conexión. En Windows, usa `py -3` en lugar de `python3`.

## Elige el punto de vista del consumidor

El laboratorio tiene dos consumidores de esquema cerrado. Una llamada v1 contiene `sku` y `quantity`. La v2 también exige `warehouse`. Cada consumidor comprueba versión, campos ausentes, campos desconocidos y valores. Un booleano falla en `quantity`, aunque Python implemente `bool` como subclase de `int`.

## Verifica el contrato antes del replay

Prueba las llamadas del nuevo productor con cada consumidor que prometes soportar. Si el anterior rechaza campos adicionales, incluso añadir un campo opcional puede romperlo. Elige una versión o un adaptador explícito antes de sustituir grabaciones. El replay sirve después para comprobar el orden y los efectos esperados.

## Pasa el cambio por dos consumidores

La versión `v2` incluye `warehouse`. El consumidor `v1` tiene una lista cerrada de campos y rechaza esa carga incluso si el productor aún declara `v1`. Ejecuta la misma intención con el consumidor `v2`, usando la versión y el campo correspondientes. Si ambos consumidores siguen activos, conserva la ruta anterior mientras pruebas la migración con la nueva.

## Show-Me-The-Code

### Opción 1. Ejecuta con la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0013_contratos_de_ferramentas/README.es.md)

Las grabaciones correspondientes pasan con v1 y v2. Al comprobar el lote incompatible con v1, el informe indica versión incompatible, campo desconocido y valor inválido.

### Opción 2. Comprueba el caso aislado

Ejecuta esta prueba desde la raíz del repositorio.

```bash
python3 tools/test_reliability_articles.py -k contract
```

[Pruebas automatizadas](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/tools/test_reliability_articles.py)

### Cómo comprobar el resultado

Lee la grabación de ruptura en orden. El primero cambia la versión. El segundo declara la antigua y añade un campo. El tercero conserva los nombres y cambia el tipo. Cada fallo debe indicar una causa distinta.

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0013_contratos_de_ferramentas/article/ARTICLE.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
