# Flujo de favoritos en el panel

[Português (Brasil)](scenario.md) · [English](scenario.en.md) · **Español**

1. Abre solo la URL local del laboratorio y comprueba el título del panel.
2. Busca `MCP no Agregador` y espera a que se actualice la lista. Comprueba que `Roteamento no OpenCode` haya desaparecido de la cuadrícula de tarjetas, que es independiente del resumen.
3. Haz clic en `Favoritar` en la tarjeta de `MCP no Agregador`. Registra la confirmación `Adicionado aos favoritos`.
4. Activa el filtro `⭐ Apenas Favoritos` y confirma que aparece el artículo.
5. Recarga la página, activa de nuevo `⭐ Apenas Favoritos` y confirma que el favorito se conserva.
6. Borra la búsqueda si es necesario y haz clic en `Remover dos favoritos` en la misma tarjeta. Confirma que desapareció de la lista de favoritos y que el artículo de control sigue allí.

## Solicitud para Claude Code

> Usa solo Playwright MCP y la aplicación local indicada. Sigue el escenario anterior en el panel. En cada paso, registra el estado observado y el texto o elemento que demostró el resultado. Si algún paso falla, indica en qué estado te detuviste. Trabaja con los artículos de demostración y deja los archivos intactos.
