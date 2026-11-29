# Sigue una petición de código por un gateway de inferencia

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/article/ARTICLE_LINKEDIN.en.md) · **Español**

Un modelo puede aparecer en un gateway y fallar cuando el cliente inicia el streaming o pide una herramienta. El artículo actualizado de ClaudeGravity separa la evidencia del cliente, el gateway y el proveedor.

## Requisitos previos

Consulta los enlaces oficiales de instalación en la [guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/README.es.md).

## Comprueba permisos, ruta y comportamiento

El cliente prepara la petición, el gateway la resuelve y traduce, y el proveedor aplica permisos y cuotas. Primero comprueba la ruta y la clave autorizadas. Después verifica la ruta Messages efectiva, una respuesta breve en streaming y una llamada inocua en un proyecto desechable.

La integración original con la sesión de Antigravity es histórica. Google indica que los agentes de terceros que usen Gemini deben hacerlo con una clave oficial de Google AI Studio o Gemini Enterprise. Usa la configuración del gateway o cliente admitida por tu cuenta autorizada. [Preguntas frecuentes del Google Antigravity](https://antigravity.google/docs/faq) · [Métodos de conexión de Claude Code](https://code.claude.com/docs/en/llm-gateway-connect).

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/README.es.md)

### Opción 2. Prueba el ejemplo aislado

[ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/article/ARTICLE.es.md)

### Cómo comprobar el resultado

El diagnóstico recibe dos respuestas HTTP `200`. Acepta un `requireLogin` booleano y rechaza el mismo campo como texto. La prueba también verifica que `--somente-saude` termina sin pedir una clave. La salud del endpoint se comprueba por separado de la inferencia.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0002_claude_gravity_utilizando_9router/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
