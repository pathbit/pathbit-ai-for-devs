# Practical example

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

> **Compatibility.** The original publication documented the ClaudeGravity integration as it existed during the experiment. The connector, model aliases, benchmarks, and screenshots are historical. Google documents API credentials from Google AI Studio or Gemini Enterprise for third-party agents using Gemini. Google identifies use of an Antigravity login through third-party tools as a violation of its terms. [Google Antigravity FAQ](https://antigravity.google/docs/faq) · [Gemini API key guide](https://ai.google.dev/gemini-api/docs/api-key).

## Prerequisites

- [Claude Code](https://code.claude.com/docs/en/setup) for an authorized client session.
- An authorized Messages-compatible route and its gateway key. Check which clients and models the gateway actually supports. [Claude Code gateway documentation](https://code.claude.com/docs/en/llm-gateway-connect).
- Optional for a self-hosted test gateway. [Docker with Compose](https://docs.docker.com/compose/install/) and the [9Router release instructions](https://github.com/decolua/9router).

## Quick start

Choose a disposable project and an authorized gateway. Record the client build, route name, requested model, and observed HTTP status without collecting credentials or request content. Use a synthetic request first, then a harmless sample tool call if the route documents tool support. Repeat after changing only the configured model. Keep comparison data in the test workspace.

[Module guide](../README.en.md) · [Full article](../article/ARTICLE.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
