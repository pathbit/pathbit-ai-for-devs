# Spec-driven development with Claude Code

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Define the software behavior and its acceptance evidence before asking an agent to implement a change. The News Aggregator demonstrates six increments with versioned specifications and executable tests.

## Prerequisites

- [Node.js 22 with npm](https://nodejs.org/en/download/archive/v22.23.1) to install and run the News Aggregator, which uses the native `better-sqlite3` dependency.
- Optional. [Claude Code](https://code.claude.com/docs/en/setup) for exercises with an agent. The local fallback and test suite run with synthetic inputs.

If installation needs to compile the native addon, follow the [node-gyp prerequisites for your OS](https://github.com/nodejs/node-gyp#installation).

## Quick start

Open a new terminal at the repository root and follow the block for your shell. Tests use an in-memory database.

```sh
cd 0005_sdd_do_vibe_coding_a_engenharia_deterministica
node --version
npm ci
npm test
```

In PowerShell, set `NODE_ENV` before invoking the Node test runner.

```powershell
cd 0005_sdd_do_vibe_coding_a_engenharia_deterministica
node --version
npm ci
$env:NODE_ENV = 'test'
node --test
Remove-Item Env:NODE_ENV
```

Expect **9 passing tests and zero failures**. After the tests pass, start the server.

```sh
npm start
```

After `npm start`, open the [dashboard](http://127.0.0.1:3005/) or check the [articles API](http://127.0.0.1:3005/artigos). With a fresh database, `/artigos` responds with HTTP `200` and `[]`. Press `Ctrl+C` to stop.

The server listens on `127.0.0.1` by default. The local fallback works without an inference API key. [Article 0006 on OpenSpec (PT-BR)](../0006_openspec_claude_code/article/ARTICLE.md) uses a disposable copy of the app to verify a favorite-export contract.

### Use pnpm or Yarn in a copy of the lab

The repository tests use `package-lock.json` as their reference. Use a separate copy for each package manager when trying the steps below. The `better-sqlite3` dependency prepares its native addon during installation. [Locked installation with npm ci](https://docs.npmjs.com/cli/npm-ci/)

**[pnpm 10](https://pnpm.io/10.x/installation).** In the copy, add `onlyBuiltDependencies: [better-sqlite3]` to `pnpm-workspace.yaml`. Run `pnpm import`, `pnpm install --frozen-lockfile`, and `pnpm test`. [Import a lockfile](https://pnpm.io/10.x/cli/import) · [Allow a specific dependency](https://pnpm.io/10.x/settings#onlybuiltdependencies)

**[Yarn 4](https://yarnpkg.com/getting-started/install).** In the copy, set `nodeLinker: node-modules` and `enableScripts: false` in `.yarnrc.yml`. Add `"dependenciesMeta": {"better-sqlite3": {"built": true}}` to the top-level object in `package.json`. Run `yarn install` to create the lockfile, `yarn install --immutable` to verify it, and `yarn test`. [Yarn settings](https://yarnpkg.com/configuration/yarnrc#nodeLinker) · [Allow a specific dependency](https://yarnpkg.com/configuration/manifest#dependenciesMeta.built)

In PowerShell, after installing with your package manager, run the three lines from the test block that set `NODE_ENV`, run `node --test`, and remove the variable.

[Full article](article/ARTICLE.en.md) · [Practical example](examples/README.en.md) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
