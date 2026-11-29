# Spec-driven development with Claude Code

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

Define the software behavior and its acceptance evidence before asking an agent to implement a change. The News Aggregator demonstrates six increments with versioned specifications and executable tests.

## Prerequisites

- [Node.js 22 with npm](https://nodejs.org/en/download) to install and run the News Aggregator.
- Optional. [Claude Code](https://code.claude.com/docs/en/setup) for exercises with an agent. The local fallback and test suite run with synthetic inputs.

## Convert intent into observable criteria

“Do not duplicate links” is a useful intent. Reimporting the same RSS feed and observing two rows on the first import and zero new rows on the second provides evidence. The specification describes the behavior and its rationale. The plan chooses an implementation, and tests verify observable outcomes. Model outputs and implementation choices can still vary.

A quick sketch helps the team explore an uncertain idea. Before shipping a change, decide how to handle data identity, invalid input, compatibility, authorization, and operational constraints. Describe requirements as examples and treat the specification as a versioned artifact. [Specification by Example](https://martinfowler.com/bliki/SpecificationByExample.html).

## Write the smallest spec that covers the change

| Section | Questions to answer |
| --- | --- |
| Goal and rationale | What user problem changes, and why now? |
| Functional requirements | What behavior must be visible externally? |
| Nonfunctional requirements | Which latency, reliability, or observability requirements can be measured? |
| Scope | Which endpoints, data, and files can change? Which neighboring behavior must be preserved? |
| Technical constraints | What compatibility, architecture, and dependency choices already bind this work? |
| Acceptance evidence | Given an input and system state, what result can an independent test check? |

One ambiguous verb can hide a product decision. Replace “process a feed correctly” with import, deduplication, expected counts, and failure behavior. TDD can turn each of those criteria into a failing test before implementation. Keep the spec and relevant file links small enough for a reviewer to understand. Measure improvements using time to acceptance, rework, and failures on comparable tasks.

## Iterate in six phases

1. Record standing build, test, and policy instructions in `CLAUDE.md` or `AGENTS.md`.
2. Specify a single increment with acceptance criteria and scope.
3. Review a read-only plan, including the files and risks.
4. Break the work into tasks with evidence for each.
5. Implement in a scoped working copy.
6. Review the diff and run the agreed tests. If a criterion is ambiguous, update the spec and return to planning.

Split product, architecture, quality, and coding responsibilities as needed. A separate reviewer can use the spec and diff as its inputs. Claude Code supports project instructions, planning and subagents, each with its own settings and available tools. Keep shared coding rules in version control and pair agents with a reviewer who can inspect the evidence. [Claude Code overview](https://code.claude.com/docs/en/overview) · [Claude Code subagents](https://code.claude.com/docs/en/sub-agents).

## The News Aggregator across six increments

| Cycle | Behavior | Decision verified |
| --- | --- | --- |
| 01 | Import and list feed items | Uniqueness by link and ordering by publication date. |
| 02 | Manage and refresh feeds | Isolate an unavailable source so the others can finish. |
| 03 | Summarize articles and cache the output | Reuse the stored summary on subsequent reads. |
| 04 | Categorize and filter | Predictable category matching and HTTP 422 for invalid queries. |
| 05 | Provide digest and telemetry | Define empty-day behavior and run tests with synthetic model behavior. |
| 06 | Add favorites and a dashboard | Check the filter, separate local service settings and keep credentials in local configuration. |

All six specifications live in [examples/specs](../examples/specs/). The app uses Express, an RSS parser, and SQLite. The [Article 0006 on OpenSpec](../../0006_openspec_claude_code/article/ARTICLE.md) verifies the favorites export in a disposable copy.

## Operate the application locally

The default dashboard URL is [localhost port 3005](http://localhost:3005). The environment supports `HOST`, `PORT`, and `DATABASE_PATH`. The built-in summarizer runs when external credentials are empty. If you configure an authorized provider, check its documented endpoint and set `ANTHROPIC_BASE_URL` and `AI_MODEL` as applicable. The implementation uses `ANTHROPIC_API_KEY` for the Anthropic API and `ANTHROPIC_AUTH_TOKEN` for an authorized gateway that expects Bearer authentication. Keep credential values out of git, prompts, and logs. [The worktrees article](../../0008_claude_code_worktrees/article/ARTICLE.md) shows how to define the scope and verification criteria for each agent task.

## Show-Me-The-Code

### Option 1. Follow the module guide

[Module guide](../README.en.md).

### Option 2. Try in an isolated environment

[Practical example](../examples/README.en.md).

### How to verify the result

The suite turns specification acceptance criteria into executable checks. It verifies pagination, filters, cached summaries and favorite toggling. Read one test beside the matching specification to see how the criterion becomes evidence.

[Test source](../tests/artigos.test.js)

Run from the repository root.

```bash
make test-app
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
