# 0005 - Do Vibe Coding à Engenharia Determinística usando Spec-Driven Development (SDD) no Claude Code

**Português (Brasil)** · [English](README.en.md) · [Español](README.es.md)

Os módulos anteriores tratam de permissões, roteamento e fallback. Este laboratório estuda a próxima decisão: que especificação você entrega à equipe e quais verificações demonstram que o resultado atende ao contrato?

Este módulo apresenta o **Spec Driven Development (SDD)**, a disciplina de escrever a especificação antes do código e tratá-la como a fonte primária da verdade do projeto. O código passa a ser um artefato estritamente derivado dela, e o agente deixa de adivinhar o que você queria dizer por telepatia.

## O que este módulo cobre

1. Por que pedir código no improviso transfere decisões críticas de produto para o agente em silêncio
2. As seis seções fundamentais de uma especificação executável, com critérios de aceite binários no centro
3. O ciclo iterativo em seis fases: princípios, especificar, planejar, tarefas, implementar e verificar
4. Como um agente interpreta uma especificação: janela de contexto, preenchimento de lacunas e curadoria enxuta
5. Onde o SDD brilha, onde é exagero, e como ele se combina com o TDD sem qualquer competição
6. Por que o SDD transforma a equipe inteira: o alinhamento multidisciplinar entre Produto (PM), Qualidade (QA), Arquitetura e Engenharia
7. As ferramentas nativas do Claude Code encaixadas em cada fase: `CLAUDE.md`, plan mode, slash commands e subagentes isolados
8. Um estudo de caso completo: a API de Agregador de Notícias com resumo por inteligência artificial, construída em seis ciclos de SDD em Node.js

## Estrutura do módulo

| Diretório | Conteúdo |
| :--- | :--- |
| `src/` | Aplicação executável: API Express, banco SQLite, serviço de resumo com IA, rotas e dashboard web |
| `article/` | O artigo completo para o repositório, a versão editorial para LinkedIn e o post de divulgação |
| `examples/` | Kit pronto para uso: as seis specs do estudo de caso, o `CLAUDE.md.example`, os slash commands `/spec` e `/implementar-spec`, o subagente revisor e o roteiro de prompts |
| `assets/` | Diagramas conceituais em PNG de alta resolução acompanhados de seus respectivos briefs em Markdown e fontes HTML |
| `tests/` | Suíte de testes automatizados cobrindo os critérios de aceite das specs 01 a 06 |

## Pré-requisitos obrigatórios

Instale [Node.js 22 com npm](https://nodejs.org/en/download/archive/v22.23.1). O Agregador usa a dependência nativa `better-sqlite3`. O modo local de resumo e os testes usam dados de exemplo.

Se a instalação precisar compilar o módulo nativo, siga os [pré-requisitos do node-gyp para seu sistema](https://github.com/nodejs/node-gyp#installation).

## Início rápido com o Agregador de Notícias

Abra um novo terminal na raiz do repositório e siga o bloco correspondente. Os testes usam um banco em memória.

```sh
cd 0005_sdd_do_vibe_coding_a_engenharia_deterministica
node --version
npm ci
npm test
```

No PowerShell, defina `NODE_ENV` antes de executar o test runner do Node.

```powershell
cd 0005_sdd_do_vibe_coding_a_engenharia_deterministica
node --version
npm ci
$env:NODE_ENV = 'test'
node --test
Remove-Item Env:NODE_ENV
```

O resultado esperado é **9 testes aprovados e zero falhas**. Com os testes aprovados, inicie o servidor.

```sh
npm start
```

Após `npm start`, abra o [dashboard](http://127.0.0.1:3005/) ou consulte a [API de artigos](http://127.0.0.1:3005/artigos). Em um banco novo, `/artigos` retorna HTTP `200` e `[]`. Use `Ctrl+C` para encerrar.

O processo escuta em `127.0.0.1` por padrão. Ajuste `HOST`, `PORT` e `DATABASE_PATH` no `.env` para um ambiente controlado. Se quiser usar um provedor de resumo, defina `ANTHROPIC_BASE_URL`, `AI_MODEL` e a credencial quando necessária. A API Anthropic direta usa `ANTHROPIC_API_KEY`. Um gateway que exige Bearer usa `ANTHROPIC_AUTH_TOKEN`. Com essas variáveis vazias, o resumo usa o fallback local.

O [artigo 0006](../0006_openspec_claude_code/article/ARTICLE.md) usa uma cópia descartável do Agregador para elaborar e verificar a exportação CSV de favoritos com OpenSpec.

### Usar pnpm ou Yarn em uma cópia do laboratório

O `package-lock.json` é a referência dos testes do repositório. Separe uma cópia por gerenciador ao experimentar os fluxos abaixo. O `better-sqlite3` precisa preparar seu módulo nativo durante a instalação. [Instalação travada com npm ci](https://docs.npmjs.com/cli/npm-ci/)

**[pnpm 10](https://pnpm.io/10.x/installation).** Na cópia, adicione `onlyBuiltDependencies: [better-sqlite3]` ao `pnpm-workspace.yaml`. Execute `pnpm import`, `pnpm install --frozen-lockfile` e `pnpm test`. [Importação do lockfile](https://pnpm.io/10.x/cli/import) · [Permissão por dependência](https://pnpm.io/10.x/settings#onlybuiltdependencies)

**[Yarn 4](https://yarnpkg.com/getting-started/install).** Na cópia, defina `nodeLinker: node-modules` e `enableScripts: false` no `.yarnrc.yml`. Adicione `"dependenciesMeta": {"better-sqlite3": {"built": true}}` ao objeto raiz do `package.json`. Execute `yarn install` para criar o lockfile, `yarn install --immutable` para conferi-lo e `yarn test`. [Configuração do Yarn](https://yarnpkg.com/configuration/yarnrc#nodeLinker) · [Permissão por dependência](https://yarnpkg.com/configuration/manifest#dependenciesMeta.built)

No PowerShell, após instalar com seu gerenciador, execute as três linhas do bloco de teste que definem `NODE_ENV`, rodam `node --test` e removem a variável.

> Sobre as imagens: os diagramas em `assets/` seguem rigorosamente a paleta de cores e o padrão editorial sóbrio dos módulos anteriores. Cada imagem conta com um brief descritivo em arquivo `.md` contendo seu conteúdo semântico, dimensões e instruções de geração.

## Leitura recomendada

1. [Artigo completo](./article/ARTICLE.md)
2. [Artigo para LinkedIn](./article/ARTICLE_LINKEDIN.md)
3. [Kit de exemplos práticos](./examples/README.md)
4. [Roteiro de prompts por ciclo](./examples/PROMPTS.md)
