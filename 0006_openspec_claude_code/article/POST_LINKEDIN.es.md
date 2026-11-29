# Pidieron «exportar los favoritos». Tres palabras que dieron lugar a seis decisiones.

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/POST_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/POST_LINKEDIN.en.md) · **Español**

El Agregador de esta serie ya lista los favoritos en JSON. La novedad era descargar esa lista en CSV. Antes de abrir Claude Code, me surgieron varias preguntas concretas.

- Si el panel usa JSON, ¿qué ruta ofrece la descarga?
- ¿Qué recibe la persona cuando la lista está vacía?
- ¿Cómo se tratan las comas y las comillas en el título de un artículo?
- ¿Podrá alguien que revise el cambio más adelante ver que el listado original sigue siendo un contrato?

En el laboratorio del módulo 0006 usé OpenSpec para registrar la especificación vigente y el delta de la exportación. Después comprobé el cambio por HTTP con una base de datos SQLite desechable. Abrí la respuesta como CSV, comprobé los campos y el adjunto y confirmé que la respuesta JSON seguía disponible. También hice la prueba con una lista vacía. El archivo sigue incluyendo el encabezado.

Saber dónde encontrar cada evidencia facilita la revisión. OpenSpec localiza los cuatro artefactos de planificación. El verificador HTTP comprueba el contrato de la aplicación. El archivado consolida el requisito nuevo y conserva el anterior para la próxima persona que llegue al proyecto.

Dejé el flujo con Claude Code y una alternativa reproducible con el parche de referencia. [Artículo completo en GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/ARTICLE.es.md)

![La ruta real devuelve el adjunto y el verificador confirma los escenarios](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0006_openspec_claude_code/assets/03_http_terminal.png)

#OpenSpec #ClaudeCode #SDD #DesarrolloDeSoftware
