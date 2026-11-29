# Reproducción de llamadas a herramientas

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

![Un escenario sintético permite comparar el nombre, los argumentos y el orden de las llamadas](../assets/es/00_cover_tool_replay.png)

En un flujo de inventario, el almacén de la segunda llamada viene de la primera respuesta. Cuando cambie el resultado final, reproduce la secuencia con entradas y respuestas fijas. Así podrás localizar si el flujo solicitó otra herramienta, cambió un argumento o terminó demasiado pronto.

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/). Es la única instalación obligatoria. Para una instalación nueva, usa la actualización más reciente de la serie 3.14.
- [Guía del módulo](../README.es.md#requisitos-previos).

## Pasa la herramienta al flujo como dependencia

El [script del laboratorio](../src/replay_tools.py) recibe un objeto invocable en el punto en el que el flujo consulta sus herramientas. El flujo solicita `lookup_product` con el SKU y llama a `count_available` con el SKU y el almacén devuelto. El objeto de reproducción responde con el siguiente paso de la fixture local.

Una fixture de versión `1` describe el nombre, los argumentos y el resultado de cada paso. El diseño sigue la idea de sustituir una dependencia durante una prueba y comprobar los argumentos que recibe. [Biblioteca `unittest.mock` de Python](https://docs.python.org/3/library/unittest.mock.html).

## Compara cada llamada y comprueba el final

La reproducción compara el nombre de la herramienta y el diccionario de argumentos en la posición actual. El orden de las claves de un objeto JSON no afecta a la comparación. El orden de las llamadas forma parte de la prueba. Al final, `finish()` exige que se hayan consumido todos los pasos registrados.

| Resultado | Significado | Código de salida |
| --- | --- | --- |
| `matched` | Las llamadas coinciden y se consumió toda la fixture | `0` |
| `unexpected-call` | El nombre o los argumentos difieren en la posición indicada | `1` |
| `extra-call` | El flujo hizo una llamada después del final de la fixture | `1` |
| `unused-step` | El flujo terminó antes del próximo paso esperado | `1` |
| Diagnóstico fijo en stderr | La grabación o los datos que consume el flujo son inválidos | `2` |

## Cambia una respuesta para observar la discrepancia

El primer caso devuelve `lab-west` al consultar el producto, usa ese almacén en el segundo paso y presenta siete unidades. El segundo devuelve `lab-east` en el primer paso y conserva `lab-west` en el argumento esperado en el segundo. La reproducción se detiene en la llamada 2 y emite solo el estado, la posición y el motivo.

Comprueba también el resultado final. Si la cantidad registrada cambia de siete a ocho, las llamadas aún pueden coincidir. La aserción de cantidad en [`ToolReplayTests`](../../../tools/test_engineering_articles.py) cubre ese contrato. Mantén pruebas de integración específicas para disponibilidad, latencia y efectos en el servicio real.

## Show-Me-The-Code

### Opción 1. Reproduce la secuencia en tu entorno

La [guía del módulo](../README.es.md) usa la secuencia compatible y explica cómo ejecutar las pruebas.

### Opción 2. Reproduce una discrepancia en el laboratorio aislado

En el [ejemplo práctico](../examples/README.es.md), compara los dos archivos y reproduce la discrepancia entre almacenes. Para provocar una diferencia en la primera llamada, sustituye `--sku BOOK` por `--sku PEN` en la secuencia compatible.

### Cómo comprobar el resultado

La grabación compatible devuelve la cantidad 7. Al cambiar el almacén devuelto, la segunda llamada diverge y el informe indica su posición. La prueba distingue una secuencia distinta de un resultado inválido.

[Código de la prueba](../../../tools/test_engineering_articles.py)

Ejecuta desde la raíz del repositorio.

```bash
python3 tools/test_engineering_articles.py ToolReplayTests -v
```

## Continúa la revisión

Empieza con [fixtures reproducibles](../../0008_fixtures_reproduziveis/article/ARTICLE.es.md) para mantener estables las entradas. Usa [registros con campos limitados](../../0011_logs_sem_dados_sensiveis/article/ARTICLE.es.md) para mantener la evidencia operativa separada de la fixture sintética.

---

Artículo siguiente · [Compatibilidad de contratos de herramientas](../../0013_contratos_de_ferramentas/article/ARTICLE.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
