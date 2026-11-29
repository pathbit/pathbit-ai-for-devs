# Un guion de búsqueda y favoritos con resultados observables

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Inicie el panel según la [guía del módulo](../README.es.md). Copie [`.mcp.json`](.mcp.json) a la raíz de la aplicación desechable para usarlo con Claude Code. El [verificador directo](verify_dashboard.py) usa el mismo archivo.

## Ejecute el recorrido

Siga el [guion para el agente](scenario.es.md). Compruebe las tarjetas de `#articlesGrid` por separado del resumen de destacados. El resumen puede seguir mostrando títulos que ya no aparecen en la cuadrícula después de una búsqueda. Registre el estado del filtro antes y después de recargar.

Ejecute este script desde la raíz del repositorio mientras el Agregador esté escuchando en el puerto de la demostración.

```bash
python3 0010_playwright_mcp_agregador/examples/verify_dashboard.py
```

La salida esperada confirma, en este orden, el filtro de búsqueda, la escritura de favoritos, la persistencia tras recargar y la eliminación. Si una ejecución se interrumpió después de marcar el favorito, prepare una copia nueva y cargue los datos de ejemplo en una base nueva antes de repetir el guion completo.
