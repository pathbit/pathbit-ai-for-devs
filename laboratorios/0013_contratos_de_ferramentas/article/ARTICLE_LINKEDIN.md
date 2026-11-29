# Compatibilidade de contratos de ferramentas

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0013_contratos_de_ferramentas/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0013_contratos_de_ferramentas/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0013_contratos_de_ferramentas/article/ARTICLE_LINKEDIN.es.md)

Um replay de inventário volta a funcionar quando a equipe troca a gravação pelo formato novo. Mas um consumidor existente, que ainda conhece somente `sku` e `quantity`, passa a receber um argumento inesperado. Fixar a gravação por versão expõe a quebra antes da integração.

## Pré-requisitos obrigatórios

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/). A CLI usa a biblioteca padrão e roda offline. No Windows, use `py -3` no lugar de `python3`.

## Fixe o ponto de vista do consumidor

O laboratório oferece dois consumidores de esquema fechado. Na v1, a chamada carrega `sku` e `quantity`. A v2 também exige `warehouse`. Cada consumidor verifica versão, campos presentes, campos inesperados e valores. Um booleano em `quantity` falha embora Python trate `bool` como subclasse de `int`.

## Valide o contrato antes de repetir o fluxo

Verifique as chamadas do produtor novo com cada consumidor que você declara suportar. Se o contrato antigo rejeita campos extras, adicionar um campo mesmo opcional pode quebrá-lo. Escolha versão ou adaptação explícita antes de trocar as gravações. O replay em seguida continua útil para conferir a ordem e o efeito esperado.

## Faça a mudança percorrer dois consumidores

A versão `v2` inclui `warehouse`. O contrato do consumidor `v1` fecha a lista de campos e recusa essa carga mesmo que o produtor ainda declare `v1`. Rode a mesma intenção pelo consumidor `v2` com a versão e o campo correspondentes. Se os dois consumidores ainda existem, mantenha o caminho antigo enquanto testa a migração com o novo.

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0013_contratos_de_ferramentas/README.md)

As gravações correspondentes passam na v1 e na v2. O lote de quebra, avaliado pela v1, aponta versão incompatível, campo desconhecido e valor inválido.

### Opção 2. Confira o caso isolado

Execute este teste na raiz do repositório.

```bash
python3 tools/test_reliability_articles.py -k contract
```

[Testes automatizados](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/tools/test_reliability_articles.py)

### Como conferir o resultado

Leia a gravação de quebra na ordem. O primeiro caso muda a versão. O segundo declara a versão antiga e acrescenta um campo. O terceiro mantém os nomes, mas muda o tipo. Cada erro precisa apontar para uma causa diferente.

[Artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0013_contratos_de_ferramentas/article/ARTICLE.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
