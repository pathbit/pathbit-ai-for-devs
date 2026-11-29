# Dos terminales en el mismo directorio siguen editando el mismo checkout.

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/article/POST_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/article/POST_LINKEDIN.en.md) · **Español**

Tenía dos tareas en el Agregador. Añadir `GET /health` y cambiar el título del panel. Cada una cabía en una revisión pequeña, pero dos sesiones de Claude Code en la misma carpeta podían mezclar las ediciones e incluso preparar el mismo commit.

En el laboratorio del módulo 0008 partí de un SHA conocido.

1. Una worktree se quedó con la ruta y la prueba de API.
2. La segunda se quedó con el cambio de `h1`.
3. Una tercera recibió los dos commits y ejecutó la prueba de integración.

En el tercer directorio, `npm test` aprobó 10 pruebas. Consulté dos veces la misma instancia. `/health` devolvió `{"status":"ok"}` y `/` sirvió el título nuevo.

La comprobación conjunta merece la pena incluso cuando Git aplica los commits sin conflicto. Los cambios pueden tocar archivos distintos y aun así discrepar sobre el contrato entre API e interfaz. Comprueba también qué instancia estás probando. Directorios separados todavía pueden usar el mismo puerto o la misma base de datos.

El módulo incluye el flujo con `claude --worktree`, la alternativa con Git y los parches del ejercicio. [Artículo y laboratorio en GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/README.es.md)

![Terminal de integración con los dos resultados HTTP](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0008_claude_code_worktrees/assets/03_integracao_terminal.png)

#ClaudeCode #Git #Worktrees #DesarrolloDeSoftware
