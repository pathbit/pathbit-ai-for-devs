# Practical example

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/) for the local verifier.
- For online requests, [Claude Code](https://code.claude.com/docs/en/setup) and an authorized key from [DeepSeek Platform](https://platform.deepseek.com/sign_in) or [OrcaRouter](https://www.orcarouter.ai/login). Check model access, allowed data use, and billing before the first request.

## Quick start

Pick a provider based on its current documentation. Use the DeepSeek example in the commands below. To try OrcaRouter, choose `settings.local.json.orcarouter.example` as the source file and use its own credential.

```sh
cd 0004_deepclaude_alternativa_ao_claudegravity/examples
cp .claude/settings.local.json.deepseek.example .claude/settings.local.json
```

In PowerShell, use the equivalent copy command.

```powershell
cd 0004_deepclaude_alternativa_ao_claudegravity/examples
Copy-Item .claude/settings.local.json.deepseek.example .claude/settings.local.json
```

Set `ANTHROPIC_AUTH_TOKEN` in the ignored local copy. Keep the original template with its placeholder. Check that the configured model exists in your account and that the base matches the provider's Messages endpoint. Review permissions in this disposable workspace before you launch.

Validate that the local JSON parses. In PowerShell, use `py -3` in place of `python3`.

```sh
python3 -c "import json; json.load(open('.claude/settings.local.json', encoding='utf-8'))"
```


```sh
claude --settings .claude/settings.local.json -p "Reply with one word: OK." --max-turns 1
```

For an optional live API verification, return to the repository root and run the command below. It submits a request under your provider's quota.

```sh
python3 0004_deepclaude_alternativa_ao_claudegravity/src/verify_deepclaude.py --online
```

If the model list or CLI behavior differs, record the Claude Code version and the provider route. A live text response confirms basic inference for that account and moment. Check streaming and harmless tool calls separately when needed.

[Module guide](../README.en.md) · [Full article](../article/ARTICLE.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
