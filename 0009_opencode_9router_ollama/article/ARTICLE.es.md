# OpenCode con 9Router y Ollama — Cómo saber adónde fue tu petición

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

![Portada del artículo sobre selección de modelos en OpenCode](../assets/00_capa.png)

← [0008 · Claude Code y Git Worktrees](../../0008_claude_code_worktrees/article/ARTICLE.es.md) · [Índice de la serie](../../README.es.md) · [0010 · Playwright MCP en el Agregador](../../0010_playwright_mcp_agregador/article/ARTICLE.es.md) →

## Llegó la respuesta. ¿De dónde vino?

Configuras OpenCode con un combo de 9Router y conectas un modelo local de Ollama. Abres el Agregador y pides una explicación de la ruta de favoritos. La terminal muestra una respuesta perfectamente plausible. El texto describe la ruta que conoces. Queda una pregunta operativa. ¿Qué endpoint recibió el archivo?

Hay tres decisiones. OpenCode selecciona un proveedor y un ID de modelo. 9Router puede aplicar su propia política después de recibir la petición. Ollama carga y ejecuta el modelo de la etiqueta solicitada. Una respuesta en lenguaje natural muestra lo que se generó. Para identificar la ruta, quien opera el transporte necesita otra evidencia.

El [artículo 0003](../../0003_fallback_modelos_gratuitos_9router/article/ARTICLE.es.md) explica la cadena de fallback entre proveedores. Aquí nos centramos en el límite inmediatamente anterior. Configuraremos dos rutas en el mismo cliente, comprobaremos la ruta HTTP y el ID enviado a cada una y después conectaremos servicios reales. La primera etapa se puede completar con Python y OpenCode, sin comprar crédito para modelos ni exponer código del proyecto.

## Selección, enrutamiento y ejecución

![Flujo desde la selección del modelo hasta el recibo HTTP](../assets/01_roteamento_modelos.png)

| Decisión | Dónde ocurre | Evidencia práctica |
| --- | --- | --- |
| Qué proveedor se seleccionó | OpenCode lee `--model provedor/id` y la configuración del proyecto | La entrada de configuración y el nombre elegido en el comando |
| Qué URL recibió la petición | El cliente construye la URL a partir de `baseURL` | El registro del servicio receptor o una sonda local |
| Qué ID llegó | El cuerpo JSON de la petición de generación | El contrato de la sonda o un registro de petición con el campo `model` |
| Qué miembro del combo atendió la petición | La política y el estado de 9Router | Telemetría de la instancia para esa petición |
| Qué pesos cargó el servicio local | Ollama resuelve la etiqueta instalada | El catálogo de Ollama, los modelos cargados y la información de ejecución |
| Qué respuesta sirve para la tarea | Evaluación del desarrollador, pruebas y métricas de la tarea | Un diff revisado o una respuesta comprobada contra el contrato del proyecto |

El ID `router/pathbit-code` indica que OpenCode seleccionó el proveedor `router` y envió `pathbit-code` como modelo. En una instancia real, ese ID puede identificar un combo con varios miembros. La CLI conoce la dirección y el ID inicial. El trace del gateway permite comprobar si hubo fallback.

`local/qwen2.5-coder:7b` selecciona otra entrada de configuración. Los dos puntos forman parte de la etiqueta de Ollama. Una instalación con `qwen2.5-coder:3b`, por ejemplo, tiene otra etiqueta y debe usar ese mismo valor en la llamada y en la configuración.

## Qué aporta una API compatible

El [archivo de configuración](../examples/opencode.json.example) registra dos entradas en `providers`. Ambas usan el adaptador `@opencode/ai/providers/openai-compatible`. Así el cliente construye las peticiones de completions de manera uniforme. Los servicios reales pueden exponer catálogos de modelos distintos y comportarse de manera diferente en las llamadas a herramientas y el streaming.

| Entrada | Identificador de sesión | URL base del laboratorio | Conexión con el servicio real |
| --- | --- | --- | --- |
| `router` | `router/pathbit-code` | `http://127.0.0.1:19809/router/v1` | `PATHBIT_ROUTER_BASE` apunta a la API del gateway y `PATHBIT_ROUTER_KEY` viene de la sesión |
| `local` | `local/qwen2.5-coder:7b` | `http://127.0.0.1:19809/local/v1` | `PATHBIT_OLLAMA_BASE` apunta a la API en loopback y el servicio local predeterminado usa el valor `ollama` |

La configuración completa usa como clave el nombre del proveedor y solo enumera el modelo que debe recibir cada destino. Es idéntica al ejemplo versionado.

```json
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "router": {
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "{env:PATHBIT_ROUTER_BASE}",
        "apiKey": "{env:PATHBIT_ROUTER_KEY}"
      },
      "models": {
        "pathbit-code": { "name": "Pathbit Code" }
      }
    },
    "local": {
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "{env:PATHBIT_OLLAMA_BASE}",
        "apiKey": "ollama"
      },
      "models": {
        "qwen2.5-coder:7b": { "name": "Qwen 2.5 Coder 7B" }
      }
    }
  }
}
```

Lee cada entrada de fuera hacia dentro. En `router/pathbit-code`, `router` resuelve `providers.router` y `pathbit-code` resuelve la clave de `models`. El nombre visible `Pathbit Code` ayuda a reconocer la opción en la interfaz. Puedes cambiarlo sin alterar el ID que acepta el endpoint. La interpolación `{env:PATHBIT_ROUTER_BASE}` deja la dirección fuera del archivo versionado y `{env:PATHBIT_ROUTER_KEY}` hace lo mismo con la credencial.

Al adaptar el ejemplo a otro proyecto, usa nombres de proveedor distintos y empieza con una etiqueta por proveedor. Si dos entradas apuntan a destinos distintos, elige explícitamente mediante `--model provedor/id` durante el diagnóstico. El ID de modelo puede coincidir en ambas entradas. La clave del proveedor identifica la configuración del transporte.

La opción `--standalone` mantiene la ejecución en el modo local de la CLI. Ejecuta el comando desde el directorio que contiene `opencode.json`. Si tu workspace ya define plugins u otras fuentes de configuración, empieza por reproducir el error en el directorio temporal. Si la sonda funciona allí y el proyecto falla, compara el modelo seleccionado, la dirección resuelta y la configuración encontrada en cada entorno.

El esquema de URI del laboratorio mantiene los destinos separados con un solo puerto. El adaptador añade la ruta `/chat/completions`. En una instancia real, la base suele terminar en `/v1`. Guarda únicamente los nombres de las variables en el ejemplo y deja la clave real en el entorno de la sesión. Si la instancia de Ollama usa un proxy autenticado, usa la autenticación que este exija.

Puede resultar tentador modificar el archivo global para que el combo esté disponible en todos los proyectos. En este primer ejercicio, la configuración vive en un directorio temporal. Así puedes reproducir las llamadas con plugins, ajustes y claves aislados de tu workspace habitual. Tras validar los contratos, usa la configuración de proyecto donde te resulte útil y deja las credenciales fuera de Git. [Documentación de proveedores en OpenCode](https://opencode.ai/docs/providers/) · [Compatibilidad con OpenAI en Ollama](https://docs.ollama.com/api/openai-compatibility)

## Paso 1 · Inicia un destino con respuestas conocidas

Usa Python 3.10+ y OpenCode 2.4.x. La reproducción que muestran las capturas se hizo con OpenCode 2.4.1. Inicia la sonda en una terminal desde la raíz del repositorio de la serie.

```bash
python3 0009_opencode_9router_ollama/examples/probe_server.py --port 19809
```

La sonda escucha en `127.0.0.1`. Reconoce dos pares y rechaza las combinaciones desconocidas. Cada ruta tiene un modelo esperado y un recibo fijo. Lo importante es comprobar el par. Un servidor que respondiera siempre `OK` daría un falso positivo si el cliente envía la etiqueta equivocada a la ruta correcta.

| Ruta recibida | Campo `model` esperado | Contenido devuelto |
| --- | --- | --- |
| `/router/v1/chat/completions` | `pathbit-code` | `PATHBIT_ROUTER_OK` |
| `/local/v1/chat/completions` | `qwen2.5-coder:7b` | `PATHBIT_LOCAL_OK` |

La sonda devuelve `404` fuera de esas rutas. Un cuerpo inválido o un modelo que no corresponde a la ruta producen `400`. La sonda implementa JSON y SSE para aceptar tanto una petición sin streaming como una que solicita respuestas por eventos. El código cabe en un archivo que puedes leer junto con la salida de la terminal. [Código de la sonda](../examples/probe_server.py)

## Paso 2 · Abre el cliente en un directorio de laboratorio

En otra terminal, parte de la raíz de la serie y crea la configuración de proyecto. `lab-only` es una credencial ficticia de demostración. Las URL del laboratorio usan el servidor local que acabas de iniciar.

```bash
lab=$(mktemp -d)
cp 0009_opencode_9router_ollama/examples/opencode.json.example "$lab/opencode.json"
cd "$lab"
export PATHBIT_ROUTER_BASE=http://127.0.0.1:19809/router/v1
export PATHBIT_ROUTER_KEY=lab-only
export PATHBIT_OLLAMA_BASE=http://127.0.0.1:19809/local/v1
opencode --standalone run --model router/pathbit-code 'Return only a route receipt.'
opencode --standalone run --model local/qwen2.5-coder:7b 'Return only a route receipt.'
```

La primera ejecución devolvió `PATHBIT_ROUTER_OK`. La segunda devolvió `PATHBIT_LOCAL_OK`. Las dos sesiones usaron el mismo prompt. La diferencia proviene de la selección del proveedor y la comprobación en el servidor. En la captura, el puerto de la sonda se asignó de forma dinámica. Las rutas son las del ejemplo.

![OpenCode con los recibos de router y local](../assets/02_respostas_cli.png)

El registro HTTP guarda la ruta y el código de estado. En la ejecución capturada, esta versión del cliente hizo dos peticiones `POST` a cada ruta. Para validar tu configuración, comprueba que ruta, ID y recibo coinciden. El número de llamadas internas puede variar según la versión del cliente.

![Rutas HTTP de ejemplo esperadas en cada prefijo](../assets/03_trafego_sonda.png)

## Observa cómo falla la sonda antes de cambiar el destino

Los dos recibos muestran los recorridos que tuvieron éxito. Una comprobación de control ayuda a ver qué distingue realmente el laboratorio. Con la sonda del paso 1 en ejecución, envía el modelo local a la ruta conocida del gateway. También puedes enviar el ID correcto del modelo a una ruta que no existe de forma deliberada.

```bash
probe=http://127.0.0.1:19809
curl -sS -i -H 'Content-Type: application/json' \
  -d '{"model":"pathbit-code"}' "$probe/router/v1/chat/completions"
curl -sS -i -H 'Content-Type: application/json' \
  -d '{"model":"qwen2.5-coder:7b"}' "$probe/router/v1/chat/completions"
curl -sS -i -H 'Content-Type: application/json' \
  -d '{"model":"pathbit-code"}' "$probe/invalido/v1/chat/completions"
```

![Respuestas HTTP previstas para una petición aceptada, un modelo incorrecto y una ruta desconocida](../assets/04_controles_sonda.png)

Las tres peticiones devolvieron `200`, `400` con `Expected model pathbit-code` y `404` con `Unknown route`. El segundo error indica que la ruta llegó al handler correcto y que el cuerpo incumplió su contrato. El tercero interrumpe la llamada antes de interpretar el modelo. Usa esta diferencia para decidir si debes revisar la entrada `models` o la URL.

### Qué demuestra el recibo cuando la respuesta llega en partes

El cliente y el servidor pueden negociar un flujo de eventos. Si la petición contiene `stream:true`, la sonda emite `text/event-stream` y cierra la secuencia con `[DONE]`. En modo JSON devuelve una respuesta de completions con un solo mensaje. La comprobación de `model` ocurre antes de elegir la representación. Por eso los códigos de estado se aplican a ambos modos de petición.

Un servicio real puede devolver `200` y quedarse sin texto visible si el adaptador no interpreta el último evento. Eso requiere revisar la compatibilidad del streaming y el registro del cliente. Un error de modelo en la sonda ocurre antes de emitir eventos. Mantener los controles pequeños permite determinar qué capa falló.

## Paso 3 · Cambia un destino cada vez

Cuando el circuito con la sonda funcione, conecta primero el gateway o primero Ollama. Deja el otro en la sonda para entender un resultado nuevo cada vez. El [procedimiento para servicios reales](../examples/README.es.md) reúne comandos de consulta y ejemplos de sesiones.

### Conecta 9Router

Usa la dirección de la instancia que administras y una clave con alcance para el combo. En el ejemplo local, la API está en `http://127.0.0.1:20128/v1`. Consulta el catálogo antes de iniciar la sesión. Puedes comprobar el ID sin buscar la clave en registros ni pegarla en el proyecto.

```bash
export PATHBIT_ROUTER_BASE=http://127.0.0.1:20128/v1
curl -fsS -H "Authorization: Bearer $PATHBIT_ROUTER_KEY" "$PATHBIT_ROUTER_BASE/models"
opencode --standalone run --model router/pathbit-code 'Responda apenas OK.'
```

Estos comandos presuponen que has configurado `PATHBIT_ROUTER_KEY` para tu instancia. Sustituye el valor de demostración por medio del prompt protegido del procedimiento. Si el catálogo expone otro ID de combo, cambia la clave de `providers.router.models` y el identificador pasado a `--model`. Tras una ejecución correcta, busca la misma transacción en la instancia del gateway para saber qué miembro del combo respondió.

### Conecta Ollama

Ollama debe estar en ejecución en la dirección de loopback configurada. Comprueba si existe la etiqueta antes de pedir una inferencia. `ollama pull` descarga el modelo y requiere tiempo y espacio en disco.

```bash
export PATHBIT_OLLAMA_BASE=http://127.0.0.1:11434/v1
ollama pull qwen2.5-coder:7b
ollama list
opencode --standalone run --model local/qwen2.5-coder:7b 'Responda apenas OK.'
```

La calidad, la velocidad, el uso de memoria y la compatibilidad con herramientas pueden variar por modelo, hardware y cliente. Haz una petición sencilla antes de abrir código o activar herramientas. Si alternas entre proyectos en la misma máquina, comprueba qué modelo está cargado. Un fallo de memoria al cargar requiere un diagnóstico distinto de una etiqueta ausente del catálogo.

## Paso 4 · Haz la misma pregunta sobre el código en los dos destinos

Cuando ambos destinos autorizados funcionen, prepara una [copia del Agregador para el laboratorio](../../0006_openspec_claude_code/README.es.md). Copia `opencode.json` a esa copia. Usa la misma pregunta, un archivo autorizado y criterios que puedas comprobar en el código.

```bash
opencode --standalone run --model router/pathbit-code \
  'Quais métodos e formatos o módulo de favoritos expõe? Cite a informação que confirma cada um.' \
  --file src/routes/favoritos.js
opencode --standalone run --model local/qwen2.5-coder:7b \
  'Quais métodos e formatos o módulo de favoritos expõe? Cite a informação que confirma cada um.' \
  --file src/routes/favoritos.js
```

Usa `--file` solo con destinos autorizados a recibir ese archivo. Un proxy en `127.0.0.1` puede reenviar peticiones a otro servicio. La ruta de red y la política del gateway indican qué datos salen de la máquina. Ejecuta las sesiones por separado para vincular cada resultado con su configuración y evitar que el historial de conversación influya en la comparación.

| Criterio | Cómo evaluarlo en el Agregador |
| --- | --- |
| Corrección | Compara los métodos y formatos mencionados con las rutas registradas y las respuestas reales |
| Especificidad | Busca archivos, handlers y condiciones que la persona revisora pueda consultar |
| Costo y latencia | Mide las dos sesiones en las mismas condiciones y registra el método antes de concluir |
| Contexto enviado | Usa el destino autorizado y registra qué archivos y herramientas tenían permiso |
| Disponibilidad | Comprueba si la instancia receptora estaba sana y si hubo fallback en el gateway |

El laboratorio con la sonda comprobó las dos direcciones y los dos ID con respuestas deterministas. El paso anterior es la evaluación que puedes ejecutar con tus propias instancias y modelos. Separar las etapas mantiene la calidad de la respuesta fuera de la prueba de transporte.

## Diagnostica el problema sin adivinar a partir del texto de la respuesta

| Síntoma | Primera comprobación | Qué distingue la observación |
| --- | --- | --- |
| `model not found` antes de que llegue tráfico a la sonda | Nombre del proveedor, ID y directorio que contiene `opencode.json` | Validación en el cliente y resolución de la configuración |
| `404` en la sonda | URL recibida y `baseURL` con `/v1` | Prefijo incorrecto o ruta HTTP ausente |
| `400` con `Expected model` en la sonda | Ruta y valor enviado en `model` | El cliente llegó al servidor con el ID equivocado |
| `401` o `403` en el gateway real | Clave, alcance e instancia configurada | Permisos de la API o del combo |
| Respuesta del modelo sin la herramienta esperada | Funcionalidad anunciada por el modelo y su adaptador | Límite de capacidad posterior al transporte |
| La sesión local tarda o termina al cargar | `ollama list`, `ollama ps` y recursos disponibles en la máquina | Modelo instalado frente a modelo cargado |
| El gateway responde, pero no queda claro si hubo fallback | Trace de la transacción en 9Router | La recepción de HTTP no muestra qué upstream atendió la petición |

Las dos rutas cubren necesidades diferentes que pueden convivir. El gateway centraliza la política, la observabilidad y la selección de proveedores. El endpoint local permite elegir un modelo instalado en la máquina, donde tú gestionas los recursos y la compatibilidad del hardware. Una vez verificada la ruta, puedes elegir un destino por tarea y revisar el resultado contra el código. En el [artículo 0010](../../0010_playwright_mcp_agregador/article/ARTICLE.es.md), la misma práctica de comprobar límites pasa del transporte a la interfaz y al estado del servidor.

## Referencias

- [Proveedores en OpenCode](https://opencode.ai/docs/providers/)
- [Compatibilidad con OpenAI en Ollama](https://docs.ollama.com/api/openai-compatibility)
- [Sonda en Python](../examples/probe_server.py) · [Configuración de OpenCode](../examples/opencode.json.example) · [Figuras del ejercicio](../assets/figuras.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
