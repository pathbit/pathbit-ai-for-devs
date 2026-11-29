# Reintentos sin duplicar efectos

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/POST_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/POST_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/POST_LINKEDIN.es.md)

Un agente solicita una reserva de inventario y se agota el tiempo de espera. La reserva podría existir. Si el agente genera un ID nuevo al reintentar, la herramienta puede contar la misma intención dos veces.

El escenario predeterminado confirma en dos intentos y guarda una reserva. Con un intento, devuelve `unconfirmed` aunque haya un efecto. Con `unavailable` también devuelve `unconfirmed` y el simulador registra cero efectos.

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/ARTICLE.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
