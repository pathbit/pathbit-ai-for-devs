# OpenSpec and Claude Code in the News Aggregator

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Add CSV export to the application from article 0005. Keep the current specification and the proposed change separate, implement the change in a copy, and archive the requirement after checking the HTTP response.

## Quick start

### Prerequisites

- Node.js 22.20+ with npm, Python 3.10+, and Git.
- An authenticated Claude Code session to implement the change with the agent. The reference files let you run and verify the API without a session.

### Prepare the application and the change

Run these commands in Bash or zsh from the root of this repository. Keep using the same terminal until the server starts. The application and database directories are outside the clone.

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
npm test
export OPENSPEC_TELEMETRY=0
npx -y @fission-ai/openspec@2.2.0 init --tools claude --scope project .
cp -R "$repo/0006_openspec_claude_code/examples/openspec/." openspec/
npx -y @fission-ai/openspec@2.2.0 validate export-favorites-csv --strict
```

### Apply and verify

Review `openspec/changes/export-favorites-csv/`. To implement the change with the agent, start `claude` in the lab application and use `/openspec-apply-change export-favorites-csv`. To reproduce the reference solution, run the two copy commands.

```bash
cp "$repo/0006_openspec_claude_code/examples/reference/favoritesCsv.js" src/services/
cp "$repo/0006_openspec_claude_code/examples/reference/favoritos.js" src/routes/
export HOST=127.0.0.1 PORT=19806 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
npm start
```

If you implemented the change with the agent, start at `export` and keep your patch. In another terminal at the repository root, run `python3 0006_openspec_claude_code/examples/verify_export.py`. The script checks the download, quoting, filtering, and the empty list. It restores the favorite it temporarily removes from the disposable database. After you verify the application, run `npm test` in the copy. Mark the completed tasks in `tasks.md` and run `npx -y @fission-ai/openspec@2.2.0 archive export-favorites-csv` to incorporate the requirement into the current specification.

## Module materials

- [Full article](article/ARTICLE.en.md)
- [Exercise files and walkthrough](examples/README.en.md)
- [LinkedIn article](article/ARTICLE_LINKEDIN.en.md)
- [LinkedIn post](article/POST_LINKEDIN.en.md)
- [Figures and exercise walkthrough](assets/figuras.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
