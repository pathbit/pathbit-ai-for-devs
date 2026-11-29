# Permisos de Google Antigravity para proyectos de código

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

> **Compatibilidad.** La publicación original en portugués registra una configuración histórica de permisos. Esta edición usa los controles actuales para trabajar con código local. [Permisos de Google Antigravity](https://antigravity.google/docs/permissions).

Usa los permisos del espacio de trabajo para que las revisiones de tareas locales de código sean manejables. La IDE y la CLI ofrecen sus propios controles. Confirma el modo en cada interfaz que uses.

## Requisitos previos

- [Google Antigravity](https://antigravity.google/download) para el ejercicio de permisos. Elige el instalador de tu sistema operativo.
- Un espacio local desechable con un archivo de ejemplo pequeño. Basta con un archivo de texto.

## Elige la política del espacio de trabajo

Las sesiones pueden leer archivos, proponer cambios, llamar herramientas y solicitar comandos del terminal. El modo de permisos controla qué acciones requieren revisión. Comienza por el ajuste del proyecto y usa el selector de sesión, cuando esté disponible, para confirmar el modo aplicado. Tu organización puede gestionar algunas políticas. [Modos por proyecto y acciones admitidas](https://antigravity.google/docs/permissions).

| Situación | Configuración que revisar |
| --- | --- |
| Sandbox disponible para un espacio local desechable | En la aplicación, `Default` ejecuta comandos en el sandbox y pide aprobación para acciones que deben ejecutarse fuera. El proyecto y los directorios temporales delimitan el trabajo. |
| Revisión explícita de cada acción de terminal | `Request Review` pregunta por los comandos. El acceso a archivos del proyecto y las herramientas disponibles se documentan aparte. |
| Sesión de CLI | Comprueba el modo activo y la política de terminal de la CLI instalada. Revisa los controles de IDE y CLI por separado. |

## Comprueba la acción y el destino

Una tarea larga de programación puede combinar ediciones rutinarias y operaciones de mayor impacto. Revisa la ruta, el comando, la herramienta o el dominio exacto antes de autorizar una petición. Decide por separado el acceso a red, la ejecución de dependencias y las actividades fuera del proyecto. Usa un espacio pequeño y datos sintéticos en la primera ejecución. Guarda las credenciales fuera de ese espacio.

El estudio original examinó la ubicación de configuraciones en macOS, Linux y Windows, las coincidencias de permitir, preguntar y denegar, y cómo los scripts detectaban y restauraban la configuración local. Esas observaciones pertenecen a la versión probada. La documentación vigente explica los modos, las reglas explícitas, la precedencia y el aislamiento de terminal para cada interfaz. [Referencia actual de políticas de Google](https://antigravity.google/docs/permissions).

## Comprueba la evidencia en el entorno adecuado

Los tests que simulan rutas de configuración muestran qué lee y escribe un script. Un espacio desechable demuestra qué permite la aplicación instalada. Examina el diff resultante y prueba una operación que requiera revisión antes de confiar en una configuración nueva en un proyecto real. [Revisión de cambios en worktrees independientes (PT-BR)](../../0008_claude_code_worktrees/article/ARTICLE.md).

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[Guía del módulo](../README.es.md).

### Opción 2. Prueba en un entorno aislado

Usa un proyecto controlado y compara el resultado con los pasos del ejercicio. [Ejemplo práctico](../examples/README.es.md).

### Cómo comprobar el resultado

Las pruebas crean archivos temporales para los tres sistemas. Comprueban que el modo de simulación deja los archivos intactos y que la restauración recupera la configuración de prueba. Verifica las reglas de permisos de tu versión del cliente en un entorno de pruebas.

[Código de la prueba](../src/test_permissions.py)

Ejecuta desde la raíz del repositorio.

```bash
python3 0001_antigravity_acesso_total_irrestrito/src/test_permissions.py
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
