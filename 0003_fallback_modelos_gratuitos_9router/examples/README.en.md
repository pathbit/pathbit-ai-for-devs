# Practical example

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

> **Compatibility.** The original catalog and preconfigured combos describe a historical 9Router installation. Use providers and credentials that your workspace is authorized to use. Google documents API credentials from Google AI Studio or Gemini Enterprise for third-party agents using Gemini. Google identifies use of an Antigravity login through third-party tools as a violation of its terms. [Google Antigravity FAQ](https://antigravity.google/docs/faq) · [Gemini API key guide](https://ai.google.dev/gemini-api/docs/api-key).

## Prerequisites

- [9Router](https://github.com/decolua/9router) for testing a configured catalog. Follow its release installation guide.
- An authorized API credential and a documented model name for each external route you intend to test. For a local route, prepare the model and runtime first. [Ollama downloads](https://ollama.com/download).
- Optional. [Claude Code](https://code.claude.com/docs/en/setup) for exercises with a coding client.

## Quick start

Use a controlled test gateway or stub with two synthetic routes A and B. Configure A to return 429 before the first response chunk and B to return a short text. Record which route completed. Next, simulate A returning a partial chunk before it fails. Confirm the client reports an incomplete stream and parks any retry involving a tool with effects for human review. Use a separate experiment to send a harmless read-only tool call.

[Module guide](../README.en.md) · [Full article](../article/ARTICLE.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
