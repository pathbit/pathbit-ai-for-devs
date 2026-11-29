# Decide una entrega con contratos HTTP ejecutables

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/article/ARTICLE_LINKEDIN.en.md) · **Español**

El servidor devuelve HTTP 200 dos veces. ¿La segunda importación guardó duplicados? Lee los recuentos y el estado persistido antes de promover la versión.

## Requisitos previos

Consulta los enlaces oficiales de instalación en la [guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/README.es.md).

## Trata cada resultado como un contrato de entrega

La verificación inicia la aplicación Express real con una base SQLite nueva y sirve un RSS de ejemplo en loopback. La primera importación crea dos artículos, la segunda cero y el resumen confirma que persisten dos.

La suite comprueba nueve contratos, incluidos caché, búsqueda con tilde, paginación inválida y favoritos. Guarda el JSON junto al commit candidato. Una ejecución incompleta o cualquier contrato fallido bloquean la promoción.

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/README.es.md)

### Opción 2. Prueba el ejemplo aislado

[ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/article/ARTICLE.es.md)

### Cómo comprobar el resultado

El control inicia el Agregador con SQLite temporal y un feed sintético. La segunda importación debe conservar el número de artículos y la paginación inválida debe devolver `422`. El código de salida informa si pasaron los contratos.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0006_gate_de_release_de_contratos/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
