# Claude Code y Git Worktrees — Dos tareas en un repositorio, una integración verificable

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

![Portada del artículo sobre Claude Code y Git Worktrees](../assets/00_capa.png)

← [0007 · Skills de Claude Code](../../0007_skills_claude_code/article/ARTICLE.es.md) · [Índice de la serie](../../README.es.md) · [0009 · OpenCode con 9Router y Ollama](../../0009_opencode_9router_ollama/article/ARTICLE.es.md) →

## Cuando la segunda terminal empieza a estorbar

Estás añadiendo `/health` al Agregador. La ruta responde en la terminal, estás ajustando la prueba de integración y todavía no has hecho el commit. Llega otra petición. Hay que cambiar el título del panel antes de una demostración. El plazo es corto y el cambio ocupa una línea. Abres otra terminal y otra sesión de Claude Code en el mismo directorio. Cuando vuelves, `git status` muestra juntos el título, la ruta nueva y la prueba que aún estabas preparando.

Cada terminal tiene su propio proceso, pero ambas apuntan al mismo directorio. Comparten la rama actual, los archivos editados y el índice de Git. Cambiar de rama en ese directorio cambia lo que ven las dos sesiones. Una revisión mientras el otro proceso todavía edita archivos puede llegar a describir una versión transitoria del diff. El problema aparece antes de que intervengan el modelo o el prompt.

Una worktree es otro checkout del mismo repositorio. Cada tarea obtiene un directorio, un índice y una rama de trabajo. Podemos abrir dos sesiones de Claude Code con contextos independientes y obtener dos commits que se puedan revisar. Todavía hay que decidir cómo comparar, probar e integrar los cambios. Vamos a separar esas etapas con dos peticiones reales sobre el Agregador del [artículo 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.es.md).

## Qué cambia al abrir una worktree

Git comparte las referencias y los objetos del repositorio. Una tercera worktree puede referenciar un commit creado en `lab/api-health` en cuanto este existe localmente. Cada checkout tiene su propio árbol de archivos y su propio índice. Puedes partir del mismo commit y obtener diffs diferentes con un único historial del proyecto.

| Capa | Qué aísla el laboratorio | Qué decide el desarrollador |
| --- | --- | --- |
| Directorio e índice | Los archivos en disco, los cambios preparados y sin preparar y los archivos sin seguimiento pertenecen a cada checkout | Comprueba el directorio y la rama antes de editar o ejecutar `git add` |
| Referencias y objetos | Las ramas y los commits son visibles en todo el repositorio | Da un nombre distinto a cada tarea y registra la base común |
| Sesión del agente | Una sesión abierta en cada directorio puede leer su propio checkout | Define el alcance, los archivos permitidos y los criterios de cada sesión |
| Proceso y puerto | El proceso web usa el puerto que recibe al iniciarse | Asigna puertos separados si ejecutas dos servidores |
| Base de datos y archivos de entorno | La ruta de la base de datos y los artefactos generados provienen de la configuración de cada proceso | Usa un archivo SQLite propio por checkout o ejecuta solo la instancia de integración |
| Dependencias | Una worktree nueva necesita las dependencias del proyecto | Ejecuta `npm ci` antes de correr la suite en ese checkout |

En una worktree nueva puede faltar un archivo `.env` ignorado por Git. Lo mismo sucede con `node_modules` y los datos locales. El entorno de ejecución puede diferir aunque las ramas tengan un diff vacío. A la inversa, dos servidores iniciados en distintos directorios todavía pueden competir por el mismo puerto o escribir en el mismo SQLite si usan una ruta absoluta idéntica. El directorio delimita el contexto de edición del agente. La configuración determina el aislamiento del estado de ejecución.

![Diagrama de la base común, las worktrees de API y panel, la integración y la verificación](../assets/01_topologia_worktrees.png)

## Define los contratos antes de abrir dos agentes

El experimento funciona porque las peticiones pueden describirse y evaluarse por separado.

| Tarea | Contrato nuevo | Alcance previsto en el diff | Qué preservar |
| --- | --- | --- | --- |
| API | `GET /health` devuelve `200` y `{"status":"ok"}` | `src/server.js` y `tests/artigos.test.js` | Las rutas `/`, `/artigos` y los demás contratos existentes |
| Panel | El `h1` de `/` muestra «Meu Agregador de Notícias» | `src/public/index.html` | Los botones, filtros y acciones del panel |
| Integración | Ambos comportamientos conviven en el mismo proceso | Los dos commits seleccionados | La suite de pruebas de la aplicación |

El `/health` del artículo demuestra que el proceso HTTP responde. Una aplicación también puede tener una sonda de disponibilidad que consulte la base de datos y sus dependencias, pero eso cambiaría el encargo, el plazo de respuesta y las pruebas. El cambio de título tiene un límite parecido. El texto de la pestaña, la navegación, la búsqueda y la API quedan fuera de la tarea.

Imagina otro encargo. Una sesión cambia el nombre del campo de favoritos devuelto por la API mientras otra modifica el botón que lee ese campo. Los archivos pueden ser distintos y Git puede aplicar ambos commits sin conflicto. El riesgo está en el contrato compartido. Conviene acordarlo primero, mantener una prueba que atraviese las dos capas y decidir el orden de entrega. La cercanía entre rutas de un diff es una pista útil, pero no mide las dependencias funcionales.

## Paso 1 · Identifica la base antes de dividir el trabajo

El laboratorio comienza con una copia desechable del Agregador. El repositorio de la serie proporciona la preparación y los parches. Node.js 22, Git y Python 3.10+ bastan para reproducir el ejercicio con parches. La ruta con Claude Code usa dos sesiones autenticadas, cada una con su petición. Ejecuta los comandos desde la raíz del repositorio de la serie.

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
git init -b main
git add .
git commit -m 'Record aggregator baseline'
base=$(git rev-parse HEAD)
git worktree list
```

`$repo` conserva la ruta del repositorio de la serie. `$base` conserva el SHA que usan las tres worktrees. Un commit base es más preciso que «donde esté main hoy». Si la rama avanza durante el experimento, el SHA sigue apuntando a la revisión evaluada.

Para repetirlo en un proyecto existente, parte de una revisión aprobada y comprueba el estado del checkout que usarás. `git status --short`, `git branch --show-current` y `git rev-parse HEAD` indican si hay cambios locales, en qué rama estás y qué commit representan los archivos.

## Paso 2 · Elige cómo iniciar las dos tareas

### Dos sesiones con Claude Code

Abre dos terminales en el checkout base. En cada una usa un nombre de worktree y dale solo la [petición correspondiente](../examples/prompts.es.md).

```bash
claude --worktree api-health
claude --worktree dashboard-title
```

La opción `--worktree` crea una worktree para la sesión. En un espacio de trabajo real, revisa el punto de partida y la ruta creada por Claude Code con `git worktree list` y `git rev-parse HEAD`. Abre los archivos de API en la sesión de API y usa la otra para revisar el cambio del panel. Puedes usar las sesiones en secuencia. La separación de directorios permite trabajar en paralelo cuando merece la pena. [Claude Code · Git worktrees](https://code.claude.com/docs/es/worktrees)

Si las sesiones comparten instrucciones de proyecto, conviene dar criterios concretos a cada una. Para la API, incluye el código de estado, el cuerpo JSON y la conservación de las rutas. Para el panel, menciona el selector o el archivo que contiene el título y pide comprobar el HTML servido. El [artículo 0007](../../0007_skills_claude_code/article/ARTICLE.es.md) muestra cómo reunir ese inventario en una Skill si el procedimiento se repite.

### Worktrees explícitas con Git

La ejecución documentada en las capturas eligió esta opción. Los comandos definen la base y las rutas y aceptan los parches preparados. Desde el checkout `$lab/app`, crea las dos worktrees y aplica cada parche al directorio correspondiente.

```bash
git worktree add -b lab/api-health ../api-health "$base"
git worktree add -b lab/dashboard-title ../dashboard-title "$base"
git -C ../api-health apply "$repo/0008_claude_code_worktrees/examples/health.patch"
git -C ../dashboard-title apply "$repo/0008_claude_code_worktrees/examples/dashboard.patch"
git -C ../api-health diff --stat
git -C ../dashboard-title diff --stat
```

`git -C` indica el directorio de cada comando. Esto ayuda cuando una terminal se alterna entre revisar la API y el panel. `git worktree list` permite comprobar la rama, la ruta y el commit, incluso si una herramienta crea las worktrees en otro directorio.

![Terminal con la creación de las worktrees y las estadísticas de los dos diffs](../assets/02_separacao_terminal.png)

### Descubre dónde registró Git cada checkout

Tras crear las worktrees, ejecuta este comando en cada directorio o usa `git -C` desde el checkout inicial.

```bash
git rev-parse --show-toplevel --git-common-dir --git-path index
```

La primera línea es la raíz de trabajo. La segunda apunta al directorio administrativo común del repositorio. La tercera muestra el índice de ese checkout. En el laboratorio, todas apuntan al `.git` de la aplicación, pero cada worktree vinculada tiene una ruta propia en `.git/worktrees/`. Git puede mostrar el directorio del checkout base como `.git`, con una ruta relativa al checkout. Para las worktrees vinculadas del ejercicio, muestra una ruta absoluta.

![Salida de Git con la raíz, el directorio común y el índice de cada checkout](../assets/04_indice_e_git_comum.png)

Esta observación explica el resultado de `git diff --stat` con más precisión que contar terminales. Los procesos pueden tener nombres similares y directorios de trabajo distintos. Git indica qué índice usa cada uno. Si una sesión sigue en el checkout inicial, mostrará el índice de ese primer directorio. Compruébalo antes de preparar el commit.

## Paso 3 · Revisa los límites y valida cada cambio

El cambio de API es lo bastante pequeño para leerlo entero. Se encuentra junto a las rutas de la aplicación. La prueba hace una petición HTTP y comprueba el cuerpo interpretado como JSON. Una prueba que buscase la palabra `ok` también aceptaría una página HTML de error que contuviera esa palabra.

```js
app.get('/health', (_req, res) => res.json({ status: 'ok' }));
```

```js
test('GET /health returns process status', async () => {
  const response = await fetch(`${baseUrl}/health`);
  assert.equal(response.status, 200);
  assert.deepEqual(await response.json(), { status: 'ok' });
});
```

En el otro directorio, lee el diff del HTML. El parche cambia el texto del elemento `h1` y conserva la clase `main-title` y los botones cercanos. Comprobar el título en el HTML servido complementa la revisión del parche. El diff muestra dónde cambió el texto. HTTP confirma qué archivo expone realmente el proceso.

Haz cada commit tras comprobar su diff. Para ejecutar la suite en cada rama por separado, instala las dependencias en cada checkout con `npm ci` y usa bases desechables por ejecución. La evidencia del laboratorio incluye los dos diffs separados y la suite ejecutada tras combinar los cambios. El [procedimiento del laboratorio](../examples/README.es.md) contiene todos los comandos de preparación, commit e integración.

## Paso 4 · Integra en una tercera worktree

Crea el tercer checkout a partir del mismo `$base`. Los nombres de las ramas identifican el último commit de cada cambio en el ejercicio. En un equipo, anotar los SHA revisados deja claro qué se integra si las ramas reciben más commits.

```bash
git worktree add -b lab/integracao ../integracao "$base"
git -C ../integracao cherry-pick lab/api-health lab/dashboard-title
git -C ../integracao log --oneline -3
cd ../integracao
npm ci
npm test
HOST=127.0.0.1 PORT=19808 DATABASE_PATH="$PWD/data/lab.sqlite" npm start
```

Abre otra terminal para consultar la misma instancia con las dos peticiones. Usa el mismo puerto que pasaste al servidor.

```bash
curl -fsS http://127.0.0.1:19808/health
curl -fsS http://127.0.0.1:19808/ | rg -o '<h1[^>]*>[^<]+'
```

La suite del tercer checkout obtuvo **10 pruebas aprobadas y cero fallos**. Las peticiones HTTP devolvieron `{"status":"ok"}` y el título esperado. La captura se tomó en la misma ejecución, con un puerto de loopback libre asignado al laboratorio. Así se pueden vincular ambos commits al mismo proceso y evitar comprobar por error una instancia anterior.

![Cherry-pick, las diez pruebas y las comprobaciones HTTP en el checkout de integración](../assets/03_integracao_terminal.png)

## Qué demuestra el historial y qué queda por comprobar con HTTP

Git puede decir si se aplicaron dos commits. El `git log --oneline -3` del ejercicio vincula el checkout de integración con la base y los commits de API y panel. `git diff "$base"..HEAD --stat` ayuda a revisar el cambio combinado. Estas observaciones describen el contenido del checkout. Si otro proceso responde en el puerto elegido, el HTML puede proceder de otro checkout aunque el historial sea correcto.

```bash
git diff "$base"..HEAD --stat
git diff "$base"..HEAD -- src/server.js src/public/index.html
git status --short
```

Empieza por los dos detalles esperados en el diff. El registro de la ruta debe estar junto a las rutas de Express. El `h1` debe conservar su clase. Después revisa el registro de inicio del proceso lanzado por `npm start` y compara el puerto con la dirección usada por cURL. La secuencia es rápida: árbol, proceso y protocolo.

Elige la prueba según lo que quieras demostrar. La prueba de Node verifica el contrato HTTP de `/health` y conserva las comprobaciones del Agregador. Buscar el `h1` confirma que el cambio está en el HTML devuelto. Si JavaScript definiera el título después de cargar, cURL sería insuficiente. En el [módulo 0010](../../0010_playwright_mcp_agregador/article/ARTICLE.es.md), el navegador permite verificar qué muestra la interfaz y qué persiste el servidor.

### Compara dos formas de integrar los resultados

`cherry-pick` encaja aquí porque cada rama tiene un solo cambio y elegimos los commits de forma explícita. En un proyecto que conserva las ramas de cada pull request, el checkout de integración puede usar merges locales desde la misma base. La elección depende del historial esperado en el proyecto. Los criterios de prueba siguen siendo los mismos.

Una worktree de integración local permite revisar mientras los otros checkouts siguen en uso. Si el primer cambio necesita una corrección, vuelve a la worktree de API, haz el commit de la corrección y actualiza la integración. Documenta la revisión que pasó. El nombre `lab/api-health` puede apuntar a otro commit mañana. El SHA observado vincula la salida de la suite con la revisión realmente probada.

## Qué hacer cuando falla el aislamiento

| Síntoma | Primera comprobación | Próximo paso |
| --- | --- | --- |
| Los dos diffs muestran el cambio de título | Compara `pwd`, `git branch --show-current` y `git worktree list` en ambas terminales | Vuelve al directorio de cada tarea y comprueba el origen de la edición antes de moverla |
| La rama ya está en uso | Busca las worktrees que usan esa referencia | Abre el checkout existente o crea una rama exclusiva desde esa base |
| El servidor que devuelve el título usa datos inesperados | Comprueba el puerto, el registro de inicio y el `DATABASE_PATH` del proceso | Detén la instancia del experimento y reiníciala en el checkout de integración con su propia ruta y puerto |
| `cherry-pick` se detiene ante un conflicto textual | Abre el diff y revisa qué quiere preservar cada commit | Resuelve y prueba en el checkout de integración. Si hay que cambiar la división, usa `git cherry-pick --abort` y revisa las tareas |
| Se aplican ambos commits pero falla la suite | Comprueba el contrato compartido por las dos tareas y compara con la base | Prueba la combinación o reúne los cambios acoplados en una sola revisión |
| La worktree existe pero falla el entorno antes de responder | Comprueba Node, las dependencias y los archivos locales del checkout | Ejecuta `npm ci` con el entorno del proyecto y restaura solo la configuración que necesita el escenario |

Git señala directamente un conflicto textual. Un conflicto de contrato suele ser más difícil de diagnosticar porque el merge parece limpio. Por eso la ejecución conjunta aporta la evidencia más sólida en este ejemplo.

## Cuándo abrir una worktree y cuándo trabajar en secuencia

Para un cambio que atraviesa servidor, tipos e interfaz, una sola sesión en el mismo checkout puede entender mejor el contrato completo. Para una investigación de solo lectura, una sesión puede bastar. Una segunda worktree compensa cuando produce un trabajo útil y delimitado, una referencia revisable y una forma de integrar el resultado.

| Situación | Enfoque probable | Pregunta para decidir |
| --- | --- | --- |
| Corrección corta en archivos que no dependen del trabajo en curso | Worktree dedicada | ¿Se puede revisar, probar y revertir el parche por separado? |
| Dos tareas que modifican el mismo contrato HTTP | Trabajar en secuencia o acordar el contrato antes de dividir | ¿Qué capa de pruebas descubrirá una incompatibilidad? |
| Cambio con una base de datos de desarrollo persistente | Worktree con base de datos desechable propia | ¿Qué proceso puede modificar cada dato? |
| Experimento de implementación en paralelo | Worktrees desde el mismo SHA | ¿Qué criterio elige un resultado y cómo se descarta el otro? |

Antes de limpiar, comprueba `git status --short` en cada directorio y guarda los commits necesarios para la revisión. Usa `git worktree remove <caminho>` después de detener los procesos y preservar el trabajo. Si Git indica cambios locales, inspecciona cada checkout y decide dónde deben quedar. La rama puede seguir siendo útil después de retirar su directorio.

El primer beneficio llega antes de ejecutar agentes en paralelo. Saber dónde aparece cada edición, cuál es el commit base y en qué proceso conviven ambos cambios convierte una revisión apresurada en una investigación que otra persona puede reproducir.

## Referencias

- [Documentación de Claude Code sobre Git worktrees](https://code.claude.com/docs/es/worktrees)
- [Manual de git worktree](https://git-scm.com/docs/git-worktree)
- [Manual de git cherry-pick](https://git-scm.com/docs/git-cherry-pick)
- [Inicio rápido del módulo](../README.es.md) · [Parches y pasos de integración](../examples/README.es.md) · [Figuras del ejercicio](../assets/figuras.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
