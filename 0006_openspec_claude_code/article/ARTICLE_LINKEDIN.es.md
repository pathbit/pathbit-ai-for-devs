# Pidieron un CSV. ¿Qué contrato conservarías antes de abrir Claude Code?

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/ARTICLE_LINKEDIN.en.md) · **Español**

![El recorrido desde la especificación hasta el archivado](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0006_openspec_claude_code/assets/01_fluxo_specs.png)

La primera versión del Agregador ya lista los favoritos. El panel solicita JSON para construir sus tarjetas y usa las acciones existentes para añadir y quitar favoritos. Entonces alguien nos pidió «exportar favoritos a CSV» para abrir la lista en una hoja de cálculo.

Las preguntas que quedaban fuera de esa frase tardaron más en responderse. ¿Debía la descarga aplicar las mismas reglas de selección que la lista original? ¿Tendría las mismas columnas que la tabla de la base de datos? ¿Una lista vacía produciría un archivo, un mensaje o un error? ¿Podría la hoja de cálculo abrir el archivo si el título contiene comas y comillas? ¿Dónde quedaría documentado que el panel sigue necesitando JSON?

Usé este caso para trabajar con OpenSpec y Claude Code. El [artículo sobre SDD](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.es.md) presenta la idea de tomar decisiones que se puedan revisar. Aquí el laboratorio muestra dónde queda cada decisión cuando el proyecto ya tiene una implementación en uso y un cambio pequeño por entregar.

## La regla vigente y la propuesta viven en archivos distintos

La regla vigente de Favoritos está en `openspec/specs/favorites/spec.md`. La propuesta, el diseño técnico, las tareas y el delta viven en `openspec/changes/export-favorites-csv/`. Los escenarios del delta especifican un adjunto CSV con columnas fijas, las mismas reglas de selección y un comportamiento explícito para la lista vacía. El listado JSON sigue disponible.

Así, dos personas pueden discutir la regla leyendo los artefactos. Para un CSV vacío, elegimos entregar el encabezado. Quien descarga recibe el mismo formato, haya resultados o no. Esa decisión también se convierte en una prueba pequeña. Si el producto pide un mensaje distinto en la interfaz, podemos discutir la presentación sin cambiar el formato que entrega el servidor.

Cada documento responde a una pregunta distinta.

| Pregunta durante la revisión | Dónde encontré la respuesta |
| --- | --- |
| ¿Por qué proponer este cambio? | En la propuesta de exportación |
| ¿Qué comportamiento nuevo promete el producto? | En el requisito y los escenarios del delta |
| ¿Dónde se transforman los datos? | En el diseño y el parche de la ruta de favoritos |
| ¿Cómo se repite la comprobación de aceptación? | En las tareas y el verificador HTTP |
| ¿Cómo se actualiza la regla vigente? | Mediante el archivado y la especificación actualizada de Favoritos |

Un cambio de una línea puede funcionar sin todos esos archivos. La estructura vale la pena cuando una pregunta reaparece en varias revisiones, cambia un contrato público o es fácil confundir el comportamiento vigente con el requisito nuevo.

## El caso que justificó el laboratorio

Elegimos un título de ejemplo con una coma, comillas y un carácter que puede iniciar una fórmula en una hoja de cálculo. Un CSV generado con `join(',')` parece correcto con el título «Arquitetura». Un valor como `=Arquitetura, "em prática"` obliga al código a escapar las comillas internas, entrecomillar el campo completo y tratar el prefijo antes de entregar el archivo. Esa decisión corresponde a la transformación a CSV. Añadir el prefijo al título almacenado cambiaría lo que el panel muestra a partir del JSON.

El laboratorio comprobó la ruta nueva y la existente a través de la aplicación. Verificó el tipo de contenido, el nombre del adjunto, los valores recuperados por un lector de CSV, la selección de registros y el archivo que solo trae el encabezado. En la misma ejecución se verificó el JSON por separado.

![Ejemplo de la respuesta de descarga de favoritos y salida del verificador](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0006_openspec_claude_code/assets/03_http_terminal.png)

Las dos comprobaciones responden a preguntas distintas. `openspec validate export-favorites-csv --strict` verificó la estructura del cambio, y `status` encontró los cuatro artefactos. El verificador llamó a la ruta real y confirmó el contrato en ejecución. Unos artefactos de planificación completos ayudan a explicar el diff. Los encabezados, las comillas y los filtros deben funcionar también en la respuesta que recibe la persona usuaria.

## Dónde entra Claude Code

El proyecto se inicializó con OpenSpec 2.2.0 y las Skills se crearon en el checkout. El flujo interactivo empieza con `/openspec-propose` y pasa a `/openspec-apply-change` cuando el equipo ya ha discutido los criterios. Usé el parche de referencia para que el ejercicio se pudiera repetir con independencia de la cuenta, el modelo elegido o las variaciones en la respuesta del agente.

Revisaría el cambio en dos momentos. Antes de aplicarlo, abriría la especificación y preguntaría si un campo adicional pasa a formar parte del contrato público del CSV. Después de aplicarlo, leería la ruta y ejecutaría los escenarios por HTTP. Si `validate` pasa y al CSV vacío le falta el encabezado, conviene revisar la serialización o el tratamiento de listas vacías. Si HTTP pasa y `validate` rechaza el delta, hay que revisar los artefactos. Así es más fácil pedir al agente una revisión concreta.

Al terminar las comprobaciones, el archivado actualizó la especificación de Favoritos. Conservó el requisito del listado e incorporó el de descarga. Quien aborde la siguiente evolución del panel podrá abrir esa base y saber qué debe seguir funcionando.

## Dónde toca la aplicación la solución

La ruta de exportación llama a la misma consulta que usa JSON. Esa consulta ya se encarga del orden, de seleccionar los favoritos y del límite de la lista. La transformación para la hoja de cálculo ocurre después, cuando la ruta prepara la respuesta. Así, un futuro cambio en el orden de la lista se puede hacer en un solo lugar.

El código de referencia separa la selección de columnas de la función que escribe cada celda. Fijar el orden `titulo,link,fonte` aclara el contrato. Escapar las comillas internas resuelve la sintaxis del CSV. La misma salida trata los valores que una hoja de cálculo podría interpretar como fórmulas antes de entrecomillarlos. Si el agente aplica la transformación al resultado de la consulta, cualquier ruta que consuma esos objetos puede mostrar texto destinado a la hoja de cálculo.

Tres observaciones cierran la revisión del diff.

1. El `Content-Type` indica CSV en UTF-8 y el encabezado del adjunto propone el nombre esperado.
2. El lector recupera las tres columnas aunque el título tenga comas y comillas.
3. La salida JSON contiene el valor original y la ruta sigue disponible.

El verificador realiza esas comparaciones en orden y restablece el favorito que quita de forma temporal para crear el caso vacío. Por eso se ejecuta en una copia con datos del ejercicio. En una revisión de producción, usaría registros reservados para la prueba y comprobaría también el importador que el equipo quiere admitir. El lector confirma la sintaxis del archivo. Cada hoja de cálculo tiene sus propias reglas de importación.

### Qué queda para la próxima revisión

Alguien puede sugerir que la descarga incluya todo el historial. La ruta consulta hasta 100 elementos, exactamente igual que la representación JSON que reutiliza. Quitar ese límite cambia la promesa. Antes de aprobarlo, esperaría una muestra que permita distinguir 100, 101 y muchas más filas, junto con una decisión sobre el orden mientras se actualiza la lista. Añadir un botón al panel es otra decisión. Introduce estados de interfaz que conviene probar en el navegador. La función actual puede avanzar con el contrato acotado que respaldan el código y la evidencia.

## Lleva el ejercicio a otro proyecto

Elige una operación cotidiana y define un formato, un caso vacío y un comportamiento vigente que debe mantenerse. Un buen primer cambio permite comprobar los tres con datos desechables. En el Agregador, ese alcance convirtió la petición de una hoja de cálculo en un cambio que cabe en una revisión, con archivos que otra persona puede abrir y comandos que puede ejecutar.

El artículo completo cubre la arquitectura, la preparación de SQLite, las opciones con Claude Code y el parche de referencia, y el diagnóstico. [OpenSpec y Claude Code en el Agregador](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/article/ARTICLE.es.md) · [Módulo 0006 en GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0006_openspec_claude_code/README.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
