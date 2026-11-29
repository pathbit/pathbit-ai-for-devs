# How to read the evidence behind a red CI run

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE_LINKEDIN.es.md)

![JUnit reports result in approval, failure or insufficient evidence](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0009_diagnostico_ci_com_junit/assets/en/00_cover_ci_junit.png)

One job recorded a failed assertion and another produced no XML. What does each one need before it can move forward?

## Requirements

Python. See [requirements and downloads](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/README.en.md#requirements).

The article 0009 summary starts from the required job list. It reads local XML, counts cases and records the result for each job. Exit 0 requires evidence of a pass in every job. An observed failure exits 1. Insufficient evidence with no recorded failure exits 2.

## What the lab shows

In the failing case, the JSON retains `test-failures` for `api` and `missing-report` for `storage`. The first points to an assertion. The second points to evidence collection. Automation retains both facts in one summary.

Attach the finding to the commit and run ID. In an agent-assisted review, pass along the reason, the relevant artifact and the information you still need.

## Show-Me-The-Code

### Option 1. Follow the setup guide

[Setup guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/README.en.md)

### Option 2. Reproduce in the isolated scenario

[Practical example](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/examples/README.en.md)

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE.en.md)

### How to verify the result

Two complete passing reports allow approval. A missing report makes the result inconclusive. If an available report records a failure, that failure takes precedence even if the other file is missing. Missing evidence therefore never becomes approval.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
