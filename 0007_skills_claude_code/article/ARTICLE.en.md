# Use a Claude Code project Skill to investigate the News Aggregator before editing

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

![Cover of the article about project Skills](../assets/00_capa.png)

In [article 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.en.md), the News Aggregator grows through several specification cycles. In [article 0006](../../0006_openspec_claude_code/article/ARTICLE.en.md), a change goes through a proposal, a delta, and an HTTP check. That practice helps us version a decision. **How can two people begin different investigations with the same discipline when reading the code?**

Today the task is to show how many articles appear after filtering by category. Tomorrow someone will ask for a notification after favoriting an article. The first request needs to define what “how many” measures. The second may describe a confirmation the application already displays. If the agent starts both by editing the HTML, the first change may give the number the wrong meaning and the second may duplicate an existing notification.

We'll version that investigation procedure as a **Claude Code project Skill**. It takes a focused request, directs the agent to the relevant files, and uses a proposal format the team can review. The lab demonstrates the contracts using the actual News Aggregator files. The person running a model session evaluates its output, which depends on the context and the responses in that session.

---

## The cost shows up when the project has several plausible starting points

Someone new to a repository usually searches for the first file that mentions the request. In the News Aggregator, “favorites” appears in update routes, search filters, statistics, and card rendering. Each occurrence supports a different conclusion. The persistence route explains what happened on the server. The notification text lives in the browser. The filter determines what the grid shows. A reference map narrows the search without turning a list of paths into a product contract.

| Request | Where to start | What to check before concluding |
| --- | --- | --- |
| Show the number of results in a category | `GET /artigos` and the function that renders the grid | Find out whether the API returns just one page or also the total |
| Notify the reader after favoriting | Dashboard favorites handler | Find when the success message appears and whether there is an error notification |
| Change how articles appear in the list | Service that applies search and filters | Check the effective selection and which consumers use the same service |
| Preserve current behavior during the change | News Aggregator tests and the current contract | Identify existing coverage and which cases still need to be added |

The Skill helps surface the product question at the right time. JavaScript can display `artigos.length` as “total results” and still report a false number. If the label says “shown on this page,” the same calculation matches a different contract. The proposal needs to record the distinction before anyone asks for code.

## Where each kind of context belongs

![Durable project context, a Skill, and the specification for one change](../assets/01_contexto_skill.png)

> **Figure 1.** Persistent context describes conventions. A Skill introduces a procedure on demand, and the proposal for each change records the decisions approved for that change.

In the [SDD article](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.en.md), `CLAUDE.md` provides general guidance for the session. A rule like “run the application tests with the project's Node version” can help with any task. Putting a full procedure for investigating every feature in the same file creates a recurring cost. On each new topic, the agent loads material that only applies to a few cases.

| Type of information | Where it lives | Example |
| --- | --- | --- |
| Project-wide convention | `CLAUDE.md` | Node.js 22 and preservation of existing routes |
| Procedure someone chooses to start | `.claude/skills/planejar-mudanca/SKILL.md` | Read the route, service, and test before proposing a change |
| Reference consulted during the procedure | `references/aggregator-map.md` | Paths for reading articles, managing favorites, and rendering the dashboard |
| Format that makes the response reviewable | `templates/proposal.md` | Current behavior, boundaries, examples, and an open question |
| Approved decision for a feature | The change or its spec | Count the articles actually rendered |

The commands in 0005 showed how to replace a long prompt with a short invocation. This Skill adds a unit of maintenance. The main file, its references, and the template can be updated together. If a route moves, update the Skill map in the same change. If behavior changes, update the capability specification. That distinction makes it clear which review covers each decision.

### Compare the ways to run the same investigation

| Approach | When it helps | What needs reviewing |
| --- | --- | --- |
| Direct chat prompt | A one-off investigation with a clear scope | The next person has to repeat or rediscover the same steps |
| `CLAUDE.md` with short conventions | Recurring decisions that apply across the project | Each rule should still help with tasks unrelated to this feature |
| Manually invoked Skill with supporting files | The team repeats the same procedure on different topics | The map should keep pointing to current code |
| Change specification | An approved rule needs to govern implementation and testing | The result should be verifiable without rereading the chat |

These resources work together. A session starts with the project conventions, invokes the Skill when the task requires discovery, and records the proposal in the change after resolving ambiguities. Executable checks of product behavior remain a separate step.

---

## Build a Skill you can review in a diff

The [versioned Skill](../examples/.claude/skills/planejar-mudanca/SKILL.md) lives in a directory the team can review and copy. Three small files cover the procedure, its reference, and its proposal template.

```text
.claude/skills/planejar-mudanca/
├── SKILL.md
├── references/
│   └── aggregator-map.md
└── templates/
    └── proposal.md
```

The front matter defines the invocation name. `description` explains its purpose, and `argument-hint` suggests an argument in the interface. `disable-model-invocation: true` reserves invocation for a person. In the body, `$ARGUMENTS` passes the request to the procedure. Check the rules for your installed version before adopting the same front matter. [Skills documentation](https://code.claude.com/docs/en/skills).

The first instruction opens the [News Aggregator map](../examples/.claude/skills/planejar-mudanca/references/aggregator-map.md) and identifies which aspects of the request appear in the route, service, and tests. The [proposal template](../examples/.claude/skills/planejar-mudanca/templates/proposal.md) asks for a response that separates observed facts from the agent's suggested option. The agent can cite another file when it supports the interpretation. The map provides a starting point, and reading the code confirms whether it is current. The shared Skill files are in English.

### Invocation and permissions govern different things

Invoking a Skill manually gives you control over when the procedure starts. The session mode still determines which tool actions are allowed. “Work read-only” in the Skill guides execution. Confirm the mode in the interface and keep the normal authorization prompts. In this exercise, start Claude Code with `--permission-mode plan`. Use a disposable copy, check `git status` at the start, and check the same tree when the session ends. [Claude Code permission modes](https://code.claude.com/docs/en/permission-modes).

---

## Case 1. A category count seems simple until someone says “total”

Open the [first request](../examples/prompts.en.md). The dashboard should show how many articles appear after the reader filters by category. “Appear” suggests counting what the grid displays. Before approving that interpretation, ask the agent to show the request the page makes.

Find `carregarArtigos` in `src/public/index.html`. It builds the query with `URLSearchParams`, sets the limit sent by the grid, and applies category, source, search, and favorites based on the page state. In `src/routes/artigos.js`, the route reads those parameters, validates pagination, and returns an array. The response has no field for the total matching records in storage. Read the route and rendering code before deriving a global count from a page.

| Count to request | Observation that verifies it | Consequence |
| --- | --- | --- |
| Articles rendered on this page | Length of the array used for rendering | The interface can calculate it without a new route |
| Matches across the full collection | A separate total that respects the same filters | May require a contract change or a count query |
| Total in the database | Statistic with a different scope | May be useful on its own card and answers a different question |

A good session result includes **a question for confirmation** when the product has yet to choose among these options. After that decision, replace “the counter is correct” with acceptance examples someone else can check.

| Given | When | Observable result |
| --- | --- | --- |
| The API returns three records for the current selection | The grid finishes rendering the category | The displayed count shows 3 |
| The category query returns no records | The empty state appears | The count shows 0 |
| The reader changes the filter and the new response is smaller | The latest render finishes | The count reflects the current selection |

In production, two requests in quick succession may complete out of order. That is another scope decision. The counter should follow **the results actually rendered**, and the dashboard update flow is where to look for protection against stale responses. If the request only covers the label and count, record the concurrent case as a review question before changing multiple routes.

## You can verify what the counter means today

The lab exercised the News Aggregator route with five sample articles. Four belong to Engenharia (Engineering). Three of those titles contain Node. Two search matches come from Fonte A (Source A), and the newest comes from Fonte B (Source B). The first query sent the search filter with a limit of 2. We then ran the search with a limit large enough for the sample, queried the category without the search, and finally added a source filter to the search.

| HTTP query | Items returned | Contract it illustrates |
| --- | --- | --- |
| `categoria=Engenharia&busca=Node&limit=2` | 2 | Number on the page displayed for this search |
| `categoria=Engenharia&busca=Node&limit=50` | 3 | All matches in this known sample |
| `categoria=Engenharia&limit=50` | 4 | All category articles in this sample |
| `categoria=Engenharia&busca=Node&fonte=Fonte%20A&limit=50` | 2 | Matches by category, search, and source |

![HTTP requests that produce different counts for the same category](../assets/03_contagens_terminal.png)

> **Figure 2.** The terminal shows each response's array length and titles. A high limit is enough for this five-article dataset. With a larger collection, a paginated response still measures that page.

Repeat the queries with the sample dataset and the repository's verifier. The walkthrough prepares a disposable copy, seeds the same five articles, and checks the four numbers against the API. [Step-by-step counting exercise](../examples/README.en.md#reproduce-the-four-counts).

During review, ask the agent to tie the counter specification to one of these queries and explain how a filter change updates the number. A page count can live in the rendering cycle. A full count could use a dedicated count operation or a response with items and metadata. The latter changes the interface that clients may already consume. A consumer using `for (const artigo of dados)` would need to change if the server started returning an object. Include that effect and a compatibility test in the proposal.

## Case 2. The request describes existing behavior

The [second request](../examples/prompts.en.md) asks for a notification after adding or removing a favorite. The favorites route can show what is persisted. The browser handler is where to verify the notification. It contains the success messages for both actions. Check the error branch too, because seeing a message in the source does not establish when it is displayed.

![CLI, Skill directory, and source lines supporting both scenarios](../assets/02_arvore_e_codigo_terminal.png)

> **Figure 3.** The CLI reports its version, the terminal lists the three Skill files, and the search points to the lines that support the investigation. The figure guides you through the local code without reproducing a model response.

A useful response explains when the messages already appear and asks what visual or wording change is needed. If the user wants a confirmation to remain accessible after disappearing, discuss its duration and where it can be found. Calling the same notification twice would leave those questions open. If the existing message meets the request, the investigation can end with evidence and no patch.

---

## Show-Me-The-Code in a reviewable copy

The [module guide](../README.en.md) groups the setup in one block. From the repository root, make a copy, install the Skill in it, and record a clean baseline. Use a suitable Git work identity in the lab.

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
mkdir -p .claude/skills
cp -R "$repo/0007_skills_claude_code/examples/.claude/skills/planejar-mudanca" .claude/skills/
git init -b main
git add .
git commit -m 'Registrar base do Agregador e Skill de planejamento'
git status --short
claude --permission-mode plan
```

In an authenticated session, run one request at a time. After the first result, check the cited paths and compare the requirements to what the route returns. Exit or start a new conversation for the second request. This lets you see whether the Skill provides enough context without relying on the first session's conclusion.

Check the proposal against these points.

1. **Current behavior.** The response lists at least one existing source and explains what it found there.
2. **Requested change.** The response identifies what the user will observe and what the application already does.
3. **Implementation boundary.** The response explains whether the screen alone can address the request or whether the API needs to change.
4. **Acceptance cases.** Examples identify the input, action, and result, including the empty case where applicable.
5. **Open question.** The response asks for the decision that would affect the design before choosing a direction.
6. **Project state.** Planning ends with a clean tree. Compare `git status --short` in the same copy.

A fair comparison keeps the question, files, and evaluation criteria fixed between sessions. One good response is insufficient to measure productivity. A proposal that someone else can verify using the same references is reusable evidence. After review, carry it into the [OpenSpec change](../../0006_openspec_claude_code/article/ARTICLE.en.md).

### Diagnose why the Skill falls short

| Symptom | Quick check | Interpretation |
| --- | --- | --- |
| The invocation does not appear | Check the root, directory name, front matter, and session policy | The file may be outside the open project |
| The invocation appears, but the cited files are unavailable | Open the supporting links in the repository | A reference may be outdated or point to the wrong path |
| The response invents a `total` field | Inspect the route and the response test | Reading the code did not confirm the assumption |
| The proposal duplicates notifications | Ask for the browser code that already shows the notification | The request needs investigation before implementation |
| The proposal edits files during planning | Check the mode and the status of the copy | The session was doing more than the expected planning step |

The Skill is ready for the team when someone else can use it on the same kind of request, understand the sources behind the conclusion, and review the next step. In [article 0008](../../0008_claude_code_worktrees/article/ARTICLE.en.md), we'll make two changes with boundaries clear enough to work in separate checkouts.

## Technical references

- [Claude Code project Skills](https://code.claude.com/docs/en/skills).
- [Claude Code permission modes](https://code.claude.com/docs/en/permission-modes).
- [Using worktrees in Claude Code](https://code.claude.com/docs/en/worktrees).

[Figures and exercise walkthrough](../assets/figuras.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
