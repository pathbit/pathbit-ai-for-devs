# They asked for a CSV. Which contract would you preserve before opening Claude Code?

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/ARTICLE_LINKEDIN.es.md)

![The path from specification to archiving](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0006_openspec_claude_code/assets/01_fluxo_specs.png)

The first version of the News Aggregator already lists favorites. The dashboard requests JSON to build its cards and uses the existing actions to add and remove favorites. Then someone asked us to “export favorites to CSV” so the list could open in a spreadsheet.

The questions behind that request took longer to answer. Should the download use the same selection rules as the original list? Should it have the same columns as the database table? Would an empty list produce a file, a message, or an error? Could the spreadsheet open a file whose titles contain commas and quote marks? Where would we document that the dashboard still needs JSON?

I used this case to work with OpenSpec and Claude Code. The [article on SDD](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.en.md) introduces the idea of making decisions reviewable. This lab shows where each decision belongs when a project already has an implementation in use and a small change to deliver.

## The current rule and the proposal live in different files

The current Favorites rule lives in `openspec/specs/favorites/spec.md`. The change proposal, technical design, tasks, and delta live in `openspec/changes/export-favorites-csv/`. The delta scenarios specify a CSV attachment with fixed columns, the same selection rules, and explicit behavior for an empty list. The JSON listing remains available.

Two people can discuss the rule by reading the artifacts. For an empty CSV, we chose to return the header. Users download the same format whether the result is empty or populated. That decision also makes for a small test. If the product needs a different message in the interface, we can discuss presentation without changing the format the server delivers.

Each document answers a different question.

| Review question | Where I found the answer |
| --- | --- |
| Why propose this change? | The export proposal |
| What new behavior does the product promise? | The requirement and scenarios in the delta |
| Where should the data transformation happen? | The design and the favorites route patch |
| How can someone repeat the acceptance check? | The tasks and the HTTP verifier |
| How will the current rule be updated? | The archive operation and the updated Favorites spec |

A one-line change can work without all these files. The structure is worth using when a question comes up in more than one review, a public contract changes, or it is easy to confuse existing behavior with a new requirement.

## The case that made the lab worthwhile

We chose a sample title with a comma, quote marks, and a character that can start a spreadsheet formula. CSV produced with `join(',')` looks fine for a title like “Arquitetura.” A title such as `=Arquitetura, "em prática"` requires the code to escape the inner quotes, quote the entire field, and handle the prefix before delivering the file. That decision belongs in the CSV transformation. Adding the prefix to the stored title would change what the dashboard displays from JSON.

The lab exercised the new and existing endpoints through the application. It checked the content type, attachment name, field values recovered by a CSV parser, list selection, and the header-only file. The same run verified JSON separately.

![Sample favorites download response and verifier output](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0006_openspec_claude_code/assets/03_http_terminal.png)

Two checks answer different questions. `openspec validate export-favorites-csv --strict` checked the change structure, and `status` found all four artifacts. The verifier called the actual route and confirmed the running contract. Complete planning artifacts help explain a diff. Headers, quoting, and filters must also work in the response the user receives.

## Where Claude Code fits

The project was initialized with OpenSpec 2.2.0, which created the Skills in the checkout. The interactive workflow starts with `/openspec-propose` and moves to `/openspec-apply-change` once the team has discussed the criteria. I used the reference patch to make the exercise reproducible regardless of account, model, or variations in the agent's response.

I would review at two points. Before applying the change, I would open the spec and ask whether an additional field becomes part of the public CSV contract. After applying it, I would read the route and run the scenarios over HTTP. If `validate` passes and the empty CSV lacks a header, inspect serialization or the empty-list path. If HTTP passes and `validate` rejects the delta, inspect the artifacts. This makes it easier to ask the agent for a focused revision.

Once the checks passed, archiving updated the Favorites spec. It kept the listing requirement and incorporated the download requirement. Whoever picks up the next dashboard change can open that baseline and see what needs to keep working.

## Where the solution touches the application

The export route calls the same query as the JSON route. That query already handles ordering, favorite selection, and the list limit. The spreadsheet transformation happens after the query as the route prepares its response. A future change in list ordering can be made in one place.

The reference code separates column selection from the function that writes a cell. Fixing the order to `titulo,link,fonte` makes the contract clear. Escaping quotes inside a cell handles CSV syntax. The same output path handles values a spreadsheet could interpret as formulas before quoting them. If the agent applies the transformation to the query, any route that consumes those objects may start displaying text intended for the spreadsheet.

Three observations close out the diff review.

1. The `Content-Type` identifies UTF-8 CSV, and the attachment header suggests the expected file name.
2. The parser recovers all three columns even when the title contains a comma and quotes.
3. The JSON output contains the original value, and the route itself remains available.

The verifier runs those comparisons in order and restores the favorite it temporarily removes to create the empty case. That is why it runs in a copy seeded for the exercise. In a production review, I would use records dedicated to the test and check the importer the team plans to support. The parser confirms the file's syntax. A spreadsheet has its own import rules.

### What belongs in the next review

Someone may propose including the entire history. The current route retrieves up to 100 items, just like the JSON representation it reuses. Removing that limit changes the promise. Before approving it, I would expect a sample that distinguishes 100, 101, and many more rows, along with a decision about ordering while the list is updated. A dashboard button is a decision of its own. It adds interface states worth exercising in a browser. The current feature can ship with the small contract backed by the code and evidence.

## Take the exercise to another project

Choose an everyday operation and define one format, an empty case, and an existing behavior that needs to keep working. A good first change lets you test all three with disposable data. In the News Aggregator, that small scope turned the spreadsheet request into a change that fits in a review, with files someone else can open and commands they can run.

The full article covers the architecture, SQLite setup, workflows with Claude Code or the reference patch, and troubleshooting. [OpenSpec and Claude Code in the News Aggregator](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/ARTICLE.en.md) · [Module 0006 on GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/README.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
