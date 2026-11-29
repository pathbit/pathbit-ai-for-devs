# 0013 · Planejar, reproduzir ou perguntar?

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Escolha a primeira ação do agente de código a partir do pedido e das evidências que acompanham a especificação.

## Início rápido

Use [Python 3.10 ou posterior](https://www.python.org/downloads/) na raiz do repositório. No Windows, use `py -3` no lugar de `python3`. Os comandos reexecutam respostas controladas e usam somente a biblioteca padrão.

```bash
python3 tools/decision_labs.py spec --case ambiguous-export
python3 tools/decision_labs.py spec --case export-ready
python3 tools/decision_labs.py spec --case unconfirmed-bug
python3 tools/decision_labs.py spec --case storage-migration
```

As ações saem, na ordem, como `clarify`, `draft-plan`, `reproduce` e `human-review`.

## Modelos reais

Siga a [instalação de Laya, Ollama e Jev no 0011](../0011_modelos_de_decisao_triagem/README.md).

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py spec --case ambiguous-export --backend laya --require-inference
python3 tools/decision_labs.py spec --case ambiguous-export --backend ollama --require-inference
python3 tools/decision_labs.py spec --case ambiguous-export --backend jev --require-inference
```

## Material do módulo

- [Artigo completo](article/ARTICLE.md)
- [Pergunta e opções](examples/choice.json)
- [Entradas, respostas controladas e resultados esperados](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
