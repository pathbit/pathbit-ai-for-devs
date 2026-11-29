# «Añade un contador junto al filtro» parece claro hasta que entra en juego la paginación.

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/article/POST_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/article/POST_LINKEDIN.en.md) · **Español**

En el Agregador de esta serie podía contar los elementos de la página, todas las coincidencias de los filtros activos o todos los artículos de la categoría. Con pocos datos, las cifras pueden coincidir. Así es fácil entregar algo que parece correcto en la demostración y falla con datos reales.

Para el módulo 0007 preparé una Skill de Claude Code que orienta la planificación de este tipo de cambio. Pide una petición acotada, un inventario del código existente, las decisiones pendientes y un escenario de aceptación en el que las opciones produzcan resultados distintos.

El segundo ejercicio empezó cuando alguien pidió un aviso al marcar un favorito. Al abrir el panel, encontramos que el botón ya mostraba mensajes al añadir y quitar favoritos. Antes de incorporar más código, valía la pena confirmar qué comportamiento quería cambiar la persona.

El ejemplo incluye la estructura de la Skill y las líneas de código que sustentan ambas conclusiones. Puedes copiarla a un directorio de laboratorio, probar `/planejar-mudanca` y contrastar la propuesta con el código. [Artículo y ejercicio en GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/README.es.md)

![La terminal muestra la estructura de la Skill, los filtros y el aviso existente](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0007_skills_claude_code/assets/02_arvore_e_codigo_terminal.png)

#ClaudeCode #Skills #SDD #DesarrolloDeSoftware
