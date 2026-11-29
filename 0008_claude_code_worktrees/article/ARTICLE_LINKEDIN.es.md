# Dos agentes, un repositorio y tres directorios

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/article/ARTICLE_LINKEDIN.en.md) · **Español**

![Diagrama de las dos tareas que parten de la misma base y de la integración de los resultados](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0008_claude_code_worktrees/assets/01_topologia_worktrees.png)

Una tarea del Agregador pedía un endpoint de estado. La otra pedía un título nuevo para el panel. Dos terminales sirven para navegar por los archivos. Para editar en dos sesiones de Claude Code, conviene separar mejor el trabajo. En el mismo directorio, cada sesión ve los archivos que edita la otra. Hasta el índice que prepara el próximo commit es compartido.

Usé dos worktrees para el experimento. Ambas partieron del mismo commit. Una quedó en `lab/api-health` y la otra en `lab/dashboard-title`. Los commits son objetos del mismo repositorio, así que una tercera worktree pudo recibirlos. Git comparte el historial de referencias y objetos. Cada checkout tiene su propio directorio de trabajo e índice.

## Definir las tareas marcó la diferencia

La ruta debía devolver `200` y `{"status":"ok"}`, conservando `/` y `/artigos`. Ese contrato se convirtió en una ruta de `src/server.js` y una prueba en `tests/artigos.test.js`. En la otra worktree, la tarea era cambiar el `h1` a «Meu Agregador de Notícias» en `src/public/index.html`, manteniendo botones y filtros.

| Tarea | Diff esperado | Dónde ver el resultado |
| --- | --- | --- |
| API | Servidor y prueba | Cuerpo de `GET /health` |
| Panel | Un cambio en el HTML | Título devuelto por `GET /` |
| Integración | Los commits de ambas tareas | La suite y dos endpoints en el mismo proceso |

Imagina que la primera tarea cambiara el nombre de un campo de la API y la segunda mantuviera el nombre anterior en el panel. Los archivos podrían seguir siendo distintos. La relación entre los campos, sin embargo, exigiría una prueba conjunta. Lo que funcionó aquí fue definir el contrato de cada lado y elegir una comprobación que observe ambos resultados juntos.

## Cómo hizo el laboratorio que esto fuera reproducible

Con Claude Code disponible, puedes ejecutar `claude --worktree api-health` y `claude --worktree dashboard-title` en terminales distintas y seguir las peticiones de la serie. Para la ejecución que acompaña al artículo, creamos los checkouts con Git y aplicamos los parches incluidos en el módulo. Guardamos el SHA inicial en `$base` para que la API y el panel partieran de la misma revisión.

```bash
git worktree add -b lab/api-health ../api-health "$base"
git worktree add -b lab/dashboard-title ../dashboard-title "$base"
git -C ../api-health apply "$repo/0008_claude_code_worktrees/examples/health.patch"
git -C ../dashboard-title apply "$repo/0008_claude_code_worktrees/examples/dashboard.patch"
git -C ../api-health diff --stat
git -C ../dashboard-title diff --stat
```

`git worktree list` muestra los directorios y las ramas activas. `git -C` indica a qué checkout pertenece cada comprobación. La API cambió dos archivos. El panel cambió uno. Tras hacer los commits, integramos ambos en el tercer directorio.

Una worktree nueva crea un checkout. La aplicación sigue necesitando su entorno de ejecución. Si dos servidores usan el mismo puerto, el segundo puede fallar al iniciarse. Si usan la misma ruta de SQLite, las dos instancias pueden afectar el mismo estado. En el laboratorio bastó con una única instancia de integración y un SQLite desechable en su directorio.

## El tercer directorio fue el más importante

`cherry-pick` aplicó ambos commits desde la base conocida. Ejecuté `npm test` y pasaron 10 pruebas. A continuación, dos peticiones al mismo puerto mostraron el JSON de estado y el nuevo título. La primera observación demuestra que el proceso responde. La segunda muestra que ese proceso cargó el HTML modificado.

![Terminal con los commits, la suite de Node y las comprobaciones HTTP](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0008_claude_code_worktrees/assets/03_integracao_terminal.png)

Si `cherry-pick` se detiene, revisa el conflicto entre revisiones. Si termina y falla la suite de integración, investiga la combinación y compara con la base. Si cURL devuelve el título anterior mientras las pruebas pasan, comprueba el puerto y qué checkout inició el proceso. Localiza el punto de divergencia antes de rehacer cualquiera de las tareas.

El experimento cabe en tres directorios contiguos. El beneficio aparece cuando otra persona puede decir qué produjo cada sesión, qué commits se aplicaron y dónde se comprobaron los dos comportamientos. Para una tarea que modifica un contrato de extremo a extremo, una secuencia coherente en un único directorio puede seguir siendo la mejor opción.

## Un plan para el próximo cambio

Antes de dividir una entrega en ramas, anota los resultados que otra persona podría probar. Pregunta si cada diff se entiende por separado, si ambas ramas necesitan editar un campo compartido y qué prueba verá los dos resultados juntos. Para estas tareas, la respuesta cabía en un contrato de ruta y un cambio en el HTML. Para un trabajo con base de datos, tipos e interfaz, quizá convenga empezar por revisar cómo evolucionará el contrato común.

Cuando terminen las tareas, compara rutas y estado en los tres árboles. Usa `git branch --show-current` para confirmar dónde estás. Guarda los SHA revisados antes de aplicar nuevos cambios en el origen. Un nombre de rama puede moverse, mientras que el SHA identifica la revisión que pasó. Conserva esa revisión con la salida de las pruebas.

Si la sesión del panel todavía ocupa el mismo puerto, cURL podría recibir HTML servido desde otra carpeta. Yo miraría el registro de inicio para comprobar el puerto, confirmaría qué proceso lo usa y luego leería el resultado HTTP. Un cambio visible solo después de que el navegador ejecute JavaScript requiere comprobarlo en el navegador. El título del ejercicio está en el HTML devuelto, así que basta consultar directamente el endpoint.

Tras la revisión, detén los procesos y comprueba qué quedó en cada directorio. Usa `git worktree remove` para retirar cada checkout desechable. La rama puede seguir apuntando a los commits después de retirar el directorio. Si hay cambios locales, revisa y conserva el trabajo que quieras antes de retirar la worktree.

[Artículo, comandos y parches en GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0008_claude_code_worktrees/README.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
