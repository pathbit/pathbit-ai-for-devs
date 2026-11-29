# OpenCode with 9Router and Ollama

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Reuse the gateway from the first articles and add a local endpoint to OpenCode. Verify each session's route and model ID with an OpenAI-compatible probe.

## Quick start

### Prerequisites

- OpenCode 2.4.x and Python 3.10+.
- For the live-service exercise, configure 9Router as shown in the previous articles and download a model in Ollama. The local probe runs on its own.

### Verify routing first

From the repository root, keep the probe running in one terminal.

```bash
python3 0009_opencode_9router_ollama/examples/probe_server.py --port 19809
```

In another terminal, start from the repository root and create a separate directory.

```bash
lab=$(mktemp -d)
cp 0009_opencode_9router_ollama/examples/opencode.json.example "$lab/opencode.json"
cd "$lab"
export PATHBIT_ROUTER_BASE=http://127.0.0.1:19809/router/v1
export PATHBIT_ROUTER_KEY=lab-only
export PATHBIT_OLLAMA_BASE=http://127.0.0.1:19809/local/v1
opencode --standalone run --model router/pathbit-code 'Return only a route receipt.'
opencode --standalone run --model local/qwen2.5-coder:7b 'Return only a route receipt.'
```

The results include `PATHBIT_ROUTER_OK` and `PATHBIT_LOCAL_OK`. Check the probe log to see which paths received the requests. Follow the [live-service exercise](examples/README.en.md) to change the URLs, choose an existing combo, and repeat the check with an Aggregator request.

## Module materials

- [Full article](article/ARTICLE.en.md)
- [Exercise files and walkthrough](examples/README.en.md)
- [LinkedIn article](article/ARTICLE_LINKEDIN.en.md)
- [LinkedIn post](article/POST_LINKEDIN.en.md)
- [Figures and exercise notes](assets/figuras.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
