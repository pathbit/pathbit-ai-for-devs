# Playwright MCP on the News Aggregator dashboard

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Connect the MCP server to Claude Code and reproduce search, favorites, persistence after a reload, and removal in the interface from article 0005.

## Quick start

### Prerequisites

- Node.js 22 with npm, Python 3.10+, and Google Chrome.
- An authenticated Claude Code session to run the scenario in chat. The direct verifier uses the same MCP server without a model session.

### Start the original Aggregator with a lab database

Run this from the repository root.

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

In a second terminal, open `claude` from the `$lab/app` directory shown in the first terminal. Review and approve the project's MCP integration. Follow the [scenario](examples/scenario.en.md) to interact with `http://127.0.0.1:19810/`. To repeat the flow with the direct client, run `python3 0010_playwright_mcp_agregador/examples/verify_dashboard.py` from this repository's root while the server is running. The expected result is that the article is favorited, survives a reload, and is then removed while the control favorite remains in place.

## Module materials

- [Full article](article/ARTICLE.en.md)
- [Exercise files and scenario](examples/README.en.md)
- [LinkedIn article](article/ARTICLE_LINKEDIN.en.md)
- [LinkedIn post](article/POST_LINKEDIN.en.md)
- [Exercise figures and scenario](assets/figuras.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
