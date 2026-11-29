# Ejemplo práctico

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

> **Compatibilidad.** El catálogo original y los grupos preconfigurados describen una instalación histórica de 9Router. Usa proveedores y credenciales que tu espacio de trabajo tenga autorización para usar. Google indica que los agentes de terceros que usan Gemini deben usar credenciales de API de Google AI Studio o Gemini Enterprise. Google identifica el uso de una sesión de Antigravity a través de herramientas de terceros como una infracción de sus términos. [Preguntas frecuentes de Google Antigravity](https://antigravity.google/docs/faq) · [Guía de claves de la API de Gemini](https://ai.google.dev/gemini-api/docs/api-key).

## Requisitos previos

- [9Router](https://github.com/decolua/9router) para probar un catálogo configurado. Sigue la guía de instalación de la versión elegida.
- Una credencial de API autorizada y un nombre documentado de modelo por cada ruta externa. Para una ruta local, prepara primero el runtime y el modelo. [Descargas de Ollama](https://ollama.com/download).
- Opcional. [Claude Code](https://code.claude.com/docs/en/setup) para ejercicios con un cliente de código.

## Inicio rápido

Usa un gateway de pruebas controlado o un stub con dos rutas sintéticas A y B. Haz que A responda 429 antes del primer fragmento y que B devuelva un texto breve. Registra qué ruta terminó. Después simula que A emite un fragmento y falla. Comprueba que el cliente marca el stream como incompleto y deja para revisión humana cualquier reintento con una herramienta que ya produjo efectos. En un experimento aparte, envía una llamada inocua de solo lectura.

[Guía del módulo](../README.es.md) · [Artículo completo](../article/ARTICLE.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
