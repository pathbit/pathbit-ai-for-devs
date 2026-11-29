# From the favorites contract to CSV export with OpenSpec and Claude Code

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

![Cover of the article about OpenSpec in the News Aggregator](../assets/00_capa.png)

[Article 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.en.md) ends with a working News Aggregator. Six specification cycles left behind routes, architectural decisions, and verifiable criteria. The project now raises a new question. How do you add a feature without asking the agent to rediscover the product in every conversation?

Suppose someone asks, **“I want to export my favorites.”** A short request leaves the format, order, maximum size, empty-list behavior, and difference between exporting and syncing open. If the team approves the sentence and jumps into code, it could mark two opposing implementations as done. One adds a download route. The other replaces a JSON response that an extension already uses.

We'll treat the change as the seventh increment in that case study. The request becomes a reviewable proposal. The proposal becomes a specification delta. The delta is checked against the application's Express and SQLite code. Finally, the behavior we exercised enters the current specification. **OpenSpec and Claude Code** support the authoring workflow. You can reproduce the experiment with the reference implementation without relying on a model response.

---

## Start with the code already serving readers

“Favorites” can mean three different things. The application gives each behavior its own interface.

| News Aggregator behavior | Interface | Role in this increment |
| --- | --- | --- |
| Add or remove an article from favorites | `POST /artigos/:id/favoritar` and `DELETE /artigos/:id/favoritar` | Continue to change favorite status |
| Retrieve the set of favorites | `GET /favoritos` | Continues to return JSON |
| Export the set to open in a spreadsheet | `GET /favoritos/export.csv` | The only added interface |

Open the [favorites route from article 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/src/routes/favoritos.js). It calls `listarArtigos({ apenasFavoritos: true, limit: 100 })` and returns the results as JSON. Read the [service query](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/src/services/feedService.js) as well. It handles selection and ordering. A separate query for export would introduce another place that can decide what “my list” means. Reusing the query keeps one product decision behind both representations.

The proposal defines **which experience the product should add**. In this chapter, the answer is a snapshot of the bounded list the reader can already retrieve. If the request changes to “export my entire history,” the limit becomes a central decision. The review needs to cover maximum size, how to read the data, memory use, and what happens if the list changes during the download. Adding an export queue now would increase review work without addressing a current requirement.

### Put the request through a decision table

| Review question | Choice for this increment | Lab evidence |
| --- | --- | --- |
| Is the file a new representation of the collection? | Yes. JSON stays available at the current route | Request the original route before and after calling the CSV route |
| Which columns will a reader import? | `titulo,link,fonte`, in that order | First line and values returned by a CSV reader |
| Which rows belong? | The same favorites, in query order and within the 100-item limit | The favorite is included. The non-favorite is absent |
| What does an empty list mean? | A download with a header and no data rows | The verifier removes the favorite, repeats the request, and restores it |
| How does the reader download the file? | `200`, UTF-8 `text/csv`, and an attachment header naming `favoritos.csv` | Headers received by the HTTP client |
| What if a title contains a comma, quote marks, or a formula prefix? | Quote the field, double internal quote marks, and prefix values caught by the lab's protection with an apostrophe | Compare the original JSON title with the decoded CSV title |

The table makes the proposal reviewable before opening a code editor. The title rule follows from where the data comes from. The News Aggregator reads content produced outside the application. A title such as `=Arquitetura, "em prática"` belongs in the list like any other. Quoting the field protects the structure of the CSV. A spreadsheet can still interpret the value inside it as a formula. The serializer makes two transformations in order. It prepares the value as text for the cases in the contract, then applies CSV escaping. The stored title and JSON keep the original value.

Some importers perform additional conversions when reading CSV. The apostrophe is an explicit choice in this lab and needs testing with whichever importer the team supports. The verifier uses a CSV reader and confirms the received value. It does not open a spreadsheet or assume that every editor behaves the same way.

---

## How OpenSpec fits an existing project

![Relationship between the baseline, change, verification, and archive](../assets/01_fluxo_specs.png)

> **Figure 1.** The current specification describes the existing application. The change adds a rule, the test confirms the HTTP contract, and archiving records the new current specification.

Consider a common approach. Open `specs/favorites/spec.md`, add the new requirement, and start implementing it. Someone reading that folder already sees the export as if it existed. If the proposal is abandoned, the description promises behavior the software never delivered. If two teams are changing the same capability, the review starts with a conflict in a file that should describe what has already shipped.

OpenSpec gives the work in progress its own location. The current spec lives in `openspec/specs`. The named change package lives in `openspec/changes` so you can find it in Git. Its specification records the differences relevant to that change. After acceptance, archiving applies the delta to the current rule and keeps the change artifacts in the project history.

```text
openspec/
├── specs/
│   └── favorites/
│       └── spec.md
└── changes/
    └── export-favorites-csv/
        ├── proposal.md
        ├── design.md
        ├── tasks.md
        └── specs/
            └── favorites/
                └── spec.md
```

The two files named `spec.md` have different jobs. The first says that `GET /favoritos` returns the list as JSON. The second uses `ADDED Requirements` to add a download to the same `favorites` capability. Open the [current spec](../examples/openspec/specs/favorites/spec.md) and [change delta](../examples/openspec/changes/export-favorites-csv/specs/favorites/spec.md) side by side. The delta alone omits the reference list's limit and order. The baseline alone does not say exactly what will ship now. Both examples are shared lab inputs.

### Choose the type of delta based on what changes for consumers

- **Added requirement.** A new download that coexists with JSON adds a requirement to the same capability.
- **Modified requirement.** Changing what `GET /favoritos` returns changes a contract a consumer uses today. Identify the current rule, describe the new behavior, and discuss compatibility.
- **Removed requirement.** Eliminating the last interface a client uses calls for a transition plan, identified consumers, and evidence that removal is viable.

Here we chose to **add** a requirement. If the agent renames `GET /favoritos` to `GET /favoritos.json`, it has changed the kind of problem. Reviewing the delta catches that before debating JavaScript style.

### What to review in each file

| Artifact | Review question | Where the News Aggregator shows the details |
| --- | --- | --- |
| [Proposal](../examples/openspec/changes/export-favorites-csv/proposal.md) | Does the team agree on the benefit and scope? | Export the current list to a spreadsheet |
| [Design](../examples/openspec/changes/export-favorites-csv/design.md) | Does the design reuse the existing architecture? | Shared query, serialization at the HTTP boundary, and no new schema |
| [Delta](../examples/openspec/changes/export-favorites-csv/specs/favorites/spec.md) | Could a reader determine whether it passed? | Attachment, row selection, header, and field handling |
| [Tasks](../examples/openspec/changes/export-favorites-csv/tasks.md) | Can we implement and verify the change in reviewable steps? | Output contract, route change, and HTTP checks |

The proposal records the product reasons. The design records alternatives. The spec records verifiable behavior. A checked task marks progress in the review. The run provides the evidence behind the checkmark. Keeping these artifacts separate helps prevent an important decision from getting buried in a chat.

---

## Prepare the change in a copy of the application

The [module guide](../README.en.md) keeps the full sequence ready to reproduce. Use Node.js 22.20 or later in the 22 release line, Python 3.10+, and Git. The application loads native SQLite, so choose the Node version before installing dependencies in the copy. Claude Code needs an authenticated session if you choose the agent workflow. The HTTP verifier and reference solution run without that session.

### Step 1. Record the starting state

From the repository root, run the following block.

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
npm test
```

The preparation script copies the News Aggregator's source, manifests, and tests to a disposable directory. The exercise database is created outside the original checkout. That keeps the series history, the tree you will change, and the data the server writes separate.

### Step 2. Install the integration in the project

The lab uses **OpenSpec 2.2.0**. The scope option installs the configuration in the current project copy.

```bash
export OPENSPEC_TELEMETRY=0
npx -y @fission-ai/openspec@2.2.0 init --tools claude --scope project .
cp -R "$repo/0006_openspec_claude_code/examples/openspec/." openspec/
npx -y @fission-ai/openspec@2.2.0 validate export-favorites-csv --strict
npx -y @fission-ai/openspec@2.2.0 status --change export-favorites-csv
```

![OpenSpec installed in the project and validating the change](../assets/02_artefatos_terminal.png)

> **Figure 2.** The terminal confirms the change structure. The server has yet to handle a download.

The `status` command tracks preparation of the artifacts. Open the directory alongside it and check what `validate` read. Structural validation can pass while the route is absent, the serializer is wrong, or the server is stopped. Each tool answers its own question. First, does the change use a format OpenSpec understands? Second, does the application deliver it?

### Step 3. Ask for a proposal based on the existing spec

To write a new proposal instead of copying the prepared change, repeat setup in **another copy**, install the integration, and keep the current spec file. Open Claude Code in the root of that copy and use the proposal command shown during installation. The reference prompt below is in Portuguese.

```text
/openspec-propose export-favorites-csv

Use a rota de favoritos e a consulta de artigos como ponto de partida.
Acrescente um download HTTP UTF-8 com título, link e fonte.
Preserve o contrato JSON, o limite e a ordem da lista existente.
Inclua os casos de lista vazia, vírgulas, aspas e campos que parecem
fórmulas de planilha. Deixe o dashboard fora desta alteração.
```

Compare the output with the versioned lab artifacts. If the plan adds a button, a schedule, or a table, ask which requirement calls for it. If the plan says “it will be compatible” without naming `GET /favoritos`, ask which consumer can keep using its interface. Comparing the two proposals exposes decisions the agent made without asking.

After review, `/openspec-apply-change export-favorites-csv` starts implementation in the integrated workflow. Invocation names can vary with the installed tool and profile. Use the output from the pinned version and check the change state before substituting a command. [CLI documentation](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md) · [OPSX workflow](https://github.com/Fission-AI/OpenSpec/blob/main/docs/opsx.md).

---

## The patch keeps the transformation at the HTTP boundary

In the reference solution, the route retrieves objects through the same service. The download headers belong to the CSV response. The service that fetches articles keeps returning objects, so other consumers can use them for any format.

The [serializer](../examples/reference/favoritesCsv.js) begins with a fixed list of columns. It projects each object in that order, so a change in JavaScript property insertion order cannot change the external contract. It applies quoting in one place. Each cell gets outer quotes and internal quotes are doubled. The output uses CRLF between records and retains the header when there are no favorites.

When reviewing the [reference route](../examples/reference/favoritos.js), follow the data through each step.

1. `listarArtigos` selects favorites and applies the existing limit.
2. The download route sets the media type and attachment headers.
3. `serializeFavorites` converts the objects to CSV.
4. The original JSON route prepares its own response using the same query.

Review both outputs. A valid CSV can coexist with broken JSON if a helper adds apostrophes to the original objects. Formula handling belongs to the exported value. The compatibility test catches this by comparing the title returned by the JSON route.

### Run the reference solution

If you implemented the change with the agent, keep your patch and start at the environment variables in the next block. To reproduce the exact reference code, also run both copy commands.

```bash
cp "$repo/0006_openspec_claude_code/examples/reference/favoritesCsv.js" src/services/
cp "$repo/0006_openspec_claude_code/examples/reference/favoritos.js" src/routes/
export HOST=127.0.0.1 PORT=19806 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
npm start
```

The sample data is enough to distinguish a correctly filtered export from one that includes every article. One favorite contains punctuation and a formula prefix. Other articles are unmarked, and the verifier can remove and restore the favorite flag. Because the database is disposable, the verifier can change that state to observe the empty case. Use the exercise database for this step.

---

## Show-Me-The-Code over HTTP and in Git

In a second terminal at the repository root, run the following commands.

```bash
curl -fsS -i http://127.0.0.1:19806/favoritos/export.csv
python3 0006_openspec_claude_code/examples/verify_export.py
```

![Favorites download response and verifier output](../assets/03_http_terminal.png)

> **Figure 3.** The client receives an attachment header and CSV content. The verifier reads the response, compares JSON, and tests the empty list using the temporary database.

Headers alone are insufficient evidence. A server can return `200` with the correct filename and still export every article. The [verifier](../examples/verify_export.py) uses Python's standard CSV reader. It compares cells after decoding quotes because a comma can be part of a value. It also compares the title returned by JSON to distinguish a representation change from a change to stored data.

Then run `npm test` inside the copy. The suite protects the original behaviors and complements the verifier for this increment. Mark only checked work in `tasks.md` and review the result in Git before archiving.

```bash
npx -y @fission-ai/openspec@2.2.0 archive export-favorites-csv
npx -y @fission-ai/openspec@2.2.0 validate favorites --strict
```

![OpenSpec incorporating the new requirement and keeping the listing requirement](../assets/04_arquivamento_terminal.png)

> **Figure 4.** After archiving, the Favorites spec includes both the JSON list and the download. The archived change retains the reasons and steps that produced this state.

Open `openspec/specs/favorites/spec.md` and check both requirements. If the description differs from what you saw in the terminal, resolve that discrepancy. The archive makes the next change start from the description the team just verified. Review the contract before relying on that description.

---

## Acceptance must protect the behavior already in use

When a change adds a representation, compare the CSV with the original favorites list first. Then isolate the representation rule with a title that would break a naive serializer. Finally, check the old behavior separately. This helps catch an implementation that correctly changes the file while accidentally changing JSON.

| Comparison | What to inspect | What a false positive would miss |
| --- | --- | --- |
| List and CSV | Set of favorites and header | A valid CSV that includes non-favorites |
| Original value and exported cell | CSV parser and in-memory value | Incorrectly doubled quotes or missing text |
| Populated CSV and empty CSV | Column structure and record count | A route that returns `204` and leaves the spreadsheet without a header |
| Original JSON and spreadsheet value | The `/favoritos` request | An apostrophe that remains in the displayed title |
| Current spec and patch | Diff after archiving | A description unrelated to the accepted behavior |

The verifier uses a disposable copy. First it reads CSV and JSON and compares their fields. Then it removes the favorite flag, requests the download again, and restores the flag. The `finally` block handles restoration even if the empty CSV check fails. A database shared with other writers would need dedicated data and stronger isolation. Here the disposable copy and seed make it clear which state the exercise can change.

The limit appears in the spec and in the shared service call. The first HTTP run uses one favorite to keep the sample readable. To test the limit, we prepared another copy with 105 favorites and one newer article that was unmarked. JSON and CSV both returned 100 records in the same link order. The first was the newest favorite, and the final item's sample ID was 6. The unmarked article was excluded, and a newline in the first title remained inside its CSV cell.

![Comparison of 100 records and the newline in the title](../assets/05_limite_e_ordem_terminal.png)

> **Figure 5.** The volume check compares the full sequence of links. A check that only counted rows would miss a different order or rows drawn from the wrong collection.

The [limit and order exercise](../examples/README.en.md#repeat-the-limit-and-order-check) shows the seed and comparison. Use a stable key when comparing sets. Titles can repeat, and a representation can change how a field appears. The link compares the identity of each item. Reading the title separately confirms that the newline was preserved.

### What should become a follow-up change

A spreadsheet may need more fields or a different order. An export button can be added to the dashboard in an increment with its own success and error states. A complete export can become another contract with a different limit. Separate these requests so the current artifact has one reason to change. That also lets you choose the best check for each change. HTTP for the attachment, a browser for the interaction, and a volume scenario for a larger export all observe different behavior.

## If results differ, find the failing layer

| Symptom | First question | How to isolate it |
| --- | --- | --- |
| The agent invocation does not appear | Did the session open in the initialized lab? | Compare the current directory with the one where you ran `init --scope project` |
| `validate` rejects the change | Does the delta name the requirement and include the expected scenarios? | Open the change directory and compare it with the [example](../examples/openspec/changes/export-favorites-csv/specs/favorites/spec.md) |
| CSV returns `404` and JSON works | Does the copy serving requests include the new route? | Check the process, port, and `src/routes/favoritos.js` |
| The CSV has no rows when there should be one favorite | Do the server and seed script use the same SQLite file? | Check `DATABASE_PATH` and request `GET /favoritos` |
| The title arrives split across two columns | Was the field read as CSV or split on commas? | Use the verifier and inspect the quote escaping |
| An exported record opens incorrectly in a spreadsheet | How does the importer detect UTF-8 and the separator? | Import explicitly as UTF-8 and compare the text representation |
| Node fails to load SQLite | Was the dependency installed with the same Node version? | Check `node --version` and run `npm ci` in the copy with the chosen version |

A team can stop after reproducing the lab or use the same approach on a real change. The distinction worth carrying over is between the current rule, the reviewable change, and evidence from a run. In [article 0007](../../0007_skills_claude_code/article/ARTICLE.en.md), we'll show how a project Skill can guide the agent to discover the interface and cite its sources before proposing a patch.

## Technical references

- [OpenSpec operations and CLI commands](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md).
- [Express response methods](https://expressjs.com/en/4x/api.html#res.attachment).
- [RFC 4180 and the CSV format](https://www.rfc-editor.org/rfc/rfc4180).

[Figures and exercise walkthrough](../assets/figuras.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
