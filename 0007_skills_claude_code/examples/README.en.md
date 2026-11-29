# A reusable workflow for planning changes

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Install [the Skill](.claude/skills/planejar-mudanca/SKILL.md) in the project by following the [module guide](../README.en.md). Read the [route map](.claude/skills/planejar-mudanca/references/aggregator-map.md) and the [proposal template](.claude/skills/planejar-mudanca/templates/proposal.md) before using the command. The shared Skill files are in English.

## Compare two planning decisions

The [two requests](prompts.en.md) follow the same procedure. In the first, decide whether the counter shows the current page or the search total. In the second, confirm whether the existing toasts already meet the request. In both cases, the output should cite files and provide acceptance examples. Compare `git status --short` before and after.

Adapt the map to your system by replacing the News Aggregator's paths and contracts. Keep the references near the procedure and each change proposal alongside its specification.

## Reproduce the four counts

The HTTP exercise uses Node.js 22 and Python 3.10+. From the repository root, prepare a clean copy of the News Aggregator.

```bash
repo="$(pwd -P)"
lab="$(mktemp -d)"
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
node "$repo/tools/seed_aggregator_lab.mjs" counts
HOST=127.0.0.1 PORT=19807 DATABASE_PATH="$PWD/data/lab.sqlite" npm start
```

From the repository root in another terminal, run the verifier.

```bash
python3 0007_skills_claude_code/examples/verify_counts.py
```

The output should show `2`, `3`, `4`, and `2`, in that order. The first result is the page size. The second runs the same search with room for all matching demonstration data. The other two change the search and source filters. The verifier exits with an error if any count differs. If you choose another port in the first terminal, use `--url http://127.0.0.1:PORTA` in the second, substituting your port for `PORTA`.
