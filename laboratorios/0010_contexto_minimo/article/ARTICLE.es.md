# Contexto mínimo para tareas de agentes

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

![Un ticket se convierte en un paquete con la tarea, los criterios y campos opcionales dentro de un límite](../assets/es/00_cover_minimal_context.png)

Un ticket de soporte puede contener una descripción del error, conversaciones internas, notas y criterios de aceptación. Para pedir a un agente que corrija una lista de facturas, envía la tarea y las condiciones que debe demostrar la prueba. Un paquete pequeño y fácil de revisar hace explícito el contexto que recibe el agente.

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/). Es la única instalación obligatoria. Para una instalación nueva, usa la actualización más reciente de la serie 3.14.
- [Guía del módulo](../README.es.md#requisitos-previos).

## Define el contenido que debe llegar completo

El [script del laboratorio](../src/build_context.py) conserva `task` y `acceptance_criteria` en cada paquete. Los criterios son una lista de textos que describen comportamientos observables. Por ejemplo, las facturas duplicadas se condensan en una fila y el filtro sigue aceptando la palabra `região`. El ejemplo usa un ticket sintético preparado para compartir. Antes de enviar un ticket real, revisa el contenido de los campos autorizados y sustituye los identificadores o datos de clientes por ejemplos aprobados.

La nota `implementation_note` y la referencia `reference` son opcionales. El script intenta incluir primero la nota. Si supera el límite, todavía intenta añadir la referencia, que es más pequeña. Los campos nuevos del ticket quedan fuera hasta que el equipo los añada a la lista.

## Mide lo que recibe el consumidor

El script genera JSON compacto y lo serializa en UTF-8, incluido el salto de línea final. Mide los bytes codificados porque caracteres como `ã` ocupan más de un byte. Compara los límites de solicitud expresados en bytes con la salida efectiva. Para un presupuesto de tokens, mide también el prompt completo con la herramienta de conteo del modelo elegido. [RFC 8259, codificación de JSON](https://www.rfc-editor.org/rfc/rfc8259.html#section-8.1).

| Límite | Salida observada |
| --- | --- |
| 300 bytes | Tarea, criterios, nota y referencia |
| 200 bytes | Tarea, criterios y referencia, en 171 bytes |
| 140 bytes | Salida vacía y código `1` |

Si el límite es insuficiente, la salida estándar queda vacía. Recortar los criterios podría producir JSON válido y perder una condición que la prueba debe verificar.

## Revisa el paquete antes de usarlo

Guarda los criterios de aceptación antes de solicitar el cambio y vuelve a usarlos en la revisión del patch. Si un fallo requiere más detalles, añade un paso de reproducción sintético a un campo autorizado y compara las dos salidas. Revisa la lista de campos cuando cambie el destino de los datos.

## Show-Me-The-Code

### Opción 1. Genera el paquete en tu entorno

La [guía del módulo](../README.es.md) usa un límite de 200 bytes y explica cómo ejecutar las pruebas.

### Opción 2. Cambia el límite en el laboratorio aislado

En el [ejemplo práctico](../examples/README.es.md), compara 300, 200 y 140 bytes. Identifica el primer campo opcional excluido y consulta el código de salida cuando el paquete supera el límite.

### Cómo comprobar el resultado

Con 200 bytes, el paquete conserva la tarea, los criterios y la referencia. La nota opcional queda fuera y la prueba comprueba el recuento UTF-8 con el salto de línea. Si los campos obligatorios no caben, la CLI debe terminar sin emitir un paquete parcial.

[Código de la prueba](../../../tools/test_engineering_articles.py)

Ejecuta desde la raíz del repositorio.

```bash
python3 tools/test_engineering_articles.py ContextPacketTests -v
```

## Continúa la revisión

El paquete define lo que recibe el agente. Después de ejecutar, usa [los criterios de alcance de Git](../../0007_revisao_git_com_escopo/article/ARTICLE.es.md) para comprobar el patch y [el esquema de registros](../../0011_logs_sem_dados_sensiveis/article/ARTICLE.es.md) para limitar lo que se registra.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
