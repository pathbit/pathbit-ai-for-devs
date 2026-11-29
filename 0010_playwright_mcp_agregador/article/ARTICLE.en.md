# Playwright MCP and the test your agent needs to see to believe

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

![Cover for the article on Playwright MCP in the Aggregator](../assets/00_capa.png)

In [article 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.en.md), we built the News Aggregator from six specifications. One describes an operation that's easy to explain. Save a story today, open the favorites list tomorrow, and find the story there. In code, that goes through a star in the HTML, a JavaScript event, an HTTP request, a write to SQLite, and a new read the next time the screen opens. Which of those steps did your agent verify when it said Favorites worked?

Imagine a patch that changes the star as soon as you click it. The screenshot looks great. In the next session, the star is back to its previous state. Maybe the server rejected the write. Maybe the button only changed the page state. Maybe the write worked and the next query used the wrong filter. A single screenshot shows the same star for three different problems. Checking only the API response can miss a story that was saved and never made it back to the screen.

Let's build a check that distinguishes those cases. Claude Code talks to a **Playwright MCP** server. The browser opens the **original Aggregator dashboard**, backed by Express and a disposable SQLite database. The scenario uses three known stories. It loads the page, searches, writes, reloads, and removes a favorite, comparing what a person sees with the API response at the relevant steps. By the end, you'll have an agent scenario, an executable verifier, and the reasoning to adapt both to your own project.

![Map of the News Aggregator dashboard showing search, the digest, and the article grid](../assets/01_dashboard_favorites.png)

> Find the search field, the digest, and the article grid on the map. The test distinguishes these regions before it checks the filter result.

## Start with a claim someone can disprove

“Open the page and see whether Favorites works” leaves open what should still be true after the page closes. It also lets the agent verify the easiest case. If there's already a favorite in the database, the agent can open the filter, see a card, and say it added a favorite. Start with the initial state and write down what should change after each action.

| Step | What we need to see in the interface | Expected server state |
| --- | --- | --- |
| Load the demo data | The grid shows the three sample articles | The favorites list contains only the control article |
| Search for `MCP no Agregador` | The target stays in the grid and the other two cards disappear | Search reads the articles and leaves the favorites list alone |
| Add the favorite | The target's star changes and “Adicionado aos favoritos” (added to favorites) appears | The list contains the target and the control |
| Filter after reloading | Search and filter settings reset. Turn on Favorites to see the target and the control | A fresh read returns the same list |
| Remove the target with the filter on | The target card disappears and the control remains | The list contains only the control again |

The control article serves a purpose. A bug could clear all favorites when a person removes a single one. A test with an empty initial list and just one article would let that bug pass. Having an article that never becomes a favorite also catches a filter that simply shows everything. Each row in the demo database tests a different condition.

Compare two reports an agent could give. “Favorites works” fits almost any situation. “After a reload, I turned the filter back on, saw MCP no Agregador and the control in the grid, and read the same two titles from `GET /favoritos`” gives you observations you can repeat.

## What happens between the request and SQLite

The Model Context Protocol gives clients a way to discover tools and ask a server to run them. Here, Claude Code sends an MCP request and Microsoft's package uses Playwright to carry out the operation. The browser reaches your HTTP server just as an ordinary browser would. Each conversation can fail independently and produce different evidence.

![The path from the verifier to the browser and the two reads of favorite state](../assets/07_fluxo_mcp.png)

> **Figure 1.** The click travels from the verifier to the browser through MCP. A separate API request helps verify that the change persisted. The grid screenshot and the `/favoritos` response answer different questions.

Why separate the transports? “Server connected” tells you the client talked to the Playwright process. Express could still be down. “Page opened” tells you the browser reached the address. The cards could still be loading or waiting on a request that failed. Record infrastructure observations separately from the product behavior.

| Boundary | What controls it | First diagnostic signal |
| --- | --- | --- |
| MCP client and server | Project configuration, `npx`, and approval in Claude Code | Status shown by `claude mcp get playwright` |
| MCP server and browser | Playwright, the Chrome binary, and an isolated context | Whether it opens the page and returns a snapshot |
| Browser and application | Port, origin, HTTP, and the page's JavaScript | Dashboard heading, request, or connection error |
| API and persisted state | Article route, service, and SQLite database | `GET /favoritos` before and after each write |

You can run this article two ways. In an interactive session, give Claude Code the scenario, review the tool it intends to use, and ask for a report for each step. The [Python verifier](../examples/verify_dashboard.py) uses the same MCP package and demo data with checks defined in code. It sends `initialize`, acknowledges completion of initialization, and sends `tools/call` for each action. You can repeat the dashboard checks when all you want is to isolate a browser integration failure. [Official Playwright MCP server](https://github.com/microsoft/playwright-mcp) · [MCP in Claude Code](https://code.claude.com/docs/en/mcp).

### What a successful MCP call tells you

The verifier has to distinguish three outcomes. The first is a JSON-RPC request error, such as an invalid method, which arrives in the `error` field. The second is a tool failure, which can arrive as `isError` in the result even when the protocol exchange works. The third is a successful Playwright operation that returns a page in an unexpected state. In that case, the scenario assertion raises an error. A client that only checks whether `result` exists misses the latter two outcomes.

When starting over `stdio`, the verifier sends `initialize` and the `notifications/initialized` notification. Each `tools/call` request then names the action and supplies its arguments, such as `browser_snapshot` scoped to `#articlesGrid`. The notification requires no response. The client uses the request identifier to wait for the matching result. When something fails, check initialization, tool execution, and the interface contract.

This setup targets the server version used in the exercise. If you update the package, check the tool names and arguments before diagnosing a failure as an Aggregator regression. An MCP client can call `tools/list` to discover what the server advertises. To see what the application returned, capture the grid or query the exercise endpoint. Those observations come from different sides of the browser.

## Read the product code before choosing an assertion

The interface has a grid at `#articlesGrid` and a digest above it. Both can display the same title. Search updates the grid and leaves digest highlights in place. A page-wide assertion can find a digest link and pass even if the card disappeared. The reverse also happens. A check that expects a title to disappear from the whole page fails when the digest still shows it, even if search is correct.

In the [Aggregator HTML](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/src/public/index.html), `carregarArtigos()` builds a URL with `limit=60` and adds `categoria`, `busca`, or `favoritos=true` based on the interface state. The digest uses another route. That contract determines what the test needs to check.

| Element or route | What it represents | How to use it in the scenario |
| --- | --- | --- |
| `#searchInput` | Text a person types to filter results | Use the browser input and wait for the grid update |
| `#articlesGrid` | Results of the current filtered query | Check for the presence and absence of titles within it |
| `#digestList` | A separate set of highlights | It can show a title that left the grid |
| `#btnToggleFavoritos` | A temporary page preference | Turn it back on after a reload |
| `GET /favoritos` | Items marked as favorites in the database | Compare the sets of titles after each write |

Timing matters. The search field waits **300 ms** after the last keystroke before applying the new filter. That delay is in the application code. The test can wait for the condition it needs, such as the control article leaving the grid. A fixed delay slows automation down on a fast machine and can still read stale state on a slow machine.

The write also spans multiple steps. `toggleFavorito` sends a `POST` or `DELETE`, reloads the grid, updates the digest, and displays a notification. The [articles route](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/src/routes/artigos.js) calls `setFavorito`, and the [favorites route](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/src/routes/favoritos.js) reads the marked items. The test follows that path. Sending the `POST` from Python first would change the state before the browser click under test.

## Choose the tool that can answer your question

If you want to know why a card appears without a title, MCP lets you inspect the page structure and explore the defect without writing a full suite up front. If the team already knows the contract and runs the same check on every PR, a direct Playwright test tends to give more controlled error messages and predictable cost. An HTTP route test is simpler still when the question concerns SQLite or the JSON contract alone.

| Question | Tool that usually answers it fastest | What it can miss |
| --- | --- | --- |
| Did the service update the right row? | An HTTP test against the response contract | Rendering and interaction in the interface |
| Did the right card leave the grid? | A browser state assertion | The cause of failure without checking requests or the API |
| How can I reproduce a defect I haven't seen before? | A Playwright MCP session with a guided investigation | Repeatability, since exploratory runs can take different paths |
| Can we verify this delivery every day? | Fixed test code and data with assertions and reporting | Behavior that appears outside simplified test states |

The article's verifier sits between the last two options. It uses the real Playwright MCP integration with a fixed sequence and criteria. That makes it practical to teach the protocol and check the demo. In a repository with dozens of scenarios, consider a test runner that manages processes, isolation, traces, and parallel execution together. [Playwright assertions](https://playwright.dev/docs/test-assertions).

## Prepare a copy you can discard and recreate

The [preparation script](../../tools/prepare_aggregator_lab.py) copies the Aggregator source, tests, and manifests into a separate directory. The demo uses Node.js 22 because the application depends on a native SQLite module. Use the same runtime to install the dependencies and start the process. The verifier uses Python 3.10 or later, npm, and Google Chrome. The interactive path also requires an installed, authenticated Claude Code client.

Use a Bash-compatible shell from the repository root. This terminal runs the application.

```bash
repo="$(pwd -P)"
lab="$(mktemp -d)"
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci

cp "$repo/0010_playwright_mcp_agregador/examples/.mcp.json" .mcp.json
export HOST=127.0.0.1 PORT=19810 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
printf 'Pasta do laboratório: %s\n' "$PWD"
npm start
```

Note the directory printed by the script. Open a second terminal in the repository root for the verifier or in the application directory for Claude Code. If you use a different port, update the browser URL, HTTP requests, and the verifier's `--url` argument together. A valid response from another Aggregator on the same machine could send the test to the wrong server.

Seeding works only in a copy created by the preparation script. It writes `data/lab.sqlite` in that directory. The database contains these articles.

- **MCP no Agregador** starts unstarred and is the scenario target.
- **Roteamento no OpenCode** starts outside Favorites and helps distinguish search results from the full list.
- **=Arquitetura, "em prática"** starts starred and must stay that way after the target is removed.

The script writes these records directly, with sample links. The automation checks the cards without opening their links. The copy has the same import and summary buttons as the original. The Favorites scenario leaves those controls untouched. Give the agent the exact lab path so the session stays with the demo data.

Before asking any client to click, read the original list from another terminal.

```bash
curl -fsS http://127.0.0.1:19810/favoritos |
  python3 -c 'import json, sys; print([item["titulo"] for item in json.load(sys.stdin)])'
```

The set should contain the control favorite alone. If the target is already listed, the first transition can't be verified. This can happen when a run stops after a write and before removal. Use a fresh copy to repeat the case under the same conditions. The verifier catches this state before interacting with the interface.

## Register the MCP server in the application directory

Copy [.mcp.json](../examples/.mcp.json) to the root of the copy. The verifier uses the same configuration. The pinned package version keeps the tool names and arguments in sync with this article.

```json
{
  "mcpServers": {
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@0.0.86", "--browser", "chrome", "--isolated", "--headless"]
    }
  }
}
```

`stdio` means the client starts the server and exchanges messages through the process's input and output streams. `--browser chrome` selects the Chrome installation on your machine. `--isolated` uses a separate profile for the exercise. `--headless` runs without a window and still loads complete pages. Follow the run through snapshots or request a screenshot of the step you're observing. The project configuration stays in the project. When you open a session, the client may ask you to trust the workspace and approve the server. Review the displayed arguments before approving. [Project configuration in Claude Code](https://code.claude.com/docs/en/mcp).

After starting the application, open another terminal in the lab directory and run these commands.

```bash
claude mcp get playwright
claude
```

If the first command shows approval is pending, approve the server in the interactive session. Listing the configuration and approving a server are separate steps. Verify that you opened Claude Code from the copy. That's where the project configuration and the exercise code are together.

Profile isolation keeps cookies and state from your personal browser out of the exercise. The browser can still reach other addresses. Keep the process in the lab environment and give it the Aggregator URL. For an application with authentication, prepare test data and accounts. Using a real account changes the scope of the session even if the test code is the same.

## From the snapshot to the right card

An accessibility snapshot represents the controls, headings, links, and text the browser exposes. It gives the model a smaller representation than the full HTML. It also differs from an image. Two buttons can look identical. The snapshot helps you check whether they have different names, and a visible label doesn't always produce the accessible name you expect.

The Aggregator button's title attribute is `Favoritar` or `Remover dos favoritos`, depending on the state. The visible content is a star. The snapshot can show that symbol as the button text. In a grid with three cards, “click the first star” is fragile. The order can change, the filter can replace the cards, and the first star can belong to the control.

The verifier identifies the card before locating its button.

```text
#articlesGrid .article-card:has(a[href="https://example.org/mcp"]) .btn-fav
```

The first part scopes the search to the grid. The middle part identifies the card by the demo article's fixed link. The final part selects the control within that card. The test stays on the dashboard. In your own product, consider an accessible action name that includes the article title or a stable component identifier. Use an existing contract to locate elements when possible so recurring tests can survive changes to styles or sibling positions. [Playwright locators](https://playwright.dev/docs/locators).

The filter renders `#articlesGrid` again. The browser may have destroyed the button from the previous snapshot and created a new one. If a reference is stale, get a new snapshot and find the card again. Reusing one reference across every step depends on the page implementation staying the same. The article identity belongs to the scenario. The reference number belongs to a particular observation.

![Expected grid after searching for the title MCP no Agregador](../assets/02_busca_grade.png)

> **Figure 2.** Search finds the target in the grid. The digest above it has a separate scope and can still show the other stories.

## The scenario the agent receives

First verify that you have the right application. Then record the evidence in order. The [scenario](../examples/scenario.en.md) separates those tasks and works as a prompt to paste into Claude Code once the integration is approved. The original prompt below is in Brazilian Portuguese. It gives the agent the same scope of observation as the verifier.

```text
Use o Playwright MCP para verificar o Agregador em http://127.0.0.1:19810/.
Trabalhe apenas na página local e nos artigos de demonstração.

1. Confirme o título e localize a grade de cartões, separada do digest.
2. Na busca, digite MCP no Agregador. Espere o estado da grade e registre
   o título encontrado e o título de controle que saiu da grade.
3. Favorite o cartão certo. Registre o aviso que o navegador mostrou.
4. Ligue Apenas Favoritos. Recarregue a página, ligue o filtro novamente
   e registre os dois favoritos presentes na grade.
5. Remova somente MCP no Agregador enquanto o filtro está ativo.
   Confirme que o cartão alvo saiu e o favorito de controle ficou.
6. Entregue uma tabela com passo, observação e evidência. Se houver falha,
   registre o estado e pare para diagnóstico.

Deixe o código e as fontes externas fora da execução.
```

The distinction between two reports is worth catching during review. “I clicked the button and took a snapshot” describes an action. “The new snapshot shows the target and the control in the grid, and the third article is absent from it” describes an outcome. If the model reports only the action, ask what it observed and which region supports the claim.

![Target card marked as a favorite while the search is still active](../assets/03_favorito_adicionado.png)

> **Figure 3.** With the search value still present, the filter shows only the target favorite. The API returns two favorites because the control remains saved outside the search results.

### Which favorites state changes on reload

The browser keeps the temporary preference in the page's JavaScript during a session. The `apenasFavoritos` variable starts as `false`. Reloading turns the filter off. The SQLite row stays marked. There are two observations to make after reloading. First, check that the full grid returns. Then turn the filter on again and confirm the favorites set with a new query.

| Event | Search text | Favorites filter | Persisted favorite rows |
| --- | --- | --- | --- |
| Just after starring | Target | Off until the scenario toggles it | Target and control |
| After turning the filter on with the search still active | Target | On | Target and control, with only the target in the grid |
| After reloading | Empty | Off | Target and control |
| After turning the filter on again | Empty | On | Target and control, now both visible |
| After removing the target | Empty | On | Control |

![Full grid after a reload, with empty search and the favorites filter off](../assets/04_pagina_recarregada.png)

> **Figure 4.** Reloading restores the full grid. The favorite icons reflect persisted data, and the search field and filter reset to their initial state.

![Grid with the target and the control after a reload and reactivation of the filter](../assets/05_apos_recarregar.png)

> **Figure 5.** With “Apenas Favoritos” (favorites only) on again, both starred articles appear. The digest can continue to highlight “Roteamento no OpenCode.”

![Grid after removing the target while preserving the control favorite](../assets/06_remocao_preserva_controle.png)

> **Figure 6.** Removing the target restores the filtered grid to its initial set. The control title with a comma and quotation marks remains visible. The API lists only that item again.

This difference also affects the specification. If the product needs to preserve the filter preference in the URL or browser storage, write a separate requirement. The scenario above describes what this version of the Aggregator does. Treating preference persistence as a side effect of the test would conflate two behaviors.

## Show-Me-The-Code

### Option 1 with an interactive session

1. Start the disposable Aggregator using the [module guide](../README.en.md) and check the initial list with `curl`.
2. Open Claude Code from the copy and approve the project's Playwright MCP server after reviewing the command.
3. Paste the scenario. Ask the model to keep the latest grid snapshot for each observed change and identify the control titles.
4. Read `GET /favoritos` after adding the favorite and after removing it. The diagnostic step ends when the interface and API agree on that stage of the run.

If you're reproducing a defect, stop at the first difference between expected and observed state. The screen at that moment is evidence. Clicking repeatedly may temporarily fix the behavior and erase the sequence that explained the error.

### Option 2 with the same MCP server and fixed assertions

With the application running from the copy, execute this command from the repository root.

```bash
python3 0010_playwright_mcp_agregador/examples/verify_dashboard.py
```

The sequence prints these lines.

```text
Search narrowed the article grid.
Favoriting updated the UI and the server list.
Favorite persisted after a new page load.
Removal preserved the control favorite.
```

These are the verifier's English messages. The application uses Brazilian Portuguese. The script prints each of the four independent checkpoints after its assertions pass. The second line, for example, requires both the notification in the browser and the set returned over HTTP. The third requires opening the page again. The set held in memory in the first tab is insufficient evidence.

This excerpt implements the wait for the grid. It checks the titles within the grid, so a count or a missing title elsewhere on the page cannot satisfy it.

```python
def wait_for_grid(mcp, *, present, absent=()):
    deadline = monotonic() + 10
    while monotonic() < deadline:
        snapshot = mcp.tool("browser_snapshot", target=GRID)
        if all(title in snapshot for title in present) and all(title not in snapshot for title in absent):
            return
        sleep(0.1)
    raise AssertionError(snapshot)
```

The verifier checks the state every 100 ms. That interval is a polling cadence. The deadline bounds attempts to retrieve a snapshot. If the MCP server call itself hangs, the transport needs a separate limit. In CI, pair the assertion deadline with a process or job timeout so an infrastructure failure can end the run too.

The initial HTTP assertion expects exactly one control favorite. The final assertion expects the same result. You can repeat the test after a complete successful run. If it stops between adding and removing the favorite, create a fresh database. The seed script preserves the favorite state of existing records, so running it against the same file won't reset an interrupted run.

### Intentionally break the precondition

A useful test fails when the starting state changes. In the copied application, mark “MCP no Agregador” as a favorite first. Now run the complete verifier. It should stop on the initial `GET /favoritos` check because it found two favorites while expecting one. Remove the target through the interface or prepare a fresh copy before trying again.

This exercise prevents a reused database from producing a false success. It also explains why the control article is there and why the verifier explicitly defaults to loopback. Use `--url http://127.0.0.1:PORTA` to target another disposable instance on your machine. Point the verifier at a lab because this scenario changes the list of favorites.

## Locate the failure at the layer that still responds

A reproducible scenario is especially valuable when it fails. With an unknown starting state, every failure can look like a network problem. A stable database and scenario let you investigate the layer closest to what you observed.

| Symptom | Immediate check | What the check distinguishes |
| --- | --- | --- |
| MCP doesn't appear in the session | Review the current directory, run `claude mcp get playwright`, and check approval | Integration configuration or an unavailable page |
| The browser reports a connection error | Run `curl -i http://127.0.0.1:19810/` outside the session | A stopped server, different port, or wrong origin |
| The page opens, but the grid never shows the three titles | Read `/artigos` and compare the SQLite path used to seed and serve the data | An empty database, an active filter, or a read error |
| Search appears to fail because the control title is still at the top | Compare the digest with `#articlesGrid` | An assertion scoped to the wrong region or a broken filter |
| The target star changes, but the article disappears after reload | Compare `GET /favoritos` with the grid after turning the filter back on | A write failure or an interface failure |
| The removed item and the control are both gone | Compare the IDs in the removal request and the complete list the server returned | An operation that removed too much or a filtering problem |
| The verifier stops at the initial favorites read | Prepare a fresh demo database | Whether a previous run changed the initial state |

If HTTP returns an error but the card still changes, investigate response handling before adjusting the wait. If HTTP reports success and the next read shows the correct row, look at the JavaScript and the filter. Use a message that describes the observed state to decide what to test next. “Test failed, try again” only gives you another chance to miss the defect.

## Turn your findings into a check the team can repeat

An exploratory scenario can decide which button to find and which state is worth capturing. That flexibility is valuable while you're learning about a defect. Once the team agrees on the criteria, encode the checkpoints that prove the contract. In Playwright Test, for example, `expect(locator).toBeVisible()` checks repeatedly until the expected state appears or the test reaches its deadline. The same mechanism can confirm a card is absent from the grid. Use the product's locators and capture the relevant state before the click.

When moving this test to continuous integration, preserve the lab architecture.

1. Start the exact version of the Aggregator you're evaluating.
2. Give each run its own database and port. Use a name that identifies the process behind the response.
3. Check readiness before opening the browser. A response at the root and the expected titles in the database are separate checks.
4. Link the trace to the failed scenario if your runner collects it. Keep the test data and transfer only the artifacts needed for diagnosis.
5. Shut down the browser and the application process afterward. Parallel tests need their own favorites lists to observe independent states.

The contract here covers search, adding a favorite, reloading, removal, and preservation of the control favorite. Multiple accounts, concurrent actions, other browsers, and the control's accessibility need their own cases. For example, a two-user test must establish that data stays separate and use the application's test authentication. Taking the same screenshot twice can't establish that separation.

## Where this fits in the Pathbit series

In [0006](../../0006_openspec_claude_code/article/ARTICLE.en.md), an OpenSpec change records the decision and criteria. In [0007](../../0007_skills_claude_code/article/ARTICLE.en.md), a Skill guides the agent to the right files and questions. In [0008](../../0008_claude_code_worktrees/article/ARTICLE.en.md), code from two tasks can come together in an integrated tree while their runs stay separate. [0009](../../0009_opencode_9router_ollama/article/ARTICLE.en.md) helps identify the model that answered the session. This article takes that sequence to the person using the product. The evidence comes from the behavior the application actually served.

When someone says Favorites is done, ask for the sequence that proves it. A control card, a fresh query, and a known final state give someone else enough evidence to review the run without opening the first agent's terminal. That's when the test becomes something the whole team can use.

## References

- [Playwright MCP and the official server options](https://github.com/microsoft/playwright-mcp)
- [MCP server configuration in Claude Code](https://code.claude.com/docs/en/mcp)
- [Playwright locators and scope](https://playwright.dev/docs/locators)
- [Playwright assertions and automatic retries](https://playwright.dev/docs/test-assertions)
- [Scenario, configuration, and verifier for this lab](../examples/README.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
