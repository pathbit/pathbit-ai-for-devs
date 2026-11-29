# Exercises in the News Aggregator

[Português (Brasil)](prompts.md) · **English** · [Español](prompts.es.md)

## Show how many articles are in the results

> /planejar-mudanca Show how many articles are displayed on the dashboard after someone filters by category. Distinguish the number returned from the total stored.

The proposal should identify `GET /artigos`, the `categoria` filter and the rendering code in `src/public/index.html`. Specify what happens when the list has results and when it is empty. Before mentioning the total stored, check whether the API returns that total.

## Show messages for favorite actions

> /planejar-mudanca Show a clear message on the dashboard after someone favorites an article or removes a favorite.

Check where the application already updates state and displays messages. If the current behavior covers the request, the proposal can explain what would have to change to justify another update.
