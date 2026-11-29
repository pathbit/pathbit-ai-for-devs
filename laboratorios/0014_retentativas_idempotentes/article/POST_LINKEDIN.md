# Retentativas sem duplicar efeitos

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/POST_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/POST_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/POST_LINKEDIN.es.md)

Um agente pede uma reserva de inventário e recebe timeout. A reserva pode ter sido gravada mesmo assim. Se o agente gerar um ID novo na tentativa seguinte, a ferramenta pode contar a mesma intenção duas vezes.

O cenário padrão confirma em duas tentativas, com uma única reserva. Com uma tentativa, o resultado é `unconfirmed` e ainda há um efeito. No cenário `unavailable`, o resultado também é `unconfirmed` e o simulador registra zero efeitos.

[Artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/ARTICLE.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
