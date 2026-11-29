# ¿Qué pruebas debe ejecutar este PR? Combina Git, reglas y un modelo de decisión

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Un PR cambia la ruta que elimina favoritos en el Agregador. El archivo apunta a pruebas de API. La descripción identifica un segundo efecto. Al eliminar un favorito en el panel, el artículo debe salir de la lista y el favorito de control debe permanecer. El archivo y la descripción justifican comprobaciones distintas.

Las reglas del proyecto fijan las comprobaciones obligatorias. Una decisión tipada puede sugerir **una comprobación adicional** para el comportamiento descrito. El plan combina la sugerencia validada con las comprobaciones requeridas.

| Archivo modificado | Comprobación requerida por el mapa del ejercicio |
| --- | --- |
| `src/routes/favoritos.js` del Agregador | `api-tests` |
| `src/public/index.html` del Agregador | `browser-smoke` |
| `src/db/index.js`, dependencias o ruta sin regla | `full`, las dos comprobaciones del ejercicio |
| Solo el `README.md` de la raíz | Ninguna de las dos comprobaciones del Agregador |

La propuesta `no-extra-checks` conserva las comprobaciones obligatorias. Si seleccionas un modelo y falla o presenta una respuesta incierta, el laboratorio propone ambas. En un proyecto real, amplía el mapa para incluir la suite de tu equipo y las verificaciones obligatorias en cada PR.

## Show-Me-The-Code

### 1. Comprueba el plan de pruebas

Ejecuta desde la raíz del repositorio con Python 3.10 o posterior.

```bash
python3 tools/decision_labs.py pr --case favorite-route --backend rules
python3 tools/decision_labs.py pr --case favorite-route
python3 tools/decision_labs.py pr --case persisted-data
```

El primer plan exige `api-tests`. El segundo reproduce la elección `browser-smoke` y lista ambas comprobaciones. El tercero reproduce `no-extra-checks`. La ruta de base de datos sigue exigiendo `full`. Los casos prueban la política con respuestas controladas.

### 2. Ejecuta las pruebas de API y navegador

Usa Node.js 22, npm y Chrome. Desde la raíz del repositorio, instala las dependencias y ejecuta la suite. El resumen debe mostrar nueve pruebas aprobadas.

```bash
node --version
npm ci --prefix 0005_sdd_do_vibe_coding_a_engenharia_deterministica
npm --prefix 0005_sdd_do_vibe_coding_a_engenharia_deterministica test
```

Para el navegador, abre dos terminales en la raíz del repositorio. En la **terminal A**, crea una copia desechable, prepara los datos y deja el servidor en ejecución.

```bash
repo="$PWD"
lab="$(mktemp -d)"
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
export HOST=127.0.0.1 PORT=19810 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
npm start
```

Con el servidor en ejecución, ejecuta esto en la **terminal B**. Debe registrar búsqueda, inclusión, persistencia tras recargar y eliminación conservando el favorito de control. Presiona Ctrl+C en la terminal A al terminar. Usa otra copia para repetir la prueba.

```bash
python3 0010_playwright_mcp_agregador/examples/verify_dashboard.py
```

### 3. Compara los dos modelos locales

Prepara Laya u Ollama según la guía del [0011](../../0011_modelos_de_decisao_triagem/README.es.md). En nuestra ejecución, Laya añadió `browser-smoke`. Qwen propuso `no-extra-checks` y la API quedó en el plan. Comprueba `required` y `checks`.

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py pr --case favorite-route --backend laya --require-inference
python3 tools/decision_labs.py pr --case favorite-route --backend ollama --require-inference
```

### 4. Prueba con un diff real de Git

Abre la rama del PR y actualiza la referencia de destino. Sustituye `origin/master` si el PR apunta a otra rama.

```bash
base="$(git merge-base origin/master HEAD)"
python3 tools/decision_labs.py pr --base "$base" --head HEAD \
  --summary "Favorite behavior change"
```

El CLI lee nombres separados por bytes nulos entre los commits indicados. Desactiva la detección de renombres para conservar ambas rutas al mover un archivo entre áreas. Los clones superficiales necesitan los commits pertinentes. Los cambios sin commit quedan fuera de la comparación. [Manual de git diff](https://git-scm.com/docs/git-diff)

Para un diff real, el valor predeterminado usa reglas de rutas. Con la [configuración del 0011](../../0011_modelos_de_decisao_triagem/README.es.md), prueba `--case favorite-route --backend laya` o añade un modelo al comando del diff. Laya lee el resumen y los nombres localmente. Jev recibe los mismos campos en su API alojada. Usa datos sintéticos o aprobados para esas solicitudes.

Mantén activas las verificaciones de CI mientras comparas sugerencias. Si el CI detecta un fallo fuera del plan, revisa el mapa de rutas y la descripción del PR. Convierte las dependencias conocidas en reglas. Continúa con el [0013, que propone el siguiente paso antes de implementar](../../0013_modelos_de_decisao_specs/article/ARTICLE.es.md).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
