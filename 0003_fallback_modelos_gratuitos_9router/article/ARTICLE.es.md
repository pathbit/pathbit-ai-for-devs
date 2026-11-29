# Respaldo entre rutas autorizadas de 9Router

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

> **Compatibilidad.** El catálogo original y los grupos preconfigurados describen una instalación histórica de 9Router. Usa proveedores y credenciales que tu espacio de trabajo tenga autorización para usar. Google indica que los agentes de terceros que usan Gemini deben usar credenciales de API de Google AI Studio o Gemini Enterprise. Google identifica el uso de una sesión de Antigravity a través de herramientas de terceros como una infracción de sus términos. [Preguntas frecuentes de Google Antigravity](https://antigravity.google/docs/faq) · [Guía de claves de la API de Gemini](https://ai.google.dev/gemini-api/docs/api-key).

Planifica una cascada acotada de modelos para un cliente de código. Mide qué rutas completan una petición y trata de forma explícita las interrupciones de streaming y los efectos de herramientas.

## Requisitos previos

- [9Router](https://github.com/decolua/9router) para probar un catálogo configurado. Sigue la guía de instalación de la versión elegida.
- Una credencial de API autorizada y un nombre documentado de modelo por cada ruta externa. Para una ruta local, prepara primero el runtime y el modelo. [Descargas de Ollama](https://ollama.com/download).
- Opcional. [Claude Code](https://code.claude.com/docs/en/setup) para ejercicios con un cliente de código.

## Elige rutas por compatibilidad y causa

Una cascada de respaldo prueba la próxima ruta elegible cuando un error coincide con la política. Especifica para cada ruta el proveedor, el proyecto autorizado, el identificador del modelo, el límite de costo, de contexto y de salida, y las herramientas esperadas. Elige nombres distintos para grupos virtuales e identificadores de proveedor/modelo. El artículo histórico enumera nueve fuentes y usa cinco en su configuración de referencia. Consulta los catálogos vigentes, límites y permisos de cuenta antes de elegir un plan.

| Señal | Acción de la política |
| --- | --- |
| La ruta devuelve 429 antes de emitir datos | Respeta la espera indicada por el proveedor y prueba una ruta compatible y aprobada si queda presupuesto. |
| Error de autenticación o configuración | Registra y corrige la credencial o ruta. Repetir la misma configuración repite el fallo. |
| El streaming se detiene tras emitir datos | Marca el resultado como incompleto. Trata una petición nueva de acuerdo con el contrato de producto. |
| Una herramienta ya produjo efectos | Comprueba su estado o usa el contrato de idempotencia validado antes de repetirla. |
| Fallan todas las rutas elegibles | Emite un diagnóstico acotado y devuelve el fallo al solicitante. |

## Prueba la sesión completa

Comprueba la ruta efectiva de Messages, incluida la forma en que el cliente añade `/v1/messages`. Confirma cada candidata con texto, streaming y una llamada de herramienta aprobada. Una ruta que responde a un ping puede tener menos contexto o un comportamiento de herramientas distinto. Un modelo local exige pesos previamente descargados y memoria y cómputo suficientes. [Documentación de 9Router](https://github.com/decolua/9router) · [Documentación de Ollama](https://docs.ollama.com/).

## Limita los reintentos de cada solicitud

Registra intentos, tiempo y causa del cambio sin enviar contenido ni credenciales a métricas o logs. Aplica un plazo común y detén el proceso cuando se agote. Define una regla específica para streaming y pruébala con una respuesta controlada. Antes de aplicar la política a un proyecto real, comprueba la facturación y la ruta exacta de cada reintento. El [artículo de gateways](../../0002_claude_gravity_utilizando_9router/article/ARTICLE.es.md) explica cómo diagnosticar rutas y proveedores. [El laboratorio de OpenCode](../../0009_opencode_9router_ollama/article/ARTICLE.md) usa un servidor local con respuestas predeterminadas.

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[Guía del módulo](../README.es.md).

### Opción 2. Prueba en un entorno aislado

Usa un proyecto controlado y compara el resultado con los pasos del ejercicio. [Ejemplo práctico](../examples/README.es.md).

### Cómo comprobar el resultado

La primera ruta simulada devuelve `429` y la segunda responde en SSE. El diagnóstico conserva el primer fallo y reconoce el texto de la segunda respuesta. Esto comprueba cómo el cliente local lee cada nivel. La conmutación del gateway se prueba en el ejercicio de integración con rutas autorizadas.

[Código de la prueba](../../tools/test_architecture_and_sizing.py)

Ejecuta desde la raíz del repositorio.

```bash
python3 tools/test_architecture_and_sizing.py -k test_fallback_probe
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
