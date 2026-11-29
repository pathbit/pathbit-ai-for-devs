# Playwright MCP en el panel del Agregador de Noticias

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Conecte el servidor MCP a Claude Code y reproduzca la búsqueda, el marcado como favorito, la persistencia al recargar y la eliminación en la interfaz del artículo 0005.

## Inicio rápido

### Requisitos previos

- Node.js 22 con npm, Python 3.10+ y Google Chrome.
- Una sesión autenticada en Claude Code para ejecutar el guion desde el chat. El verificador directo usa el mismo servidor MCP sin una sesión con el modelo.

### Inicie el Agregador original con una base de datos de laboratorio

Ejecute estos comandos desde la raíz del repositorio.

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
cp "$repo/0010_playwright_mcp_agregador/examples/.mcp.json" .mcp.json
export HOST=127.0.0.1 PORT=19810 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
npm start
```

En otra terminal, abra `claude` desde el directorio `$lab/app` indicado en la primera. Revise y apruebe la integración MCP del proyecto. Use el [guion](examples/scenario.es.md) para interactuar con `http://127.0.0.1:19810/`. Para repetir el recorrido con el cliente directo, ejecute `python3 0010_playwright_mcp_agregador/examples/verify_dashboard.py` desde la raíz del repositorio mientras el servidor esté funcionando. El resultado esperado es que el artículo se marque como favorito, siga guardado después de recargar y se retire al final, conservando el favorito de control.

## Material del módulo

- [Artículo completo](article/ARTICLE.es.md)
- [Archivos y guion del ejercicio](examples/README.es.md)
- [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md)
- [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)
- [Figuras y guion del ejercicio](assets/figuras.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
