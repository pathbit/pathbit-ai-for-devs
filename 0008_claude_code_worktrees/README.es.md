# Claude Code y Git Worktrees

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Aísla dos cambios del Agregador en ramas y directorios separados. Reúne los cambios en un mismo checkout y comprueba los contratos reales de la aplicación.

## Inicio rápido

### Requisitos previos

- Git 2.28+, Python 3.10+ y Node.js 22 con npm.
- Claude Code autenticado para trabajar en las sesiones. La opción con parches reproduce el ejercicio de forma local.

### Crea el repositorio de demostración

Ejecuta lo siguiente desde la raíz de este repositorio:

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
git init -b main
git add .
git commit -m 'Record aggregator baseline'
base=$(git rev-parse HEAD)
git worktree list
```

Abre dos terminales en la raíz de la copia. Ejecuta `claude --worktree api-health` en la primera y `claude --worktree dashboard-title` en la segunda, con las [dos peticiones](examples/prompts.es.md). Para elegir los nombres de rama y aplicar los parches preparados, sigue el [ejercicio con Git](examples/README.es.md).

Después de revisar y confirmar cada cambio, crea una tercera worktree a partir de `$base`. Aplica allí los dos commits y ejecuta `npm ci` y `npm test`. Usa `HOST=127.0.0.1 PORT=19808 DATABASE_PATH="$PWD/data/lab.sqlite" npm start` para comprobar `/health` y `/`.

## Material del módulo

- [Artículo completo](article/ARTICLE.es.md)
- [Archivos y pasos del ejercicio](examples/README.es.md)
- [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md)
- [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)
- [Figuras y notas del ejercicio](assets/figuras.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
