# Ejercicios en el Agregador

[Português (Brasil)](prompts.md) · [English](prompts.en.md) · **Español**

## Mostrar cuántos artículos aparecen en los resultados

> /planejar-mudanca Muestra cuántos artículos aparecen en el panel después de filtrar por categoría. Distingue la cantidad devuelta del total almacenado.

La propuesta debe identificar `GET /artigos`, el filtro `categoria` y el código que renderiza el listado en `src/public/index.html`. Define qué ocurre si la lista contiene resultados o está vacía. Antes de hablar del total almacenado, comprueba si la API lo devuelve.

## Mostrar mensajes al cambiar favoritos

> /planejar-mudanca Muestra un mensaje claro en el panel después de marcar un artículo como favorito o quitarlo de favoritos.

Comprueba dónde actualiza el estado y muestra mensajes la aplicación. Si el comportamiento actual cubre la solicitud, la propuesta puede señalar qué tendría que cambiar para justificar otra actualización.
