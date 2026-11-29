# Retries without duplicate effects

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/POST_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/POST_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/POST_LINKEDIN.es.md)

An agent requests an inventory reservation and gets a timeout. The reservation may already exist. If the agent generates a new ID when retrying, the tool may count the same intent twice.

The default scenario confirms after two attempts with one reservation. With one attempt it returns `unconfirmed` even though there is one effect. With `unavailable` the status is also `unconfirmed` and the simulator records zero effects.

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
