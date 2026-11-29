# 0012 · ¿Qué pruebas debe ejecutar este pull request?

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Usa las rutas de Git para conservar las verificaciones obligatorias y una decisión tipada para sugerir cobertura adicional.

## Inicio rápido

Usa [Python 3.10 o posterior](https://www.python.org/downloads/) desde la raíz del repositorio. En Windows, usa `py -3` en lugar de `python3`. Los comandos reproducen respuestas controladas con la biblioteca estándar.

```bash
python3 tools/decision_labs.py pr --case favorite-route
python3 tools/decision_labs.py pr --case persisted-data
```

El primer plan combina `api-tests` y `browser-smoke`. En el segundo caso, la ruta de datos exige `full`.

Para ejecutar las pruebas del plan, sigue la [preparación del Agregador](../0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.es.md) y la [guía en portugués para el navegador con base desechable](../0010_playwright_mcp_agregador/README.md).

## Modelos reales

Sigue la [instalación de Laya, Ollama y Jev en 0011](../0011_modelos_de_decisao_triagem/README.es.md).

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py pr --case favorite-route --backend laya --require-inference
python3 tools/decision_labs.py pr --case favorite-route --backend ollama --require-inference
python3 tools/decision_labs.py pr --case favorite-route --backend jev --require-inference
```

## Material del módulo

- [Artículo completo](article/ARTICLE.es.md)
- [Pregunta y opciones permitidas](examples/choice.json)
- [Entradas, respuestas controladas y resultados esperados](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
