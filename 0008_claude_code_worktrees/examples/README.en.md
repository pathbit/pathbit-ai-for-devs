# Two Aggregator branches and an integration checkout

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Follow the [quick start](../README.en.md) through the application baseline commit. Run the commands in Bash or zsh from the copy's base checkout. `$repo` points to the series repository, and `$base` points to the lab's initial commit.

## Create the two worktrees

```bash
git worktree add -b lab/api-health ../api-health "$base"
git worktree add -b lab/dashboard-title ../dashboard-title "$base"
git worktree list
```

In each directory, open Claude Code with the [corresponding request](prompts.en.md) or apply the reference patch. Review the changed file before committing. Use your usual Git name and email.

```bash
git -C ../api-health apply "$repo/0008_claude_code_worktrees/examples/health.patch"
git -C ../dashboard-title apply "$repo/0008_claude_code_worktrees/examples/dashboard.patch"
git -C ../api-health diff --stat
git -C ../dashboard-title diff --stat
git -C ../api-health add src/server.js tests/artigos.test.js
git -C ../api-health commit -m 'Add process health endpoint'
git -C ../dashboard-title add src/public/index.html
git -C ../dashboard-title commit -m 'Update the dashboard title'
```

## Verify the combined changes in a third worktree

```bash
git worktree add -b lab/integracao ../integracao "$base"
git -C ../integracao cherry-pick lab/api-health lab/dashboard-title
cd ../integracao
npm ci
npm test
HOST=127.0.0.1 PORT=19808 DATABASE_PATH="$PWD/data/lab.sqlite" npm start
```

In another terminal, `curl -fsS http://127.0.0.1:19808/health` should return `{"status":"ok"}`. Verify that `curl -fsS http://127.0.0.1:19808/` includes `Meu Agregador de Notícias`. The results from both branches appear in the same process.
