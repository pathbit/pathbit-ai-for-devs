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

Ejecuta desde la raíz del repositorio con Python 3.10 o posterior.

```bash
python3 tools/decision_labs.py pr --case favorite-route --backend rules
python3 tools/decision_labs.py pr --case favorite-route
python3 tools/decision_labs.py pr --case persisted-data
```

El primer plan exige `api-tests`. El segundo reproduce la elección `browser-smoke` y lista ambas comprobaciones. El tercero reproduce `no-extra-checks`. La ruta de base de datos sigue exigiendo `full`. Los casos prueban la política con respuestas controladas.

La salida muestra los argumentos de los comandos. Ejecuta `make test-app` con Node.js 22 y las [dependencias del Agregador](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.es.md) para verificar la API. Para el navegador, sigue el [inicio rápido del 0010 en portugués](../../0010_playwright_mcp_agregador/README.md) y prepara la base desechable. El recorrido prueba la búsqueda, la persistencia tras recargar y la eliminación que conserva un favorito de control.

## Prueba con un diff real de Git

Abre la rama del PR y actualiza la referencia de destino. Sustituye `origin/master` si el PR apunta a otra rama.

```bash
base="$(git merge-base origin/master HEAD)"
python3 tools/decision_labs.py pr --base "$base" --head HEAD \
  --summary "Favorite behavior change"
```

El CLI lee nombres separados por bytes nulos entre los commits indicados. Desactiva la detección de renombres para conservar ambas rutas al mover un archivo entre áreas. Los clones superficiales necesitan los commits pertinentes. Los cambios sin commit quedan fuera de la comparación. [Manual de git diff](https://git-scm.com/docs/git-diff)

Para un diff real, el valor predeterminado usa reglas de rutas. Con la [configuración del 0011](../../0011_modelos_de_decisao_triagem/README.es.md), prueba `--case favorite-route --backend laya` o añade un modelo al comando del diff. Laya lee el resumen y los nombres localmente. Jev recibe los mismos campos en su API alojada. Usa datos sintéticos o aprobados para esas solicitudes.

En una ejecución del caso ficticio `favorite-route`, Laya 0.5.6 añadió `browser-smoke` a `api-tests`, exigida por el mapa. El laboratorio también ejecutó Playwright MCP sobre una base desechable para comprobar el comportamiento del Agregador.

Mantén activas las verificaciones de CI mientras comparas sugerencias. Si el CI detecta un fallo fuera del plan, revisa el mapa de rutas y la descripción del PR. Convierte las dependencias conocidas en reglas. Continúa con el [0013, que propone el siguiente paso antes de implementar](../../0013_modelos_de_decisao_specs/article/ARTICLE.es.md).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
