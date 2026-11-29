# How to replay test data without rewriting the fixture

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE_LINKEDIN.es.md)

![The seed and customer IDs derive stable values for three orders](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0008_fixtures_reproduziveis/assets/en/00_cover_fixtures.png)

If every integration failure comes with a different set of orders, how can you confirm you fixed the same problem?

## Requirements

Python. See [requirements and downloads](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/README.en.md#requirements).

In the lab, the UTC timestamp and seed are inputs. The ID names the order and derives its amount in cents. Inserting another customer therefore leaves existing records alone. The generator sorts IDs, formats JSON consistently and keeps the expected output under review.

## What the lab shows

The initial comparison passes. Reverse the customers in a copy of the input and the bytes stay identical. Change the seed and the checker exits 1, leaving the golden file available for diff review.

Use a reproducible fixture to replay the failure. Add explicit cases for business boundaries that need to appear every time.

## Show-Me-The-Code

### Option 1. Follow the setup guide

[Setup guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/README.en.md)

### Option 2. Reproduce in the isolated scenario

[Practical example](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/examples/README.en.md)

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE.en.md)

### How to verify the result

Reorder the inputs and compare the bytes with the reference. They should stay identical. A mismatch must return an error without rewriting the reference, so fixture changes can be reviewed.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
