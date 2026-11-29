# Prepare o contexto de uma tarefa antes de enviá-la ao agente

**Português (Brasil)** · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE_LINKEDIN.es.md)

![Um chamado vira um pacote dentro de um orçamento de bytes](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0010_contexto_minimo/assets/00_cover_minimal_context.png)

Um chamado de cobrança tem critérios de aceite e uma conversa interna. O contexto da tarefa pode ficar menor se você escolher os campos que a implementação precisa.

## Pré-requisitos

[Python 3.10 ou posterior](https://www.python.org/downloads/).

## Use um limite de bytes sem cortar critérios

O laboratório transforma um chamado sintético em JSON UTF-8. Com o limite de 200 bytes, preserva a tarefa, os critérios e uma referência em 171 bytes. A nota opcional só entra com um limite maior.

Com 140 bytes, o comando falha e deixa a saída vazia. Assim você consegue revisar o pacote com todos os critérios antes de enviar. Revise também o conteúdo dos campos permitidos e use entradas adequadas ao destino.

## Show-Me-The-Code

### Opção 1. Siga o guia local

[Guia do módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/README.md)

### Opção 2. Rode o cenário isolado

[Exemplo prático](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/examples/README.md)

[Artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE.md)

### Como conferir o resultado

Com 200 bytes, o pacote conserva a tarefa, os critérios e a referência. A nota opcional fica de fora e o teste confere a contagem UTF-8 com a quebra de linha. Quando os campos obrigatórios não cabem, a CLI deve terminar sem produzir um pacote parcial.

Confira o procedimento e o resultado esperado no [artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE.md#como-conferir-o-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
