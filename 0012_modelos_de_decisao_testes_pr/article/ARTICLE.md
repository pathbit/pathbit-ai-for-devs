# Quais testes rodar neste PR? Combine Git, regras e um modelo de decisão

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Um PR muda a rota que remove favoritos no Agregador. Pelo nome do arquivo, a suíte de API é a escolha óbvia. A descrição explica o segundo efeito da mudança. Ao remover o favorito pelo dashboard, o artigo deve sair da lista e o favorito de controle precisa permanecer. O caminho do arquivo e a descrição sustentam verificações diferentes.

A ideia é entregar ao revisor uma lista curta, com a origem de cada teste. As regras do projeto mantêm os testes obrigatórios. A pergunta ao modelo é **qual verificação adicional faz diferença para o efeito descrito?**

## Mapeie as regras que valem em todo PR

O [Agregador do 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.md) tem uma suíte Node que cobre a API e um percurso de navegador no [0010](../../0010_playwright_mcp_agregador/README.md). O laboratório mapeia os arquivos alterados com base no código que o repositório já usa.

| Arquivo alterado | Verificação exigida pelo mapa didático |
| --- | --- |
| `src/routes/favoritos.js` no Agregador | `api-tests` |
| `src/public/index.html` no Agregador | `browser-smoke` |
| `src/db/index.js`, dependências ou caminho sem regra | `full`, os dois testes do exercício |
| `README.md` na raiz, sozinho | Nenhuma das duas verificações do Agregador |

A lista usa a união do que o mapa exige com a sugestão validada. Uma proposta `no-extra-checks` preserva as exigências do mapa. Quando o modelo é selecionado e falha ou apresenta uma resposta incerta, o laboratório propõe as duas verificações. O termo `full` cobre as duas verificações do exemplo. Cada equipe precisa representar seu conjunto real de testes, inclusive as verificações que a organização manda executar em todo PR.

## Show-Me-The-Code

### 1. Confira o plano de testes

Rode na raiz do repositório com Python 3.10 ou posterior.

```bash
python3 tools/decision_labs.py pr --case favorite-route --backend rules
python3 tools/decision_labs.py pr --case favorite-route
python3 tools/decision_labs.py pr --case persisted-data
```

| Rodada | O que olhar | Resultado esperado |
| --- | --- | --- |
| `favorite-route` com regras | `required` e `checks` | A rota alterada exige `api-tests`. |
| `favorite-route` com resposta controlada | `proposal` e `checks` | O modelo do exercício sugere `browser-smoke` e o plano inclui as duas verificações. |
| `persisted-data` com resposta controlada | `proposal`, `coverage` e `reason` | A proposta é `no-extra-checks`. O caminho compartilhado exige `full`. |

### 2. Rode a API e o navegador

Use Node.js 22, npm e Chrome. Na raiz do repositório, instale as dependências e rode a suíte. O resumo deve indicar nove testes aprovados.

```bash
node --version
npm ci --prefix 0005_sdd_do_vibe_coding_a_engenharia_deterministica
npm --prefix 0005_sdd_do_vibe_coding_a_engenharia_deterministica test
```

Para o navegador, abra dois terminais na raiz do repositório. No **terminal A**, crie uma cópia descartável, prepare os dados e deixe o servidor rodando.

```bash
repo="$PWD"
lab="$(mktemp -d)"
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
export HOST=127.0.0.1 PORT=19810 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
npm start
```

Com o servidor rodando, rode no **terminal B**. A saída deve registrar busca, inclusão, persistência depois de recarregar e remoção com preservação do favorito de controle. Encerre o terminal A com Ctrl+C. Para repetir, prepare outra cópia.

```bash
python3 0010_playwright_mcp_agregador/examples/verify_dashboard.py
```

### 3. Compare os dois modelos locais

Instale Laya ou prepare Ollama conforme o guia do [0011](../../0011_modelos_de_decisao_triagem/README.md). Na nossa rodada, Laya acrescentou `browser-smoke`. Qwen propôs `no-extra-checks` e a API permaneceu no plano. Confira `required` e `checks`.

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py pr --case favorite-route --backend laya --require-inference
python3 tools/decision_labs.py pr --case favorite-route --backend ollama --require-inference
```

### 4. Monte o plano de um diff real

Com a branch do PR em checkout e a referência da base atualizada, passe o ancestral comum e o commit da branch. Use o nome da branch de destino do seu PR no lugar de `origin/master` quando for diferente.

```bash
base="$(git merge-base origin/master HEAD)"
python3 tools/decision_labs.py pr --base "$base" --head HEAD \
  --summary "Favorite behavior change"
```

O exercício lê nomes de arquivo de dois commits com `git diff`. A saída usa separação por byte nulo para preservar espaços. A detecção de renome é desativada para que um arquivo movido entre áreas apareça nos dois caminhos. Se a base estiver ausente em um clone raso, obtenha os commits necessários antes de comparar. Mudanças soltas no diretório de trabalho ficam fora dessa comparação. [Documentação do git diff](https://git-scm.com/docs/git-diff)

Na rodada de um diff real, o padrão usa apenas regras. Com `--backend laya`, o modelo recebe o resumo e os caminhos, depois pode sugerir um teste adicional. O Jev usa a mesma entrada via serviço hospedado. Para um primeiro ensaio, siga a [instalação do 0011](../../0011_modelos_de_decisao_triagem/README.md) e use `--case favorite-route --backend laya`.

## Compare o plano com o que o CI encontrou

Durante a adaptação, execute as verificações já exigidas pelo CI e guarde a seleção sugerida como observação. Quando um teste fora da seleção falhar, revise se faltou um caminho no mapa ou se o resumo omitiu um efeito. Se outra camada depender da mesma configuração, transforme essa relação em regra explícita. Use as sugestões para perceber lacunas e melhorar o mapa ao longo dos PRs.

O próximo artigo leva o mesmo padrão para antes da implementação, quando o revisor precisa decidir se o agente já tem informações para montar um plano. [0013 · Planejar, reproduzir ou perguntar?](../../0013_modelos_de_decisao_specs/article/ARTICLE.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
