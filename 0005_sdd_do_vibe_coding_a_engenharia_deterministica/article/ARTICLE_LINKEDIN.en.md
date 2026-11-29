# Turn a coding agent task into an acceptance test

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE_LINKEDIN.es.md)

Ask for an RSS importer and you still need to define what counts as an existing article. The News Aggregator uses the article link as the duplicate key and checks what happens when the same feed arrives again.

## Prerequisites

See the official installation links in the [module guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.en.md).

## Write the criterion before the patch

Start with a goal, requirements, scope, constraints, and observable acceptance evidence. Review the plan with the agent, implement a small increment, and check the result with tests and a diff review.

The article follows six increments from importing feeds to a dashboard. The module runs on Node.js with a local summarizer. Use the repository's example specs to trace an implementation decision back to the criterion it serves.

## Show-Me-The-Code

### Option 1. Follow the module guide

[module guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.en.md)

### Option 2. Try the isolated example

[practical example](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/examples/README.en.md)

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.en.md)

### How to verify the result

The suite turns specification acceptance criteria into executable checks. It verifies pagination, filters, cached summaries and favorite toggling. Read one test beside the matching specification to see how the criterion becomes evidence.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.en.md#how-to-verify-the-result).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
