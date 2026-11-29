# The star changed. Did your agent prove the favorite was saved?

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/article/ARTICLE_LINKEDIN.es.md)

![Playwright MCP follows search, favorites, and reload in the Aggregator](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0010_playwright_mcp_agregador/assets/00_capa.png)

Ask an agent to check a favorites feature and it may hand you a polished report. It opened the page, clicked the star, and took a screenshot. The image shows a marked star. That tells you what was on screen at that moment. Now close the page, open it again, and find the exact article you meant to save. The click alone leaves that part of the story unanswered.

In an earlier article on **Spec-Driven Development**, we built a News Aggregator with Express, SQLite, and a web dashboard. The favorites contract sounds simple until you follow it through the system. The card's button triggers an HTTP write to the `favorito` column in the database, and the dashboard reads it again in a new query. A test that checks one step gives you a partial diagnosis. Here, we follow the same path a person takes through the dashboard using **Claude Code and Playwright MCP**, then compare what appears in the browser with what the server returns.

## The specification needs a before and an after

Our scenario gives the implementation a few concrete ways to fail. We start with three demo articles.

| Record | Initial state | Why it's in the test |
| --- | --- | --- |
| `MCP no Agregador` | Unstarred | We search for it, star it, find it again, and remove it |
| `Roteamento no OpenCode` | Unstarred | It reveals whether search or the filter shows extra items |
| `=Arquitetura, "em prática"` | Starred | It must stay starred after we remove the target |

The third row tells us more than a polished screenshot. With a single favorite in the database, a bug that cleared all favorites would pass the removal step. The screen would be empty and the test would conclude it removed the correct item. A saved control gives us two conditions to check together. The target disappears and the control stays.

We also need to know what was on the list at the start. If a previous run already marked the target as a favorite, the demo begins after the write it was supposed to prove. Turning on the filter and finding two articles gives us no record of what changed in this run. The verifier reads the API first. It continues only when the control is the sole favorite.

## Which component clicked, and which one saved the data?

MCP connects a client to the process that provides tools. The client asks for a snapshot or a click. Playwright performs the action in the browser. The browser talks to Express over the local network. Express updates SQLite when it receives the request. Each part gives you a response of its own.

```text
Claude Code
   │ ferramenta MCP
Playwright MCP
   │ operação no navegador
Chrome isolado
   │ POST /artigos/<id>/favoritar
Express
   │ persiste alteração
SQLite
```

A tool can report a successful click even when the application's write fails. The star might change briefly, and the list might come back empty after a reload. The scenario writes through the browser and checks the result through the API. Marking the article from the terminal first would change the state before the step under test.

To locate a problem, start with the last boundary that responded. If `claude mcp get playwright` shows a pending configuration, investigate the client and the tool server. If MCP is connected and the browser cannot reach the address, check the HTTP origin and port. If the page opens and the API returns favorites, investigate the grid and the filter state. This sequence gives you a specific place to look for each symptom. [MCP in Claude Code](https://code.claude.com/docs/en/mcp) · [Official Playwright MCP server](https://github.com/microsoft/playwright-mcp).

## A search failure can come from the assertion itself

The same article can appear in two places on the Aggregator dashboard. The digest is at the top. Below it, the card grid responds to filters. Search updates the grid, so the digest can still show “Roteamento no OpenCode” after its card has disappeared.

An assertion that searches the whole page mixes the two regions. It can fail while the product works or pass while the product is broken. To verify search, scope the observation to `#articlesGrid` and compare titles within that component.

Button selection has a similar pitfall. Each card has a star. “Click the first star” depends on the current order of the HTML. The lab verifier identifies the card first and then selects the button inside it.

```text
#articlesGrid .article-card:has(a[href="https://example.org/mcp"]) .btn-fav
```

The URL is part of the disposable test data and identifies the card. The test stays on the Aggregator page. If your project gives the action a clear accessible name, locate the button by role and name within the component. If the application renders the grid again, request a fresh snapshot before reusing element references. [Playwright locators](https://playwright.dev/docs/locators).

### What changes after a reload

In this version of the dashboard, `apenasFavoritos` is a JavaScript variable initialized to `false`. Reloading clears the filter and search text held in the page's memory. The stored `favorito` value stays in SQLite. To verify the requirement, we reload, observe the unfiltered grid, turn the filter back on, and compare both articles with a fresh server response.

![Dashboard map showing search, digest, and grid](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0010_playwright_mcp_agregador/assets/01_dashboard_favorites.png)

> The diagram shows where to observe the cards. To verify persistence in your own environment, reload the page and query the API again.

That distinction affects the specification. If your team also wants the **filter preference** to survive a reload, define where to store it and for how long, then add a separate scenario. This case verifies that the article's favorite status persists. The interface preference returns to its initial state.

## Prepare the lab with the code from article 0005

The series includes a script that copies the original Aggregator, tests, and manifests to a temporary directory. The copy uses Node.js 22 and installs the native SQLite module for that runtime. The seed script adds the three articles to the exercise database without contacting external feeds. You'll need Python 3.10+, npm, and Google Chrome to run the lab. The chat path also requires an authenticated Claude Code session.

From the repository root, start the application in one terminal.

```bash
repo="$(pwd -P)"
lab="$(mktemp -d)"
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
cp "$repo/0010_playwright_mcp_agregador/examples/.mcp.json" .mcp.json
export HOST=127.0.0.1 PORT=19810 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
npm start
```

The integration file uses `@playwright/mcp@0.0.86` over `stdio` and launches Chrome with an isolated profile. Open Claude Code from the copy and check that the server is approved. The separate profile keeps accounts from your personal browser out of the exercise. The scenario is scoped to the local lab address. For another application, spell out which accounts, actions, and data are in scope before the first click.

## The four checks

**Search.** Type the target title and check the grid after the update. The Aggregator uses a 300 ms debounce. Wait for the expected result. Keep the digest and stale element references out of the assertion.

**Write.** Star the correct card. Look for “Adicionado aos favoritos” (added to favorites) and call `GET /favoritos`. The list must contain the target and the control. That gives you a diagnostic checkpoint before the reload.

**Persistence.** Open the dashboard again, turn on “Apenas Favoritos” (favorites only), and look for both cards. Compare the grid with a fresh server response to distinguish a write failure from a filtering failure.

**Removal.** With the filter on, remove only the target. The grid goes back to showing the control alone. The API returns that same set. The final state matches the initial state, so repeated runs can be compared.

Ask Claude Code to report the step, observation, and evidence for each transition. If the first difference occurs at search, stop there and keep the snapshot. Treating an early failure as if the flow worked through removal makes it harder to see where the run diverged.

![Control favorite still in the grid after the target was removed](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0010_playwright_mcp_agregador/assets/06_remocao_preserva_controle.png)

> This figure shows the expected state after removing the target. The filter stays on and the grid shows only the control. Make a separate `GET /favoritos` request to verify the list.

## Run the same experiment without a model session

From the root of the series repository, with the application running, execute the verifier.

```bash
python3 0010_playwright_mcp_agregador/examples/verify_dashboard.py
```

The script starts the same MCP server, sends browser operations in order, and verifies the data returned by Express. It prints one line after each set of assertions passes.

```text
Search narrowed the article grid.
Favoriting updated the UI and the server list.
Favorite persisted after a new page load.
Removal preserved the control favorite.
```

Compare the chat scenario with the verifier's results. If the agent reports success and the script disagrees, look at which conditions each one actually observed. The verifier needs the lab's initial database state. If you stop after adding a favorite, prepare a fresh copy before repeating the full case.

## Read the signals when the scenario fails

If MCP opens the URL and the grid stays empty, check the application terminal and query `/artigos`. The server might be using another database. A failed request can also leave the filter with an empty list even when the dashboard HTML loads. Start with the contract you can test directly.

If the star changes and `GET /favoritos` still returns only the control, wait for the write to finish and check the action's HTTP response. A local animation can run before the backend has confirmed the change. If the API shows both favorites after a reload but the grid filter hides one, check the search value, requested URL, and snapshot scope. The evidence now points to how the interface reads or renders the data.

If the control disappears along with the target, check which item was selected and what the new set contains. Counting the rows tells you less. Two lists of one item can contain different articles. The verifier checks the titles as well as the star.

### Where this fits in a production project

Use MCP to explore new behavior, reproduce reports, and discover which elements show each transition. Once the team agrees on the evidence, move the critical checkpoints into a suite with assertions, fixed data, and a separate environment for each run. If two tests change the same favorites list in parallel, even correct assertions will observe an inconsistent database state.

Start with a single action that writes persistent state in your product. Describe what should appear before the action, immediately after it, and after reopening the page. Add a control item that must stay the same. When you can trace the star through a fresh read the next day, you have evidence for the whole contract.

[Read the full article and open the Pathbit lab on GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/README.en.md)

#Playwright #MCP #ClaudeCode #SpecDrivenDevelopment #SoftwareEngineering #Pathbit
