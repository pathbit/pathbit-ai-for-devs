# Registros de herramientas con campos limitados

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

![La proyección conserva operación, resultado y duración de un evento de herramienta](../assets/es/00_cover_safe_tool_logs.png)

Una herramienta de consulta falla. El equipo necesita saber qué operación falló y cuánto tardó. Para investigar esa señal, registra el resultado y la duración en un formato fijo. Las entradas, respuestas y excepciones sin procesar pueden contener datos de clientes, texto de prompts o credenciales.

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/). Es la única instalación obligatoria. Para una instalación nueva, usa la actualización más reciente de la serie 3.14.
- [Guía del módulo](../README.es.md#requisitos-previos).

## Elige los campos según las decisiones que ayudan a tomar

Usa el nombre de la operación para identificar si un problema ocurrió en la consulta o en el resumen. Usa el resultado y la duración para distinguir fallos de operaciones lentas. Los encabezados de autorización, las direcciones de correo y el texto libre de respuestas o excepciones quedan fuera del evento. Define los campos según el uso del registro y revisa cada adición antes de recogerla. [OWASP Logging Cheat Sheet, datos que se deben excluir](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html#data-to-exclude).

| Campo de salida | Valores admitidos en el laboratorio |
| --- | --- |
| `event` | Valor fijo `tool_completed` |
| `operation` | `lookup` o `summarize` |
| `outcome` | `ok`, `failed` o `skipped` |
| `duration_ms` | Entero de 0 a 600000 |
| `invalid_fields` | Nombres fijos de campos obligatorios ausentes o inválidos |

En producción, define la unidad y el intervalo de cada medida y verifica que los valores provengan de la instrumentación prevista. Los campos de diagnóstico que requieran texto libre necesitan un flujo separado con controles de acceso y retención.

## Construye un evento nuevo antes de registrarlo

El [script del laboratorio](../src/project_events.py) crea un diccionario nuevo con la estructura de la tabla. Descarta los valores que rechaza el esquema y registra los nombres de los campos inválidos. El último evento conserva `skipped` aunque la operación sea desconocida y la duración sea booleana. Cada objeto se serializa en una línea JSON.

Aplica la proyección antes del primer destino de telemetría, incluidos los registros de depuración y los exportadores. Revisa las bibliotecas que puedan capturar entradas o respuestas automáticamente. Mantén fuera de la recolección los datos brutos del laboratorio al reproducir el ejemplo.

## Comprueba qué aparece y qué queda fuera

Las pruebas comparan toda la salida y buscan marcadores sintéticos que deban permanecer en la entrada. Al ampliar el esquema, añade un evento válido, valores inesperados y un dato ficticio que solo pueda existir en la entrada. Comprueba la salida de error con el mismo cuidado. El laboratorio valida la estructura del lote antes de imprimir la primera línea y usa un mensaje fijo si no puede leerlo.

## Show-Me-The-Code

### Opción 1. Proyecta eventos en tu entorno

La [guía del módulo](../README.es.md) ejecuta el archivo de ejemplo y muestra cómo repetir las pruebas.

### Opción 2. Examina las tres líneas en el laboratorio aislado

El [ejemplo práctico](../examples/README.es.md) explica qué valores se conservaron y qué campos inválidos enumera la tercera línea.

### Cómo comprobar el resultado

La prueba pasa un evento con datos sensibles sintéticos. La salida debe mostrar la operación, el resultado y la duración permitidos, omitiendo campos privados. Un lote inválido debe rechazarse antes de emitir eventos parciales.

[Código de la prueba](../../../tools/test_engineering_articles.py)

Ejecuta desde la raíz del repositorio.

```bash
python3 tools/test_engineering_articles.py SafeLogTests -v
```

## Continúa la revisión

Aplica [contexto mínimo](../../0010_contexto_minimo/article/ARTICLE.es.md) antes de enviar datos al agente. Para reproducir una secuencia de llamadas, crea [una fixture sintética para la reproducción](../../0012_replay_de_ferramentas/article/ARTICLE.es.md) separada de los registros operativos.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
