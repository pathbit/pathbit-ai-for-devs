# “Add a count next to the filter” sounds clear until pagination kicks in.

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/article/POST_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/article/POST_LINKEDIN.es.md)

In the News Aggregator from this series, I could count the items on the current page, all items matching the active filters, or all items in the category. A small dataset can make them look identical. That makes it easy to ship something that looks right in a demo and behaves poorly with real data.

For module 0007, I built a Claude Code Skill to guide the planning of this kind of change. It asks for a focused request, an inventory of the existing code, the decisions still open, and an acceptance scenario in which the options yield different results.

The second exercise started when someone asked to see a notification after favoriting an article. The dashboard already showed messages when articles were added to or removed from favorites. Before adding more code, it was worth confirming which behavior the person wanted to change.

The example includes the Skill's file tree and the actual lines that led to both conclusions. Copy it into a lab directory, try `/planejar-mudanca`, and compare the proposal with the code. [Article and exercise on GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/README.en.md)

![The terminal shows the Skill structure, the filters, and the existing notification](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0007_skills_claude_code/assets/02_arvore_e_codigo_terminal.png)

#ClaudeCode #Skills #SDD #SoftwareDevelopment
