# Reproduza a sequência de chamadas para localizar uma diferença

**Português (Brasil)** · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE_LINKEDIN.es.md)

![Uma fixture sintética permite comparar chamadas em ordem](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0012_replay_de_ferramentas/assets/00_cover_tool_replay.png)

Um fluxo de inventário obtém o depósito no primeiro passo e consulta a quantidade no segundo. Uma mudança na primeira resposta afeta o argumento enviado depois.

## Pré-requisitos

[Python 3.10 ou posterior](https://www.python.org/downloads/).

## Controle as respostas do cenário

A fixture local contém nome, argumentos e resposta de cada ferramenta. O fluxo recebe as respostas sintéticas em ordem e o replay confere todas as chamadas. Com a sequência esperada, o exemplo mostra sete unidades disponíveis.

No segundo cenário, o primeiro resultado muda de depósito. O replay sinaliza divergência na chamada 2 e registra o motivo. As asserções do laboratório verificam também a contagem final.

## Show-Me-The-Code

### Opção 1. Siga o guia local

[Guia do módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/README.md)

### Opção 2. Rode o cenário isolado

[Exemplo prático](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/examples/README.md)

[Artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE.md)

### Como conferir o resultado

A gravação compatível devolve a quantidade 7. Ao mudar o depósito retornado, a segunda chamada diverge e o relatório aponta a posição dessa chamada. O teste distingue uma sequência diferente de um resultado inválido.

Confira o procedimento e o resultado esperado no [artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE.md#como-conferir-o-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
