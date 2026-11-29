# Retentativas sem duplicar efeitos

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Um agente pede uma reserva de inventário e recebe timeout. A reserva pode ter sido gravada mesmo assim. Se o agente gerar um ID novo na tentativa seguinte, a ferramenta pode contar a mesma intenção duas vezes.

## Pré-requisitos obrigatórios

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/). A CLI usa a biblioteca padrão e roda offline. No Windows, use `py -3` no lugar de `python3`.

## Mantenha a identidade da operação durante a retentativa

O chamador gera um ID por intenção e o reutiliza enquanto tenta obter confirmação. No caso padrão, a ferramenta grava a reserva e perde o comprovante. A segunda chamada recupera o ID já registrado. O mesmo ID com quantidade diferente é um conflito.

## Trate confirmação ausente como estado em aberto

O exemplo limita o número de chamadas e devolve `unconfirmed` quando o orçamento acaba. Compare perda de resposta após gravação com indisponibilidade antes da gravação. A resposta ao agente é inconclusiva nos dois casos. Em um serviço real, consulte o estado registrado pelo mesmo ID e aplique prazos e orçamento de retries.

## O mesmo timeout pode esconder dois estados

Com `--attempts 1`, a ferramenta grava a reserva e a confirmação se perde. Com `--scenario unavailable`, a reserva sequer chega a ser gravada. Os dois caminhos retornam `unconfirmed`. O campo `effects` torna a diferença visível no simulador. Em produção, consulte um recibo autoritativo com a mesma chave antes de afirmar para o usuário que a reserva existe ou refazê-la como uma operação nova.

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](../README.md)

O cenário padrão confirma em duas tentativas, com uma única reserva. Com uma tentativa, o resultado é `unconfirmed` e ainda há um efeito. No cenário `unavailable`, o resultado também é `unconfirmed` e o simulador registra zero efeitos.

### Opção 2. Confira o caso isolado

Execute este teste na raiz do repositório.

```bash
python3 tools/test_reliability_articles.py -k retry -k unconfirmed -k idempotency
```

[Código do laboratório](../src/retry_tool.py) · [Testes automatizados](../../../tools/test_reliability_articles.py) · [Exemplo prático](../examples/README.md)

### Como conferir o resultado

Compare as duas saídas inconclusivas. Só a ferramenta de teste sabe quantas gravações ocorreram. Em produção, decida com o comprovante ou uma consulta de estado, mantendo o mesmo identificador durante a investigação.

## Referências e continuidade

[Capítulo anterior](../../0013_contratos_de_ferramentas/article/ARTICLE.md) · [Amazon Builders’ Library](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) · [Continue no catálogo da trilha](../../../README.md)

Próximo artigo · [Execução em sombra para comparar decisões de agentes](../../0015_execucao_em_sombra/article/ARTICLE.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
