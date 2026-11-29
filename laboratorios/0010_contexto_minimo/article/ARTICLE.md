# Contexto mínimo para tarefas de agentes

**Português (Brasil)** · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

![Um chamado vira um pacote com tarefa, critérios e campos opcionais dentro de um orçamento](../assets/00_cover_minimal_context.png)

Um chamado de atendimento pode incluir a descrição de um erro, conversas internas, anotações e critérios de aceite. Para pedir que um agente corrija a lista de faturas, envie a tarefa e as condições que o teste precisa demonstrar. Um pacote pequeno e revisável torna explícito o que foi entregue ao agente.

## Pré-requisitos

- [Python 3.10 ou posterior](https://www.python.org/downloads/). É a única instalação obrigatória. Para uma instalação nova, use a atualização mais recente da série 3.14.
- [Guia do módulo](../README.md#pré-requisitos).

## Defina o conteúdo que precisa chegar inteiro

O [script do laboratório](../src/build_context.py) seleciona `task` e `acceptance_criteria` em todos os pacotes. Os critérios são uma lista de textos que descrevem comportamentos observáveis. Por exemplo, as faturas repetidas deixam uma só linha e o filtro continua aceitando a palavra `região`. O exemplo usa um chamado sintético preparado para compartilhamento. Antes de enviar um chamado real, revise o conteúdo dos campos liberados e troque identificadores ou dados de cliente por exemplos aprovados.

A nota `implementation_note` e a referência `reference` são opcionais. O script tenta a nota primeiro. Se ela ficar fora do limite, ele ainda tenta a referência, que é menor. Novos campos no chamado ficam fora do pacote até que a equipe decida incluí-los na lista.

## Meça a saída que o consumidor recebe

O script gera JSON compacto e serializa em UTF-8, incluindo a quebra de linha final. Ele mede os bytes já codificados, pois caracteres como `ã` ocupam mais de um byte. Um limite de requisição medido em bytes deve ser comparado com a saída efetiva. Para um orçamento de tokens, meça também o prompt completo com a ferramenta de contagem do modelo escolhido. [RFC 8259, codificação de JSON](https://www.rfc-editor.org/rfc/rfc8259.html#section-8.1).

| Limite | Saída observada |
| --- | --- |
| 300 bytes | Tarefa, critérios, nota e referência |
| 200 bytes | Tarefa, critérios e referência, em 171 bytes |
| 140 bytes | Sem pacote, com código de saída `1` |

O limite insuficiente deixa a saída vazia. Um recorte dos critérios poderia produzir um JSON válido e retirar uma condição que o teste precisaria verificar.

## Revise o pacote antes de usar

Salve os critérios de aceite antes de pedir a alteração e use-os de novo na revisão do patch. Se uma falha exigir mais detalhes, acrescente um passo de reprodução sintético a um campo permitido e compare as duas saídas. Revise a lista de campos sempre que mudar o destino dos dados.

## Show-Me-The-Code

### Opção 1. Gere o pacote no seu ambiente

O [guia do módulo](../README.md) usa o limite de 200 bytes e indica como rodar os testes.

### Opção 2. Varie o limite no laboratório isolado

No [exemplo prático](../examples/README.md), compare 300, 200 e 140 bytes. Identifique o primeiro campo opcional que fica de fora e confira o código de saída do pacote que excede o limite.

### Como conferir o resultado

Com 200 bytes, o pacote conserva a tarefa, os critérios e a referência. A nota opcional fica de fora e o teste confere a contagem UTF-8 com a quebra de linha. Quando os campos obrigatórios não cabem, a CLI deve terminar sem produzir um pacote parcial.

[Código do teste](../../../tools/test_engineering_articles.py)

Na raiz do repositório, execute.

```bash
python3 tools/test_engineering_articles.py ContextPacketTests -v
```

## Continue a revisão

O pacote define o que o agente recebe. Depois da execução, use [os critérios de escopo do Git](../../0007_revisao_git_com_escopo/article/ARTICLE.md) para conferir o patch e [o esquema de logs](../../0011_logs_sem_dados_sensiveis/article/ARTICLE.md) para limitar o que vai para os registros.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
