# ClaudeGravity and API gateway routing for coding agents

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

> **Compatibility.** The original publication documented the ClaudeGravity integration as it existed during the experiment. The connector, model aliases, benchmarks, and screenshots are historical. Google documents API credentials from Google AI Studio or Gemini Enterprise for third-party agents using Gemini. Google identifies use of an Antigravity login through third-party tools as a violation of its terms. [Google Antigravity FAQ](https://antigravity.google/docs/faq) · [Gemini API key guide](https://ai.google.dev/gemini-api/docs/api-key).

Study how a coding client, a gateway, and an inference provider interact. Use documented APIs and an approved provider account when reproducing the gateway pattern.

## Prerequisites

- [Claude Code](https://code.claude.com/docs/en/setup) for an authorized client session.
- An authorized Messages-compatible route and its gateway key. Check which clients and models the gateway actually supports. [Claude Code gateway documentation](https://code.claude.com/docs/en/llm-gateway-connect).
- Optional for a self-hosted test gateway. [Docker with Compose](https://docs.docker.com/compose/install/) and the [9Router release instructions](https://github.com/decolua/9router).

## Quick start

1. Select a provider endpoint and model documented for your authorized workspace.
2. For a gateway that supports Claude Code, follow its client configuration and authentication instructions. Use a local project configuration and keep the credential outside version control.
3. Send a short synthetic text request. Check the selected route and response in the gateway's restricted diagnostics.

To use Gemini with an external coding agent, obtain an official API credential and choose a client or approved endpoint with a documented Gemini integration. Confirm provider charges and limits from that API.

[Full article](article/ARTICLE.en.md) · [Practical example](examples/README.en.md) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
