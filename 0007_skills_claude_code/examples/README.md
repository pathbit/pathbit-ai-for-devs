# Fluxo reutilizável para planejar mudanças

**Português (Brasil)** · [English](README.en.md) · [Español](README.es.md)

Instale [a Skill](.claude/skills/planejar-mudanca/SKILL.md) no projeto conforme o [guia](../README.md). Leia o [mapa de rotas](.claude/skills/planejar-mudanca/references/aggregator-map.md) e o [modelo de proposta](.claude/skills/planejar-mudanca/templates/proposal.md) antes de usar o comando.

## Compare duas decisões de planejamento

Os [dois pedidos](prompts.md) usam o mesmo procedimento. No primeiro, defina se o contador mostra a página ou o total da busca. No segundo, confirme se os toasts já atendem ao pedido. Em ambos, a saída deve citar arquivos e trazer exemplos de aceite. Compare `git status --short` antes e depois.

Adapte o mapa para o seu sistema substituindo os caminhos e contratos do Agregador. Deixe as referências perto do procedimento e a proposta de cada mudança junto à sua especificação.

## Reproduza as quatro contagens

O exercício HTTP usa Node.js 22 e Python 3.10+. A partir da raiz do repositório, prepare uma cópia vazia do Agregador.

```bash
repo="$(pwd -P)"
lab="$(mktemp -d)"
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
node "$repo/tools/seed_aggregator_lab.mjs" counts
HOST=127.0.0.1 PORT=19807 DATABASE_PATH="$PWD/data/lab.sqlite" npm start
```

Em outro terminal, a partir da raiz do repositório, execute o verificador.

```bash
python3 0007_skills_claude_code/examples/verify_counts.py
```

A saída deve mostrar `2`, `3`, `4` e `2`, nessa ordem. O primeiro resultado é o tamanho da página. O segundo considera a mesma busca com espaço para todo o conjunto didático. Os outros dois alteram os filtros de busca e fonte. O verificador sai com erro se uma contagem divergir. Se escolher outra porta no primeiro terminal, use `--url http://127.0.0.1:PORTA` no segundo.
