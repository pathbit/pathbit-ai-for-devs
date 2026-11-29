# Pathbit AI for Devs

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Agent architectures and AI engineering for developers, published by Pathbit. Each article has a guide and an exercise you can follow in a project of your own.

## Mandatory prerequisites

Install [Python 3.10 or later](https://www.python.org/downloads/) and [Git](https://git-scm.com/install/) for the quick-start tests. To run the News Aggregator, install [Node.js 22 with npm](https://nodejs.org/en/download/archive/v22.23.1). Each module guide lists the tools it needs.

## Quick start

[Download the ZIP archive](https://github.com/pathbit/pathbit-ai-for-devs/archive/refs/heads/master.zip) or clone the repository. From the folder containing this README, check the disposable copies, patches, and configuration used in the current exercises.

```sh
python3 --version
python3 tools/test_series_labs.py -v
```

Expect **four passing tests** and a final `OK`. In PowerShell, use `py -3` in place of `python3`. Continue with the [News Aggregator in 0005](0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.en.md) or the [favorite-export exercise in 0006 (PT-BR)](0006_openspec_claude_code/README.md).

## Decision models in software development

Run `python3 tools/decision_labs.py pr --case favorite-route` from the repository root. The plan lists `api-tests` and `browser-smoke`. [Start with the PR guide](0012_modelos_de_decisao_testes_pr/README.en.md)

## Articles

Modules 0001–0005 have English guides. Modules 0006–0010 link to their current Portuguese material. The decision-model series in 0011–0013 has English articles and guides.

### 0001 · Google Antigravity permissions for coding projects

Configure project permissions with the current workspace and terminal controls. The original Portuguese publication records an earlier setup.

[Read article](0001_antigravity_acesso_total_irrestrito/article/ARTICLE.en.md) · [Module guide](0001_antigravity_acesso_total_irrestrito/README.en.md) · [Practical example](0001_antigravity_acesso_total_irrestrito/examples/README.en.md)

### 0002 · ClaudeGravity and API gateway routing for coding agents

Trace an authorized client request through a gateway and an inference provider. The original ClaudeGravity connection is historical.

[Read article](0002_claude_gravity_utilizando_9router/article/ARTICLE.en.md) · [Module guide](0002_claude_gravity_utilizando_9router/README.en.md) · [Practical example](0002_claude_gravity_utilizando_9router/examples/README.en.md)

### 0003 · Fallback between authorized 9Router routes

Define an eligible route list and retry budget, then test what happens before streaming and after output begins.

[Read article](0003_fallback_modelos_gratuitos_9router/article/ARTICLE.en.md) · [Module guide](0003_fallback_modelos_gratuitos_9router/README.en.md) · [Practical example](0003_fallback_modelos_gratuitos_9router/examples/README.en.md)

### 0004 · DeepClaude with DeepSeek and OrcaRouter

Compare the documented Messages routes from DeepSeek Platform and OrcaRouter. Validate templates locally before a live request.

[Read article](0004_deepclaude_alternativa_ao_claudegravity/article/ARTICLE.en.md) · [Module guide](0004_deepclaude_alternativa_ao_claudegravity/README.en.md) · [Practical example](0004_deepclaude_alternativa_ao_claudegravity/examples/README.en.md)

### 0005 · Spec-driven development with Claude Code

Create acceptance criteria, review a plan, and run the News Aggregator through six incremental specifications.

[Read article](0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.en.md) · [Module guide](0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.en.md) · [Practical example](0005_sdd_do_vibe_coding_a_engenharia_deterministica/examples/README.en.md)

### 0006 · OpenSpec and Claude Code in the News Aggregator

Separate the current contract from a proposed change and verify favorite export as CSV.

[Read article (PT-BR)](0006_openspec_claude_code/article/ARTICLE.md) · [Module guide (PT-BR)](0006_openspec_claude_code/README.md) · [Practical example (PT-BR)](0006_openspec_claude_code/examples/README.md)

### 0007 · Project skills for Claude Code

Plan with a reusable skill and reproduce the four search and source-filter counts.

[Read article (PT-BR)](0007_skills_claude_code/article/ARTICLE.md) · [Module guide (PT-BR)](0007_skills_claude_code/README.md) · [Practical example (PT-BR)](0007_skills_claude_code/examples/README.md)

### 0008 · Claude Code and Git worktrees

Develop two changes on separate worktrees and verify both together in a third checkout.

[Read article (PT-BR)](0008_claude_code_worktrees/article/ARTICLE.md) · [Module guide (PT-BR)](0008_claude_code_worktrees/README.md) · [Practical example (PT-BR)](0008_claude_code_worktrees/examples/README.md)

### 0009 · OpenCode with 9Router and Ollama

Compare model routes with a local probe before selecting an authorized gateway or local runtime.

[Read article (PT-BR)](0009_opencode_9router_ollama/article/ARTICLE.md) · [Module guide (PT-BR)](0009_opencode_9router_ollama/README.md) · [Practical example (PT-BR)](0009_opencode_9router_ollama/examples/README.md)

### 0010 · Playwright MCP on the News Aggregator dashboard

Check search, persistence after reload, and favorite removal in a disposable app.

[Read article (PT-BR)](0010_playwright_mcp_agregador/article/ARTICLE.md) · [Module guide (PT-BR)](0010_playwright_mcp_agregador/README.md) · [Practical example (PT-BR)](0010_playwright_mcp_agregador/examples/README.md)

### 0011 · Bug triage with Laya and Jev

Use an Aggregator bug report to suggest the first team to investigate and route missing evidence to human review.

[Read article](0011_modelos_de_decisao_triagem/article/ARTICLE.en.md) · [Module guide](0011_modelos_de_decisao_triagem/README.en.md) · [Practical examples](0011_modelos_de_decisao_triagem/examples/cases.json)

### 0012 · Which tests should this pull request run?

Combine the required checks for changed Git paths with a suggestion for additional coverage.

[Read article](0012_modelos_de_decisao_testes_pr/article/ARTICLE.en.md) · [Module guide](0012_modelos_de_decisao_testes_pr/README.en.md) · [Practical examples](0012_modelos_de_decisao_testes_pr/examples/cases.json)

### 0013 · Plan, reproduce, or ask?

Use the specification to decide whether a coding agent should draft a plan, reproduce a bug, or ask for missing information.

[Read article](0013_modelos_de_decisao_specs/article/ARTICLE.en.md) · [Module guide](0013_modelos_de_decisao_specs/README.en.md) · [Practical examples](0013_modelos_de_decisao_specs/examples/cases.json)

## Documentation

The [documentation index](docs/_DOCS.md) has shared settings, environment lifecycle, troubleshooting, and publication conventions in Portuguese. For a chapter's English steps, use its module guide or practical example above.

## Tests

Run the four quick-start tests again from the repository root. For the News Aggregator, use the PowerShell instructions in [the 0005 guide](0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.en.md) or run these commands with [Make](https://www.gnu.org/software/make/).

```sh
npm ci --prefix 0005_sdd_do_vibe_coding_a_engenharia_deterministica
make test-app
```

The News Aggregator suite should report **nine passing tests**. `make test-unit` also runs editorial checks, using the three RTKSync repositories when available. Use the [Portuguese test guide](README.md#-execução-de-testes) for the provider integrations and their provisioned test environments.

## Supplementary labs

The catalog links to local exercises on contracts, review, fixtures, and reliability. [Open the catalog](laboratorios/README.en.md)

## Coding agent setup

Use Node.js 24 or later with npm to recreate the agent setup after cloning the repository. [Download Node.js](https://nodejs.org/en/download).

```console
node .pbai4devs/scripts/sincronizar-agentes/SCRIPT.mjs
node .pbai4devs/scripts/sincronizar-agentes/SCRIPT.mjs --check
```

The selection is stored in `.pbai4devs/project.json`. The second command checks whether the local agent files are up to date.

---

## Contributing and Branch Protection

1. [Create a fork on GitHub](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/fork-a-repo) and clone it.
2. Use the next numbered article folder, with a module guide, a complete article, and a practical example in the three languages.
3. Add the article to the catalogs and run the checks that apply to its lab.
4. Open a pull request from your fork to `master` for review.

Activate the local commit hook and validate the documents before requesting review. The repository has [rules for coding agents](AGENTS.md), and publication commits use the maintainer's human identity.

```sh
make setup
make valida-consistencia
```

[Open an issue](https://github.com/pathbit/pathbit-ai-for-devs/issues) to report an error or propose a topic.

## 📄 License

Distributed under the MIT License. [Full license](LICENSE).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
