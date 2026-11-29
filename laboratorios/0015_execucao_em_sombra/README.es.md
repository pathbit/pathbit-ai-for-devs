# 0015 - Ejecución en sombra para comparar decisiones de agentes

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Una versión nueva sigue respondiendo muchas consultas, pero ahora propone una acción donde la versión actual espera revisión. Antes de exponer sus decisiones, mide qué comportamientos cambian, en qué casos y con cuánta evidencia.

## Requisitos obligatorios

Instala [Python 3.10 o posterior](https://www.python.org/downloads/). La CLI usa la biblioteca estándar y funciona sin conexión. En Windows, usa `py -3` en lugar de `python3`.

## Inicio rápido

Ejecuta desde la carpeta del laboratorio.

```bash
python3 src/compare_decisions.py
```

Hay cuatro casos en la versión principal y tres comparables. Uno coincide, dos difieren y `pending` está ausente. El denominador del acuerdo es tres.

## Cómo comprobar el resultado

Vacía una copia de la grabación de sombra. El acuerdo debe ser `null` y todos los casos deben aparecer como ausentes. Es el resultado esperado cuando la muestra no permite comparar.

Ejecuta desde la raíz del repositorio.

```bash
python3 tools/test_reliability_articles.py -k shadow
```

[Artículo completo](article/ARTICLE.es.md) · [Código del laboratorio](src/compare_decisions.py) · [Ejemplo práctico](examples/README.es.md) · [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
