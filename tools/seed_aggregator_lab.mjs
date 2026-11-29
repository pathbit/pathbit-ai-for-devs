import { existsSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

if (!existsSync('.pathbit-aggregator-lab') || process.env.NODE_ENV === 'test') {
  throw new Error('Run from a disposable aggregator created by prepare_aggregator_lab.py.');
}
const [preset = 'favorites', ...extraArgs] = process.argv.slice(2);
if (extraArgs.length || !['favorites', 'counts'].includes(preset)) {
  throw new Error('Usage: node seed_aggregator_lab.mjs [favorites|counts]');
}
const databasePath = resolve('data/lab.sqlite');
process.env.DATABASE_PATH = databasePath;

const { db, inicializarSchema } = await import(pathToFileURL(resolve('src/db/index.js')));
inicializarSchema();
const insert = db.prepare(`
  INSERT INTO artigo (titulo, link, data_publicacao, fonte, conteudo, categoria, favorito)
  VALUES (@title, @url, @published, @source, @body, @category, @favorite)
  ON CONFLICT(link) DO NOTHING
`);
const favorites = [
  { title: 'MCP no Agregador', url: 'https://example.org/mcp', published: '2026-11-27T09:30:00Z',
    source: 'Pathbit Lab', body: 'Um laboratório de navegador usa dados locais.', category: 'Ferramentas', favorite: 0 },
  { title: 'Roteamento no OpenCode', url: 'https://example.org/routing', published: '2026-11-27T09:00:00Z',
    source: 'Pathbit Lab', body: 'Compare um gateway e um servidor de modelos local.', category: 'Modelos', favorite: 0 },
  { title: '=Arquitetura, "em prática"', url: 'https://example.org/architecture', published: '2026-11-27T08:30:00Z',
    source: 'Pathbit Lab', body: 'O título cobre a proteção para planilhas do laboratório.', category: 'Engenharia', favorite: 1 }
];
const counts = [
  'Node e SQLite', 'Git para projetos', 'Node com Express', 'Node no Linux', 'CSS com grids',
].map((title, index) => {
  const id = index + 1;
  return {
    title,
    url: `https://example.org/article-${id}`,
    published: `2026-11-27T0${id}:00:00Z`,
    source: id === 4 ? 'Fonte B' : 'Fonte A',
    category: id === 5 ? 'Interface' : 'Engenharia',
    body: '',
    favorite: 0,
  };
});
const entries = preset === 'counts' ? counts : favorites;
db.transaction(() => entries.forEach((entry) => insert.run(entry)))();
console.log(`Lab database: ${databasePath}`);
db.close();
