# Desarrollo guiado por especificaciones con Claude Code

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

Define el comportamiento del software y su evidencia de aceptación antes de pedir a un agente que implemente un cambio. El Agregador de Noticias muestra seis incrementos con especificaciones versionadas y pruebas ejecutables.

## Requisitos previos

- [Node.js 22 con npm](https://nodejs.org/en/download) para instalar y ejecutar el Agregador de Noticias.
- Opcional. [Claude Code](https://code.claude.com/docs/en/setup) para los ejercicios con un agente. El resumen local y las pruebas usan entradas sintéticas.

## Convierte la intención en criterios observables

«Evitar enlaces duplicados» expresa una intención. Importar dos veces el mismo RSS y observar dos filas nuevas en la primera importación y cero en la segunda aporta evidencia. La especificación describe el comportamiento y su motivo. El plan decide la implementación y las pruebas verifican resultados observables. La salida del modelo y las decisiones de implementación pueden variar.

Un bosquejo rápido sirve para explorar una idea incierta. Antes de entregar un cambio, decide cómo tratar la identidad de datos, las entradas inválidas, la compatibilidad, la autorización y las restricciones operativas. Describe los requisitos mediante ejemplos y versiona la especificación. [Specification by Example](https://martinfowler.com/bliki/SpecificationByExample.html).

## Escribe la especificación más pequeña que cubra el cambio

| Sección | Preguntas que responder |
| --- | --- |
| Objetivo y motivo | ¿Qué problema cambia para el usuario y por qué ahora? |
| Requisitos funcionales | ¿Qué comportamiento debe ser visible desde fuera? |
| Requisitos no funcionales | ¿Qué requisitos de latencia, fiabilidad u observabilidad se pueden medir? |
| Alcance | ¿Qué endpoints, datos y archivos pueden cambiar? ¿Qué comportamiento se conserva? |
| Restricciones técnicas | ¿Qué decisiones de compatibilidad, arquitectura y dependencias se aplican? |
| Evidencia de aceptación | Dadas la entrada y el estado del sistema, ¿qué resultado puede comprobar una prueba independiente? |

Un verbo ambiguo puede ocultar una decisión de producto. Sustituye «procesar bien un feed» por importación, deduplicación, cantidades esperadas y tratamiento de fallos. El TDD puede convertir cada criterio en una prueba fallida antes de implementar. Mantén la especificación y sus enlaces manejables para la revisión. Mide mejoras con el tiempo hasta aceptación, el retrabajo y los fallos en tareas comparables.

## Itera en seis fases

1. Registra los comandos de build, pruebas y reglas en `CLAUDE.md` o `AGENTS.md`.
2. Especifica un incremento con sus criterios de aceptación y alcance.
3. Revisa un plan de solo lectura que describa archivos y riesgos.
4. Divide el trabajo en tareas con evidencia para cada una.
5. Implementa en una copia de trabajo acotada.
6. Revisa el diff y ejecuta las pruebas acordadas. Si un criterio es ambiguo, actualiza la especificación y vuelve al plan.

Reparte responsabilidades de producto, arquitectura, calidad e implementación según el equipo. Un revisor separado puede partir de la especificación y del diff. Claude Code admite instrucciones de proyecto, planificación y subagentes con sus propios ajustes y herramientas disponibles. Versiona las reglas compartidas y mantén la revisión de evidencia. [Introducción a Claude Code](https://code.claude.com/docs/en/overview) · [Subagentes en Claude Code](https://code.claude.com/docs/en/sub-agents).

## El Agregador de Noticias en seis incrementos

| Ciclo | Comportamiento | Decisión verificada |
| --- | --- | --- |
| 01 | Importar y listar elementos RSS | Unicidad por enlace y orden por fecha de publicación. |
| 02 | Gestionar y actualizar fuentes | Aislar una fuente caída para que terminen las otras. |
| 03 | Resumir artículos y guardar la salida | Reutilizar el resumen guardado y evitar inferencias por cada lectura. |
| 04 | Categorizar y filtrar | Clasificación predecible y HTTP 422 para consultas inválidas. |
| 05 | Ofrecer resumen diario y telemetría | Definir el día vacío y ejecutar las pruebas con comportamiento sintético del modelo. |
| 06 | Agregar favoritos y panel | Verificar el filtro, aislar la configuración local y mantener las credenciales en archivos locales. |

Las seis especificaciones están en [examples/specs](../examples/specs/). La aplicación usa Express, un parser RSS y SQLite. [El artículo 0006 sobre OpenSpec](../../0006_openspec_claude_code/article/ARTICLE.md) verifica la exportación de favoritos en una copia desechable.

## Opera la aplicación en local

El panel se abre en [localhost, puerto 3005](http://localhost:3005). El entorno admite `HOST`, `PORT` y `DATABASE_PATH`. El resumen integrado funciona con credenciales externas vacías. Si configuras un proveedor autorizado, comprueba el endpoint documentado y configura `ANTHROPIC_BASE_URL` y `AI_MODEL` según corresponda. La implementación usa `ANTHROPIC_API_KEY` para la API Anthropic y `ANTHROPIC_AUTH_TOKEN` para un gateway autorizado con autenticación Bearer. Mantén las credenciales fuera de Git, prompts y registros. [El artículo sobre worktrees](../../0008_claude_code_worktrees/article/ARTICLE.md) muestra cómo definir el alcance y los criterios de verificación de cada tarea de un agente.

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[Guía del módulo](../README.es.md).

### Opción 2. Prueba en un entorno aislado

[Ejemplo práctico](../examples/README.es.md).

### Cómo comprobar el resultado

La suite convierte los criterios de las especificaciones en comprobaciones ejecutables. Verifica paginación, filtros, resúmenes en caché y el cambio de favoritos. Lee una prueba junto a su especificación para ver cómo el criterio se convierte en evidencia.

[Código de la prueba](../tests/artigos.test.js)

Ejecuta desde la raíz del repositorio.

```bash
make test-app
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
