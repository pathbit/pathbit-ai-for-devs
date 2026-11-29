# DeepClaude with DeepSeek and OrcaRouter

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Connect a local Claude Code session to a provider that documents Anthropic Messages compatibility. This module provides separate, versioned examples for DeepSeek's API and OrcaRouter.

## Prerequisites

- [Python 3.10 or later](https://www.python.org/downloads/) for the local verifier.
- For online requests, [Claude Code](https://code.claude.com/docs/en/setup) and an authorized key from [DeepSeek Platform](https://platform.deepseek.com/sign_in) or [OrcaRouter](https://www.orcarouter.ai/login). Check model access, allowed data use, and billing before the first request.

## Quick start

From the repository root, validate the example templates offline.

```sh
python3 0004_deepclaude_alternativa_ao_claudegravity/src/verify_deepclaude.py
```

The verifier reads both templates and checks the base URL, placeholder credential, and configured model IDs. A missing active local file is expected for this offline check.

[Full article](article/ARTICLE.en.md) · [Practical example](examples/README.en.md) · [LinkedIn article](article/ARTICLE_LINKEDIN.en.md) · [LinkedIn post](article/POST_LINKEDIN.en.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
