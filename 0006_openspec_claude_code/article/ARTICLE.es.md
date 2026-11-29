# Del contrato de favoritos a la exportación CSV con OpenSpec y Claude Code

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

![Portada del artículo sobre OpenSpec en el Agregador](../assets/00_capa.png)

El [artículo 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.es.md) termina con un Agregador de Noticias en funcionamiento. Seis ciclos de especificación dejaron rutas, decisiones de arquitectura y criterios verificables. Entonces aparece un problema distinto al del primer día. ¿Cómo añadir una función sin pedir al agente que redescubra el producto en cada conversación?

Imagina que alguien pide **«quiero exportar mis favoritos»**. La frase breve deja abiertos el formato, el orden, el tamaño máximo, el caso de lista vacía y la diferencia entre exportar y sincronizar. Si el equipo aprueba la frase y pasa directamente al código, puede dar por terminadas dos implementaciones opuestas. Una incorpora una ruta de descarga. La otra sustituye el JSON que ya utiliza una extensión.

Trataremos el cambio como el séptimo incremento de aquel caso de estudio. La petición se convierte en una propuesta que se puede revisar. La propuesta pasa a un delta de especificación, y el delta se comprueba con el Express y el SQLite de la aplicación. Al final, el comportamiento comprobado entra en la especificación vigente. El flujo de trabajo usa **OpenSpec y Claude Code**. Puedes repetir el experimento con la implementación de referencia sin depender de la respuesta de un modelo.

---

## El punto de partida es el código que ya atiende a los lectores

«Favoritos» puede referirse a tres comportamientos. La aplicación distingue cada uno.

| Comportamiento del Agregador | Interfaz | Papel en el incremento |
| --- | --- | --- |
| Marcar o quitar un favorito | `POST /artigos/:id/favoritar` y `DELETE /artigos/:id/favoritar` | Siguen cambiando el estado del favorito |
| Consultar el conjunto de favoritos | `GET /favoritos` | Sigue devolviendo JSON |
| Exportar el conjunto para abrirlo en una hoja de cálculo | `GET /favoritos/export.csv` | Única interfaz añadida |

Abre la [ruta de favoritos del artículo 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/src/routes/favoritos.js). Llama a `listarArtigos({ apenasFavoritos: true, limit: 100 })` y entrega el resultado en JSON. Lee también la [consulta del servicio](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/src/services/feedService.js), que aplica la selección y el orden. Una consulta exclusiva para exportar introduciría otro lugar donde decidir qué significa «mi lista». Reutilizar la consulta mantiene una sola decisión de producto para ambas representaciones.

La propuesta define **qué experiencia quiere añadir el producto**. En este capítulo la respuesta es una instantánea de la lista acotada que el lector ya puede obtener. Si la petición pasa a ser «exportar todo mi historial», el límite se vuelve una decisión central. La revisión tendrá que cubrir el tamaño máximo, cómo se leen los datos, el consumo de memoria y lo que ocurre si la lista cambia durante la descarga. Añadir ahora una cola de exportación encarecería la revisión sin atender un requisito vigente.

### Pasa la petición por una tabla de decisiones

| Pregunta durante la revisión | Elección para este incremento | Evidencia del laboratorio |
| --- | --- | --- |
| ¿Es el archivo una nueva representación de la colección? | Sí. JSON sigue disponible en la ruta actual | Consultar la ruta original antes y después de solicitar el CSV |
| ¿Qué columnas importará el lector? | `titulo,link,fonte`, en ese orden | La primera línea y los valores que devuelve un lector de CSV |
| ¿Qué filas se incluyen? | Los mismos favoritos, en el orden de la consulta y con el límite de 100 | El artículo marcado se incluye. El artículo sin marcar queda fuera |
| ¿Qué significa una lista vacía? | Una descarga con encabezado y sin filas de datos | El verificador quita la marca, repite la consulta y la restablece |
| ¿Cómo se descarga el archivo? | `200`, `text/csv` en UTF-8 y un encabezado de adjunto con `favoritos.csv` | Encabezados que recibe el cliente HTTP |
| ¿Qué ocurre si el título contiene comas, comillas o un prefijo de fórmula? | Entrecomillar el campo, duplicar las comillas internas y anteponer un apóstrofo a los valores que reconoce la protección del laboratorio | Comparar el título original en JSON con el título decodificado en CSV |

La tabla permite revisar una propuesta antes de abrir el editor. La regla del título viene del origen de los datos. El Agregador lee contenido producido fuera de la aplicación. Un título como `=Arquitetura, "em prática"` pertenece a la lista como cualquier otro. Entrecomillar el campo protege la estructura de CSV. Una hoja de cálculo todavía puede interpretar el valor interior como fórmula. El serializador aplica dos transformaciones en orden. Prepara como texto los valores contemplados en el contrato y después escapa la sintaxis de CSV. El título almacenado y el JSON conservan el valor original.

Algunos importadores hacen conversiones adicionales al leer CSV. El apóstrofo es una decisión explícita del laboratorio y debe probarse con el importador que el equipo acepta. El verificador usa un lector de CSV y comprueba el valor recibido. No abre una hoja de cálculo ni da por hecho que todos los editores se comporten igual.

---

## Cómo encaja OpenSpec en un proyecto existente

![Relación entre la base, el cambio, la verificación y el archivado](../assets/01_fluxo_specs.png)

> **Figura 1.** La especificación vigente describe la aplicación que ya existe. El cambio añade una regla, la prueba confirma el contrato HTTP y el archivado registra la nueva descripción vigente.

Una opción habitual es abrir `specs/favorites/spec.md`, escribir el nuevo requisito y empezar a implementar. Quien consulte esa carpeta ya verá la exportación como si existiera. Si se abandona la propuesta, queda la descripción de un comportamiento que el software nunca cumplió. Si dos equipos cambian la misma capacidad, la revisión empieza con un conflicto en el archivo que debería representar lo entregado.

OpenSpec da al trabajo en curso una ubicación propia. La especificación vigente queda en `openspec/specs`. El paquete de trabajo tiene un nombre en `openspec/changes` que permite localizarlo en Git. El archivo de especificación del paquete registra las diferencias que corresponden a ese cambio. Tras la aceptación, el archivado aplica el delta a la regla vigente y conserva los artefactos en el historial del proyecto.

```text
openspec/
├── specs/
│   └── favorites/
│       └── spec.md
└── changes/
    └── export-favorites-csv/
        ├── proposal.md
        ├── design.md
        ├── tasks.md
        └── specs/
            └── favorites/
                └── spec.md
```

Los dos archivos llamados `spec.md` tienen funciones distintas. El primero dice que `GET /favoritos` devuelve la lista en JSON. El segundo usa `ADDED Requirements` y añade la descarga a la misma capacidad `favorites`. Abre la [especificación vigente del ejercicio](../examples/openspec/specs/favorites/spec.md) y el [delta](../examples/openspec/changes/export-favorites-csv/specs/favorites/spec.md) en paralelo. El delta por sí solo omite el límite y el orden de la lista de referencia. La base por sí sola no dice con precisión qué se entregará ahora. Ambos archivos son entradas compartidas del laboratorio.

### Elige el tipo de delta según su efecto en los consumidores

- **Requisito añadido.** Una descarga nueva que convive con JSON añade un requisito a la misma capacidad.
- **Requisito modificado.** Cambiar lo que devuelve `GET /favoritos` altera el contrato que un consumidor usa en la actualidad. Identifica la regla vigente, describe el nuevo comportamiento y aborda la compatibilidad.
- **Requisito eliminado.** Quitar la última interfaz que usa un cliente exige un plan de transición, identificar a los consumidores y demostrar que se puede retirar.

Aquí era importante **añadir**. Si el agente cambia `GET /favoritos` por `GET /favoritos.json`, el problema ya es de otro tipo. Una revisión guiada por el delta lo detecta antes de entrar en cuestiones de estilo de JavaScript.

### Qué revisamos en cada archivo

| Artefacto | Pregunta de revisión | Dónde muestra el detalle el Agregador |
| --- | --- | --- |
| [Propuesta](../examples/openspec/changes/export-favorites-csv/proposal.md) | ¿Está de acuerdo el equipo con el beneficio y el alcance? | Exportar la lista actual a una hoja de cálculo |
| [Diseño](../examples/openspec/changes/export-favorites-csv/design.md) | ¿El diseño aprovecha la arquitectura existente? | Consulta compartida, serialización en el límite HTTP y sin un esquema nuevo |
| [Delta](../examples/openspec/changes/export-favorites-csv/specs/favorites/spec.md) | ¿Puede un lector saber si se cumple? | Adjunto, selección de filas, encabezado y tratamiento de campos |
| [Tareas](../examples/openspec/changes/export-favorites-csv/tasks.md) | ¿Se pueden revisar por etapas la implementación y la verificación? | Contrato de salida, cambio de ruta y comprobaciones HTTP |

La propuesta registra motivos de producto. El diseño registra alternativas. La especificación recoge comportamientos verificables. Una tarea marcada indica que la revisión avanzó. La ejecución aporta la evidencia de esa marca. Mantener separados esos archivos evita que una decisión importante quede enterrada en el chat.

---

## Prepara el cambio en una copia de la aplicación

La [guía del módulo](../README.es.md) reúne la secuencia completa. Usa Node.js 22.20 o superior dentro de la rama 22, Python 3.10+ y Git. La aplicación carga SQLite nativo, así que elige la versión de Node antes de instalar las dependencias en la copia. Si eliges el flujo con agente, Claude Code requiere una sesión autenticada. El verificador HTTP y la solución de referencia funcionan sin esa sesión.

### Paso 1. Registra el estado inicial

Desde la raíz del repositorio, ejecuta el siguiente bloque.

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
npm test
```

El preparador copia el código, los manifiestos y las pruebas del Agregador a un directorio desechable. La base de datos del ejercicio se crea fuera del checkout original. Así quedan separados el historial de la serie, el árbol que vas a modificar y los datos que escribe el servidor.

### Paso 2. Instala la integración en el proyecto

El laboratorio usa **OpenSpec 2.2.0**. La opción de alcance instala la configuración en la copia actual.

```bash
export OPENSPEC_TELEMETRY=0
npx -y @fission-ai/openspec@2.2.0 init --tools claude --scope project .
cp -R "$repo/0006_openspec_claude_code/examples/openspec/." openspec/
npx -y @fission-ai/openspec@2.2.0 validate export-favorites-csv --strict
npx -y @fission-ai/openspec@2.2.0 status --change export-favorites-csv
```

![OpenSpec instalado en el proyecto y validando el cambio](../assets/02_artefatos_terminal.png)

> **Figura 2.** La terminal confirma la estructura del cambio. En este punto el servidor todavía no ha atendido ninguna descarga.

El comando `status` sigue la preparación de los artefactos. Abre la carpeta y comprueba qué leyó `validate`. La validación estructural puede pasar aunque falte la ruta, falle el serializador o el servidor esté apagado. Cada herramienta responde a una pregunta. Primero, ¿está el cambio descrito en un formato que entiende OpenSpec? Después, ¿lo entrega la aplicación?

### Paso 3. Pide una propuesta a partir de la especificación vigente

Para redactar una propuesta en vez de copiar el cambio preparado, repite los pasos en **otra copia**, instala la integración y conserva el archivo de la especificación vigente. Abre Claude Code en la raíz de esa copia y usa el comando de propuesta que muestra la instalación. El mensaje de referencia del bloque está en portugués.

```text
/openspec-propose export-favorites-csv

Use a rota de favoritos e a consulta de artigos como ponto de partida.
Acrescente um download HTTP UTF-8 com título, link e fonte.
Preserve o contrato JSON, o limite e a ordem da lista existente.
Inclua os casos de lista vazia, vírgulas, aspas e campos que parecem
fórmulas de planilha. Deixe o dashboard fora desta alteração.
```

Contrasta la respuesta con los archivos versionados del ejercicio. Si el plan añade un botón, una tarea programada o una tabla, pregunta qué requisito lo exige. Si promete «será compatible» sin mencionar `GET /favoritos`, pide que identifique al consumidor que conserva su interfaz. La comparación muestra qué decisiones tomó el agente sin preguntar.

Al terminar la revisión, `/openspec-apply-change export-favorites-csv` inicia la implementación en el flujo integrado. Los nombres de las invocaciones pueden variar según la instalación de la herramienta y el perfil. Usa la salida de la versión fijada y comprueba el estado antes de sustituir una invocación. [Documentación de la CLI](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md) · [Flujo OPSX](https://github.com/Fission-AI/OpenSpec/blob/main/docs/opsx.md).

---

## El parche mantiene la transformación en el límite HTTP

En la solución de referencia, la ruta obtiene los objetos mediante el mismo servicio. Los encabezados de descarga pertenecen a la respuesta CSV. El servicio que consulta los artículos sigue devolviendo objetos, que otros consumidores pueden usar con cualquier formato.

El [serializador](../examples/reference/favoritesCsv.js) empieza con una lista fija de columnas. Proyecta cada objeto en ese orden, de modo que un cambio en el orden de inserción de las propiedades de JavaScript no altere el contrato externo. Aplica las comillas en un solo sitio. Cada celda va entre comillas y las comillas internas se duplican. El resultado usa CRLF entre registros y conserva el encabezado cuando no hay favoritos.

Al revisar la [ruta de referencia](../examples/reference/favoritos.js), sigue los datos por cada paso.

1. `listarArtigos` selecciona los favoritos y aplica el límite actual.
2. La ruta de descarga fija los encabezados de tipo de contenido y de adjunto.
3. `serializeFavorites` convierte los objetos a CSV.
4. La ruta JSON original prepara su respuesta a partir de la misma consulta.

Revisa las dos salidas. El CSV puede ser correcto y el JSON quedar alterado si una función añade apóstrofos a los objetos originales. El tratamiento de fórmulas corresponde al valor exportado. La prueba de compatibilidad detecta este error al comparar el título que entrega la ruta JSON.

### Ejecuta la solución de referencia

Si implementaste el cambio con el agente, conserva tu parche y comienza en las variables de entorno del bloque siguiente. Para repetir tal cual la solución de referencia, ejecuta también los dos comandos de copia.

```bash
cp "$repo/0006_openspec_claude_code/examples/reference/favoritesCsv.js" src/services/
cp "$repo/0006_openspec_claude_code/examples/reference/favoritos.js" src/routes/
export HOST=127.0.0.1 PORT=19806 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
npm start
```

Los datos de demostración distinguen una exportación correctamente filtrada de otra que incluye todos los artículos. Hay un favorito con puntuación y un prefijo de fórmula, otros artículos sin marcar y un procedimiento para quitar y devolver la marca. La base es desechable, por lo que el verificador puede cambiar el estado para comprobar el caso vacío. Usa la base del ejercicio en este paso.

---

## Show-Me-The-Code por HTTP y en Git

En una segunda terminal, desde la raíz del repositorio, ejecuta los comandos siguientes.

```bash
curl -fsS -i http://127.0.0.1:19806/favoritos/export.csv
python3 0006_openspec_claude_code/examples/verify_export.py
```

![Respuesta de descarga de favoritos y salida del verificador](../assets/03_http_terminal.png)

> **Figura 3.** El cliente recibe un encabezado de adjunto y contenido CSV. El verificador lee la respuesta, compara el JSON y prueba la lista vacía con la base temporal.

Los encabezados por sí solos no bastan. El servidor puede devolver `200` con el nombre correcto y exportar todos los artículos. El [verificador](../examples/verify_export.py) usa el lector de CSV de la biblioteca estándar de Python. Compara las celdas después de decodificar las comillas, porque una coma puede formar parte del contenido. También compara el título de JSON para distinguir un cambio de representación de una alteración de los datos guardados.

Después, ejecuta `npm test` en la copia. Las pruebas protegen los comportamientos originales y complementan al verificador de este incremento. Marca en `tasks.md` solo los pasos comprobados y revisa el resultado en Git antes de archivar.

```bash
npx -y @fission-ai/openspec@2.2.0 archive export-favorites-csv
npx -y @fission-ai/openspec@2.2.0 validate favorites --strict
```

![OpenSpec incorpora el requisito nuevo y conserva el requisito de listado](../assets/04_arquivamento_terminal.png)

> **Figura 4.** Tras el archivado, la especificación de Favoritos incluye tanto la lista JSON como la descarga. El cambio archivado conserva los motivos y los pasos que llevaron a ese estado.

Abre `openspec/specs/favorites/spec.md` y comprueba los dos requisitos. Si la descripción difiere de lo que viste en la terminal, resuelve la discrepancia. El archivo hace que el próximo cambio parta de la descripción que el equipo acaba de verificar. Revisa el contrato antes de confiar en esa descripción.

---

## La aceptación debe proteger el comportamiento en uso

Cuando el cambio añade una representación, compara primero el CSV con el listado original de favoritos. Después aísla la regla de representación con un título que rompería un serializador ingenuo. Por último, comprueba por separado el comportamiento anterior. Así es más fácil encontrar una implementación que genera correctamente el archivo y altera por error la respuesta JSON.

| Comparación | Qué inspeccionar | Qué dejaría pasar un falso positivo |
| --- | --- | --- |
| Lista y CSV | Conjunto de favoritos y encabezado | Un CSV válido que incluye artículos sin marcar |
| Valor original y celda exportada | Lector de CSV y valor en memoria | Comillas duplicadas de forma incorrecta o texto perdido |
| CSV con datos y CSV vacío | Estructura de columnas y número de registros | Una ruta que devuelve `204` y deja la hoja sin encabezado |
| JSON original y valor en la hoja | Consulta a `/favoritos` | Un apóstrofo que permanece en el título mostrado |
| Especificación vigente y parche | Diff después del archivado | Una descripción ajena al comportamiento aceptado |

El verificador trabaja en una copia desechable. Primero lee CSV y JSON y compara sus campos. Después quita la marca de favorito, llama otra vez a la descarga y la restablece. El bloque `finally` restablece la marca aunque falle la comprobación del CSV vacío. Una base compartida con otros escritores necesitaría datos propios y mayor aislamiento. Aquí la copia desechable y los datos de prueba dejan claro qué estado puede modificar el ejercicio.

El límite figura en la especificación y en la llamada compartida al servicio. La primera ejecución HTTP usa un solo favorito para que la muestra sea fácil de leer. Para probar el límite, preparamos otra copia con 105 favoritos y un artículo más reciente sin marcar. Tanto el JSON como el CSV devolvieron 100 registros con el mismo orden de enlaces. El primero era el favorito más reciente y el último tenía el ID de muestra 6. El artículo sin marcar quedó fuera y el salto de línea del primer título permaneció dentro de su celda CSV.

![Comparación de los 100 registros y del salto de línea en el título](../assets/05_limite_e_ordem_terminal.png)

> **Figura 5.** El ejercicio de volumen compara la secuencia completa de enlaces. Una comprobación que solo contara filas dejaría pasar un orden distinto o filas de la colección equivocada.

El [ejercicio del límite y el orden](../examples/README.es.md#repite-la-comprobación-del-límite-y-el-orden) muestra la preparación y la comparación. Para comparar dos conjuntos, elige una clave estable. Un título puede repetirse y el formato puede cambiar la representación de un campo. El enlace identifica cada elemento. Leer el título por separado confirma que se conservó el salto de línea.

### Qué debería convertirse en un cambio posterior

La hoja puede necesitar más campos u otro orden. Un botón de exportación puede entrar en el panel como incremento con sus propios estados de éxito y error. Una exportación completa puede tener otro contrato y otro límite. Separar esas peticiones mantiene un motivo concreto para revisar el artefacto actual. También permite elegir la comprobación que mejor observa cada comportamiento. HTTP para el adjunto, navegador para la interacción y una prueba de volumen para una exportación mayor.

## Si el resultado difiere, localiza en qué capa falla

| Síntoma | Primera pregunta | Cómo aislarlo |
| --- | --- | --- |
| No aparece la invocación del agente | ¿Se abrió la sesión en el laboratorio inicializado? | Compara el directorio actual con aquel donde ejecutaste `init --scope project` |
| `validate` rechaza el cambio | ¿El delta identifica el requisito e incluye los escenarios esperados? | Abre el directorio del cambio y compáralo con el [ejemplo](../examples/openspec/changes/export-favorites-csv/specs/favorites/spec.md) |
| El CSV responde `404` y JSON funciona | ¿La copia que atiende las peticiones incluye la ruta nueva? | Comprueba el proceso, el puerto y `src/routes/favoritos.js` |
| El CSV no tiene filas cuando debería haber un favorito | ¿El servidor y el script de carga usan el mismo archivo SQLite? | Comprueba `DATABASE_PATH` y consulta `GET /favoritos` |
| El título llega partido en dos columnas | ¿Se leyó el campo como CSV o se dividió por comas? | Usa el verificador y comprueba el escape de comillas |
| El registro exportado se abre mal en una hoja de cálculo | ¿Cómo detecta el importador UTF-8 y el separador? | Importa de forma explícita como UTF-8 y compara el texto |
| Node no puede cargar SQLite | ¿Se instaló la dependencia con la misma versión de Node? | Comprueba `node --version` y ejecuta `npm ci` en la copia con la versión elegida |

El equipo puede detenerse después de reproducir el laboratorio o usar el mismo enfoque en un cambio real. Lo que conviene trasladar es la distinción entre la regla vigente, el cambio revisable y la evidencia de una ejecución. En el [artículo 0007](../../0007_skills_claude_code/article/ARTICLE.es.md) veremos cómo una Skill de proyecto guía al agente para descubrir la interfaz y citar sus fuentes antes de proponer un parche.

## Referencias técnicas

- [Operaciones y comandos de la CLI de OpenSpec](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md).
- [Métodos de respuesta de Express](https://expressjs.com/en/4x/api.html#res.attachment).
- [RFC 4180 y el formato CSV](https://www.rfc-editor.org/rfc/rfc4180).

[Figuras y guía del ejercicio](../assets/figuras.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
