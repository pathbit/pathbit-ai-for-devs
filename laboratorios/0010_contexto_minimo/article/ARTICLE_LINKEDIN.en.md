# Prepare task context before handing it to an agent

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE_LINKEDIN.es.md)

![A ticket becomes a context packet within a byte budget](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0010_contexto_minimo/assets/en/00_cover_minimal_context.png)

A billing ticket includes acceptance criteria and an internal conversation. Keep the task context small by choosing the fields the implementation needs.

## Prerequisites

[Python 3.10 or later](https://www.python.org/downloads/).

## Use a byte limit and keep every criterion

The lab turns a synthetic ticket into UTF-8 JSON. With a 200-byte limit it keeps the task, criteria, and a reference in 171 bytes. An optional note fits when the limit is higher.

With 140 bytes, the command fails and leaves standard output empty. This makes it possible to review every criterion before sending a valid packet. Inspect the contents of approved fields and use inputs that suit their destination.

## Show-Me-The-Code

### Option 1. Follow the local guide

[Module guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/README.en.md)

### Option 2. Run the isolated scenario

[Practical example](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/examples/README.en.md)

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE.en.md)

### How to verify the result

At 200 bytes, the packet keeps the task, acceptance criteria and reference. The optional note is dropped, and the test checks the UTF-8 count including the newline. When the required fields do not fit, the CLI must exit without emitting a partial packet.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE.en.md#how-to-verify-the-result).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
