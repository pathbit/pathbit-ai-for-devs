# Log what helps diagnose a tool

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE_LINKEDIN.es.md)

![Tool event with operation, outcome and duration](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0011_logs_sem_dados_sensiveis/assets/en/00_cover_safe_tool_logs.png)

A lookup operation failed. To understand the incident, the team needs the operation type, outcome, and elapsed time.

## Prerequisites

[Python 3.10 or later](https://www.python.org/downloads/).

## Define the schema before recording the event

The lab reads three synthetic events and emits one JSON line per event. It preserves operation, outcome, and duration when they meet the schema. For invalid values it records the affected field names.

Compare the input file with the log. Headers, email addresses, and raw responses stay out of the example output. In your application, apply this control before the first exporter. [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html#data-to-exclude).

## Show-Me-The-Code

### Option 1. Follow the local guide

[Module guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/README.en.md)

### Option 2. Run the isolated scenario

[Practical example](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/examples/README.en.md)

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE.en.md)

### How to verify the result

The test passes an event containing synthetic sensitive data. The output should show the allowed operation, outcome and duration while omitting private fields. An invalid batch must be rejected before any partial event is emitted.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE.en.md#how-to-verify-the-result).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
