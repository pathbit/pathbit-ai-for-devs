# OpenSpec y Claude Code en el Agregador de Noticias

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Añade la exportación a CSV a la aplicación del artículo 0005. Separa la especificación vigente del cambio, impleméntalo en una copia y archiva el requisito después de comprobar la respuesta HTTP.

## Inicio rápido

### Requisitos previos

- Node.js 22.20+ con npm, Python 3.10+ y Git.
- Una sesión autenticada de Claude Code para implementar el cambio con el agente. Los archivos de referencia permiten ejecutar y verificar la API sin esa sesión.

### Prepara la aplicación y el cambio

Ejecuta estos comandos en Bash o zsh desde la raíz del repositorio. Usa la misma terminal hasta iniciar el servidor. Los directorios de la aplicación y de la base de datos quedan fuera del clon.

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
npm test
export OPENSPEC_TELEMETRY=0
npx -y @fission-ai/openspec@2.2.0 init --tools claude --scope project .
cp -R "$repo/0006_openspec_claude_code/examples/openspec/." openspec/
npx -y @fission-ai/openspec@2.2.0 validate export-favorites-csv --strict
```

### Aplica y verifica el cambio

Revisa `openspec/changes/export-favorites-csv/`. Para implementar el cambio con el agente, inicia `claude` en la aplicación del laboratorio y usa `/openspec-apply-change export-favorites-csv`. Para reproducir la solución de referencia, ejecuta los dos comandos de copia.

```bash
cp "$repo/0006_openspec_claude_code/examples/reference/favoritesCsv.js" src/services/
cp "$repo/0006_openspec_claude_code/examples/reference/favoritos.js" src/routes/
export HOST=127.0.0.1 PORT=19806 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
npm start
```

Si implementaste el cambio con el agente, continúa a partir de `export` y conserva tu parche. En otra terminal, desde la raíz del repositorio, ejecuta `python3 0006_openspec_claude_code/examples/verify_export.py`. El script comprueba la descarga, las comillas, el filtro y la lista vacía. Después, restablece el favorito que retiró temporalmente de la base de datos desechable. Una vez verificada la aplicación, ejecuta `npm test` en la copia. Marca las tareas completadas en `tasks.md` y ejecuta `npx -y @fission-ai/openspec@2.2.0 archive export-favorites-csv` para incorporar el requisito a la especificación vigente.

## Material del módulo

- [Artículo completo](article/ARTICLE.es.md)
- [Archivos y guía del ejercicio](examples/README.es.md)
- [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md)
- [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)
- [Figuras y guía del ejercicio](assets/figuras.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
