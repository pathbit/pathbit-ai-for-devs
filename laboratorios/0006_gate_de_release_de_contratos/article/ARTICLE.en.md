# Release gate with executable acceptance criteria

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

![A release checklist with tasks moving through verification](../assets/00_capa_gate_release.png)

The lab starts the News Aggregator from article 0005 and verifies its HTTP contracts. The RSS feed, port, and SQLite database are local and disposable. Summarization uses the app's local fallback.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/) to run the gate.
- [Node.js 22 with npm](https://nodejs.org/en/download) to install and start the News Aggregator.

## Turn each criterion into observable behavior

For idempotency, import the same feed twice. Check for two new articles in the first response and zero in the second, then verify the stored total from the digest. A pass requires the correct side effect as well as the HTTP response.

| Contract | Evidence |
| --- | --- |
| Run isolation | The new database starts empty. |
| Import and idempotency | The same RSS feed yields two articles and then zero. |
| Search and classification | The Security filter and the accented search return the expected article. |
| Pagination | An invalid limit returns HTTP 422. |
| Summarization | The second call returns the same text with a cache signal. |
| Favorites | An article enters the filtered list after marking and disappears after removal. |
| Digest | The API counts two articles, one summary, and zero favorites. |

The RSS fixture has a deliberately ambiguous title. The letters `ai` appear inside “Daily newsletter de autenticação”. The expected category is Security. The test catches implementations that choose AI based on a substring before checking the authentication topic.

## Use the running application in an isolated environment

The app uses real Express handlers, an RSS parser, and SQLite. The script serves two synthetic items over loopback and starts the Aggregator on a free port with a temporary database. It verifies persisted state and the cache with external API credentials empty. Add dedicated checks for dashboard interactions, live model quality, and state after restart.

## Make the release decision from evidence

A release advances when the application starts and all nine contracts run and pass. An incomplete run fails the gate. Keep the JSON report and commit ID together when running in CI. To inspect Git scope, continue to [article 0007](../../0007_revisao_git_com_escopo/article/ARTICLE.en.md).

## Show-Me-The-Code

### Option 1. Follow the module guide

[Module guide](../README.en.md).

### Option 2. Try in an isolated environment

[Practical example](../examples/README.en.md).

### How to verify the result

The gate starts the aggregator with temporary SQLite and a synthetic feed. The second import must preserve the article count, and invalid pagination must return `422`. The exit code reports whether the contracts passed.

[Test source](../src/verificar_release.py)

Run from the repository root.

```bash
make test-gate
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
