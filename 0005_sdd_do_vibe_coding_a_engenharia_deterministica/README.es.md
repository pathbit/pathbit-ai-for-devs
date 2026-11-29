# Desarrollo guiado por especificaciones con Claude Code

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Define el comportamiento del software y su evidencia de aceptación antes de pedir a un agente que implemente un cambio. El Agregador de Noticias muestra seis incrementos con especificaciones versionadas y pruebas ejecutables.

## Requisitos previos

- [Node.js 22 con npm](https://nodejs.org/en/download/archive/v22.23.1) para instalar y ejecutar el Agregador de Noticias, que usa la dependencia nativa `better-sqlite3`.
- Opcional. [Claude Code](https://code.claude.com/docs/en/setup) para los ejercicios con un agente. El resumen local y las pruebas usan entradas sintéticas.

Si la instalación necesita compilar el módulo nativo, sigue los [requisitos de node-gyp para tu sistema](https://github.com/nodejs/node-gyp#installation).

## Inicio rápido

Abre un terminal nuevo en la raíz del repositorio y sigue el bloque correspondiente. Las pruebas usan una base en memoria.

```sh
cd 0005_sdd_do_vibe_coding_a_engenharia_deterministica
node --version
npm ci
npm test
```

En PowerShell, define `NODE_ENV` antes de invocar el ejecutor de pruebas de Node.

```powershell
cd 0005_sdd_do_vibe_coding_a_engenharia_deterministica
node --version
npm ci
$env:NODE_ENV = 'test'
node --test
Remove-Item Env:NODE_ENV
```

El resultado esperado es **9 pruebas aprobadas y cero fallidas**. Cuando pasen las pruebas, inicia el servidor.

```sh
npm start
```

Tras `npm start`, abre el [panel](http://127.0.0.1:3005/) o consulta la [API de artículos](http://127.0.0.1:3005/artigos). Con una base nueva, `/artigos` responde con HTTP `200` y `[]`. Pulsa `Ctrl+C` para detener la aplicación.

El servidor escucha en `127.0.0.1` por defecto. El modo local funciona sin clave de una API de inferencia. El [artículo 0006 sobre OpenSpec (PT-BR)](../0006_openspec_claude_code/article/ARTICLE.md) usa una copia desechable para verificar el contrato de exportación de favoritos.

### Usar pnpm o Yarn en una copia del laboratorio

Las pruebas del repositorio toman `package-lock.json` como referencia. Usa una copia separada para cada gestor al probar los pasos siguientes. La dependencia `better-sqlite3` prepara su módulo nativo durante la instalación. [Instalación con lockfile mediante npm ci](https://docs.npmjs.com/cli/npm-ci/)

**[pnpm 10](https://pnpm.io/10.x/installation).** En la copia, añade `onlyBuiltDependencies: [better-sqlite3]` a `pnpm-workspace.yaml`. Ejecuta `pnpm import`, `pnpm install --frozen-lockfile` y `pnpm test`. [Importar un lockfile](https://pnpm.io/10.x/cli/import) · [Permiso para una dependencia concreta](https://pnpm.io/10.x/settings#onlybuiltdependencies)

**[Yarn 4](https://yarnpkg.com/getting-started/install).** En la copia, define `nodeLinker: node-modules` y `enableScripts: false` en `.yarnrc.yml`. Añade `"dependenciesMeta": {"better-sqlite3": {"built": true}}` al objeto raíz de `package.json`. Ejecuta `yarn install` para crear el lockfile, `yarn install --immutable` para verificarlo y `yarn test`. [Configuración de Yarn](https://yarnpkg.com/configuration/yarnrc#nodeLinker) · [Permiso para una dependencia concreta](https://yarnpkg.com/configuration/manifest#dependenciesMeta.built)

En PowerShell, después de instalar con tu gestor de paquetes, ejecuta las tres líneas del bloque de pruebas que definen `NODE_ENV`, ejecutan `node --test` y eliminan la variable.

[Artículo completo](article/ARTICLE.es.md) · [Ejemplo práctico](examples/README.es.md) · [Artículo de LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación de LinkedIn](article/POST_LINKEDIN.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
