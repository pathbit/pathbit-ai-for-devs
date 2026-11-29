# Registra los datos que ayudan a diagnosticar una herramienta

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE_LINKEDIN.en.md) · **Español**

![Evento de herramienta con operación, resultado y duración](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0011_logs_sem_dados_sensiveis/assets/es/00_cover_safe_tool_logs.png)

Una consulta falló. Para investigar, el equipo necesita el tipo de operación, el resultado y el tiempo transcurrido.

## Requisitos previos

[Python 3.10 o posterior](https://www.python.org/downloads/).

## Define el esquema antes de registrar el evento

El laboratorio lee tres eventos sintéticos y emite una línea JSON por evento. Conserva operación, resultado y duración cuando cumplen el esquema. Para valores inválidos registra los nombres de los campos afectados.

Compara la entrada y el registro. Encabezados, direcciones de correo y respuestas en bruto quedan fuera de la salida de ejemplo. En tu aplicación, aplica el control antes del primer exportador. [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html#data-to-exclude).

## Show-Me-The-Code

### Opción 1. Sigue la guía local

[Guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/README.es.md)

### Opción 2. Ejecuta el escenario aislado

[Ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE.es.md)

### Cómo comprobar el resultado

La prueba pasa un evento con datos sensibles sintéticos. La salida debe mostrar la operación, el resultado y la duración permitidos, omitiendo campos privados. Un lote inválido debe rechazarse antes de emitir eventos parciales.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
