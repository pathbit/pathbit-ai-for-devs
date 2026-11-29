# Your agent clicked the star. Will the article still be there tomorrow?

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/article/POST_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/article/POST_LINKEDIN.es.md)

Clicking the favorites button can change the star before you know whether the write succeeded. In this installment of Pathbit AI for Devs, we return to the News Aggregator we built with SDD and check the feature the way a person using it would.

1. Search for a story and check that the grid shows the right card.
2. Add it to favorites and compare the on-screen confirmation with the list the API returns.
3. Reload the page, turn the filter back on, and find the article again.
4. Remove only the selected story and confirm the control favorite is still there.

The lab connects Claude Code to Playwright MCP, uses the original dashboard, and starts with three stories in a disposable SQLite database. The image shows what to expect after the reload. The article explains how to reproduce the result and verify the list of favorites through the API.

![Example of the filtered favorites grid after a reload](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0010_playwright_mcp_agregador/assets/05_apos_recarregar.png)

If you picked one action in your product to verify this way, which one would need to survive a reload?

[Article and lab commands on GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/README.en.md)

#Playwright #MCP #ClaudeCode #SoftwareEngineering #Pathbit
