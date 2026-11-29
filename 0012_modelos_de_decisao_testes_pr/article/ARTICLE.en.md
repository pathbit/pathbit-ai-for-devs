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

Run from the repository root with Python 3.10 or later.

```bash
python3 tools/decision_labs.py pr --case favorite-route --backend rules
python3 tools/decision_labs.py pr --case favorite-route
python3 tools/decision_labs.py pr --case persisted-data
```

The first plan requires `api-tests`. The second replays a `browser-smoke` choice and lists both checks. The third replays `no-extra-checks`. The database path still requires `full`. These cases test the policy with controlled answers.

The output previews the command arguments. Run `make test-app` with Node.js 22 and the [Aggregator dependencies](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.en.md) to check the API. For the browser, follow the [0010 setup in Portuguese](../../0010_playwright_mcp_agregador/README.md) and seed the disposable database. The scenario exercises search, persistence after reload, and removal while keeping a control favorite.

## Try a real Git diff

Check out the PR branch and bring the target branch reference up to date. Replace `origin/master` with your PR's target if it differs.

```bash
base="$(git merge-base origin/master HEAD)"
python3 tools/decision_labs.py pr --base "$base" --head HEAD \
  --summary "Favorite behavior change"
```

The CLI reads NUL-delimited filenames between the specified commits. Rename detection is disabled so a move between areas contributes both paths. Shallow clones need the relevant commits. Uncommitted changes are outside the comparison. [git diff manual](https://git-scm.com/docs/git-diff)

A real diff uses path rules by default. With the [0011 setup](../../0011_modelos_de_decisao_triagem/README.en.md), try `--case favorite-route --backend laya` or add a model to the real-diff command. Laya reads the summary and filenames locally. Jev uses the same fields through its hosted API. Use synthetic or approved material for hosted requests.

In one run of the fictional `favorite-route` case, Laya 0.5.6 added `browser-smoke` to the required `api-tests`. The lab also ran the Playwright MCP browser scenario on a disposable database to verify the Aggregator's behavior.

Keep your current CI checks active while comparing suggestions. If CI catches a failure outside the proposed plan, inspect the missing path mapping and the PR description. Convert known dependencies into rules as you learn them. Continue with [0013, which decides the next step before implementation](../../0013_modelos_de_decisao_specs/article/ARTICLE.en.md).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
