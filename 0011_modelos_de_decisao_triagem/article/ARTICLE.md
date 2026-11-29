# O bug caiu no time errado. Use um modelo de decisão para triar issues

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

O dashboard do Agregador mostra os quatro resultados da busca anterior. A requisição da segunda busca já devolveu os dois artigos corretos. Se o primeiro encaminhamento for para a API só porque a issue menciona HTTP, a pessoa responsável vai repetir uma verificação que o relato já fez.

A pergunta que vale automatizar é **quem deve olhar a primeira evidência?** O exercício usa o [Agregador do artigo 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.md) e separa a triagem do diagnóstico. A saída serve para sugerir um rótulo ou uma fila que alguém pode conferir na própria issue.

## Defina opções que correspondem ao trabalho

| Opção | Evidência que aponta para a fila |
| --- | --- |
| `frontend` | A API devolve os dados esperados, mas a tela mostra resultados antigos ou incorretos. |
| `api` | Uma chamada HTTP direta reproduz um status, filtro ou formato incorreto. |
| `feed-ingestion` | A fonte RSS tem os itens, mas a importação termina sem persistir o conteúdo esperado. |
| `human-review` | Faltam os passos para repetir ou as evidências se contradizem. |

Uma regra por palavras-chave seria barata, mas os três primeiros relatos podem mencionar “lista”, “artigo” ou “busca”. Um modelo de decisão recebe a descrição inteira, uma pergunta e as opções. O campo `choice` identifica a candidata, enquanto `probabilities` distribui a pontuação entre as opções. Laya permite testar esse contrato localmente. Jev expõe uma pergunta do tipo `choice` pela API. [Laya](https://github.com/NandhaKishorM/laya) · [TypeSafe Choice](https://docs.typesafe.ai/primitives/choice)

O contrato do exemplo fica em [`choice.json`](../examples/choice.json). A aplicação aceita uma candidata se a maior pontuação atingir 0,70 e superar a segunda por pelo menos 0,15. A distribuição precisa conter todas as opções previstas. Recusa do modelo, resposta inválida ou baixa separação levam a `human-review`. Os números são parâmetros didáticos. Para escolher valores de produção, use erros e custos observados na sua própria fila.

## Show-Me-The-Code

Da raiz do repositório, rode com Python 3.10 ou posterior.

```bash
python3 tools/decision_labs.py issue --case stale-search
python3 tools/decision_labs.py issue --case no-reproduction
```

No primeiro caso, `proposal` e `action` são `frontend`. No segundo, a candidata ainda é `frontend`, mas a ação é `human-review` e o motivo é `low_score_or_margin`. A [coleção de exemplos](../examples/cases.json) inclui também um filtro HTTP errado, uma falha de importação e uma abstenção explícita. O modo padrão desses comandos reexecuta respostas escritas para o exercício. Os resultados comprovam a política do programa.

O primeiro caso já contém o comparativo entre API e tela. Para ir além do rótulo, confira o corpo da resposta antes de abrir o debugger do navegador. No caso sem reprodução, peça uma busca exata, o resultado esperado e o observado. O [roteiro do 0010](../../0010_playwright_mcp_agregador/examples/scenario.md) mostra como coletar parte dessa evidência em uma cópia do Agregador.

## Troque a resposta controlada por um modelo

```bash
python3 -m venv .venv
.venv/bin/python -m pip install 'laya==0.5.6'
.venv/bin/python tools/decision_labs.py issue --backend laya --case stale-search
python3 tools/decision_labs.py issue --backend jev --case stale-search
```

O Laya baixa pesos na primeira rodada e usa o checkpoint multilíngue. Para Jev, configure `TYPESAFE_API_KEY` no ambiente. Use dados sintéticos para as primeiras chamadas e só envie títulos e descrições que a equipe autoriza compartilhar com o provedor. Compare `proposal`, `action` e `reason` ao trocar de backend. A rodada real pode divergir do exemplo controlado.

Na execução local com Laya 0.5.6, `stale-search` propôs `frontend`, mas ficou em `human-review` pela política de pontuação. O caso `no-reproduction` propôs `api` e também foi para revisão. São resultados da amostra fictícia. Eles dão dois exemplos de como ler a diferença entre a proposta e a ação.

## Experimente em paralelo com a triagem humana

Copie o objeto `input` de um caso para um arquivo local. Substitua `title` e `description` por um relato anonimizado e use `--input caminho.json --backend laya`. Rode primeiro em paralelo à triagem manual e verifique onde os rótulos divergem. Conte separadamente sugestões erradas, casos enviados a revisão e reatribuições após o primeiro encaminhamento. Para uma issue sem sinais suficientes, uma pergunta bem feita pode poupar mais tempo que um rótulo automático.

O CLI devolve uma prévia em JSON. Quando a equipe estiver pronta para integrar ao GitHub, mapeie as opções do laboratório aos rótulos mantidos no repositório e faça a aceitação da sugestão por uma pessoa. [Rótulos no GitHub](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels)

No [0022 da Academy IA](https://github.com/pathbit/pathbit-academy-ai/tree/master/0022_avaliacao_decisoes) você pode reproduzir uma avaliação com gabarito e amostra reservada. O próximo artigo desta série usa decisões tipadas depois que a correção virou PR. [0012 · Quais testes rodar neste PR?](../../0012_modelos_de_decisao_testes_pr/article/ARTICLE.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
