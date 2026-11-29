# Pathbit AI for Devs

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Arquitecturas agénticas e ingeniería de IA para desarrolladores, publicadas por Pathbit. Cada artículo tiene una guía y un ejercicio que puedes seguir en un proyecto propio.

## Requisitos obligatorios

Instala [Python 3.10 o posterior](https://www.python.org/downloads/) y [Git](https://git-scm.com/install/) para las pruebas del inicio rápido. Para ejecutar el Agregador de Noticias, instala [Node.js 22 con npm](https://nodejs.org/en/download/archive/v22.23.1). La guía de cada módulo indica qué herramientas necesita.

## Inicio rápido

[Descarga el ZIP](https://github.com/pathbit/pathbit-ai-for-devs/archive/refs/heads/master.zip) o clona el repositorio. En la carpeta que contiene este README, comprueba las copias desechables, los parches y la configuración usados en los ejercicios actuales.

```sh
python3 --version
python3 tools/test_series_labs.py -v
```

La salida debe mostrar **cuatro pruebas aprobadas** y terminar en `OK`. En PowerShell, usa `py -3` en lugar de `python3`. Continúa con el [Agregador del 0005](0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.es.md) o el [ejercicio de exportación del 0006 (PT-BR)](0006_openspec_claude_code/README.md).

## Modelos de decisión en el desarrollo de software

Ejecuta `python3 tools/decision_labs.py pr --case favorite-route` desde la raíz del repositorio. El plan enumera `api-tests` y `browser-smoke`. [Empieza por la guía del PR](0012_modelos_de_decisao_testes_pr/README.es.md)

## Artículos

Los módulos 0001–0005 tienen guías en español. Los módulos 0006–0010 enlazan al material actual en portugués. La serie de modelos de decisión 0011–0013 tiene artículos y guías en español.

### 0001 · Permisos de Google Antigravity para proyectos de código

Configura permisos del proyecto con los controles actuales del espacio y el terminal. La publicación original en portugués registra una configuración anterior.

[Leer artículo](0001_antigravity_acesso_total_irrestrito/article/ARTICLE.es.md) · [Guía del módulo](0001_antigravity_acesso_total_irrestrito/README.es.md) · [Ejemplo práctico](0001_antigravity_acesso_total_irrestrito/examples/README.es.md)

### 0002 · ClaudeGravity y el enrutamiento por gateway para agentes de código

Sigue una petición autorizada a través de un cliente, un gateway y un proveedor. La conexión original de ClaudeGravity es histórica.

[Leer artículo](0002_claude_gravity_utilizando_9router/article/ARTICLE.es.md) · [Guía del módulo](0002_claude_gravity_utilizando_9router/README.es.md) · [Ejemplo práctico](0002_claude_gravity_utilizando_9router/examples/README.es.md)

### 0003 · Respaldo entre rutas autorizadas de 9Router

Define rutas elegibles y un límite de reintentos. Prueba los fallos antes del streaming y después de iniciar la salida.

[Leer artículo](0003_fallback_modelos_gratuitos_9router/article/ARTICLE.es.md) · [Guía del módulo](0003_fallback_modelos_gratuitos_9router/README.es.md) · [Ejemplo práctico](0003_fallback_modelos_gratuitos_9router/examples/README.es.md)

### 0004 · DeepClaude con DeepSeek y OrcaRouter

Compara las rutas Messages documentadas por DeepSeek Platform y OrcaRouter. Valida las plantillas localmente antes de enviar peticiones en vivo.

[Leer artículo](0004_deepclaude_alternativa_ao_claudegravity/article/ARTICLE.es.md) · [Guía del módulo](0004_deepclaude_alternativa_ao_claudegravity/README.es.md) · [Ejemplo práctico](0004_deepclaude_alternativa_ao_claudegravity/examples/README.es.md)

### 0005 · Desarrollo guiado por especificaciones con Claude Code

Define criterios de aceptación, revisa un plan y ejecuta el Agregador de Noticias en seis especificaciones incrementales.

[Leer artículo](0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.es.md) · [Guía del módulo](0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.es.md) · [Ejemplo práctico](0005_sdd_do_vibe_coding_a_engenharia_deterministica/examples/README.es.md)

### 0006 · OpenSpec y Claude Code en el Agregador

Separa el contrato vigente de la propuesta de cambio y comprueba la exportación CSV de favoritos.

[Leer artículo (PT-BR)](0006_openspec_claude_code/article/ARTICLE.md) · [Guía del módulo (PT-BR)](0006_openspec_claude_code/README.md) · [Ejemplo práctico (PT-BR)](0006_openspec_claude_code/examples/README.md)

### 0007 · Skills de proyecto en Claude Code

Planifica con una skill reutilizable y reproduce los cuatro recuentos de búsqueda y filtrado por origen.

[Leer artículo (PT-BR)](0007_skills_claude_code/article/ARTICLE.md) · [Guía del módulo (PT-BR)](0007_skills_claude_code/README.md) · [Ejemplo práctico (PT-BR)](0007_skills_claude_code/examples/README.md)

### 0008 · Claude Code y Git worktrees

Desarrolla dos cambios en worktrees independientes y compruébalos juntos en una tercera copia de trabajo.

[Leer artículo (PT-BR)](0008_claude_code_worktrees/article/ARTICLE.md) · [Guía del módulo (PT-BR)](0008_claude_code_worktrees/README.md) · [Ejemplo práctico (PT-BR)](0008_claude_code_worktrees/examples/README.md)

### 0009 · OpenCode con 9Router y Ollama

Compara rutas de modelos con una sonda local antes de elegir un gateway autorizado o una ejecución local.

[Leer artículo (PT-BR)](0009_opencode_9router_ollama/article/ARTICLE.md) · [Guía del módulo (PT-BR)](0009_opencode_9router_ollama/README.md) · [Ejemplo práctico (PT-BR)](0009_opencode_9router_ollama/examples/README.md)

### 0010 · Playwright MCP en el panel del Agregador

Comprueba la búsqueda, la persistencia tras recargar y la eliminación de favoritos en una aplicación desechable.

[Leer artículo (PT-BR)](0010_playwright_mcp_agregador/article/ARTICLE.md) · [Guía del módulo (PT-BR)](0010_playwright_mcp_agregador/README.md) · [Ejemplo práctico (PT-BR)](0010_playwright_mcp_agregador/examples/README.md)

### 0011 · Clasificación de bugs con Laya y Jev

Usa un informe del Agregador para sugerir qué equipo debe investigar y deriva las evidencias insuficientes a revisión.

[Leer artículo](0011_modelos_de_decisao_triagem/article/ARTICLE.es.md) · [Guía del módulo](0011_modelos_de_decisao_triagem/README.es.md) · [Ejemplos prácticos](0011_modelos_de_decisao_triagem/examples/cases.json)

### 0012 · ¿Qué pruebas debe ejecutar este pull request?

Combina las pruebas obligatorias según las rutas de Git con una sugerencia de cobertura adicional.

[Leer artículo](0012_modelos_de_decisao_testes_pr/article/ARTICLE.es.md) · [Guía del módulo](0012_modelos_de_decisao_testes_pr/README.es.md) · [Ejemplos prácticos](0012_modelos_de_decisao_testes_pr/examples/cases.json)

### 0013 · ¿Planificar, reproducir o preguntar?

Usa la especificación para decidir si el agente debe proponer un plan, reproducir un bug o pedir la información que falta.

[Leer artículo](0013_modelos_de_decisao_specs/article/ARTICLE.es.md) · [Guía del módulo](0013_modelos_de_decisao_specs/README.es.md) · [Ejemplos prácticos](0013_modelos_de_decisao_specs/examples/cases.json)

## Documentación

El [índice de documentación](docs/_DOCS.md) contiene ajustes compartidos, ciclo de vida, solución de problemas y normas de publicación en portugués. Para los pasos en español de cada capítulo, abre su guía o ejemplo práctico.

## Pruebas

Vuelve a ejecutar las cuatro pruebas del inicio rápido desde la raíz del repositorio. Para el Agregador, usa las instrucciones de PowerShell en [la guía del 0005](0005_sdd_do_vibe_coding_a_engenharia_deterministica/README.es.md) o ejecuta estos comandos con [Make](https://www.gnu.org/software/make/).

```sh
npm ci --prefix 0005_sdd_do_vibe_coding_a_engenharia_deterministica
make test-app
```

La suite del Agregador debe mostrar **nueve pruebas aprobadas**. `make test-unit` también ejecuta verificaciones editoriales y usa los tres repositorios RTKSync cuando están disponibles. Consulta la [guía de pruebas en portugués](README.md#-execução-de-testes) para las integraciones con proveedores y su entorno de pruebas.

## Laboratorios complementarios

El catálogo reúne ejercicios locales de contratos, revisión, fixtures y fiabilidad. [Abrir el catálogo](laboratorios/README.es.md)

## Configuración de los agentes de código

Usa Node.js 24 o posterior con npm para recrear la configuración de agentes después de clonar el repositorio. [Descargar Node.js](https://nodejs.org/en/download).

```console
node .pbai4devs/scripts/sincronizar-agentes/SCRIPT.mjs
node .pbai4devs/scripts/sincronizar-agentes/SCRIPT.mjs --check
```

La selección se guarda en `.pbai4devs/project.json`. El segundo comando comprueba si los archivos locales de los agentes están actualizados.

---

## Contributing and Branch Protection

1. [Crea un fork en GitHub](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/fork-a-repo) y clónalo.
2. Usa la siguiente carpeta numerada, con guía, artículo completo y ejemplo práctico en los tres idiomas.
3. Añade el artículo a los catálogos y ejecuta las pruebas del laboratorio.
4. Abre un pull request desde tu fork a `master` para revisión.

Activa el hook local de commits y valida los documentos antes de solicitar una revisión. El repositorio tiene [reglas para agentes de código](AGENTS.md), y los commits de publicación usan la identidad humana del mantenedor.

```sh
make setup
make valida-consistencia
```

[Abre un issue](https://github.com/pathbit/pathbit-ai-for-devs/issues) para informar de un error o proponer un tema.

## 📄 License

Distribuido bajo la licencia MIT. [Licencia completa](LICENSE).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
