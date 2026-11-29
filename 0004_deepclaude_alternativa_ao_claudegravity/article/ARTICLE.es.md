# DeepClaude con DeepSeek y OrcaRouter

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

Conecta una sesión local de Claude Code con un proveedor que documente compatibilidad con Anthropic Messages. Este módulo incluye ejemplos independientes y versionados para la API de DeepSeek y OrcaRouter.

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/) para el verificador local.
- Para peticiones en línea, [Claude Code](https://code.claude.com/docs/en/setup) y una clave autorizada de [DeepSeek Platform](https://platform.deepseek.com/sign_in) u [OrcaRouter](https://www.orcarouter.ai/login). Comprueba disponibilidad, datos permitidos y facturación antes de la primera petición.

## Elige una API y consulta el catálogo actual

| Ruta | Base Messages del ejemplo | Qué verificar |
| --- | --- | --- |
| DeepSeek Platform | `https://api.deepseek.com/anthropic` | Clave, modelo vigente, saldo disponible y compatibilidad con Messages. |
| OrcaRouter | `https://api.orcarouter.ai` | Clave, catálogo, elegibilidad de cuenta y límites vigentes. |

El cliente añade `/v1/messages`. Usa la base documentada para Messages. La URL compatible con OpenAI puede usar otro prefijo. DeepSeek documenta su uso en Claude Code y el mapeo de modelos vigente. OrcaRouter publica las bases por protocolo y un catálogo actualizado. Disponibilidad, acceso gratuito, precios y longitud de contexto dependen de la cuenta y del momento. [DeepSeek y Claude Code](https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code/) · [URLs de OrcaRouter por protocolo](https://www.orcarouter.ai/switch/openrouter/) · [Modelos de OrcaRouter](https://www.orcarouter.ai/models).

## Limita la configuración al entorno de prueba

Claude Code usa configuración administrada, argumentos de sesión, ajustes locales del proyecto, ajustes compartidos y ajustes de usuario. Las restricciones administradas pueden aplicar en todos los niveles. Los archivos de este módulo son plantillas. Copia la elegida en `examples/.claude/` al archivo local ignorado y guarda ahí la credencial del proveedor. Inicia con la ruta explícita `--settings .claude/settings.local.json` dentro de `examples/` para identificar la entrada de esa sesión. [Archivos y precedencia de Claude Code](https://code.claude.com/docs/en/settings).

Las plantillas de referencia documentan identificadores por proveedor para el modelo principal y subagentes, etiquetas opcionales y mapeos para clientes que admitan esos ajustes. Comprueba el identificador de modelo que recibe el proveedor. Usa los identificadores del proveedor sin el sufijo `[1m]` específico de Claude y consulta los límites de contexto y salida actuales. Revisa la cuenta activa tras cambiar de proyecto. Si usas `/model`, selecciona la opción para la sesión que aparezca en tu versión para evitar guardar un modelo global por accidente. Prueba por separado funciones de cada proveedor, como el comportamiento de Advisor.

## Distingue las pruebas de plantilla, HTTP y en vivo

1. El verificador local comprueba JSON, convenciones y ruta sin llamar a la API. Puede avisar si un modelo global parece ser un identificador de otro proveedor.
2. Una sonda HTTP local comprueba lo que envía el cliente instalado. Ejecuta `make prova-no-fio ARTIGO=0004` desde la raíz con [Make](https://www.gnu.org/software/make/) y la CLI. Usa un proyecto sintético y el endpoint en loopback.
3. Ejecuta `--online` cuando hayas elegido un proveedor y configurado una clave autorizada. Mantén activa la validación TLS. Un 401 apunta a credenciales o permisos, un 404 a ruta o modelo y un 429 a un límite que requiere el tratamiento del proveedor.

Las capturas originales conservan el comportamiento observado en el experimento. Haz estas verificaciones con tu versión de cliente antes de depender del menú, mapeo o enrutamiento. [Patrones de respaldo con rutas autorizadas](../../0003_fallback_modelos_gratuitos_9router/article/ARTICLE.es.md).

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[Guía del módulo](../README.es.md).

### Opción 2. Prueba en un entorno aislado

[Ejemplo práctico](../examples/README.es.md).

### Cómo comprobar el resultado

Las dos plantillas versionadas deben pasar. Añadir `/v1` a la URL base del ejemplo de DeepSeek debe producir el error de sufijo duplicado. La prueba funciona sin conexión y comprueba la configuración previa a una llamada real.

[Código de la prueba](../../tools/test_architecture_and_sizing.py)

Ejecuta desde la raíz del repositorio.

```bash
python3 tools/test_architecture_and_sizing.py -k deepclaude
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
