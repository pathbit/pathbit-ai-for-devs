# Two tasks in the same News Aggregator

[Português (Brasil)](prompts.md) · **English** · [Español](prompts.es.md)

## API worktree

> Plan and implement GET /health in src/server.js. It must respond with status 200 and JSON {"status":"ok"}, and preserve GET / and GET /artigos. Compare with the existing tests. Limit the diff to the route and the contract tests. Run npm test.

## Dashboard worktree

> Plan and change only the h1 in src/public/index.html to "Meu Agregador de Notícias". Preserve the existing buttons, filters and actions. Run npm test and confirm the change in the served HTML.

## What to expect after integration

Both branches start from the same commit. The first changes the server and its tests. The second changes the HTML. Run `npm test` after integrating the two commits and check both endpoints against the same running process.
