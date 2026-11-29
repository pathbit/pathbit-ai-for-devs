# The Claude Code Skill I wanted started with a question about counting

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/article/ARTICLE_LINKEDIN.es.md)

![Diagram of the planning Skill and its sources of context](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0007_skills_claude_code/assets/01_contexto_skill.png)

Someone asked us to “put a count next to the category filter” in the News Aggregator. On the task board, it looks simple. A number next to a selector. In the code, that number can mean the items on the current page, all articles that match the active filters, or all articles in the category regardless of search or source.

The counts can coincide when no filters are in use and all ten articles fit on screen. With pagination enabled, a sample makes the difference visible. Imagine six items on the page, nine articles matching the active filters, and twelve in the category. If the interface says “12 results” when the reader expects nine, you can ship a quick implementation with a passing test and a dashboard that reports the wrong number.

Repeating “read the repository carefully” in every prompt would leave the actual questions unstated. I noticed that the same inventory came up whenever a change involved the dashboard. Which route delivers the items? What assembles the filters? What does the payload guarantee? Which file implements the current behavior? That procedure can become a **project Skill**.

## What is worth making routine

The lab Skill starts with a name, a short description, and manual invocation. In `.claude/skills/planejar-mudanca/SKILL.md`, it asks Claude Code to describe the requested behavior, find the entry point in the repository, and say how acceptance can be verified. The reference file maps the application. The template makes the plan reviewable. The decision about the counter still belongs in its own proposal.

| Type of information | Where it belongs |
| --- | --- |
| Project conventions that apply to any task | `CLAUDE.md` |
| A procedure for investigating a recurring class of change | `SKILL.md` and its references |
| The decision about the counter and its acceptance conditions | The change proposal |
| The observed contract | Implementation and tests |

The proposal can say “count the loaded page.” The Skill should teach the agent to surface that decision and show the difference. Telling it to use `response.length` for every counter would silently carry the decision into another change.

## Where the code answered the question

The screenshot shows the installed Claude Code version, the Skill files, the route that reads `categoria`, `fonte`, `busca`, `favoritos`, `limit`, and `offset`, and the point where the dashboard announces that a favorite was added or removed. It gives another developer a place to start. `GET /artigos` returns a list of results. The array alone does not report the total across all matching articles.

![Inspecting the Skill files, routes, and existing notifications](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0007_skills_claude_code/assets/02_arvore_e_codigo_terminal.png)

When someone requests the filtered total, I prefer to discuss the contract before writing the UI. A local value calculated from the array answers “how many are visible.” Counting all results requires the same combination of filters in a query that can also report the total. Changing the JSON response also means checking consumers that read it directly as an array.

The second lab request was “show a notification when I favorite an article.” The inspection revealed both messages and the condition that chooses between them. At that point, locating and confirming the behavior is more helpful than adding another component. A legitimate follow-up, such as changing the wording or making the notification easier to perceive, deserves a request and test of its own.

## What two queries already tell us

In a disposable database, I added four articles in the Engenharia (Engineering) category and one in Interface. Three Engineering titles contain “Node.” One of the three matches comes from a different source. I ran the same search with a limit of 2 and with a limit large enough to hold the sample. The response returned two items on the page and three in the filtered set. Removing the search returned all four in the category. Adding the Fonte A (Source A) filter to the search returned two records.

![Expected results of the News Aggregator queries](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0007_skills_claude_code/assets/03_contagens_terminal.png)

The difference is now observable. For “displayed,” two is right for the small page. For “Engineering results for Node,” the dataset gives three. For “Engineering articles,” it gives four. The same component could plausibly display any of those numbers. The label and the proposal's criteria determine what information the reader receives.

That difference also determines the size of the change. A page count fits in the rendering cycle. A global count must reproduce the filter, preserve selection semantics, and may require changing the API contract. Before turning the array into an object with items and a total, find consumers that treat the response as an array. Read the checkout and run a contract test to avoid concealing a compatibility change inside the count.

### What manual invocation means

The Skill declares `disable-model-invocation: true`. The person running the session chooses when to load it. In the interactive exercise, Claude Code starts in plan mode. Compare the checkout status at the end. The Skill body explains how to investigate and what evidence to look for. The session mode governs what tools can do. Together, those choices make it easier for someone on another machine to repeat and review the analysis.

## Give the next person a way to check

The [exercise directory](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/examples/README.en.md) explains how to copy the Skill into a News Aggregator lab and invoke `/planejar-mudanca`. Start with a request that has two plausible interpretations. Check that the proposal cites the right files, documents which choice needs a decision, and describes a case where the results differ.

For this counter, I would seed articles from two sources within one category and choose a page smaller than the filtered set. Then I would test search, changing categories, and an empty result. The counts diverge, so it is cheap to verify what the interface label promises. If the agent only says “add a counter” and never specifies which result to display, acceptance is still unresolved.

The same procedure works when a team invokes a Skill to prepare documentation, review a test, or map an endpoint. Keep the reusable steps short, pass a focused task, and put the decision in the proposal. Judge the Skill by what another reviewer can verify in the code it cites.

[Full article, quick start, and exercise on GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/README.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
