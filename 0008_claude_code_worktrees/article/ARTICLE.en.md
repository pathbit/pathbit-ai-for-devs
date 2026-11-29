# Claude Code and Git Worktrees — Two tasks in one repository, one verifiable integration

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

![Cover for the Claude Code and Git Worktrees article](../assets/00_capa.png)

← [0007 · Claude Code Skills](../../0007_skills_claude_code/article/ARTICLE.en.md) · [Series index](../../README.en.md) · [0009 · OpenCode with 9Router and Ollama](../../0009_opencode_9router_ollama/article/ARTICLE.en.md) →

## When the second terminal starts getting in the way

You are adding `/health` to the Aggregator. The route responds in the terminal, you are adjusting the integration test, and you have yet to commit. Another request comes in. The dashboard title needs to change before a demo. The deadline is tight and the change takes one line. You open another terminal and another Claude Code session in the same directory. When you check again, `git status` shows the title, the new route, and your unfinished test together.

Each terminal has its own process, but both point to the same directory. They share the current branch, edited files, and Git index. Switching branches in that directory changes what both sessions see. Reviewing while the other process is still editing may even describe a temporary version of the diff. This problem arises before model or prompt behavior comes into play.

A worktree is another checkout of the same repository. Each task gets a directory, an index, and a working branch. We can open two Claude Code sessions with separate contexts and produce two reviewable commits. We still need to compare, test, and integrate the changes. This article separates those steps using two real requests for the Aggregator from [article 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.en.md).

## What changes when you open a worktree

Git shares the repository's references and objects. A commit created in `lab/api-health` is available to a third worktree as soon as it exists locally. Each checkout has its own file tree and index. You can start from the same commit and get different diffs while keeping a single project history.

| Layer | What the lab isolates | What developers decide |
| --- | --- | --- |
| Directory and index | Files on disk, staged and unstaged changes, and untracked files belong to each checkout | Check the directory and branch before editing or running `git add` |
| References and objects | Branches and commits are visible across the repository | Name each task distinctly and record the shared baseline |
| Agent session | A session opened in each directory can read its own checkout | Set the scope, allowed files, and criteria for each session |
| Process and port | The web process uses the port given at startup | Assign separate ports if you run two servers |
| Database and environment files | The database path and generated artifacts come from each process's configuration | Give each checkout its own SQLite file or run only the integration instance |
| Dependencies | A fresh worktree needs the project's dependencies | Run `npm ci` before running the suite in that checkout |

A `.env` file ignored by Git may be missing from a new worktree. That also applies to `node_modules` and local data. The runtime can differ even when the branches have no diff. Conversely, two servers started in separate directories can still compete for the same port or write to the same SQLite file if they use the same absolute path. The directory bounds the agent's editing context. The configuration controls runtime state isolation.

![Diagram of the common baseline, API and dashboard worktrees, integration, and verification](../assets/01_topologia_worktrees.png)

## Define the contracts before opening two agents

The experiment works because each request can be described and evaluated independently.

| Task | New contract | Expected diff scope | What to preserve |
| --- | --- | --- | --- |
| API | `GET /health` returns `200` and `{"status":"ok"}` | `src/server.js` and `tests/artigos.test.js` | Routes `/`, `/artigos`, and other existing contracts |
| Dashboard | The `h1` at `/` reads “Meu Agregador de Notícias” | `src/public/index.html` | Dashboard buttons, filters, and actions |
| Integration | Both behaviors coexist in one process | The two selected commits | The application test suite |

The `/health` route in this article shows that the HTTP process responds. An application may also have a readiness probe that checks the database and dependencies, but that would change the request, response-time expectations, and tests. The title change has a similar boundary. Browser tab text, navigation, search, and the API stay outside the task.

Consider a different request. One session renames the favorites field returned by the API while another changes the button that reads it. The files may differ and Git may apply both commits cleanly. The risk lies in the shared contract. Agree on that contract first, keep a test that crosses both layers, and decide the delivery order. Nearby paths in a diff are a useful clue, but path proximity does not measure functional dependency.

## Step 1 · Record the baseline before splitting the work

The lab begins with a disposable copy of the Aggregator. The series repository provides the setup and patches. Node.js 22, Git, and Python 3.10+ are enough to reproduce the patch workflow. The Claude Code workflow uses two authenticated sessions, each with its own request. Run from the root of the series repository.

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

`$repo` stores the path to the series repository. `$base` stores the SHA shared by all three worktrees. A baseline commit is more precise than “wherever main is today.” If the branch advances during the experiment, the SHA still points to the revision being evaluated.

To repeat this in an existing project, start from an approved revision and check the state of the checkout you will use. `git status --short`, `git branch --show-current`, and `git rev-parse HEAD` tell you whether there are local changes, which branch the session is on, and which commit the files represent.

## Step 2 · Choose how to start the two tasks

### Two Claude Code sessions

Open two terminals in the base checkout. In each, use a worktree name and give it only the [request for that task](../examples/prompts.en.md).

```bash
claude --worktree api-health
claude --worktree dashboard-title
```

The `--worktree` option creates a worktree for the session. In a real workspace, check the starting point and the path Claude Code created with `git worktree list` and `git rev-parse HEAD`. Open the API files in the API session and use the other session to review the dashboard change. You may run the sessions in sequence. Separate directories make parallel work possible when the split is worthwhile. [Claude Code · Git worktrees](https://code.claude.com/docs/en/worktrees)

If both sessions share project instructions, give each its own concrete criteria. For the API, include the status code, JSON body, and preservation of other routes. For the dashboard, name the selector or file that contains the title and ask for confirmation in the served HTML. [Article 0007](../../0007_skills_claude_code/article/ARTICLE.en.md) shows how to collect this inventory in a Skill when the same procedure keeps coming up.

### Explicit worktrees with Git

The run shown in the screenshots used this option. The commands specify the baseline and paths and accept the prepared patches. From the `$lab/app` checkout, create both worktrees and apply each patch to the matching directory.

```bash
git worktree add -b lab/api-health ../api-health "$base"
git worktree add -b lab/dashboard-title ../dashboard-title "$base"
git -C ../api-health apply "$repo/0008_claude_code_worktrees/examples/health.patch"
git -C ../dashboard-title apply "$repo/0008_claude_code_worktrees/examples/dashboard.patch"
git -C ../api-health diff --stat
git -C ../dashboard-title diff --stat
```

`git -C` makes the target directory explicit for each command. This helps when a single terminal alternates between reviewing API and dashboard changes. `git worktree list` shows branches, paths, and commits, including when a tool creates the worktrees in another location.

![Terminal showing worktree creation and the diff statistics in each checkout](../assets/02_separacao_terminal.png)

### Find where Git registered each checkout

After creating the worktrees, run the following in each directory or use `git -C` from the initial checkout.

```bash
git rev-parse --show-toplevel --git-common-dir --git-path index
```

The first line is the working tree root. The second points to the shared administrative directory. The third shows the checkout's index. In the lab, all point into the application's `.git`, but each linked worktree has a separate path under `.git/worktrees/`. Git may display the base checkout's directory as `.git`, relative to that checkout. For the linked worktrees in the exercise, it prints an absolute path.

![Git output showing each checkout's root, common directory, and index](../assets/04_indice_e_git_comum.png)

This explains the `git diff --stat` results more directly than counting terminals. Processes may have similar names while using different working directories. Git shows which index each one uses. A session still in the initial checkout will show that directory's index. Use this check before staging your changes.

## Step 3 · Review the boundaries and validate each change

The API change is small enough to read in full. It sits beside the application routes. The test makes an HTTP request and checks the body parsed as JSON. A test that searches for the word `ok` would also accept an HTML error page containing that word.

```js
app.get('/health', (_req, res) => res.json({ status: 'ok' }));
```

```js
test('GET /health returns process status', async () => {
  const response = await fetch(`${baseUrl}/health`);
  assert.equal(response.status, 200);
  assert.deepEqual(await response.json(), { status: 'ok' });
});
```

In the other directory, read the HTML diff. The patch changes the text of the `h1` while preserving the `main-title` class and nearby buttons. Checking the title in the served HTML complements the patch review. The diff shows where the text changed. HTTP shows which file the process actually serves.

Commit each change after checking its diff. To run the suite on each branch separately, install dependencies with `npm ci` in each checkout and use a disposable database for each run. The published lab evidence includes the two separate diffs and the suite run after both changes were combined. The [lab walkthrough](../examples/README.en.md) contains all the staging, commit, and integration commands.

## Step 4 · Integrate in a third worktree

Create the third checkout from the same `$base`. The branch names identify the tip of each change in the walkthrough. In a team, recording the reviewed SHAs makes the integration inputs explicit if the branches later receive more commits.

```bash
git worktree add -b lab/integracao ../integracao "$base"
git -C ../integracao cherry-pick lab/api-health lab/dashboard-title
git -C ../integracao log --oneline -3
cd ../integracao
npm ci
npm test
HOST=127.0.0.1 PORT=19808 DATABASE_PATH="$PWD/data/lab.sqlite" npm start
```

Open another terminal to check the same process with both requests. Use the port passed to the server.

```bash
curl -fsS http://127.0.0.1:19808/health
curl -fsS http://127.0.0.1:19808/ | rg -o '<h1[^>]*>[^<]+'
```

The suite in the third checkout reported **10 passing tests and zero failures**. The HTTP requests returned `{"status":"ok"}` and the expected title. The screenshot was taken during the same run, with a free loopback port assigned to the lab. This evidence connects both commits to the same process and avoids accidentally checking an older instance.

![Cherry-pick output, all ten tests, and the HTTP checks in the integration checkout](../assets/03_integracao_terminal.png)

## What Git history shows and what HTTP still has to prove

Git can tell you whether two commits were applied. The lab's `git log --oneline -3` links the integration checkout to the baseline and the API and dashboard commits. `git diff "$base"..HEAD --stat` helps review the combined change. These observations describe the checked-out content. If another process is already listening on the chosen port, the returned HTML can come from a different checkout even when the history is correct.

```bash
git diff "$base"..HEAD --stat
git diff "$base"..HEAD -- src/server.js src/public/index.html
git status --short
```

Start with the two expected details in the diff. The route registration should sit near the other Express routes. The `h1` should retain its class. Next, check the startup log of the process launched by `npm start` and compare its port to the URL you gave cURL. The sequence is quick: inspect the tree, the process, then the protocol.

Choose the test based on what you want to prove. The Node test verifies the HTTP contract of `/health` while retaining the Aggregator's existing checks. Searching for the `h1` confirms that the change is present in the returned HTML. If JavaScript set the title after loading, cURL would be insufficient. In [module 0010](../../0010_playwright_mcp_agregador/article/ARTICLE.en.md), the browser verifies what the interface displays and what the server persists.

### Compare two ways to integrate the results

`cherry-pick` suits this exercise because each branch contains one change and we explicitly select both commits. In a project that keeps a branch for each pull request, the integration checkout can use local merges from the same baseline. The expected history determines that choice. The test criteria remain the same.

A local integration worktree also helps with review while other checkouts are in use. If the first change needs a fix, return to the API worktree, commit the correction, and update the integration. Record the revision that passed. `lab/api-health` might point to a different commit tomorrow. The observed SHA links the suite's result to the revision it exercised.

## What to do when isolation breaks down

| Symptom | First check | Next step |
| --- | --- | --- |
| Both diffs show the title change | Compare `pwd`, `git branch --show-current`, and `git worktree list` in both terminals | Return to each task directory and find where the edit originated before moving it |
| The branch is already checked out | Find the worktrees using that reference | Open the existing checkout or create a distinct branch from the baseline |
| The server returning the title uses unexpected data | Check the process's port, startup log, and `DATABASE_PATH` | Stop the lab instance and restart from the integration checkout with its own path and port |
| `cherry-pick` stops on a textual conflict | Open the diff to see what each commit is trying to preserve | Resolve it in the integration checkout and test. Use `git cherry-pick --abort` and rethink the split if the scope needs to change |
| Both commits apply but the suite fails | Find the contract shared by both tasks and compare the result with the baseline | Test the combination or bring the coupled changes into a single revision |
| The worktree exists but the runtime fails before responding | Check Node, dependencies, and local files in the checkout | Run `npm ci` with the project's runtime and restore only the configuration needed for the scenario |

Git points directly to a textual conflict. A contract conflict can take longer to diagnose because the merge looks clean. That is why the combined run provides the strongest evidence in this example.

## When to use worktrees and when to work in sequence

For a change spanning server, types, and interface, a single session in one checkout may reason better about the full contract. For a read-only investigation, one session may be enough. A second worktree pays off when it produces useful, bounded work, a reviewable reference, and a clear way to integrate the result.

| Situation | Likely approach | Question to ask |
| --- | --- | --- |
| A short fix in files unrelated to work in progress | Dedicated worktree | Can the patch be reviewed, tested, and reverted on its own? |
| Two tasks that change the same HTTP contract | Work in sequence or agree on the shared contract first | Which test layer will discover an incompatibility? |
| A change involving a persistent development database | Worktree with its own disposable database | Which process is allowed to change which data? |
| A parallel implementation experiment | Worktrees from the same SHA | What criteria determine which result is kept, and how will the other be discarded? |

Before cleanup, check `git status --short` in each directory and keep the commits needed for review. Use `git worktree remove <caminho>` after stopping the processes and preserving the work. If Git reports local changes, inspect each checkout and decide where the edits belong. The branch can remain useful after its directory is removed.

The first benefit arrives before you run concurrent agents. Knowing where each edit appears, which commit is the baseline, and which process combines both changes turns a rushed review into an investigation someone else can reproduce.

## References

- [Claude Code documentation on Git worktrees](https://code.claude.com/docs/en/worktrees)
- [git worktree manual](https://git-scm.com/docs/git-worktree)
- [git cherry-pick manual](https://git-scm.com/docs/git-cherry-pick)
- [Module quick start](../README.en.md) · [Patches and integration steps](../examples/README.en.md) · [Exercise figures](../assets/figuras.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
