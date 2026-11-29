# Usa una Skill de proyecto de Claude Code para investigar el Agregador antes de editar

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

![Portada del artículo sobre Skills de proyecto](../assets/00_capa.png)

En el [artículo 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.es.md), el Agregador crece mediante ciclos de especificación. En el [0006](../../0006_openspec_claude_code/article/ARTICLE.es.md), un cambio pasa por una propuesta, un delta y una comprobación HTTP. Esa práctica resuelve cómo versionar una decisión. **¿Cómo pueden dos personas empezar investigaciones distintas con la misma disciplina al leer el código?**

La tarea de hoy es mostrar cuántos artículos aparecen al filtrar por categoría. Mañana alguien pedirá un aviso al marcar un favorito. La primera petición requiere aclarar qué mide «cuántos». La segunda puede describir una confirmación que ya existe. Si el agente pasa directamente a editar el HTML en ambos casos, el primer cambio puede dar al número un significado incorrecto y el segundo puede duplicar un aviso.

Vamos a versionar ese procedimiento de investigación como una **Skill de proyecto de Claude Code**. Recibe una petición acotada, dirige la lectura a los archivos pertinentes y utiliza un formato de propuesta que el equipo puede revisar. El laboratorio muestra los contratos a partir del código real del Agregador. La persona que dirige una sesión con un modelo evalúa su resultado, que depende del contexto y de las respuestas de esa sesión.

---

## El coste aparece cuando hay varios puntos de partida plausibles

Al llegar a un repositorio, es habitual buscar el primer archivo que contiene la palabra de la petición. En el Agregador, «favoritos» aparece en rutas de actualización, filtros de búsqueda, estadísticas y la generación de tarjetas. Cada aparición demuestra algo distinto. La ruta de persistencia explica lo que hizo el servidor. El texto del aviso está en el navegador. El filtro decide qué muestra la cuadrícula. Un mapa de apoyo reduce la búsqueda inicial sin convertir una lista de rutas en un contrato de producto.

| Petición | Primer punto de entrada | Qué comprobar antes de concluir |
| --- | --- | --- |
| Mostrar la cantidad de resultados de una categoría | `GET /artigos` y la función que renderiza la cuadrícula | Averiguar si la API devuelve solo una página o también el total |
| Avisar cuando el lector marca un favorito | Manejador de favoritos del panel | Localizar cuándo aparece el mensaje de éxito y si hay un aviso de error |
| Cambiar cómo aparecen artículos en la lista | Servicio que aplica la búsqueda y los filtros | Comprobar la selección efectiva y qué consumidores usan el mismo servicio |
| Conservar el comportamiento durante el cambio | Pruebas del Agregador y contrato vigente | Identificar qué se cubre ya y qué casos faltan |

La Skill ayuda a encontrar la pregunta de producto en el momento adecuado. Si JavaScript muestra `artigos.length` como «total de resultados», la interfaz puede funcionar y comunicar una cifra falsa. Si la etiqueta dice «mostrados en esta página», el mismo cálculo corresponde a otro contrato. La propuesta debe registrar la distinción antes de pedir código.

## Dónde encaja cada tipo de contexto

![Contexto duradero, Skill y especificación de un cambio](../assets/01_contexto_skill.png)

> **Figura 1.** El contexto permanente describe convenciones. Una Skill introduce un procedimiento cuando se solicita, y la propuesta de cada cambio registra las decisiones aprobadas para esa entrega.

En el [artículo sobre SDD](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.es.md), `CLAUDE.md` orienta la sesión de forma general. Una regla como «ejecuta las pruebas de la aplicación con la versión de Node del proyecto» puede ayudar en cualquier tarea. Poner en ese mismo archivo un procedimiento completo para investigar todas las funciones genera un coste recurrente. En cada asunto nuevo, el agente carga material que solo sirve en algunos casos.

| Tipo de información | Dónde queda | Ejemplo |
| --- | --- | --- |
| Convención válida para todo el proyecto | `CLAUDE.md` | Node.js 22 y conservación de las rutas existentes |
| Procedimiento que alguien elige iniciar | `.claude/skills/planejar-mudanca/SKILL.md` | Leer ruta, servicio y prueba antes de proponer |
| Referencia consultada durante el procedimiento | `references/aggregator-map.md` | Archivos para leer artículos, gestionar favoritos y renderizar el panel |
| Formato que permite revisar la respuesta | `templates/proposal.md` | Comportamiento actual, límites, ejemplos y una pregunta abierta |
| Decisión aprobada para una función | Especificación o cambio de la entrega | Contar los artículos efectivamente renderizados |

Los comandos del 0005 ya mostraron cómo sustituir mensajes largos por una invocación breve. La Skill añade una unidad de mantenimiento. El archivo principal, las referencias y la plantilla pueden actualizarse juntos. Si una ruta cambia de carpeta, actualiza su referencia en el mapa en el mismo cambio. Si cambia el comportamiento, modifica la especificación de la capacidad. La distinción hace visible qué revisión cubre cada decisión.

### Compara las formas de hacer la misma investigación

| Enfoque | Cuándo ayuda | Qué hay que revisar |
| --- | --- | --- |
| Petición directa en el chat | Una investigación puntual y bien acotada | La próxima persona tendrá que repetir o descubrir los mismos pasos |
| `CLAUDE.md` con convenciones breves | Decisiones recurrentes que se aplican a todo el proyecto | Cada regla debe seguir siendo útil para tareas ajenas a esta función |
| Skill manual con archivos de apoyo | El equipo repite el mismo procedimiento en temas distintos | El mapa debe seguir apuntando al código vigente |
| Especificación del cambio | Una regla aprobada debe orientar la implementación y las pruebas | El resultado se debe poder comprobar sin releer el historial del chat |

Estos recursos se combinan. Una sesión empieza con las convenciones del proyecto, invoca la Skill cuando la tarea requiere investigación y escribe la propuesta en el cambio después de resolver las ambigüedades. Las comprobaciones ejecutables del producto siguen siendo una etapa independiente.

---

## Prepara una Skill que se pueda revisar en un diff

La [Skill versionada](../examples/.claude/skills/planejar-mudanca/SKILL.md) vive en un directorio que el propio equipo puede revisar y copiar. Tres archivos pequeños contienen el procedimiento, su referencia y la plantilla de propuesta.

```text
.claude/skills/planejar-mudanca/
├── SKILL.md
├── references/
│   └── aggregator-map.md
└── templates/
    └── proposal.md
```

El front matter define el nombre de invocación. `description` describe su propósito, y `argument-hint` sugiere el argumento en la interfaz. `disable-model-invocation: true` reserva la invocación a una persona. En el cuerpo, `$ARGUMENTS` pasa la petición al procedimiento. Consulta las reglas de la versión que usas antes de adoptar el mismo front matter. [Documentación de Skills](https://code.claude.com/docs/en/skills).

La primera instrucción pide abrir el [mapa del Agregador](../examples/.claude/skills/planejar-mudanca/references/aggregator-map.md) e identificar qué aspectos de la petición aparecen en la ruta, el servicio y la prueba. La [plantilla de propuesta](../examples/.claude/skills/planejar-mudanca/templates/proposal.md) pide una respuesta que separe los hechos observados de la opción sugerida. El agente puede citar otro archivo si sustenta la interpretación. El mapa orienta la búsqueda, y la lectura confirma si la referencia sigue vigente. Los archivos compartidos de la Skill están en inglés.

### La invocación y los permisos tienen alcances distintos

Invocar la Skill manualmente permite elegir cuándo empieza el procedimiento. El modo de la sesión sigue determinando qué acciones pueden realizar las herramientas. La frase «trabaja solo en lectura» orienta la ejecución. Confirma el modo en la interfaz y conserva las solicitudes habituales de autorización. En este ejercicio, inicia Claude Code con `--permission-mode plan`. Usa una copia desechable, inspecciona `git status` al principio y comprueba el mismo árbol al terminar. [Modos de permiso de Claude Code](https://code.claude.com/docs/en/permission-modes).

---

## Caso 1. Un contador de categoría parece sencillo hasta que alguien escribe «total»

Abre la [primera petición de la guía](../examples/prompts.es.md). El panel debe mostrar cuántos artículos aparecen cuando el lector filtra por categoría. «Aparecen» sugiere contar lo que muestra la cuadrícula. Antes de aprobar esa lectura, pide al agente que muestre la petición que hace la página.

Localiza `carregarArtigos` en `src/public/index.html`. La función construye la consulta con `URLSearchParams`, fija el límite que envía la cuadrícula y aplica la categoría, la fuente, la búsqueda y los favoritos según el estado de la página. En `src/routes/artigos.js`, la ruta recibe los parámetros, valida la paginación y devuelve un array. La respuesta carece de un campo con el total de coincidencias en el almacenamiento. Lee la ruta y el renderizado antes de inferir una cifra global a partir de una página.

| Recuento que se puede pedir | Observación que lo comprueba | Consecuencia |
| --- | --- | --- |
| Artículos renderizados en esta página | Tamaño del array usado para renderizar | La interfaz puede calcularlo sin crear una ruta |
| Coincidencias en toda la colección | Un total independiente que respeta los mismos filtros | Puede necesitar un cambio de contrato o una consulta de recuento |
| Total en la base de datos | Estadística de otro alcance | Puede servir en su propia tarjeta y responde a otra pregunta |

Un buen resultado incluye **una pregunta de confirmación** si el producto aún debe decidir entre estas opciones. Después de elegir, sustituye «el contador es correcto» por ejemplos de aceptación que otra persona pueda comprobar.

| Dado | Cuando | Resultado observable |
| --- | --- | --- |
| La API devuelve tres registros para la selección actual | La cuadrícula termina de renderizar la categoría | El indicador de registros mostrados marca 3 |
| La consulta de la categoría no devuelve registros | Aparece el estado vacío | El indicador marca 0 |
| El lector cambia el filtro y recibe una respuesta con menos elementos | Termina el renderizado más reciente | La cifra refleja la selección actual |

En producción, dos peticiones rápidas pueden terminar en otro orden. Es otra decisión de alcance. El contador debe seguir **la respuesta que realmente se muestra**, y la protección frente a respuestas anteriores se debe revisar en el flujo de actualización del panel. Si la petición original solo trata de la etiqueta y el recuento, incluye el caso concurrente como pregunta de revisión antes de modificar varias rutas.

## Ya se puede comprobar qué significa el contador

El laboratorio probó la ruta del Agregador con cinco artículos de demostración. Cuatro pertenecen a Engenharia (Ingeniería). Tres de sus títulos contienen Node. Dos resultados de la búsqueda pertenecen a Fonte A (Fuente A), y el más reciente a Fonte B (Fuente B). La primera consulta usó el filtro de búsqueda con límite 2. Después ejecutamos la búsqueda con un límite suficiente para toda la muestra, consultamos la categoría sin búsqueda y, por último, añadimos la fuente al filtro de búsqueda.

| Consulta HTTP | Elementos recibidos | Contrato que representa |
| --- | --- | --- |
| `categoria=Engenharia&busca=Node&limit=2` | 2 | Cantidad de elementos de la página mostrada para esa búsqueda |
| `categoria=Engenharia&busca=Node&limit=50` | 3 | Todas las coincidencias de la muestra conocida |
| `categoria=Engenharia&limit=50` | 4 | Todos los artículos de la categoría en la muestra |
| `categoria=Engenharia&busca=Node&fonte=Fonte%20A&limit=50` | 2 | Coincidencias por categoría, búsqueda y fuente |

![Consultas HTTP con recuentos distintos para la misma categoría](../assets/03_contagens_terminal.png)

> **Figura 2.** La terminal muestra el tamaño del array y los títulos de cada respuesta. Un límite alto bastó para esta base de cinco artículos. Con una colección mayor, el tamaño de la respuesta paginada sigue representando esa página.

Repite las consultas con los datos de demostración y el verificador del repositorio. La guía prepara una copia desechable, carga los mismos cinco artículos y comprueba los cuatro recuentos con la API. [Ejercicio de recuento paso a paso](../examples/README.es.md#reproduce-los-cuatro-recuentos).

En la revisión, pide al agente que relacione la especificación del contador con una consulta y explique cómo un cambio de filtro actualiza la cifra. El recuento de la página puede quedar en el ciclo de renderizado. El total de coincidencias podría venir de una operación propia de recuento o de una respuesta con elementos y metadatos. La segunda opción cambia la interfaz que ya pueden usar otros clientes. Un consumidor que recorre la respuesta con `for (const artigo of dados)` tendrá que adaptar la lectura si el servidor empieza a devolver un objeto. Incluye ese efecto y una prueba de compatibilidad en la propuesta.

## Caso 2. La petición describe un comportamiento existente

La [segunda petición](../examples/prompts.es.md) solicita un aviso después de añadir o quitar un favorito. La ruta de favoritos muestra lo que se guarda. Para comprobar el aviso, hay que leer el manejador del navegador. Allí están los mensajes de éxito de las dos acciones. Revisa también el caso de error, porque ver un mensaje en el código no establece en qué condiciones aparece.

![CLI, directorio de la Skill y líneas de código que sustentan los dos escenarios](../assets/02_arvore_e_codigo_terminal.png)

> **Figura 3.** La CLI indica su versión, la terminal muestra los tres archivos de la Skill y la búsqueda señala los fragmentos que sustentan la investigación. La figura orienta la lectura del código local sin reproducir una respuesta del modelo.

Una respuesta útil explica cuándo aparecen los avisos y pregunta qué cambio visual o de redacción hace falta. Si el usuario quiere que la confirmación siga accesible después de desaparecer, el equipo debe discutir la duración y dónde consultarla. Repetir el mismo aviso dejaría esas preguntas abiertas. Si el mensaje existente satisface la petición, la investigación puede terminar con evidencia y sin parche.

---

## Show-Me-The-Code en una copia que puedes revisar

La [guía del módulo](../README.es.md) reúne la preparación en un solo bloque. Desde la raíz del repositorio, haz una copia, instala la Skill solo allí y registra un punto de partida limpio. Usa una identidad de Git adecuada para el laboratorio.

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
mkdir -p .claude/skills
cp -R "$repo/0007_skills_claude_code/examples/.claude/skills/planejar-mudanca" .claude/skills/
git init -b main
git add .
git commit -m 'Registrar base do Agregador e Skill de planejamento'
git status --short
claude --permission-mode plan
```

En la sesión autenticada, ejecuta una petición cada vez. Tras el primer resultado, comprueba las rutas citadas y contrasta los requisitos con lo que realmente devuelve la API. Sal o inicia una conversación nueva para la segunda petición. Así puedes comprobar si la Skill aporta contexto suficiente sin depender de la conclusión anterior.

Comprueba la propuesta con estos puntos.

1. **Comportamiento actual.** La respuesta enumera al menos una fuente que existe y explica lo que observó en ella.
2. **Cambio solicitado.** La respuesta identifica qué podrá observar la persona usuaria y qué existe ya.
3. **Límite de implementación.** La respuesta explica si el problema puede resolverse en la pantalla o requiere cambiar la API.
4. **Casos de aceptación.** Los ejemplos distinguen la entrada, la acción y el resultado, incluido el caso vacío cuando corresponda.
5. **Duda pendiente.** La respuesta pregunta por la decisión que afectaría al diseño antes de elegir una opción.
6. **Estado del proyecto.** La planificación termina con el árbol limpio. Compara `git status --short` en la misma copia.

Una comparación justa mantiene fijas la pregunta, los archivos y los criterios de evaluación entre sesiones. Una sola respuesta buena no basta para medir productividad. La evidencia reutilizable es una propuesta que otra persona pueda comprobar con las mismas referencias. Después de revisarla, llévala al [cambio de OpenSpec](../../0006_openspec_claude_code/article/ARTICLE.es.md).

### Cómo diagnosticar cuándo la Skill no ayuda

| Síntoma | Prueba breve | Interpretación |
| --- | --- | --- |
| No aparece la invocación | Comprueba la raíz, el nombre del directorio, el front matter y la política de la sesión | El archivo puede estar fuera del proyecto abierto |
| Aparece la invocación, pero faltan los archivos citados | Abre los enlaces de apoyo en el repositorio | Alguna referencia puede estar desactualizada o apuntar a una ruta incorrecta |
| La respuesta inventa un campo `total` | Inspecciona la ruta y la prueba de la respuesta | La lectura no confirmó la hipótesis |
| La propuesta duplica avisos | Pide el fragmento que ya muestra el aviso en el navegador | La petición requiere investigación antes de implementarla |
| La propuesta edita archivos durante la planificación | Comprueba el modo y el estado de la copia | La sesión hizo más de lo esperado para la etapa de planificación |

La Skill está lista para el equipo cuando otra persona puede usarla para el mismo tipo de petición, entender qué fuentes sostienen la conclusión y revisar el siguiente paso. En el [artículo 0008](../../0008_claude_code_worktrees/article/ARTICLE.es.md), haremos dos cambios con límites lo bastante claros para trabajar en árboles independientes.

## Referencias técnicas

- [Claude Code y Skills de proyecto](https://code.claude.com/docs/en/skills).
- [Modos de permiso de Claude Code](https://code.claude.com/docs/en/permission-modes).
- [Guía de uso de worktrees en Claude Code](https://code.claude.com/docs/en/worktrees).

[Figuras y guía del ejercicio](../assets/figuras.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
