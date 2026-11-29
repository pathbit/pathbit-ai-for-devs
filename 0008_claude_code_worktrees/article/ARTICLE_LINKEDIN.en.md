# Two agents, one repository, three directories

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/article/ARTICLE_LINKEDIN.es.md)

![Diagram of the two tasks sharing a baseline and their results coming together](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0008_claude_code_worktrees/assets/01_topologia_worktrees.png)

One Aggregator task asked for a health endpoint. Another asked for a new dashboard title. Two terminals are useful for browsing files. For editing in two Claude Code sessions, they need a stronger boundary. In the same directory, each session sees the files the other is editing. They even share the index used to stage the next commit.

I used two worktrees for the experiment. Both started from the same commit. One used `lab/api-health`, the other `lab/dashboard-title`. The commits are objects in the same repository, so a third worktree could receive both. Git keeps one shared history for references and objects. Each checkout has its own working directory and index.

## Defining the tasks made a difference

The route had to return `200` and `{"status":"ok"}` while preserving `/` and `/artigos`. That contract became a route in `src/server.js` and a test in `tests/artigos.test.js`. In the other worktree, the task was to change the `h1` to “Meu Agregador de Notícias” in `src/public/index.html` while preserving the buttons and filters.

| Task | Expected diff | Where to see the result |
| --- | --- | --- |
| API | Server and test | Body of `GET /health` |
| Dashboard | One HTML change | Title returned by `GET /` |
| Integration | Both tasks' commits | The test suite and both endpoints in the same process |

Imagine that the first task renamed an API field while the dashboard kept using its old name. The files could still be distinct. The relationship between the two fields would need a combined test. What worked here was defining the contract on each side and deciding on a check that observes both results together.

## How the lab made this reproducible

With Claude Code available, use `claude --worktree api-health` and `claude --worktree dashboard-title` in separate terminals and follow the series' requests. For the run accompanying the article, we created the checkouts with Git and applied the patches included in the module. We saved the initial SHA in `$base` so the dashboard and API changes would start from the same revision.

```bash
git worktree add -b lab/api-health ../api-health "$base"
git worktree add -b lab/dashboard-title ../dashboard-title "$base"
git -C ../api-health apply "$repo/0008_claude_code_worktrees/examples/health.patch"
git -C ../dashboard-title apply "$repo/0008_claude_code_worktrees/examples/dashboard.patch"
git -C ../api-health diff --stat
git -C ../dashboard-title diff --stat
```

`git worktree list` shows the directories and active branches. `git -C` tells you which checkout each check uses. The API changed two files. The dashboard changed one. After committing the changes, we integrated both commits in the third directory.

A new worktree creates a checkout. Your application still needs its runtime environment. Two servers using the same port can prevent the second one from starting. Two instances using the same SQLite path can affect the same state. In the lab, we ran one integration instance with a disposable SQLite file in that directory.

## The third directory mattered most

`cherry-pick` applied both commits from the known baseline. I ran `npm test` and got 10 passing tests. Then two requests on the same port showed the health JSON and the new title. The first observation establishes that the process responds. The second shows that this process loaded the changed HTML.

![Terminal showing the commits, Node suite, and HTTP checks](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0008_claude_code_worktrees/assets/03_integracao_terminal.png)

If `cherry-pick` stops, inspect the conflicting revisions. If it completes and the integration suite fails, investigate the combination and compare it with the baseline. If cURL returns the old title while the tests pass, check the port and which checkout started the process. Locate the point of divergence before redoing either task.

The experiment fits in three adjacent directories. It pays off when someone else can trace what each session produced, which commits were applied, and where both behaviors were verified. For a task that modifies one end-to-end contract, a coherent sequence in one directory may still work better.

## A plan for the next change

Before dividing a delivery into branches, write down what someone else could test. Ask whether each diff can be read independently, whether both branches need to modify a shared field, and which test will observe the two results together. For these tasks, the answer fit into a route contract and an HTML change. For a change involving the database, types, and interface, the first step might be to review how the shared contract will evolve.

When both tasks are done, compare paths and state across the three trees. Use `git branch --show-current` to confirm the location. Save the reviewed commit SHAs before applying new changes upstream. A branch name can move, while the SHA identifies the passing revision. Keep that revision alongside the test output.

If someone is still running the dashboard session on the same port, cURL may receive HTML served by a different checkout. I would check the startup log for the port, confirm which process owns it, and then read the HTTP output. A change visible only after the browser executes JavaScript needs a browser check. The title in this exercise lives in the returned HTML, so the direct endpoint request is enough.

After the review, stop the processes and check what remains in each directory. Use `git worktree remove` to clean up each disposable checkout. A branch can still reference its commits after the directory is removed. If there are local edits, inspect and preserve the work you want before removing the worktree.

[Article, commands, and patches on GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/README.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
