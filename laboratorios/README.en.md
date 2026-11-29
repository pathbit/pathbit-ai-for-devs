# Supplementary labs

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

These exercises apply contracts, review, fixtures, and reliability practices to small changes you can run locally.

Install [Python 3.10 or later](https://www.python.org/downloads/) and [Git](https://git-scm.com/downloads/).

- [Git review with verifiable scope](0007_revisao_git_com_escopo/README.en.md)
- [Reproducible fixtures for integration tests](0008_fixtures_reproduziveis/README.en.md)
- [Minimal context for agent tasks](0010_contexto_minimo/README.en.md)
- [Tool logs with restricted fields](0011_logs_sem_dados_sensiveis/README.en.md)
- [Replaying tool calls](0012_replay_de_ferramentas/README.en.md)
- [0013 - Tool contract compatibility](0013_contratos_de_ferramentas/README.en.md)
- [0014 - Retries without duplicate effects](0014_retentativas_idempotentes/README.en.md)
- [0015 - Shadow runs for comparing agent decisions](0015_execucao_em_sombra/README.en.md)

In the main series, try [OpenSpec in the News Aggregator](../0006_openspec_claude_code/README.en.md) or compare model routes with [OpenCode and Ollama](../0009_opencode_9router_ollama/README.en.md).

## How to check the exercises

Run the local tests from the repository root.

```bash
python3 tools/test_engineering_articles.py -v
python3 tools/test_reliability_articles.py -v
```

Both suites should finish with `OK`.

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
