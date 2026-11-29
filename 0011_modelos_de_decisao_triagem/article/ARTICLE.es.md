# El bug llegó al equipo equivocado. Clasifica incidencias con un modelo de decisión

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

El panel del Agregador conserva cuatro resultados de la consulta anterior. La API ya devolvió los dos artículos correctos para la nueva consulta. Enviar al equipo de API todo informe que menciona HTTP obliga a repetir una comprobación que ya se hizo.

La pregunta útil es **¿quién debe revisar la primera evidencia concreta?** El ejercicio usa el [Agregador del artículo 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.es.md). El resultado es una cola sugerida que una persona puede confirmar en la incidencia.

| Opción | Evidencia que conviene buscar |
| --- | --- |
| `frontend` | La API devuelve los datos esperados y el panel muestra resultados antiguos o erróneos. |
| `api` | Una solicitud HTTP directa reproduce un problema de estado, filtro o formato. |
| `feed-ingestion` | Los elementos esperados están en la fuente RSS y faltan después de importar. |
| `human-review` | Faltan pasos de reproducción o las evidencias se contradicen. |

Las mismas palabras pueden aparecer en problemas de capas distintas. Un modelo de decisión recibe el informe, una pregunta y las opciones permitidas. El [archivo de la pregunta](../examples/choice.json) contiene ese contrato. El programa valida la distribución y acepta una puntuación de al menos 0,70 con una ventaja mínima de 0,15. Una diferencia pequeña, la abstención y las respuestas inválidas llevan a revisión. Ajusta los valores con los errores y la carga de trabajo de tu equipo. [Laya](https://github.com/NandhaKishorM/laya) · [TypeSafe Choice](https://docs.typesafe.ai/primitives/choice)

## Show-Me-The-Code

### 1. Comprueba el ejemplo controlado

Ejecuta desde la raíz del repositorio con Python 3.10 o posterior.

```bash
python3 tools/decision_labs.py issue --case stale-search
python3 tools/decision_labs.py issue --case no-reproduction
```

El primer resultado propone y selecciona `frontend`. El segundo propone `frontend` y selecciona `human-review` con el motivo `low_score_or_margin`. Los comandos reproducen respuestas controladas. Los [ejemplos](../examples/cases.json) también incluyen un filtro incorrecto, elementos RSS ausentes y una abstención explícita.

En el primer caso, compara lo que devuelve la API con lo que muestra el panel antes de depurar el navegador. Para el segundo, pide una consulta concreta y los resultados esperado y observado. El [recorrido del artículo 0010 en portugués](../../0010_playwright_mcp_agregador/examples/scenario.md) permite repetir las observaciones sobre una copia desechable del Agregador.

### 2. Ejecuta Laya en tu equipo

Usa [uv](https://docs.astral.sh/uv/getting-started/installation/) y Python 3.10 o posterior. La primera ejecución descarga los pesos multilingües. Estos comandos usan Bash o Zsh. Si ya tienes una `.venv` compatible, omite la creación.

```bash
uv venv --python "$(command -v python3)" .venv
uv pip install --python .venv/bin/python 'laya==0.5.6'
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py issue --case stale-search --backend laya --require-inference
```

Comprueba que la salida tenga `backend: laya` y una `proposal` de la lista. Compara `proposal`, `action` y `reason`. Un resultado `human-review` con una propuesta válida pasó por la política.

En una ejecución local con Laya 0.5.6, `stale-search` propuso `frontend` y terminó en `human-review` por la política de puntuación. `no-reproduction` propuso `api` y también pasó a revisión. Estos casos ficticios permiten distinguir la propuesta de la acción.

### 3. Ejecuta Ollama y Qwen

Instala [Ollama](https://docs.ollama.com/quickstart). Abre la aplicación o ejecuta `ollama serve` en otra terminal si el servicio aún no está activo. Desde la raíz del repositorio, descarga el modelo y ejecuta la clasificación.

```bash
ollama pull qwen2.5:1.5b
ollama list
python3 tools/decision_labs.py issue --case stale-search --backend ollama --require-inference
```

Comprueba `backend: ollama`, una `proposal` de la lista y `reason: unscored_local_choice`. La acción queda en `human-review` porque Qwen genera una opción restringida por esquema y el adaptador no entrega puntuaciones. `--require-inference` devuelve código 1 si falla la llamada. Si aparece `inference_error`, verifica que el servicio responda en `127.0.0.1:11434` y que `ollama list` incluya `qwen2.5:1.5b`. [Salida estructurada en Ollama](https://docs.ollama.com/capabilities/structured-outputs)

En la ejecución local con Qwen 2.5 1.5B, `stale-search` propuso `human-review`. Laya propuso `frontend` para el mismo informe.

### 4. Jev mediante la API alojada

Usa esta opción cuando tu cuenta de TypeSafe tenga acceso a `jev-1.14.0` y `TYPESAFE_API_KEY` esté disponible en el terminal. Empieza con el caso ficticio. El código 2 indica que falta la clave. El código 1 con `inference_error` indica un fallo de llamada o de contrato.

```bash
python3 tools/decision_labs.py issue --case stale-search --backend jev --require-inference
```

Para probar un caso propio, copia un objeto `input` y reemplaza `title` y `description` con un informe anonimizado. Usa `--input case.json --backend laya`. Compara las sugerencias con la clasificación humana y registra las etiquetas erróneas, las revisiones y las reasignaciones. El CLI imprime una vista previa en JSON que puedes mapear a las etiquetas reales del repositorio. [Etiquetas en GitHub](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels)

El [0022 de Academy IA](https://github.com/pathbit/pathbit-academy-ai/tree/master/0022_avaliacao_decisoes) muestra cómo evaluar con casos reservados. Sigue con el [0012 y la selección de pruebas en pull requests](../../0012_modelos_de_decisao_testes_pr/article/ARTICLE.es.md).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
