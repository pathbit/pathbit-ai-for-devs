# Respaldo entre rutas autorizadas de 9Router

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

> **Compatibilidad.** El catálogo original y los grupos preconfigurados describen una instalación histórica de 9Router. Usa proveedores y credenciales que tu espacio de trabajo tenga autorización para usar. Google indica que los agentes de terceros que usan Gemini deben usar credenciales de API de Google AI Studio o Gemini Enterprise. Google identifica el uso de una sesión de Antigravity a través de herramientas de terceros como una infracción de sus términos. [Preguntas frecuentes de Google Antigravity](https://antigravity.google/docs/faq) · [Guía de claves de la API de Gemini](https://ai.google.dev/gemini-api/docs/api-key).

Planifica una cascada acotada de modelos para un cliente de código. Mide qué rutas completan una petición y trata de forma explícita las interrupciones de streaming y los efectos de herramientas.

## Requisitos previos

- [9Router](https://github.com/decolua/9router) para probar un catálogo configurado. Sigue la guía de instalación de la versión elegida.
- Una credencial de API autorizada y un nombre documentado de modelo por cada ruta externa. Para una ruta local, prepara primero el runtime y el modelo. [Descargas de Ollama](https://ollama.com/download).
- Opcional. [Claude Code](https://code.claude.com/docs/en/setup) para ejercicios con un cliente de código.

## Inicio rápido

1. Elige dos rutas autorizadas y confirma sus cuotas, costos y herramientas compatibles.
2. Comprueba cada ruta por separado y configura un grupo con prioridades. El resolvedor de referencia interpreta un identificador que contiene `/` como una ruta proveedor/modelo. Verifica los nombres de grupo en tu versión.
3. En un entorno de pruebas usa respuestas controladas para ejercitar un límite de tasa antes del streaming y una interrupción después de iniciarlo. Guarda la ruta, el resultado y el número de intentos.

Trata el costo y la compatibilidad de herramientas como parte del contrato de la ruta. Si ninguna ruta se completa, indica el fallo con los motivos observados.

[Artículo completo](article/ARTICLE.es.md) · [Ejemplo práctico](examples/README.es.md) · [Artículo de LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación de LinkedIn](article/POST_LINKEDIN.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
