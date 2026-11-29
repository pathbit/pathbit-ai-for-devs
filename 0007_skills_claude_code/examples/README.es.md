# Flujo reutilizable para planificar cambios

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Instala [la Skill](.claude/skills/planejar-mudanca/SKILL.md) en el proyecto según la [guía del módulo](../README.es.md). Lee el [mapa de rutas](.claude/skills/planejar-mudanca/references/aggregator-map.md) y la [plantilla de propuesta](.claude/skills/planejar-mudanca/templates/proposal.md) antes de usar el comando. Los archivos compartidos de la Skill están en inglés.

## Compara dos decisiones de planificación

Las [dos peticiones](prompts.es.md) siguen el mismo procedimiento. En la primera, decide si el contador muestra los elementos de la página o el total de la búsqueda. En la segunda, confirma si los avisos existentes ya satisfacen la petición. En ambos casos, la salida debe citar archivos y ofrecer ejemplos de aceptación. Compara `git status --short` antes y después.

Adapta el mapa a tu sistema sustituyendo las rutas y los contratos del Agregador. Mantén las referencias cerca del procedimiento y cada propuesta de cambio junto a su especificación.

## Reproduce los cuatro recuentos

El ejercicio HTTP usa Node.js 22 y Python 3.10+. Prepara una copia limpia del Agregador desde la raíz del repositorio.

```bash
repo="$(pwd -P)"
lab="$(mktemp -d)"
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
node "$repo/tools/seed_aggregator_lab.mjs" counts
HOST=127.0.0.1 PORT=19807 DATABASE_PATH="$PWD/data/lab.sqlite" npm start
```

En otra terminal, ejecuta el verificador desde la raíz del repositorio.

```bash
python3 0007_skills_claude_code/examples/verify_counts.py
```

La salida debe mostrar `2`, `3`, `4` y `2`, en ese orden. El primer resultado corresponde al tamaño de la página. El segundo hace la misma búsqueda con espacio para todos los datos de demostración que coinciden. Los otros dos cambian los filtros de búsqueda y fuente. El verificador termina con un error si algún recuento difiere. Si eliges otro puerto en la primera terminal, usa `--url http://127.0.0.1:PORTA` en la segunda y sustituye `PORTA` por tu puerto.
