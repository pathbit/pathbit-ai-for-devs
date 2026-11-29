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

### Laya local

Usa [uv](https://docs.astral.sh/uv/getting-started/installation/) y Python 3.10 o posterior. La primera ejecución descarga los pesos multilingües. Estos comandos usan Bash o Zsh. Si ya tienes una `.venv` compatible, omite la creación.

```bash
uv venv --python "$(command -v python3)" .venv
uv pip install --python .venv/bin/python 'laya==0.5.6'
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py issue --case stale-search --backend laya --require-inference
```

### Jev alojado

Con `TYPESAFE_API_KEY` configurada en el entorno, usa el caso ficticio para comprobar la API.

```bash
python3 tools/decision_labs.py issue --case stale-search --backend jev --require-inference
```

### Ollama local

Instala [Ollama](https://docs.ollama.com/quickstart). Abre la aplicación o ejecuta `ollama serve` en otra terminal si el servicio aún no está activo. Desde la raíz del repositorio, descarga el modelo y ejecuta la clasificación.

```bash
ollama pull qwen2.5:1.5b
python3 tools/decision_labs.py issue --case stale-search --backend ollama --require-inference
```

Comprueba `backend: ollama`, una `proposal` de la lista y `reason: unscored_local_choice`. La acción queda en `human-review` porque Qwen genera una opción restringida por esquema y el adaptador no entrega puntuaciones. `--require-inference` devuelve código 1 si falla la llamada. Si aparece `inference_error`, verifica que el servicio responda en `127.0.0.1:11434` y que `ollama list` incluya `qwen2.5:1.5b`.

## Material del módulo

- [Artículo completo](article/ARTICLE.es.md)
- [Pregunta y opciones permitidas](examples/choice.json)
- [Entradas, respuestas controladas y resultados esperados](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
