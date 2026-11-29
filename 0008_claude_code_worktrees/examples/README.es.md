# Dos ramas del Agregador y un checkout de integración

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Sigue el [inicio rápido](../README.es.md) hasta crear el commit base de la aplicación. Ejecuta los comandos en Bash o zsh desde el checkout base de la copia. `$repo` apunta al repositorio de la serie y `$base` al commit inicial del laboratorio.

## Crea las dos worktrees

```bash
git worktree add -b lab/api-health ../api-health "$base"
git worktree add -b lab/dashboard-title ../dashboard-title "$base"
git worktree list
```

En cada directorio, abre Claude Code con la [petición correspondiente](prompts.es.md) o aplica el parche de referencia. Revisa el archivo modificado antes de hacer el commit. Usa tu nombre y correo habituales de Git.

```bash
git -C ../api-health apply "$repo/0008_claude_code_worktrees/examples/health.patch"
git -C ../dashboard-title apply "$repo/0008_claude_code_worktrees/examples/dashboard.patch"
git -C ../api-health diff --stat
git -C ../dashboard-title diff --stat
git -C ../api-health add src/server.js tests/artigos.test.js
git -C ../api-health commit -m 'Add process health endpoint'
git -C ../dashboard-title add src/public/index.html
git -C ../dashboard-title commit -m 'Update the dashboard title'
```

## Verifica los cambios combinados en una tercera worktree

```bash
git worktree add -b lab/integracao ../integracao "$base"
git -C ../integracao cherry-pick lab/api-health lab/dashboard-title
cd ../integracao
npm ci
npm test
HOST=127.0.0.1 PORT=19808 DATABASE_PATH="$PWD/data/lab.sqlite" npm start
```

En otra terminal, `curl -fsS http://127.0.0.1:19808/health` debe devolver `{"status":"ok"}`. Comprueba que `curl -fsS http://127.0.0.1:19808/` incluye `Meu Agregador de Notícias`. Los resultados de ambas ramas aparecen en un mismo proceso.
