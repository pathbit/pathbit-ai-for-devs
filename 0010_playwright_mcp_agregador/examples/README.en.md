# An observable search and favorites scenario

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Start the dashboard by following the [module guide](../README.en.md). Copy [`.mcp.json`](.mcp.json) to the root of the disposable application for Claude Code. The [direct verifier](verify_dashboard.py) uses the same file.

## Run the flow

Follow the [agent scenario](scenario.en.md). Check the cards within `#articlesGrid` separately from the digest. The digest may still show titles that disappeared from the grid after a search. Record the filter state before and after the reload.

Run this script from the repository root while the Aggregator is listening on the demo port.

```bash
python3 0010_playwright_mcp_agregador/examples/verify_dashboard.py
```

The expected output confirms the search filter, the write to favorites, persistence after a reload, and removal, in that order. If a run stopped after adding the favorite, prepare a fresh copy and seed a new database before repeating the full scenario.
