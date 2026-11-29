# Two terminals in the same directory still edit the same checkout.

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/article/POST_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/article/POST_LINKEDIN.es.md)

I had two tasks in the Aggregator. Add `GET /health` and change the dashboard title. Each fit in a small review, but two Claude Code sessions in the same directory could mix the edits and even stage the same commit.

In the module 0008 lab, I started from a known SHA.

1. One worktree held the route and API test.
2. The second held the `h1` change.
3. A third took both commits and ran the integration test.

In the third directory, `npm test` passed 10 tests. I queried the same instance twice. `/health` returned `{"status":"ok"}` and `/` served the new title.

The combined check is worthwhile even when Git applies the commits cleanly. The changes can touch different files and still disagree about the contract between the API and interface. Check which instance you are exercising too. Separate directories can still use the same port or database.

The module includes the `claude --worktree` workflow, the Git alternative, and the exercise patches. [Article and lab on GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/README.en.md)

![Integration terminal with both HTTP results](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0008_claude_code_worktrees/assets/03_integracao_terminal.png)

#ClaudeCode #Git #Worktrees #SoftwareDevelopment
