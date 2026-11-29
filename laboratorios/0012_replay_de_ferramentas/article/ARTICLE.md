# Replay de chamadas de ferramentas

**Português (Brasil)** · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

![Um cenário sintético permite comparar o nome, os argumentos e a ordem das chamadas](../assets/00_cover_tool_replay.png)

Em um fluxo de inventário, o depósito da segunda chamada vem da resposta da primeira. Quando o resultado final muda, reproduza a sequência com entradas e respostas fixas. Assim você consegue localizar se o fluxo pediu a ferramenta errada, trocou um argumento ou encerrou cedo demais.

## Pré-requisitos

- [Python 3.10 ou posterior](https://www.python.org/downloads/). É a única instalação obrigatória. Para uma instalação nova, use a atualização mais recente da série 3.14.
- [Guia do módulo](../README.md#pré-requisitos).

## Passe a ferramenta ao fluxo como uma dependência

O [script do laboratório](../src/replay_tools.py) recebe um objeto chamável no lugar em que o fluxo consulta as ferramentas. O fluxo pede `lookup_product` com o SKU e depois chama `count_available` com o SKU e o depósito retornado. O objeto de replay responde usando a próxima etapa da fixture local.

Uma fixture de versão `1` descreve nome, argumentos e resultado para cada etapa. Esse desenho usa a mesma ideia de substituir uma dependência durante um teste e verificar os argumentos das chamadas. [Biblioteca `unittest.mock` do Python](https://docs.python.org/3/library/unittest.mock.html).

## Compare cada chamada e verifique o fim

O replay compara o nome da ferramenta e o dicionário de argumentos da posição atual. A ordem das chaves de um objeto JSON não interfere na comparação. A ordem das chamadas faz parte do teste. Ao terminar, `finish()` exige que todas as etapas tenham sido consumidas.

| Resultado | Significado | Saída |
| --- | --- | --- |
| `matched` | As chamadas coincidem e a fixture foi consumida | `0` |
| `unexpected-call` | Nome ou argumentos divergem na posição indicada | `1` |
| `extra-call` | O fluxo fez outra chamada após o fim da fixture | `1` |
| `unused-step` | O fluxo terminou antes da próxima etapa esperada | `1` |
| Diagnóstico fixo em stderr | A gravação ou os dados consumidos pelo fluxo estão inválidos | `2` |

## Mude só uma resposta para observar a divergência

O caso inicial devolve `lab-west` na busca do produto, usa esse depósito no segundo passo e apresenta sete unidades. O segundo caso devolve `lab-east` no primeiro passo e mantém `lab-west` no argumento esperado pelo segundo. O replay para na chamada 2 e publica apenas estado, posição e motivo.

Verifique também o resultado final. Se a contagem registrada mudar de sete para oito, as chamadas ainda podem coincidir. A asserção da contagem em [`ToolReplayTests`](../../../tools/test_engineering_articles.py) cobre esse contrato do exemplo. Mantenha testes de integração próprios para disponibilidade, latência e efeitos no serviço real.

## Show-Me-The-Code

### Opção 1. Faça o replay no seu ambiente

O [guia do módulo](../README.md) usa a sequência válida e indica como rodar os testes.

### Opção 2. Reproduza uma divergência no laboratório isolado

No [exemplo prático](../examples/README.md), compare os dois arquivos e reproduza a divergência entre depósitos. Para exercitar uma divergência na primeira chamada, troque `--sku BOOK` por `--sku PEN` na sequência válida.

### Como conferir o resultado

A gravação compatível devolve a quantidade 7. Ao mudar o depósito retornado, a segunda chamada diverge e o relatório aponta a posição dessa chamada. O teste distingue uma sequência diferente de um resultado inválido.

[Código do teste](../../../tools/test_engineering_articles.py)

Na raiz do repositório, execute.

```bash
python3 tools/test_engineering_articles.py ToolReplayTests -v
```

## Continue a revisão

Comece por [fixtures reproduzíveis](../../0008_fixtures_reproduziveis/article/ARTICLE.md) para manter as entradas estáveis. Use [logs com campos limitados](../../0011_logs_sem_dados_sensiveis/article/ARTICLE.md) para manter a evidência operacional separada da fixture sintética.

---

Próximo artigo · [Compatibilidade de contratos de ferramentas](../../0013_contratos_de_ferramentas/article/ARTICLE.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
