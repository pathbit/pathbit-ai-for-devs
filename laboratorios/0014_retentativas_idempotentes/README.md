# 0014 - Retentativas sem duplicar efeitos

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Um agente pede uma reserva de inventário e recebe timeout. A reserva pode ter sido gravada mesmo assim. Se o agente gerar um ID novo na tentativa seguinte, a ferramenta pode contar a mesma intenção duas vezes.

## Pré-requisitos obrigatórios

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/). A CLI usa a biblioteca padrão e roda offline. No Windows, use `py -3` no lugar de `python3`.

## Início rápido

Na pasta do laboratório, execute.

```bash
python3 src/retry_tool.py
```

Os casos de falha abaixo retornam código de saída 1 de propósito.

```bash
python3 src/retry_tool.py --attempts 1
python3 src/retry_tool.py --scenario unavailable
```

O cenário padrão confirma em duas tentativas, com uma única reserva. Com uma tentativa, o resultado é `unconfirmed` e ainda há um efeito. No cenário `unavailable`, o resultado também é `unconfirmed` e o simulador registra zero efeitos.

## Como conferir o resultado

Compare as duas saídas inconclusivas. Só a ferramenta de teste sabe quantas gravações ocorreram. Em produção, decida com o comprovante ou uma consulta de estado, mantendo o mesmo identificador durante a investigação.

Execute este teste na raiz do repositório.

```bash
python3 tools/test_reliability_articles.py -k retry -k unconfirmed -k idempotency
```

[Artigo completo](article/ARTICLE.md) · [Código do laboratório](src/retry_tool.py) · [Exemplo prático](examples/README.md) · [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post para LinkedIn](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
