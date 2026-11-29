# Laboratórios complementares

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Estes exercícios aplicam contratos, revisão, fixtures e técnicas de confiabilidade a mudanças pequenas que você pode executar localmente.

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/) e [Git](https://git-scm.com/downloads/).

- [Revisão Git com escopo verificável](0007_revisao_git_com_escopo/README.md)
- [Fixtures reproduzíveis para testes de integração](0008_fixtures_reproduziveis/README.md)
- [Contexto mínimo para tarefas de agentes](0010_contexto_minimo/README.md)
- [Logs de ferramentas com campos limitados](0011_logs_sem_dados_sensiveis/README.md)
- [Replay de chamadas de ferramentas](0012_replay_de_ferramentas/README.md)
- [0013 - Compatibilidade de contratos de ferramentas](0013_contratos_de_ferramentas/README.md)
- [0014 - Retentativas sem duplicar efeitos](0014_retentativas_idempotentes/README.md)
- [0015 - Execução em sombra para comparar decisões de agentes](0015_execucao_em_sombra/README.md)

Na trilha principal, siga o [OpenSpec no Agregador](../0006_openspec_claude_code/README.md) ou compare rotas com [OpenCode e Ollama](../0009_opencode_9router_ollama/README.md).

## Como verificar

Na raiz do repositório, execute os testes locais.

```bash
python3 tools/test_engineering_articles.py -v
python3 tools/test_reliability_articles.py -v
```

As duas suítes devem terminar com `OK`.

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
