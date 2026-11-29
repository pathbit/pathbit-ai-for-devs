# Laboratórios complementares

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Estes exercícios aplicam contratos, revisão, fixtures e técnicas de confiabilidade a mudanças pequenas que você pode executar localmente.

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/) e [Git](https://git-scm.com/downloads/). O gate do Agregador usa também [Node.js 22 com npm](https://nodejs.org/en/download).

- [Gate de release com critérios de aceite executáveis](0006_gate_de_release_de_contratos/README.md)
- [Revisão Git com escopo verificável](0007_revisao_git_com_escopo/README.md)
- [Fixtures reproduzíveis para testes de integração](0008_fixtures_reproduziveis/README.md)
- [Diagnóstico de CI com relatórios JUnit](0009_diagnostico_ci_com_junit/README.md)
- [Contexto mínimo para tarefas de agentes](0010_contexto_minimo/README.md)
- [Logs de ferramentas com campos limitados](0011_logs_sem_dados_sensiveis/README.md)
- [Replay de chamadas de ferramentas](0012_replay_de_ferramentas/README.md)
- [0013 - Compatibilidade de contratos de ferramentas](0013_contratos_de_ferramentas/README.md)
- [0014 - Retentativas sem duplicar efeitos](0014_retentativas_idempotentes/README.md)
- [0015 - Execução em sombra para comparar decisões de agentes](0015_execucao_em_sombra/README.md)

## Como verificar

Na raiz do repositório, execute os testes locais.

```bash
python3 tools/test_engineering_articles.py -v
python3 tools/test_reliability_articles.py -v
```

As duas suítes devem terminar com `OK`.

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
