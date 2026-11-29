# Exemplo prático - Retentativas sem duplicar efeitos

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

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

Compare as duas saídas inconclusivas. Só a ferramenta de teste sabe quantas gravações ocorreram. Em produção, decida com o comprovante ou uma consulta de estado, mantendo o mesmo identificador durante a investigação.

[Guia do laboratório](../README.md) · [Artigo completo](../article/ARTICLE.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
