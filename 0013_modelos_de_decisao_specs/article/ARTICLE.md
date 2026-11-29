# Planejar, reproduzir ou perguntar? Decida antes de pedir código ao agente

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

“Exportar os favoritos do jeito que o pessoal usa na planilha.” Um agente de código pode sugerir CSV, escolher colunas e começar a implementação. Parte do trabalho ainda pertence a quem pediu. O arquivo inclui todos os favoritos ou só os selecionados? A ordem é a da tela? Que cabeçalho permite importar a planilha sem ajustes?

A série já usa especificações executáveis no [0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.md) e no [0006](../../0006_openspec_claude_code/article/ARTICLE.md). Este exercício se encaixa antes deles. Recebe um pedido e sugere **o próximo passo que mais reduz a incerteza**.

## Declare as opções e separe os fatos

| Opção | Primeiro passo |
| --- | --- |
| `draft-plan` | Propor um plano revisável usando critérios e escopo já registrados. |
| `clarify` | Perguntar pela regra, pelo escopo ou pelo resultado esperado ausente. |
| `reproduce` | Construir uma reprodução pequena para uma regressão ainda não verificada. |
| `human-review` | Encaminhar a decisão de impacto à pessoa responsável. |

A pessoa que prepara a entrada informa se a demanda é uma funcionalidade ou bug, se já existe reprodução, quais critérios de aceitação estão registrados e se a mudança envolve migrar dados existentes. O modelo lê o pedido e essas informações para sugerir uma das opções. A política confere os fatos estruturados em uma ordem explícita.

1. Uma migração de dados existentes vai para `human-review`.
2. Um bug sem reprodução vai para `reproduce`.
3. Uma demanda sem critérios de aceitação vai para `clarify`.
4. Com esses pontos atendidos, a proposta validada pode orientar o primeiro passo.

O programa verifica a presença dos critérios. A qualidade continua revisável. “Funciona bem” preenche um campo, mas ainda não explica como confirmar que a entrega funciona. Uma equipe pode melhorar o exercício fazendo a aceitação especificar entrada, ação e resultado observável.

## Show-Me-The-Code

Da raiz do repositório, use Python 3.10 ou posterior.

```bash
python3 tools/decision_labs.py spec --case ambiguous-export
python3 tools/decision_labs.py spec --case export-ready
python3 tools/decision_labs.py spec --case unconfirmed-bug
python3 tools/decision_labs.py spec --case storage-migration
```

| Caso | `proposal` | `action` |
| --- | --- | --- |
| `ambiguous-export` | `draft-plan` | `clarify` |
| `export-ready` | `draft-plan` | `draft-plan` |
| `unconfirmed-bug` | `draft-plan` | `reproduce` |
| `storage-migration` | `draft-plan` | `human-review` |

Os quatro casos repetem uma proposta controlada com pontuação suficiente para aceitação. O que muda é a evidência anexada ao pedido. Em `export-ready`, o pedido informa que os favoritos atuais saem na ordem da tela. Os critérios pedem cabeçalho `title,url` e preservação da ordem. Eles são parte deste cenário fictício. Se for trabalhar no Agregador da série, use a especificação que o [lab do 0006](../../0006_openspec_claude_code/README.md) mantém e compare os campos e casos de borda.

Para rodar inferência sobre um caso, siga a [instalação do Laya no 0011](../../0011_modelos_de_decisao_triagem/README.md). Acrescente `--backend laya` ou use `--backend jev` com a chave configurada. As proteções da aplicação continuam valendo quando a sugestão muda. [Pergunta tipada Choice](https://docs.typesafe.ai/primitives/choice)

Na rodada real de `ambiguous-export`, o Laya 0.5.6 propôs `reproduce`. A aplicação manteve `clarify` porque faltava um critério de aceitação. A mesma regra explica o resultado com a resposta controlada.

## Transforme a ação em uma tarefa revisável

Para `clarify`, peça a quem abriu a demanda dois exemplos de saída e qual conjunto de favoritos entra no arquivo. Para `reproduce`, prepare a menor sequência com resultado esperado e observado. Se a reprodução já existe, preferencialmente linke a execução ou o teste que falha. Para `draft-plan`, peça um plano curto com arquivos prováveis, critérios de aceite e uma verificação por critério. O [guia de OpenSpec do 0006](../../0006_openspec_claude_code/README.md) mostra como organizar essa etapa no repositório.

O CLI imprime o próximo passo em JSON. Na rotina de desenvolvimento, use a prévia na issue, em uma revisão de requisitos ou antes da sessão do agente. Essa pausa é pequena. Descobrir uma regra de produto depois que o patch já existe costuma exigir mudanças em código, testes e documentação.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
