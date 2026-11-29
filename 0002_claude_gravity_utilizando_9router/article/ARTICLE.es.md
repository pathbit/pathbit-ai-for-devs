# ClaudeGravity y el enrutamiento por gateway para agentes de código

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

> **Compatibilidad.** La publicación original documentó la integración ClaudeGravity tal como existía durante el experimento. El conector, los alias de modelos, las mediciones y las capturas son históricos. Google indica que los agentes de terceros que usan Gemini deben usar credenciales de API de Google AI Studio o Gemini Enterprise. Google identifica el uso de una sesión de Antigravity a través de herramientas de terceros como una infracción de sus términos. [Preguntas frecuentes de Google Antigravity](https://antigravity.google/docs/faq) · [Guía de claves de la API de Gemini](https://ai.google.dev/gemini-api/docs/api-key).

Estudia cómo interactúan un cliente de código, un gateway y un proveedor de inferencia. Usa APIs documentadas y una cuenta autorizada al reproducir el patrón de gateway.

## Requisitos previos

- [Claude Code](https://code.claude.com/docs/en/setup) para abrir una sesión autorizada.
- Una ruta autorizada compatible con Messages y la clave de su gateway. Comprueba los clientes y modelos que admite. [Documentación de gateways de Claude Code](https://code.claude.com/docs/en/llm-gateway-connect).
- Opcional para un gateway de pruebas propio. [Docker con Compose](https://docs.docker.com/compose/install/) y las [instrucciones de la versión de 9Router](https://github.com/decolua/9router).

## Sigue la petición por tres capas

El cliente de código gestiona el espacio de trabajo, el prompt y las llamadas a herramientas. El gateway autentica al cliente, resuelve el identificador del modelo y traduce solicitudes y respuestas cuando hace falta. El proveedor autoriza la inferencia, aplica cuotas y devuelve resultados del modelo. La responsabilidad de cada capa ayuda a diagnosticar respuestas 401, 404 o 429.

El caso histórico de ClaudeGravity usó 9Router, Claude Code, traducción de protocolos, compresión de contexto y alias de modelos para funciones distintas. El catálogo disponible procedía de ese gateway. Un alias puede diferir del identificador oficial del proveedor y tener límites distintos. Revisa el catálogo actual de la API y el mapeo de rutas del gateway antes de configurar un modelo. [Documentación de modelos Gemini](https://ai.google.dev/gemini-api/docs/models).

## Comprueba el protocolo y la autenticación

Para un gateway autorizado de Claude Code, empieza por el método de conexión que documente el gateway. Uno compatible con Messages recibe las solicitudes en la ruta prevista del protocolo Messages. Verifica por separado la URL base y la ruta resultante para detectar un `/v1` duplicado. Las sesiones de escritorio, terminal y alojadas pueden usar métodos de conexión distintos. Comprueba la interfaz antes de aplicar la configuración de terminal. [Documentación de gateways de Claude Code](https://code.claude.com/docs/en/llm-gateway-connect).

Una respuesta HTTP o una lista de modelos ofrece evidencia limitada. Prueba una respuesta en streaming hasta el final antes de depender de esa función. Verifica una llamada de herramienta aprobada y su resultado en un proyecto desechable antes de probar tareas de código. Un gateway puede aceptar Messages y admitir solo ciertas herramientas, funciones o versiones del cliente.

## Conserva evidencia para las operaciones

Registra la versión del cliente, el build del gateway, el identificador de la ruta, el estado de respuesta del proveedor y el tiempo. La configuración, la autenticación, el mapeo y la inferencia tienen fallos distintos. Confirma la clave autorizada ante 401. Revisa URL y ruta ante 404. Para 429, consulta las cuotas y respeta el límite de reintentos. Restringe el acceso a las operaciones y registros del gateway. [El laboratorio de OpenCode](../../0009_opencode_9router_ollama/article/ARTICLE.md) muestra cómo comparar rutas y códigos de estado de endpoints locales.

## Gestiona las rutas de forma explícita

Usa configuración en el alcance del proyecto, una credencial aprobada por conexión y reglas documentadas de enrutamiento. Separa rutas de prueba y producción. Comprueba permisos y costo antes de añadir una ruta, publica solo metadatos seguros y planifica la revocación de claves. [Políticas de respaldo en el artículo 0003](../../0003_fallback_modelos_gratuitos_9router/article/ARTICLE.es.md).

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[Guía del módulo](../README.es.md).

### Opción 2. Prueba en un entorno aislado

Usa un proyecto controlado y compara el resultado con los pasos del ejercicio. [Ejemplo práctico](../examples/README.es.md).

### Cómo comprobar el resultado

El diagnóstico recibe dos respuestas HTTP `200`. Acepta un `requireLogin` booleano y rechaza el mismo campo como texto. La prueba también verifica que `--somente-saude` termina sin pedir una clave. La salud del endpoint se comprueba por separado de la inferencia.

[Código de la prueba](../../tools/test_architecture_and_sizing.py)

Ejecuta desde la raíz del repositorio.

```bash
python3 tools/test_architecture_and_sizing.py -k test_gateway_health
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
