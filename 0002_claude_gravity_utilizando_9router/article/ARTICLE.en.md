# ClaudeGravity and API gateway routing for coding agents

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

> **Compatibility.** The original publication documented the ClaudeGravity integration as it existed during the experiment. The connector, model aliases, benchmarks, and screenshots are historical. Google documents API credentials from Google AI Studio or Gemini Enterprise for third-party agents using Gemini. Google identifies use of an Antigravity login through third-party tools as a violation of its terms. [Google Antigravity FAQ](https://antigravity.google/docs/faq) · [Gemini API key guide](https://ai.google.dev/gemini-api/docs/api-key).

Study how a coding client, a gateway, and an inference provider interact. Use documented APIs and an approved provider account when reproducing the gateway pattern.

## Prerequisites

- [Claude Code](https://code.claude.com/docs/en/setup) for an authorized client session.
- An authorized Messages-compatible route and its gateway key. Check which clients and models the gateway actually supports. [Claude Code gateway documentation](https://code.claude.com/docs/en/llm-gateway-connect).
- Optional for a self-hosted test gateway. [Docker with Compose](https://docs.docker.com/compose/install/) and the [9Router release instructions](https://github.com/decolua/9router).

## Trace the request through three layers

The coding client manages the workspace, prompt, and tool calls. The gateway authenticates the client, resolves a model identifier, and translates the request and response as needed. The provider authorizes inference, applies quotas, and returns model output. Explicit ownership of each layer helps diagnose 401, 404, or 429 responses.

The historical ClaudeGravity case used 9Router, Claude Code, protocol translation, context compression, and model aliases for different roles. The available catalog came from that gateway. An alias visible through a gateway can differ from the official provider ID and carry different limits. Review the current API catalog and the gateway's own route mapping before configuring a model. [Gemini model documentation](https://ai.google.dev/gemini-api/docs/models).

## Check the protocol and the authentication boundary

For an authorized Claude Code gateway, start with the connection method the gateway documents. A Messages-compatible gateway receives requests on its expected Messages path. Verify the configured base URL and the resolved request path separately to catch a duplicate `/v1`. Claude Code desktop, terminal, and hosted sessions can use different connection methods. Check the intended surface before copying any terminal configuration. [Claude Code gateway documentation](https://code.claude.com/docs/en/llm-gateway-connect).

An HTTP response or a model listing establishes limited evidence. Test a streamed response to completion before relying on streaming. Verify an approved tool call and its result on a disposable project before using coding workflows. A gateway may accept Messages requests while supporting only some tools, features, or client versions.

## Keep operations observable

Record the client version, gateway build, route ID, upstream response status, and timing. Configuration, provider authentication, mapping, and inference each have distinct failure modes. Confirm an authorized key when you see 401. Check the base URL and path for 404. For 429, read the provider or gateway limits and stay within its retry budget. Keep access to gateway operations and logs restricted. [The OpenCode lab](../../0009_opencode_9router_ollama/article/ARTICLE.md) shows how to compare local endpoint paths and status codes.

## Manage multiple routes explicitly

Use project-scoped configuration, an approved credential for each connection, and documented routing rules. Keep test and production routes distinct. Check account rights and cost before adding a route, publish only safe metadata in logs, and plan how to revoke a key. [Fallback policies in article 0003](../../0003_fallback_modelos_gratuitos_9router/article/ARTICLE.en.md).

## Show-Me-The-Code

### Option 1. Follow the module guide

[Module guide](../README.en.md).

### Option 2. Try in an isolated environment

Use a controlled project and compare the result with the exercise steps. [Practical example](../examples/README.en.md).

### How to verify the result

The probe receives two HTTP `200` responses. It accepts a Boolean `requireLogin` and rejects the same field as a string. The test also checks that `--somente-saude` exits without requesting a key. Endpoint health is a separate check from inference.

[Test source](../../tools/test_architecture_and_sizing.py)

Run from the repository root.

```bash
python3 tools/test_architecture_and_sizing.py -k test_gateway_health
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
