# Trace a coding request through an inference gateway

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/article/ARTICLE_LINKEDIN.es.md)

A model listed by a gateway can still fail when a coding client starts streaming or requests a tool. The updated ClaudeGravity article separates evidence from the client, gateway, and provider.

## Prerequisites

See the official installation links in the [module guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/README.en.md).

## Check permission, route, and behavior

The client prepares a request, the gateway resolves and translates it, and the provider applies access and quota rules. First check the authorized route and API key. Then verify the resolved Messages path, a short streamed response, and one harmless tool call in a disposable project.

The original Antigravity login integration is historical. Google directs third-party agents using Gemini to an official API key from Google AI Studio or Gemini Enterprise. Use the gateway or client configuration supported by your authorized account. [Google Antigravity FAQ](https://antigravity.google/docs/faq) · [Claude Code gateway connection methods](https://code.claude.com/docs/en/llm-gateway-connect).

## Show-Me-The-Code

### Option 1. Follow the module guide

[module guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/README.en.md)

### Option 2. Try the isolated example

[practical example](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/examples/README.en.md)

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/article/ARTICLE.en.md)

### How to verify the result

The probe receives two HTTP `200` responses. It accepts a Boolean `requireLogin` and rejects the same field as a string. The test also checks that `--somente-saude` exits without requesting a key. Endpoint health is a separate check from inference.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/article/ARTICLE.en.md#how-to-verify-the-result).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
