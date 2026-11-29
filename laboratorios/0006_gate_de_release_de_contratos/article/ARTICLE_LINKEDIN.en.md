# Make release decisions from executable HTTP contracts

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/article/ARTICLE_LINKEDIN.es.md)

The server returns HTTP 200 twice. Did the second import store duplicates? Read the counts and the persisted result before promoting the release.

## Prerequisites

See the official installation links in the [module guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/README.en.md).

## Treat each outcome as a release contract

The gate starts the real Express application against a new SQLite database and serves an RSS fixture on loopback. The first import creates two articles, the second creates zero, and the digest confirms that two persisted.

The suite verifies nine contracts, including cache reuse, accented search, invalid pagination, and favorites. Store the JSON report with the candidate commit. An incomplete run or any failed contract blocks promotion.

## Show-Me-The-Code

### Option 1. Follow the module guide

[module guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/README.en.md)

### Option 2. Try the isolated example

[practical example](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/examples/README.en.md)

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/article/ARTICLE.en.md)

### How to verify the result

The gate starts the aggregator with temporary SQLite and a synthetic feed. The second import must preserve the article count, and invalid pagination must return `422`. The exit code reports whether the contracts passed.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/article/ARTICLE.en.md#how-to-verify-the-result).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
