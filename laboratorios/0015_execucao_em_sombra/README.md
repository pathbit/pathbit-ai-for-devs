# 0015 - Execução em sombra para comparar decisões de agentes

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Uma versão nova continua respondendo várias consultas, mas agora propõe uma ação onde a versão atual aguardava revisão. Antes de entregar a decisão ao usuário, vale medir quais comportamentos se separam, em quais casos e com quanta evidência.

## Pré-requisitos obrigatórios

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/). A CLI usa a biblioteca padrão e roda offline. No Windows, use `py -3` no lugar de `python3`.

## Início rápido

Na pasta do laboratório, execute.

```bash
python3 src/compare_decisions.py
```

Há quatro casos na versão principal e três comparáveis. Um par coincide, dois divergem e `pending` está ausente. O denominador do acordo é três.

## Como conferir o resultado

Torne vazia uma cópia do arquivo de sombra. O acordo deve sair como `null` e todos os casos devem aparecer como ausentes. Esse é o resultado esperado quando a amostra não permite uma comparação.

Execute este teste na raiz do repositório.

```bash
python3 tools/test_reliability_articles.py -k shadow
```

[Artigo completo](article/ARTICLE.md) · [Código do laboratório](src/compare_decisions.py) · [Exemplo prático](examples/README.md) · [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post para LinkedIn](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
