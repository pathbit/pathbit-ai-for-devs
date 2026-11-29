# 0011 · Clasificación de bugs con Laya y Jev

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Usa una decisión tipada para sugerir qué equipo debe investigar un bug.

## Inicio rápido

Usa [Python 3.10 o posterior](https://www.python.org/downloads/) desde la raíz del repositorio. En Windows, usa `py -3` en lugar de `python3`. Los comandos reproducen respuestas controladas con la biblioteca estándar.

```bash
python3 tools/decision_labs.py issue --case stale-search
python3 tools/decision_labs.py issue --case no-reproduction
```

El primer caso propone y selecciona `frontend`. El segundo termina en `human-review`.

## Modelos reales

Laya descarga los pesos multilingües la primera vez. Configura `TYPESAFE_API_KEY` en el entorno para Jev. Empieza con datos sintéticos. En PowerShell, usa `.venv\Scripts\python.exe` en lugar de `.venv/bin/python`.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install 'laya==0.5.6'
.venv/bin/python tools/decision_labs.py issue --case stale-search --backend laya
python3 tools/decision_labs.py issue --case stale-search --backend jev
```

## Material del módulo

- [Artículo completo](article/ARTICLE.es.md)
- [Pregunta y opciones permitidas](examples/choice.json)
- [Entradas, respuestas controladas y resultados esperados](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
