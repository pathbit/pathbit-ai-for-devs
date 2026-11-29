# 0014 - Reintentos sin duplicar efectos

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Un agente solicita una reserva de inventario y se agota el tiempo de espera. La reserva podría existir. Si el agente genera un ID nuevo al reintentar, la herramienta puede contar la misma intención dos veces.

## Requisitos obligatorios

Instala [Python 3.10 o posterior](https://www.python.org/downloads/). La CLI usa la biblioteca estándar y funciona sin conexión. En Windows, usa `py -3` en lugar de `python3`.

## Inicio rápido

Ejecuta desde la carpeta del laboratorio.

```bash
python3 src/retry_tool.py
```

Los casos de fallo siguientes devuelven el código 1 de forma intencionada.

```bash
python3 src/retry_tool.py --attempts 1
python3 src/retry_tool.py --scenario unavailable
```

El escenario predeterminado confirma en dos intentos y guarda una reserva. Con un intento, devuelve `unconfirmed` aunque haya un efecto. Con `unavailable` también devuelve `unconfirmed` y el simulador registra cero efectos.

## Cómo comprobar el resultado

Compara ambos resultados inconclusos. El laboratorio conoce el número de escrituras. En producción, decide al obtener el comprobante o el estado y conserva el identificador durante la investigación.

Ejecuta desde la raíz del repositorio.

```bash
python3 tools/test_reliability_articles.py -k retry -k unconfirmed -k idempotency
```

[Artículo completo](article/ARTICLE.es.md) · [Código del laboratorio](src/retry_tool.py) · [Ejemplo práctico](examples/README.es.md) · [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
