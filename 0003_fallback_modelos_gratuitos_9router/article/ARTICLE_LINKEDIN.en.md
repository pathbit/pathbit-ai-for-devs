# Test a fallback policy before trusting a second model

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/article/ARTICLE_LINKEDIN.es.md)

A request fails before the first response chunk. Another request stops after a tool result has already affected your application. Each needs its own retry decision.

## Prerequisites

See the official installation links in the [module guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/README.en.md).

## Define what can be retried

Use documented model IDs and approved provider credentials. Test text, streaming, and a small read-only tool call against each route. A fallback can try a compatible route when time and cost budgets allow. A partial stream belongs in a separate test.

The original 9Router combo list is historical. Choose routes from current approved catalogs. The practical example uses controlled responses from two routes and signals when a tool with effects needs review before a retry.

## Show-Me-The-Code

### Option 1. Follow the module guide

[module guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/README.en.md)

### Option 2. Try the isolated example

[practical example](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/examples/README.en.md)

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/article/ARTICLE.en.md)

### How to verify the result

The first simulated route returns `429`, and the second replies in SSE. The probe preserves the first failure and recognizes the second response’s text. This checks how the local client reads each level. Gateway failover is covered by the integration exercise with authorized routes.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/article/ARTICLE.en.md#how-to-verify-the-result).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
