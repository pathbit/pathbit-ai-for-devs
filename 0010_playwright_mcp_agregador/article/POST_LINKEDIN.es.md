# Tu agente hizo clic en la estrella. ¿El artículo seguirá ahí mañana?

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/article/POST_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/article/POST_LINKEDIN.en.md) · **Español**

Al hacer clic en el botón de favoritos, la estrella puede cambiar antes de que sepas si se guardó el artículo. En esta entrega de Pathbit AI for Devs, volvemos al Agregador de Noticias que construimos con SDD y comprobamos la función tal como lo haría una persona que usa el panel.

1. Buscar una noticia y comprobar que la cuadrícula muestra la tarjeta correcta.
2. Marcarla como favorita y comparar el aviso de la pantalla con la lista que devuelve la API.
3. Recargar la página, volver a activar el filtro y encontrar el artículo.
4. Quitar solo la noticia elegida y confirmar que el favorito de control sigue ahí.

El laboratorio conecta Claude Code con Playwright MCP, usa el panel original y parte de tres noticias en una base SQLite desechable. La imagen muestra el resultado esperado después de recargar. El artículo explica cómo reproducirlo y comprobar la lista de favoritos en la API.

![Ejemplo de la cuadrícula filtrada de favoritos después de recargar](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0010_playwright_mcp_agregador/assets/05_apos_recarregar.png)

Si tuvieras que verificar así una acción de tu producto, ¿cuál tendría que sobrevivir a una recarga?

[Artículo y comandos del laboratorio en GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/README.es.md)

#Playwright #MCP #ClaudeCode #IngenieríaDeSoftware #Pathbit
