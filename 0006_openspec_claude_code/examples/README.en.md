# Favorites export exercise in the News Aggregator

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

The [module guide](../README.en.md) offers two starting points. Use the prepared change to reproduce the contract. In a separate copy, write your own proposal to compare scope and criteria.

## Open the planning artifacts before implementing

- [Current JSON contract](openspec/specs/favorites/spec.md)
- [Proposal](openspec/changes/export-favorites-csv/proposal.md) · [Design](openspec/changes/export-favorites-csv/design.md)
- [Contract delta](openspec/changes/export-favorites-csv/specs/favorites/spec.md) · [Tasks](openspec/changes/export-favorites-csv/tasks.md)

Once the server is running, request both formats.

```bash
curl -is http://127.0.0.1:19806/favoritos
curl -is http://127.0.0.1:19806/favoritos/export.csv
```

The title starts with `=` in JSON and gets an apostrophe in CSV. Use [verify_export.py](verify_export.py) to check the content, headers, empty list, and unchanged JSON response. If you use the reference files, compare the [route](reference/favoritos.js) and the [serializer](reference/favoritesCsv.js) with the agent's proposal.

## Repeat the limit and order check

Use a **second disposable copy** with the reference patch and run `npm ci`. In that copy, before starting the application, seed 105 favorites with distinct dates and one newer article that is not a favorite.

```bash
node --input-type=module <<'JS'
process.env.DATABASE_PATH = './data/lab.sqlite';
const { db, inicializarSchema } = await import('./src/db/index.js');
inicializarSchema();
const insert = db.prepare(
  'INSERT INTO artigo (titulo, link, data_publicacao, fonte, favorito) VALUES (?, ?, ?, ?, ?)'
);
const baseline = Date.UTC(2026, 0, 1);
db.transaction(() => {
  for (let id = 1; id <= 106; id += 1) {
    const title = id === 105 ? 'Título\ncom duas linhas' : `Artigo ${id}`;
    const link = `https://example.org/favorite-${id}`;
    const published = new Date(baseline + id * 1000).toISOString();
    insert.run(title, link, published, 'Pathbit Lab', id === 106 ? 0 : 1);
  }
})();
db.close();
JS
HOST=127.0.0.1 PORT=19806 DATABASE_PATH="$PWD/data/lab.sqlite" npm start
```

Once the instance is running, open another terminal. The links must run from `105` down to `6` in exactly the same order in JSON and CSV. Article `106` is excluded because it is not a favorite. The comparison uses a CSV reader that handles a line break inside a quoted field.

```bash
python3 - <<'PY'
import csv
from io import StringIO
import json
from urllib.request import urlopen

base = 'http://127.0.0.1:19806'
with urlopen(base + '/favoritos', timeout=5) as response:
    articles = json.load(response)
with urlopen(base + '/favoritos/export.csv', timeout=5) as response:
    rows = list(csv.DictReader(StringIO(response.read().decode('utf-8'))))

links = [row['link'] for row in rows]
assert len(links) == 100
assert links == [article['link'] for article in articles]
assert links == [f'https://example.org/favorite-{id}' for id in range(105, 5, -1)]
assert rows[0]['titulo'] == 'Título\ncom duas linhas'
print('Os 100 links do CSV e do JSON estão na mesma ordem.')
PY
```

The script prints `Os 100 links do CSV e do JSON estão na mesma ordem.` when all 100 links appear in the same order in both responses.
