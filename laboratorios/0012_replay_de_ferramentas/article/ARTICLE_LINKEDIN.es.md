# Reproduce las llamadas para encontrar la primera discrepancia

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE_LINKEDIN.en.md) · **Español**

![Una fixture sintética permite comparar llamadas en orden](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0012_replay_de_ferramentas/assets/es/00_cover_tool_replay.png)

Un flujo de inventario obtiene el almacén en el primer paso y consulta la cantidad en el segundo. Un cambio en la primera respuesta cambia el argumento posterior.

## Requisitos previos

[Python 3.10 o posterior](https://www.python.org/downloads/).

## Controla las respuestas del ejemplo

La fixture local contiene el nombre, los argumentos y la respuesta de cada herramienta. El flujo recibe las respuestas sintéticas en orden y la reproducción comprueba cada llamada. La secuencia compatible muestra siete unidades.

En el segundo escenario, la primera respuesta cambia el almacén. La reproducción señala la llamada 2 e indica el motivo. Las aserciones del laboratorio también verifican el recuento final.

## Show-Me-The-Code

### Opción 1. Sigue la guía local

[Guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/README.es.md)

### Opción 2. Ejecuta el escenario aislado

[Ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE.es.md)

### Cómo comprobar el resultado

La grabación compatible devuelve la cantidad 7. Al cambiar el almacén devuelto, la segunda llamada diverge y el informe indica su posición. La prueba distingue una secuencia distinta de un resultado inválido.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0012_replay_de_ferramentas/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
