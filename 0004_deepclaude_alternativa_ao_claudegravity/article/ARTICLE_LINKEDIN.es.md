# Verifica por etapas una conexión a DeepSeek u OrcaRouter

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0004_deepclaude_alternativa_ao_claudegravity/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0004_deepclaude_alternativa_ao_claudegravity/article/ARTICLE_LINKEDIN.en.md) · **Español**

Una clave, un identificador de modelo y una URL base describen una ruta. Tres comprobaciones pequeñas establecen cómo se comporta desde el terminal.

## Requisitos previos

Consulta los enlaces oficiales de instalación en la [guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0004_deepclaude_alternativa_ao_claudegravity/README.es.md).

## Distingue la plantilla de la evidencia en vivo

El laboratorio DeepClaude verifica plantillas de alcance local separadas para DeepSeek Platform y OrcaRouter. Empieza con la verificación sin conexión. Con credenciales autorizadas, comprueba la ruta Messages activa y envía una petición de texto sintético breve.

Guarda la credencial en la copia local ignorada y verifica el modelo que recibe el proveedor. Comprueba precios y disponibilidad antes de la primera llamada en línea. Haz pruebas específicas de streaming, herramientas y contexto. [Integración de DeepSeek con Claude Code](https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code/) · [Modelos de OrcaRouter](https://www.orcarouter.ai/models).

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0004_deepclaude_alternativa_ao_claudegravity/README.es.md)

### Opción 2. Prueba el ejemplo aislado

[ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0004_deepclaude_alternativa_ao_claudegravity/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0004_deepclaude_alternativa_ao_claudegravity/article/ARTICLE.es.md)

### Cómo comprobar el resultado

Las dos plantillas versionadas deben pasar. Añadir `/v1` a la URL base del ejemplo de DeepSeek debe producir el error de sufijo duplicado. La prueba funciona sin conexión y comprueba la configuración previa a una llamada real.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0004_deepclaude_alternativa_ao_claudegravity/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
