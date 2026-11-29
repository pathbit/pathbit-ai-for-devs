# 0013 · ¿Planificar, reproducir o preguntar?

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Elige el primer paso del agente a partir de la petición y las evidencias que acompañan la especificación.

## Inicio rápido

Usa [Python 3.10 o posterior](https://www.python.org/downloads/) desde la raíz del repositorio. En Windows, usa `py -3` en lugar de `python3`. Los comandos reproducen respuestas controladas con la biblioteca estándar.

```bash
python3 tools/decision_labs.py spec --case ambiguous-export
python3 tools/decision_labs.py spec --case export-ready
python3 tools/decision_labs.py spec --case unconfirmed-bug
python3 tools/decision_labs.py spec --case storage-migration
```

Las cuatro acciones son `clarify`, `draft-plan`, `reproduce` y `human-review`, en ese orden.

## Modelos reales

Sigue la [instalación de Laya, Ollama y Jev en 0011](../0011_modelos_de_decisao_triagem/README.es.md).

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py spec --case ambiguous-export --backend laya --require-inference
python3 tools/decision_labs.py spec --case ambiguous-export --backend ollama --require-inference
python3 tools/decision_labs.py spec --case ambiguous-export --backend jev --require-inference
```

## Material del módulo

- [Artículo completo](article/ARTICLE.es.md)
- [Pregunta y opciones permitidas](examples/choice.json)
- [Entradas, respuestas controladas y resultados esperados](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
