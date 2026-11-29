# How to check the scope of an agent-made patch

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/article/ARTICLE_LINKEDIN.es.md)

![Index, working tree and new files converge into a decision based on path policy](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0007_revisao_git_com_escopo/assets/en/00_cover_revisao_git.png)

The agent fixed search and the tests passed. Did the patch also touch a file the task asked it to preserve?

## Requirements

Python and, for article 0007, Git. See [requirements and downloads](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/README.en.md#requirements).

A path policy makes the question measurable. The lab allows edits in `src/`, `tests/` and `README.md`, with explicit exceptions for generated code and workflows. The checker reads the index, local changes and new files. It evaluates both paths of a rename, the source and the destination.

## What the lab shows

The allowed case creates `src/app.py`. The lab then adds a fictional file under `.github/workflows/` and observes a `protected` violation. It prints both decisions as JSON and leaves the article checkout intact.

Keep the approved policy outside the task's editable scope. Use the result to guide diff review and run behavioral tests before promoting the patch.

## Show-Me-The-Code

### Option 1. Follow the setup guide

[Setup guide](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/README.en.md)

### Option 2. Reproduce in the isolated scenario

[Practical example](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/examples/README.en.md)

[Full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/article/ARTICLE.en.md)

### How to verify the result

A change to an approved file passes. Changes in protected or out-of-scope paths are flagged, including both sides of a rename. The test also confirms that review leaves the index and worktree intact.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
