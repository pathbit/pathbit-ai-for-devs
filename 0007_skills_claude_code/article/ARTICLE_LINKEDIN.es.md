# La Skill que quería para Claude Code empezaba por aclarar qué contar

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/article/ARTICLE_LINKEDIN.en.md) · **Español**

![Diagrama de la Skill de planificación y sus fuentes de contexto](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0007_skills_claude_code/assets/01_contexto_skill.png)

Alguien pidió «poner un contador junto al filtro de categorías» en el Agregador. En el tablero parece sencillo. Un número junto a un selector. En el código, el número puede corresponder a los elementos de la página, al total de artículos que coinciden con los filtros activos o al total de la categoría sin tener en cuenta la búsqueda ni la fuente.

Los recuentos pueden coincidir cuando nadie aplica filtros y caben diez artículos en pantalla. Con paginación, un ejemplo muestra la diferencia. Imagina seis elementos en la página, nueve que coinciden con los filtros y doce en la categoría. Si la interfaz dice «12 resultados» cuando la persona espera nueve, puedes entregar rápido, tener una prueba que pasa y acabar con un panel que comunica un dato incorrecto.

Repetir «lee el repositorio con cuidado» en cada mensaje habría dejado implícitas las preguntas. Cada vez que un cambio afectaba al panel, aparecía el mismo inventario. ¿Qué ruta entrega los artículos? ¿Dónde se componen los filtros? ¿Qué garantiza la respuesta? ¿En qué archivo vive el comportamiento actual? Ese procedimiento puede convertirse en una **Skill de proyecto**.

## Qué vale la pena registrar como rutina

La Skill del laboratorio empieza con un nombre, una descripción breve y una invocación manual. En `.claude/skills/planejar-mudanca/SKILL.md`, pide a Claude Code que describa el comportamiento solicitado, encuentre el punto de entrada en el repositorio y diga cómo verificar la aceptación. El archivo de referencia describe la aplicación. La plantilla permite revisar el plan. La decisión sobre el contador sigue perteneciendo a la propuesta del contador.

| Tipo de información | Dónde encaja |
| --- | --- |
| Convención del proyecto aplicable a cualquier tarea | `CLAUDE.md` |
| Procedimiento para investigar una clase de cambio recurrente | `SKILL.md` y sus referencias |
| Decisión sobre el contador y sus condiciones de aceptación | Propuesta del cambio |
| Contrato observado | Implementación y pruebas |

La propuesta puede decir «contar los elementos de la página cargada». La Skill debe enseñar a localizar esa decisión y a mostrar la diferencia. Si ordena usar `response.length` para todos los contadores, trasladará esa decisión a otro cambio sin avisar.

## Dónde resolvió la duda el código

La captura muestra la versión instalada de Claude Code, los archivos de la Skill, la ruta que lee `categoria`, `fonte`, `busca`, `favoritos`, `limit` y `offset`, y el punto donde el panel avisa de que se añadió o quitó un favorito. Es un punto de partida que otra persona puede abrir. `GET /artigos` devuelve una lista de resultados. El array por sí solo no informa del total de artículos que coinciden.

![Inspección de los archivos de la Skill, las rutas y los avisos existentes](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0007_skills_claude_code/assets/02_arvore_e_codigo_terminal.png)

Cuando alguien solicita el total filtrado, prefiero discutir el contrato antes de escribir la interfaz. Un valor calculado a partir del array responde a «cuántos están a la vista». Para contar todos los resultados, hace falta aplicar la misma combinación de filtros en una consulta que pueda devolver el total. Un cambio en la respuesta JSON también obliga a considerar los consumidores que la leen directamente como un array.

La segunda petición del laboratorio fue «muestra un aviso al marcar un favorito». La inspección reveló los dos mensajes y la condición que elige cuál mostrar. Conviene localizar y confirmar ese comportamiento antes de añadir otro componente. Una variante legítima, como ajustar el texto o hacer el aviso perceptible para más personas, se convierte en otra petición con su propia prueba.

## Qué aclaran ya dos consultas

En una base de datos desechable registré cuatro artículos de la categoría Engenharia (Ingeniería) y uno de Interface. Tres títulos de Ingeniería contienen «Node». Uno de los tres resultados viene de otra fuente. Hice la misma búsqueda con un límite de 2 y con otro lo bastante grande para toda la muestra. La respuesta trajo dos elementos en la página y tres en el conjunto filtrado. Al quitar la búsqueda, la categoría devolvió cuatro. Al aplicar el filtro Fonte A (Fuente A) a la búsqueda, el array volvió a tener dos registros.

![Resultados esperados de las consultas en el Agregador](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0007_skills_claude_code/assets/03_contagens_terminal.png)

La diferencia ya se puede observar. Si el contador dice «mostrados», dos es correcto para la página pequeña. Si dice «resultados de Node en Ingeniería», la base devuelve tres. Si dice «artículos de Ingeniería», son cuatro. El mismo componente podría mostrar cualquiera de esas cifras con un aspecto convincente. La etiqueta y los criterios de la propuesta determinan qué información recibe la persona que lee el panel.

La diferencia también determina el tamaño del cambio. Un contador de página cabe en el ciclo de renderizado. Un total global debe reproducir el filtro, conservar la semántica de la selección y quizá modificar el contrato de la API. Antes de convertir la lista en un objeto con elementos y un total, busca los consumidores que tratan la respuesta como un array. La lectura del código y una prueba de contrato permiten resolver la duda sin ocultar un cambio de compatibilidad.

### Qué significa invocar la Skill de forma manual

La Skill declara `disable-model-invocation: true`. La persona que maneja la sesión elige cuándo cargarla. En el laboratorio interactivo, Claude Code se abre en modo de planificación. Al final, conviene comparar el estado del checkout. El cuerpo de la Skill explica cómo investigar y qué evidencia buscar. El modo de la sesión gobierna las acciones que pueden ejecutar las herramientas. Juntas, ambas decisiones facilitan que alguien repita y revise el análisis en otra máquina.

## Deja un modo de comprobarlo para la próxima persona

La [carpeta del ejercicio](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/examples/README.es.md) explica cómo copiar la Skill a una copia del Agregador e invocar `/planejar-mudanca`. Empieza con una petición que tenga dos interpretaciones plausibles. Comprueba que la propuesta cita los archivos adecuados, identifica la opción que requiere una decisión y describe un caso en el que los resultados difieren.

Para este contador, prepararía una base de datos con artículos de dos fuentes en la misma categoría y una página más pequeña que el conjunto filtrado. Después probaría la búsqueda, el cambio de categoría y el resultado vacío. Los recuentos difieren, por lo que comprobar lo que promete la etiqueta cuesta poco. Si el agente solo dice «añadir un contador» y no precisa qué resultado se mostrará, todavía falta definir la aceptación.

El mismo procedimiento sirve cuando el equipo invoca una Skill para preparar documentación, revisar una prueba o localizar una ruta. Mantén breves los pasos repetibles, pasa una tarea acotada y deja la decisión en la propuesta. Juzga la Skill por lo que otra persona puede comprobar en el código que cita.

[Artículo completo, inicio rápido y ejemplo en GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0007_skills_claude_code/README.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
