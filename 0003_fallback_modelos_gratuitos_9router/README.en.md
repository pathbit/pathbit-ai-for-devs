# Fallback between authorized 9Router routes

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

> **Compatibility.** The original catalog and preconfigured combos describe a historical 9Router installation. Use providers and credentials that your workspace is authorized to use. Google documents API credentials from Google AI Studio or Gemini Enterprise for third-party agents using Gemini. Google identifies use of an Antigravity login through third-party tools as a violation of its terms. [Google Antigravity FAQ](https://antigravity.google/docs/faq) · [Gemini API key guide](https://ai.google.dev/gemini-api/docs/api-key).

Plan a bounded cascade of models for a coding client. Measure which routes can complete a request, and handle stream interruption and tool effects explicitly.

## Prerequisites

- [9Router](https://github.com/decolua/9router) for testing a configured catalog. Follow its release installation guide.
- An authorized API credential and a documented model name for each external route you intend to test. For a local route, prepare the model and runtime first. [Ollama downloads](https://ollama.com/download).
- Optional. [Claude Code](https://code.claude.com/docs/en/setup) for exercises with a coding client.

## Quick start

1. Choose two authorized routes and confirm their quotas, costs, and compatible tools.
2. Check each route independently, then configure a priority combo. The reference combo resolver treats an identifier containing `/` as a provider/model route. Confirm combo naming in your installed version.
3. In a test workspace, use controlled responses to exercise a rate limit before streaming and an interruption after streaming begins. Capture the route, outcome, and retry count.

Treat cost and tool compatibility as part of the route contract. If no route completed, report the failure with the observed reasons.

[Full article](article/ARTICLE.en.md) · [Practical example](examples/README.en.md) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
