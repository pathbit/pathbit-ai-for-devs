# Which tests should this PR run? Combine Git, rules, and a decision model

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

A PR changes the route that removes favorites in the Aggregator. The path points to API tests. The description identifies a second effect. Removing a favorite from the dashboard should remove it from the list while keeping the control favorite. The path and the description support different checks.

Project rules establish the required checks. A typed choice can suggest **one additional check** for the described behavior. The plan combines the validated choice with the required checks.

| Changed file | Required by the example map |
| --- | --- |
| Aggregator `src/routes/favoritos.js` | `api-tests` |
| Aggregator `src/public/index.html` | `browser-smoke` |
| `src/db/index.js`, dependencies, or unmapped paths | `full`, both checks in the exercise |
| Only the root `README.md` | Neither of these two Aggregator checks |

A `no-extra-checks` proposal preserves the required checks. If you select a model and it fails or gives an uncertain answer, the lab proposes both checks. In a real project, expand the map to include the suite your team owns and the checks required for every PR.

## Show-Me-The-Code

### 1. Check the test plan

Run from the repository root with Python 3.10 or later.

```bash
python3 tools/decision_labs.py pr --case favorite-route --backend rules
python3 tools/decision_labs.py pr --case favorite-route
python3 tools/decision_labs.py pr --case persisted-data
```

The first plan requires `api-tests`. The second replays a `browser-smoke` choice and lists both checks. The third replays `no-extra-checks`. The database path still requires `full`. These cases test the policy with controlled answers.

### 2. Run the API and browser checks

Use Node.js 22, npm, and Chrome. From the repository root, install dependencies and run the suite. The summary should report nine passing tests.

```bash
node --version
npm ci --prefix 0005_sdd_do_vibe_coding_a_engenharia_deterministica
npm --prefix 0005_sdd_do_vibe_coding_a_engenharia_deterministica test
```

For the browser, open two terminals at the repository root. In **terminal A**, create a disposable copy, seed the test data, and leave the server running.

```bash
repo="$PWD"
lab="$(mktemp -d)"
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
export HOST=127.0.0.1 PORT=19810 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
npm start
```

With the server running, run this in **terminal B**. The test should report search, adding a favorite, persistence after reload, and removal preserving the control favorite. Press Ctrl+C in terminal A when done. Start with a new copy to repeat the test.

```bash
python3 0010_playwright_mcp_agregador/examples/verify_dashboard.py
```

### 3. Compare the two local models

Set up Laya or Ollama using the [0011](../../0011_modelos_de_decisao_triagem/README.en.md) guide. In our run, Laya added `browser-smoke`. Qwen proposed `no-extra-checks`, and the API suite stayed in the plan. Check `required` and `checks`.

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py pr --case favorite-route --backend laya --require-inference
python3 tools/decision_labs.py pr --case favorite-route --backend ollama --require-inference
```

### 4. Try a real Git diff

Check out the PR branch and bring the target branch reference up to date. Replace `origin/master` with your PR's target if it differs.

```bash
base="$(git merge-base origin/master HEAD)"
python3 tools/decision_labs.py pr --base "$base" --head HEAD \
  --summary "Favorite behavior change"
```

The CLI reads NUL-delimited filenames between the specified commits. Rename detection is disabled so a move between areas contributes both paths. Shallow clones need the relevant commits. Uncommitted changes are outside the comparison. [git diff manual](https://git-scm.com/docs/git-diff)

A real diff uses path rules by default. With the [0011 setup](../../0011_modelos_de_decisao_triagem/README.en.md), try `--case favorite-route --backend laya` or add a model to the real-diff command. Laya reads the summary and filenames locally. Jev uses the same fields through its hosted API. Use synthetic or approved material for hosted requests.

Keep your current CI checks active while comparing suggestions. If CI catches a failure outside the proposed plan, inspect the missing path mapping and the PR description. Convert known dependencies into rules as you learn them. Continue with [0013, which decides the next step before implementation](../../0013_modelos_de_decisao_specs/article/ARTICLE.en.md).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
