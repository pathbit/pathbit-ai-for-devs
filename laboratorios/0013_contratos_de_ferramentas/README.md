# 0013 - Compatibilidade de contratos de ferramentas

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Um replay de inventário volta a funcionar quando a equipe troca a gravação pelo formato novo. Mas um consumidor existente, que ainda conhece somente `sku` e `quantity`, passa a receber um argumento inesperado. Fixar a gravação por versão expõe a quebra antes da integração.

## Pré-requisitos obrigatórios

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/). A CLI usa a biblioteca padrão e roda offline. No Windows, use `py -3` no lugar de `python3`.

## Início rápido

Na pasta do laboratório, execute.

```bash
python3 src/check_contract.py
python3 src/check_contract.py --consumer v2 --input examples/compatible-v2.json
```

Os casos de falha abaixo retornam código de saída 1 de propósito.

```bash
python3 src/check_contract.py --consumer v1 --input examples/breaking.json
```

As gravações correspondentes passam na v1 e na v2. O lote de quebra, avaliado pela v1, aponta versão incompatível, campo desconhecido e valor inválido.

## Como conferir o resultado

Leia a gravação de quebra na ordem. O primeiro caso muda a versão. O segundo declara a versão antiga e acrescenta um campo. O terceiro mantém os nomes, mas muda o tipo. Cada erro precisa apontar para uma causa diferente.

Execute este teste na raiz do repositório.

```bash
python3 tools/test_reliability_articles.py -k contract
```

[Artigo completo](article/ARTICLE.md) · [Código do laboratório](src/check_contract.py) · [Exemplo prático](examples/README.md) · [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post para LinkedIn](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
