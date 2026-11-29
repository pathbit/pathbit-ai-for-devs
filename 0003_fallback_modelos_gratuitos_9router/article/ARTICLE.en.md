# Fallback between authorized 9Router routes

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

> **Compatibility.** The original catalog and preconfigured combos describe a historical 9Router installation. Use providers and credentials that your workspace is authorized to use. Google documents API credentials from Google AI Studio or Gemini Enterprise for third-party agents using Gemini. Google identifies use of an Antigravity login through third-party tools as a violation of its terms. [Google Antigravity FAQ](https://antigravity.google/docs/faq) · [Gemini API key guide](https://ai.google.dev/gemini-api/docs/api-key).

Plan a bounded cascade of models for a coding client. Measure which routes can complete a request, and handle stream interruption and tool effects explicitly.

## Prerequisites

- [9Router](https://github.com/decolua/9router) for testing a configured catalog. Follow its release installation guide.
- An authorized API credential and a documented model name for each external route you intend to test. For a local route, prepare the model and runtime first. [Ollama downloads](https://ollama.com/download).
- Optional. [Claude Code](https://code.claude.com/docs/en/setup) for exercises with a coding client.

## Choose routes by compatibility and cause

A fallback cascade tries the next eligible route when an error follows the defined policy. Give each route an explicit provider, authorized project, model ID, cost ceiling, context and output limit, and expected tool support. Choose separate names for virtual combos and provider/model IDs. The historical article lists nine sources and uses five in its reference configuration. That record is a historical comparison. Check the current vendor catalogs, limits and account rights before selecting a plan.

| Signal | What the policy does |
| --- | --- |
| Route returns 429 before any output | Honor provider backoff guidance and try a compatible approved route if the request budget allows. |
| Authentication or configuration error | Record and repair the credential or route. Retrying the same configuration repeats the fault. |
| Stream stops after output started | Mark the result incomplete. Handle a fresh request explicitly according to the product contract. |
| Tool already caused an effect | Check its state or use the validated idempotency contract before repeating it. |
| All eligible routes fail | Emit a bounded diagnostic and return failure to the caller. |

## Test the full session

Check the gateway's resolved Messages path, including how the client appends `/v1/messages`. Confirm each candidate with text, streaming and an approved tool call. A route that can answer a ping may have a smaller context limit or different tool behavior. A local model requires downloaded weights and enough memory and compute for the intended task. [9Router project documentation](https://github.com/decolua/9router) · [Ollama documentation](https://docs.ollama.com/).

## Budget retries per request

Record attempts, elapsed time, and transition reason without sending source content or credentials to metrics or logs. Enforce a combined deadline and stop when it expires. Define a separate rule for streaming and test it with a controlled response. Before applying the policy in a real project, verify billing and the exact route selected for each retry. The [gateway article](../../0002_claude_gravity_utilizando_9router/article/ARTICLE.en.md) describes request-path and provider diagnostics. [The OpenCode lab](../../0009_opencode_9router_ollama/article/ARTICLE.md) uses a local server with predetermined responses.

## Show-Me-The-Code

### Option 1. Follow the module guide

[Module guide](../README.en.md).

### Option 2. Try in an isolated environment

Use a controlled project and compare the result with the exercise steps. [Practical example](../examples/README.en.md).

### How to verify the result

The first simulated route returns `429`, and the second replies in SSE. The probe preserves the first failure and recognizes the second response’s text. This checks how the local client reads each level. Gateway failover is covered by the integration exercise with authorized routes.

[Test source](../../tools/test_architecture_and_sizing.py)

Run from the repository root.

```bash
python3 tools/test_architecture_and_sizing.py -k test_fallback_probe
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
