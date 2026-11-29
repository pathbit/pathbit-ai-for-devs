# Claude Code and Git Worktrees

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Isolate two Aggregator changes in separate branches and directories. Bring the changes together in a single checkout and exercise the application's real contracts.

## Quick start

### Prerequisites

- Git 2.28+, Python 3.10+, and Node.js 22 with npm.
- An authenticated Claude Code session for the agent workflow. The patch workflow reproduces the exercise locally.

### Create the demo repository

From the root of this repository, run:

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
git init -b main
git add .
git commit -m 'Record aggregator baseline'
base=$(git rev-parse HEAD)
git worktree list
```

Open two terminals in the root of the copy. Run `claude --worktree api-health` in the first and `claude --worktree dashboard-title` in the second, using the [two requests](examples/prompts.en.md). To choose branch names yourself and apply the prepared patches, follow the [Git exercise](examples/README.en.md).

After reviewing and committing each change, create a third worktree from `$base`. Apply both commits there and run `npm ci` and `npm test`. Use `HOST=127.0.0.1 PORT=19808 DATABASE_PATH="$PWD/data/lab.sqlite" npm start` to check `/health` and `/`.

## Module materials

- [Full article](article/ARTICLE.en.md)
- [Exercise files and walkthrough](examples/README.en.md)
- [LinkedIn article](article/ARTICLE_LINKEDIN.en.md)
- [LinkedIn post](article/POST_LINKEDIN.en.md)
- [Figures and exercise notes](assets/figuras.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
