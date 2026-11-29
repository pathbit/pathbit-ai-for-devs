# Replay tool calls to find the first mismatch

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE_LINKEDIN.es.md)

![A synthetic fixture makes ordered tool calls comparable](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0012_replay_de_ferramentas/assets/en/00_cover_tool_replay.png)

An inventory workflow gets a warehouse in its first step and requests stock in the second. Changing the first response changes the next call's argument.

## Prerequisites

[Python 3.10 or later](https://www.python.org/downloads/).

## Control the responses in the example

The local fixture contains the name, arguments, and response for every tool. The workflow receives synthetic responses in order, and replay checks each call. The matching sequence reports seven available units.

In the second scenario, the first response changes the warehouse. Replay identifies call 2 and reports the reason. The lab assertions also verify the final count.

## Show-Me-The-Code

### Option 1. Follow the local guide

[Module guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/README.en.md)

### Option 2. Run the isolated scenario

[Practical example](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/examples/README.en.md)

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE.en.md)

### How to verify the result

The matching recording returns quantity 7. Changing the returned warehouse makes the second call diverge, and the report identifies that call’s position. The test distinguishes a different sequence from an invalid result.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE.en.md#how-to-verify-the-result).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
