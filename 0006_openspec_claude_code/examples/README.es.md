# Ejercicio de exportación de favoritos en el Agregador de Noticias

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

La [guía del módulo](../README.es.md) ofrece dos puntos de partida. Usa el cambio preparado para reproducir el contrato. En otra copia, redacta tu propia propuesta para comparar el alcance y los criterios.

## Abre los artefactos de planificación antes de implementar

- [Contrato JSON vigente](openspec/specs/favorites/spec.md)
- [Propuesta](openspec/changes/export-favorites-csv/proposal.md) · [Diseño](openspec/changes/export-favorites-csv/design.md)
- [Delta del contrato](openspec/changes/export-favorites-csv/specs/favorites/spec.md) · [Tareas](openspec/changes/export-favorites-csv/tasks.md)

Cuando el servidor esté en marcha, solicita ambos formatos.

```bash
curl -is http://127.0.0.1:19806/favoritos
curl -is http://127.0.0.1:19806/favoritos/export.csv
```

El título empieza con `=` en JSON y recibe un apóstrofo en CSV. Usa [verify_export.py](verify_export.py) para comprobar el contenido, los encabezados, la lista vacía y que la respuesta JSON se conserve. Si usas los archivos de referencia, compara la [ruta](reference/favoritos.js) y el [serializador](reference/favoritesCsv.js) con la propuesta del agente.

## Repite la comprobación del límite y el orden

Usa una **segunda copia desechable** con el parche de referencia y ejecuta `npm ci`. Desde esa copia, antes de iniciar la aplicación, carga 105 favoritos con fechas distintas y un artículo más reciente sin marcar.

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

Con la instancia en marcha, abre otra terminal. Los enlaces deben ir del `105` al `6` en el mismo orden en JSON y CSV. El artículo `106` queda fuera porque no está marcado como favorito. La comparación usa un lector de CSV que admite un salto de línea dentro de un campo entrecomillado.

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

El script imprime `Os 100 links do CSV e do JSON estão na mesma ordem.` cuando los 100 enlaces aparecen en el mismo orden en ambas respuestas.
