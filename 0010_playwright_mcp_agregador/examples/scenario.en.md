# Favorites workflow on the dashboard

[Português (Brasil)](scenario.md) · **English** · [Español](scenario.es.md)

1. Open only the local lab URL and check the dashboard title.
2. Search for `MCP no Agregador` and wait for the list to update. Confirm that `Roteamento no OpenCode` has disappeared from the card grid, which is separate from the digest.
3. Click `Favoritar` on the `MCP no Agregador` card. Record the confirmation `Adicionado aos favoritos`.
4. Enable the `⭐ Apenas Favoritos` filter and confirm that the article appears.
5. Reload the page, enable `⭐ Apenas Favoritos` again and confirm that the favorite persists.
6. Clear the search if needed, then click `Remover dos favoritos` on the same card. Confirm that it disappeared from Favorites and that the control article is still there.

## Prompt for Claude Code

> Use only Playwright MCP and the local application provided. Follow the scenario above on the dashboard. For each step, record the state you observed and the text or element that demonstrated the result. If a step fails, report the state where you stopped. Work with the sample articles and leave the files untouched.
