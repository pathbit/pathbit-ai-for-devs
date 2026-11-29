# Project Skills in Claude Code

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Version a workflow for finding routes, drafting proposals, and defining acceptance criteria. Run the same Skill for a new feature and for one the dashboard already provides.

## Quick start

### Prerequisites

- An authenticated Claude Code session, Git, and Python 3.10+.
- Node.js 22 to run the News Aggregator test suite when you want to check an implementation.

### Install the Skill in the project copy

Run these commands from the root of this repository.

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
mkdir -p .claude/skills
cp -R "$repo/0007_skills_claude_code/examples/.claude/skills/planejar-mudanca" .claude/skills/
git init -b main
git add .
git commit -m 'Record aggregator and planning skill baseline'
git status --short
claude --permission-mode plan
```

Follow the [walkthrough with two requests](examples/prompts.en.md). Check the route, the files the agent cites, and the acceptance criteria. Compare the proposal with the code and confirm that `git status --short` stays clean after you exit. To make the change, bring the approved proposal into the project's specification workflow.

To see the difference between page size, search matches, and the category total, run the [four-query exercise](examples/README.en.md#reproduce-the-four-counts). This step uses only the local API and demonstration data.

## Module materials

- [Full article](article/ARTICLE.en.md)
- [Exercise files and walkthrough](examples/README.en.md)
- [LinkedIn article](article/ARTICLE_LINKEDIN.en.md)
- [LinkedIn post](article/POST_LINKEDIN.en.md)
- [Figures and exercise walkthrough](assets/figuras.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
