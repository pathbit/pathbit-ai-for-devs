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

### 1. Compare os quatro casos controlados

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

### 2. Teste o mesmo pedido com um modelo real

Após configurar os modelos no [0011](../../0011_modelos_de_decisao_triagem/README.md), execute um ou ambos os comandos. A saída deve ter uma `proposal` válida, nenhum `inference_error` e `action: clarify`.

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py spec --case ambiguous-export --backend laya --require-inference
python3 tools/decision_labs.py spec --case ambiguous-export --backend ollama --require-inference
```

Na rodada real de `ambiguous-export`, o Laya 0.5.6 propôs `reproduce`. A aplicação manteve `clarify` porque faltava um critério de aceitação. A mesma regra explica o resultado com a resposta controlada.

### 3. Rode com uma entrada editável

O comando prepara uma cópia editável do objeto `input`. Sem alterações, a saída volta com `action: clarify`. Se adicionar um critério testável, confira a nova proposta e revise o próximo passo.

```bash
lab="$(mktemp -d)"
python3 - "$lab/request.json" <<'PY'
import json
from pathlib import Path
import sys

fixtures = Path("0013_modelos_de_decisao_specs/examples/cases.json")
request = json.loads(fixtures.read_text(encoding="utf-8"))["ambiguous-export"]["input"]
Path(sys.argv[1]).write_text(json.dumps(request, ensure_ascii=False), encoding="utf-8")
PY
.venv/bin/python tools/decision_labs.py spec --input "$lab/request.json" --backend laya --require-inference
```

## Transforme a ação em uma tarefa revisável

Para `clarify`, peça a quem abriu a demanda dois exemplos de saída e qual conjunto de favoritos entra no arquivo. Para `reproduce`, prepare a menor sequência com resultado esperado e observado. Se a reprodução já existe, preferencialmente linke a execução ou o teste que falha. Para `draft-plan`, peça um plano curto com arquivos prováveis, critérios de aceite e uma verificação por critério. O [guia de OpenSpec do 0006](../../0006_openspec_claude_code/README.md) mostra como organizar essa etapa no repositório.

O CLI imprime o próximo passo em JSON. Na rotina de desenvolvimento, use a prévia na issue, em uma revisão de requisitos ou antes da sessão do agente. Essa pausa é pequena. Descobrir uma regra de produto depois que o patch já existe costuma exigir mudanças em código, testes e documentação.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
