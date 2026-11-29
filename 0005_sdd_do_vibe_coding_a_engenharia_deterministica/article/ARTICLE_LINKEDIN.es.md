# Convierte una tarea del agente en una prueba de aceptación

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE_LINKEDIN.en.md) · **Español**

Al pedir un importador RSS todavía queda definir qué cuenta como artículo existente. El Agregador usa el enlace como clave de duplicados y comprueba qué pasa al recibir otra vez el mismo feed.

## Requisitos previos

Consulta los enlaces oficiales de instalación en la [guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.es.md).

## Escribe el criterio antes del cambio

Empieza con objetivo, requisitos, alcance, restricciones y evidencia de aceptación observable. Revisa el plan con el agente, implementa un incremento pequeño y comprueba el resultado con pruebas y revisión del diff.

El artículo recorre seis incrementos, desde importar feeds hasta generar un panel. El módulo funciona con Node.js y un resumen local. Usa las especificaciones de ejemplo para seguir una decisión de implementación hasta el criterio que satisface.

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.es.md)

### Opción 2. Prueba el ejemplo aislado

[ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.es.md)

### Cómo comprobar el resultado

La suite convierte los criterios de las especificaciones en comprobaciones ejecutables. Verifica paginación, filtros, resúmenes en caché y el cambio de favoritos. Lee una prueba junto a su especificación para ver cómo el criterio se convierte en evidencia.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
