# ¿Planificar, reproducir o preguntar? Decide antes de pedir código al agente

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

«Exportar los favoritos como los usa el equipo en la hoja de cálculo». Un agente podría suponer que el formato es CSV, elegir columnas y empezar a programar. ¿Qué favoritos se incluyen, en qué orden y con qué cabecera? Las respuestas pertenecen a la especificación.

La serie explica especificaciones ejecutables en el [0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.es.md) y el [0006 en portugués](../../0006_openspec_claude_code/article/ARTICLE.md). Este ejercicio ayuda a elegir **el siguiente paso que reduce la incertidumbre**.

| Opción | Primer paso |
| --- | --- |
| `draft-plan` | Proponer un plan revisable a partir del alcance y los criterios registrados. |
| `clarify` | Preguntar por una regla, un límite del alcance o un resultado esperado ausente. |
| `reproduce` | Preparar una reproducción mínima de una regresión sin confirmar. |
| `human-review` | Pedir a la persona responsable que revise el impacto. |

Junto con el pedido, indica si es una funcionalidad o un bug, si se ha reproducido, los criterios de aceptación y si hay que migrar los datos existentes. El modelo lee esa información y sugiere una opción. La aplicación manda las migraciones a revisión, los bugs sin confirmar a reproducción y las peticiones sin criterios a aclaración, en ese orden. En los demás casos puede usar la propuesta validada. La política verifica la presencia de criterios. Una persona todavía debe comprobar que se puedan poner a prueba.

## Show-Me-The-Code

### 1. Compara los cuatro casos controlados

Desde la raíz del repositorio, usa Python 3.10 o posterior.

```bash
python3 tools/decision_labs.py spec --case ambiguous-export
python3 tools/decision_labs.py spec --case export-ready
python3 tools/decision_labs.py spec --case unconfirmed-bug
python3 tools/decision_labs.py spec --case storage-migration
```

| Caso | `proposal` | `action` |
| --- | --- | --- |
| `ambiguous-export` | `draft-plan` | `clarify` |
| `export-ready` | `draft-plan` | `draft-plan` |
| `unconfirmed-bug` | `draft-plan` | `reproduce` |
| `storage-migration` | `draft-plan` | `human-review` |

Los cuatro casos reproducen la misma elección controlada con una puntuación suficiente. Cambia la evidencia. `export-ready` usa la cabecera `title,url` y conserva el orden visible. Esos criterios pertenecen al ejemplo ficticio. Si trabajas sobre el Agregador de la serie, consulta la [especificación del 0006 en portugués](../../0006_openspec_claude_code/README.md).

### 2. Prueba la misma petición con un modelo real

Tras configurar los modelos en [0011](../../0011_modelos_de_decisao_triagem/README.es.md), ejecuta uno o ambos comandos. La salida debe mostrar una `proposal` permitida, ningún `inference_error` y `action: clarify`.

```bash
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py spec --case ambiguous-export --backend laya --require-inference
python3 tools/decision_labs.py spec --case ambiguous-export --backend ollama --require-inference
```

En una ejecución real de `ambiguous-export`, Laya 0.5.6 propuso `reproduce`. La aplicación mantuvo `clarify` por falta de criterios de aceptación. La misma regla explica el resultado controlado.

### 3. Ejecuta con una entrada editable

El comando crea una copia editable del objeto `input`. La copia original conserva `action: clarify`. Si añades un criterio que se pueda probar, comprueba la nueva propuesta y revisa el siguiente paso.

```bash
lab="$(mktemp -d)"
python3 - "$lab/request.json" <<'PY'
import json
from pathlib import Path
import sys

fixtures = Path("0013_modelos_de_decisao_specs/examples/cases.json")
request = json.loads(fixtures.read_text(encoding="utf-8"))["ambiguous-export"]["input"]
Path(sys.argv[1]).write_text(json.dumps(request, ensure_ascii=False), encoding="utf-8")
PY
.venv/bin/python tools/decision_labs.py spec --input "$lab/request.json" --backend laya --require-inference
```

## Convierte la acción en una tarea revisable

Para `clarify`, pide dos ejemplos de salida y el conjunto exacto de favoritos. Para `reproduce`, registra la secuencia mínima con el resultado esperado y el observado, y enlaza la prueba que falla cuando esté disponible. Para `draft-plan`, pide archivos probables y una verificación por criterio de aceptación. Para `human-review`, comparte el contexto con quien gestiona los datos o la regla de producto.

El CLI imprime una vista previa del siguiente paso. Úsala en una incidencia, en una revisión de requisitos o justo antes de abrir una sesión de código.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
