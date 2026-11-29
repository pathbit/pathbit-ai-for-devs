# 0012 · Quais testes rodar neste pull request?

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Use os caminhos do Git para manter os testes obrigatórios e uma decisão tipada para sugerir cobertura extra.

## Início rápido

Use [Python 3.10 ou posterior](https://www.python.org/downloads/) na raiz do repositório. No Windows, use `py -3` no lugar de `python3`. Os comandos reexecutam respostas controladas e usam somente a biblioteca padrão.

```bash
python3 tools/decision_labs.py pr --case favorite-route
python3 tools/decision_labs.py pr --case persisted-data
```

O primeiro plano combina `api-tests` e `browser-smoke`. No segundo caso, o caminho de dados exige `full`.

Para executar os testes indicados pelo plano, use a preparação do [Agregador](../0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.md) e do [navegador com base descartável](../0010_playwright_mcp_agregador/README.md).

## Modelos reais

Siga a [instalação de Laya, Ollama e Jev no 0011](../0011_modelos_de_decisao_triagem/README.md).

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py pr --case favorite-route --backend laya --require-inference
python3 tools/decision_labs.py pr --case favorite-route --backend ollama --require-inference
python3 tools/decision_labs.py pr --case favorite-route --backend jev --require-inference
```

## Material do módulo

- [Artigo completo](article/ARTICLE.md)
- [Pergunta e opções](examples/choice.json)
- [Entradas, respostas controladas e resultados esperados](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
