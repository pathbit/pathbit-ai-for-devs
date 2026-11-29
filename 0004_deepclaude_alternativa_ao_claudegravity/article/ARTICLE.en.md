# DeepClaude with DeepSeek and OrcaRouter

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

Connect a local Claude Code session to a provider that documents Anthropic Messages compatibility. This module provides separate, versioned examples for DeepSeek's API and OrcaRouter.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/) for the local verifier.
- For online requests, [Claude Code](https://code.claude.com/docs/en/setup) and an authorized key from [DeepSeek Platform](https://platform.deepseek.com/sign_in) or [OrcaRouter](https://www.orcarouter.ai/login). Check model access, allowed data use, and billing before the first request.

## Choose an API and check the current catalog

| Route | Messages base from the example | What to verify |
| --- | --- | --- |
| DeepSeek Platform | `https://api.deepseek.com/anthropic` | API key, current model ID, available balance, Messages support. |
| OrcaRouter | `https://api.orcarouter.ai` | API key, model catalog, account eligibility and changing limits. |

The client appends `/v1/messages`. Use the base documented for the Messages protocol. The OpenAI-compatible URL can use a different prefix. DeepSeek documents use in Claude Code and its current model mapping. OrcaRouter publishes protocol-specific base URLs and a live model catalog. Model availability, free access, pricing, and context length are account and time dependent. [DeepSeek and Claude Code](https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code/) · [OrcaRouter protocol URLs](https://www.orcarouter.ai/switch/openrouter/) · [OrcaRouter models](https://www.orcarouter.ai/models).

## Keep settings scoped to the test

Claude Code uses managed settings, session arguments, local project settings, shared project settings, and user settings. Managed restrictions can apply across scopes. The files in this module are templates. Copy your chosen template in `examples/.claude/` to the ignored local file and supply the provider credential there. Start with the explicit `--settings .claude/settings.local.json` path inside `examples/` so you can identify the input for this run. [Claude Code settings files and precedence](https://code.claude.com/docs/en/settings).

The reference templates document provider-specific IDs for the default model and subagents, optional picker labels, and mappings for clients that recognize those settings. Verify the model ID received by the provider. Use provider model IDs without a Claude-specific `[1m]` suffix, and read context and output limits from the current provider documentation. Review the active account after switching projects. If you use `/model`, choose the session-only option shown in your build to avoid saving an unintended global default. Test provider-specific features, such as Advisor behavior, separately.

## Distinguish template, wire and live checks

1. The offline verifier checks the JSON, local conventions, and provider path without calling the API. It can flag a global model that looks like a provider-specific ID.
2. A local HTTP probe can verify what the installed client sends. Run `make prova-no-fio ARTIGO=0004` from the repository root with [Make](https://www.gnu.org/software/make/) and the CLI installed. Use the harness with a synthetic project and its loopback endpoint.
3. Run `--online` only when you have selected and configured a provider with an authorized key. Keep TLS verification enabled. A 401 points to credential or permissions, 404 to route/path/model, and 429 to a limit requiring provider-specific handling.

The original test screenshots preserve the behavior observed during the experiment. Use these checks with your actual client version before relying on menu options, mapping, or routing. [Authorized fallback patterns](../../0003_fallback_modelos_gratuitos_9router/article/ARTICLE.en.md).

## Show-Me-The-Code

### Option 1. Follow the module guide

[Module guide](../README.en.md).

### Option 2. Try in an isolated environment

[Practical example](../examples/README.en.md).

### How to verify the result

Both versioned templates must pass. Appending `/v1` to the DeepSeek example’s base URL must report the duplicate suffix. The test runs offline and verifies the configuration before a real call.

[Test source](../../tools/test_architecture_and_sizing.py)

Run from the repository root.

```bash
python3 tools/test_architecture_and_sizing.py -k deepclaude
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
