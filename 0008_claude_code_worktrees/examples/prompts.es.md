# Dos tareas en el mismo Agregador

[Português (Brasil)](prompts.md) · [English](prompts.en.md) · **Español**

## Worktree de API

> Planifica e implementa GET /health en src/server.js. Debe responder con estado 200 y JSON {"status":"ok"}, y preservar GET / y GET /artigos. Compara con las pruebas existentes. Limita el diff a la ruta y las pruebas de contrato. Ejecuta npm test.

## Worktree del panel

> Planifica y cambia únicamente el h1 en src/public/index.html a "Meu Agregador de Notícias". Conserva los botones, filtros y acciones existentes. Ejecuta npm test y confirma el cambio en el HTML servido.

## Qué esperar al integrar

Ambas ramas parten del mismo commit. La primera cambia el servidor y sus pruebas. La segunda cambia el HTML. Ejecuta `npm test` tras integrar los dos commits y comprueba ambos endpoints contra el mismo proceso en ejecución.
