# They asked to “export the favorites.” Three words led to six decisions.

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/POST_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/POST_LINKEDIN.es.md)

The News Aggregator in this series already lists favorites as JSON. The new feature was a CSV download. Before opening Claude Code, I had a few concrete questions.

- If the dashboard uses JSON, which route should serve the download?
- What does the user receive when the list is empty?
- How do we handle commas and quote marks in an article title?
- Will a future reviewer be able to see that the original listing is still a contract?

In the module 0006 lab, I used OpenSpec to record the current spec and the export delta. Then I checked the change over HTTP with a disposable SQLite database. I opened the response as CSV, checked the fields and attachment, and confirmed that JSON was still available. I tested the empty list too. The file still contains the header.

Knowing where to find each piece of evidence made the review easier. OpenSpec locates the four planning artifacts. The HTTP verifier checks the application's contract. Archiving consolidates the new requirement and preserves the previous one for the next person to work on the project.

I included the Claude Code workflow and a reproducible reference patch. [Full article on GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/ARTICLE.en.md)

![The live endpoint returns the attachment, and the verifier confirms the scenarios](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0006_openspec_claude_code/assets/03_http_terminal.png)

#OpenSpec #ClaudeCode #SDD #SoftwareDevelopment
