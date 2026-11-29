# Prepara el contexto antes de enviar la tarea al agente

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE_LINKEDIN.en.md) · **Español**

![Un ticket se convierte en un paquete con un límite de bytes](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0010_contexto_minimo/assets/es/00_cover_minimal_context.png)

Un ticket de facturación incluye criterios de aceptación y conversaciones internas. Elige los campos necesarios para que el contexto de la tarea sea manejable.

## Requisitos previos

[Python 3.10 o posterior](https://www.python.org/downloads/).

## Usa un límite de bytes y conserva los criterios

El laboratorio transforma un ticket sintético en JSON UTF-8. Con un límite de 200 bytes conserva la tarea, los criterios y una referencia en 171 bytes. La nota opcional entra con un límite mayor.

Con 140 bytes el comando falla y deja vacía la salida estándar. Así puedes revisar cada criterio antes de enviar un paquete completo. Examina el contenido de los campos autorizados y usa entradas adecuadas para su destino.

## Show-Me-The-Code

### Opción 1. Sigue la guía local

[Guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/README.es.md)

### Opción 2. Ejecuta el escenario aislado

[Ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE.es.md)

### Cómo comprobar el resultado

Con 200 bytes, el paquete conserva la tarea, los criterios y la referencia. La nota opcional queda fuera y la prueba comprueba el recuento UTF-8 con el salto de línea. Si los campos obligatorios no caben, la CLI debe terminar sin emitir un paquete parcial.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0010_contexto_minimo/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
