# ClaudeGravity y el enrutamiento por gateway para agentes de código

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

> **Compatibilidad.** La publicación original documentó la integración ClaudeGravity tal como existía durante el experimento. El conector, los alias de modelos, las mediciones y las capturas son históricos. Google indica que los agentes de terceros que usan Gemini deben usar credenciales de API de Google AI Studio o Gemini Enterprise. Google identifica el uso de una sesión de Antigravity a través de herramientas de terceros como una infracción de sus términos. [Preguntas frecuentes de Google Antigravity](https://antigravity.google/docs/faq) · [Guía de claves de la API de Gemini](https://ai.google.dev/gemini-api/docs/api-key).

Estudia cómo interactúan un cliente de código, un gateway y un proveedor de inferencia. Usa APIs documentadas y una cuenta autorizada al reproducir el patrón de gateway.

## Requisitos previos

- [Claude Code](https://code.claude.com/docs/en/setup) para abrir una sesión autorizada.
- Una ruta autorizada compatible con Messages y la clave de su gateway. Comprueba los clientes y modelos que admite. [Documentación de gateways de Claude Code](https://code.claude.com/docs/en/llm-gateway-connect).
- Opcional para un gateway de pruebas propio. [Docker con Compose](https://docs.docker.com/compose/install/) y las [instrucciones de la versión de 9Router](https://github.com/decolua/9router).

## Inicio rápido

1. Selecciona un endpoint de proveedor y un modelo documentados para tu espacio autorizado.
2. Para un gateway que admita Claude Code, sigue sus instrucciones de autenticación y configuración del cliente. Usa configuración local del proyecto y mantén la credencial fuera del control de versiones.
3. Envía una petición corta y sintética. Comprueba la ruta seleccionada y la respuesta en los diagnósticos de acceso restringido del gateway.

Para usar Gemini con un agente externo, obtén una credencial de API oficial y elige un cliente o endpoint autorizado con una integración de Gemini documentada. Confirma los costos y límites de esa API.

[Artículo completo](article/ARTICLE.es.md) · [Ejemplo práctico](examples/README.es.md) · [Artículo de LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación de LinkedIn](article/POST_LINKEDIN.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
