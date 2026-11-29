# Playwright MCP y la prueba que tu agente necesita ver para creer

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

![Portada del artículo sobre Playwright MCP en el Agregador](../assets/00_capa.png)

En el [artículo 0005](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/article/ARTICLE.es.md), construimos el Agregador de Noticias a partir de seis especificaciones. Una de ellas describe una operación fácil de explicar. Guarda una noticia, abre mañana la lista de favoritos y encuentra la noticia ahí. En el código, eso pasa por una estrella en el HTML, un evento de JavaScript, una petición HTTP, un cambio en SQLite y otra lectura al volver a abrir la pantalla. ¿Qué parte comprobó tu agente cuando dijo que Favoritos funciona?

Imagina un cambio que actualiza la estrella en el instante del clic. La captura se ve bien. En la sesión siguiente, la estrella vuelve a su estado anterior. Quizá el servidor rechazó la escritura. Quizá el botón solo cambió el estado de la página. Quizá la escritura funcionó y la consulta siguiente usó el filtro incorrecto. Quien mira solo una captura ve la misma estrella para tres problemas diferentes. Revisar únicamente la respuesta de la API puede pasar por alto una noticia que se guardó y nunca volvió a aparecer en la pantalla.

Vamos a preparar una verificación que distinga esos casos. Claude Code se comunica con un servidor **Playwright MCP**. El navegador abre el **panel original del Agregador**, con Express y una base SQLite desechable. El guion usa tres noticias conocidas. Carga la página, busca, escribe, recarga y retira un favorito. En los pasos correspondientes compara lo que ve la persona con la respuesta de la API. Al final tendrás un guion para el agente, un verificador ejecutable y el razonamiento para adaptar ambos a tu proyecto.

![Mapa del panel del Agregador con el buscador, el resumen de destacados y la cuadrícula de artículos](../assets/01_dashboard_favorites.png)

> Ubica en el mapa el campo de búsqueda, el resumen de destacados y la cuadrícula. La prueba distingue esas regiones antes de comprobar el resultado del filtro.

## Empieza con una afirmación que se pueda refutar

“Abre la pantalla y comprueba que funcionan los favoritos” deja sin definir qué debería seguir siendo cierto al cerrar la página. También permite que el agente compruebe el caso más fácil. Si la base ya contiene un favorito, puede activar el filtro, ver una tarjeta y responder que consiguió marcarla. Empieza por el estado inicial y escribe qué debe cambiar con cada acción.

| Paso | Estado de la interfaz que necesitamos observar | Estado esperado en el servidor |
| --- | --- | --- |
| Cargar los datos de demostración | La cuadrícula muestra los tres artículos de ejemplo | La lista de favoritos contiene solo el artículo de control |
| Buscar `MCP no Agregador` | El artículo objetivo sigue en la cuadrícula y los otros dos desaparecen | La búsqueda lee los artículos y deja intacta la lista de favoritos |
| Agregar el favorito | Cambia la estrella del artículo objetivo y aparece “Adicionado aos favoritos” (añadido a favoritos) | La lista contiene el artículo objetivo y el de control |
| Filtrar después de recargar | La búsqueda y el filtro se restablecen. Al activar Favoritos aparecen el artículo objetivo y el de control | Una consulta nueva devuelve la misma lista |
| Quitar el artículo objetivo con el filtro activo | Desaparece la tarjeta del artículo objetivo y queda la de control | La lista vuelve a contener solo el artículo de control |

El artículo de control tiene una función concreta. Un fallo podría borrar todos los favoritos cuando la persona quita uno solo. Una prueba que empezara con una lista vacía y un único artículo dejaría pasar ese fallo. Un artículo que nunca se marca como favorito también permite detectar un filtro que muestra todo. Cada fila de la base de demostración comprueba una condición distinta.

Compara dos posibles informes del agente. “Favoritos funciona” puede encajar en casi cualquier situación. “Después de recargar, volví a activar el filtro, vi MCP no Agregador y el artículo de control en la cuadrícula y leí los mismos títulos en `GET /favoritos`” aporta observaciones que puedes repetir.

## Qué ocurre entre la petición y SQLite

El Model Context Protocol ofrece al cliente una forma de descubrir herramientas y pedir a un servidor que las ejecute. Aquí, Claude Code envía la petición MCP y el paquete de Microsoft usa Playwright para realizar la operación. El navegador accede al servidor HTTP como lo haría cualquier navegador. Cada conversación puede fallar por separado y producir evidencia distinta.

![Recorrido del verificador al navegador y las dos lecturas de los favoritos](../assets/07_fluxo_mcp.png)

> **Figura 1.** El clic va del verificador al navegador a través de MCP. Una consulta separada a la API ayuda a comprobar que el cambio quedó guardado. La captura de la cuadrícula y la lectura de `/favoritos` responden preguntas distintas.

¿Por qué separar los transportes? “Servidor conectado” indica que el cliente logró comunicarse con el proceso de Playwright. Express aún puede estar detenido. “Página abierta” indica que el navegador llegó a la dirección. Las tarjetas aún pueden estar cargando o haber recibido una respuesta de error. Registra por separado las observaciones de infraestructura y de comportamiento.

| Conexión | Qué la controla | Primera señal para el diagnóstico |
| --- | --- | --- |
| Cliente y servidor MCP | Configuración del proyecto, `npx` y aprobación en Claude Code | Estado que muestra `claude mcp get playwright` |
| Servidor MCP y navegador | Playwright, el binario de Chrome y el contexto aislado | Si logra abrir la página y devolver una instantánea |
| Navegador y aplicación | Puerto, origen, HTTP y JavaScript de la página | Encabezado del panel, petición o error de conexión |
| API y estado persistente | Ruta de artículos, servicio y base SQLite | `GET /favoritos` antes y después de cada escritura |

Puedes ejecutar el artículo de dos maneras. En la sesión interactiva, entrega el guion a Claude Code, revisa la herramienta que quiere usar y pide un informe por paso. El [verificador en Python](../examples/verify_dashboard.py) usa el mismo paquete MCP y los mismos datos de ejemplo con comprobaciones definidas en el código. Envía `initialize`, confirma que terminó la inicialización y llama a `tools/call` para cada acción. Puedes repetir la verificación del panel cuando solo quieras aislar un fallo de la integración con el navegador. [Servidor oficial de Playwright MCP](https://github.com/microsoft/playwright-mcp) · [MCP en Claude Code](https://code.claude.com/docs/en/mcp).

### Qué demuestra que una llamada MCP haya funcionado

El verificador distingue tres resultados. El primero es un error de la petición JSON-RPC, como un método inválido, que llega en el campo `error`. El segundo es un fallo de la herramienta, que puede aparecer como `isError` en el resultado aunque el intercambio del protocolo funcione. El tercero es una operación de Playwright que termina correctamente y devuelve una página en un estado inesperado. En ese caso, la aserción del escenario señala el error. Un cliente que solo comprueba que exista `result` pasa por alto los dos últimos casos.

Al iniciar por `stdio`, el verificador envía `initialize` y la notificación `notifications/initialized`. A continuación, cada petición `tools/call` indica la acción y sus argumentos, como `browser_snapshot` con alcance en `#articlesGrid`. La notificación no espera respuesta. El cliente usa el identificador de la petición para esperar el resultado correspondiente. Si algo falla, revisa la inicialización, la ejecución de la herramienta y el contrato de la interfaz.

Esta configuración se ajusta a la versión del servidor que usa el ejercicio. Si actualizas el paquete, revisa los nombres de las herramientas y sus argumentos antes de interpretar un fallo como una regresión del Agregador. Un cliente MCP puede consultar `tools/list` para saber qué herramientas anuncia el servidor. Para saber qué devolvió la aplicación, captura la cuadrícula o consulta la ruta del ejercicio. Las observaciones vienen de lados distintos del navegador.

## Lee el código del producto antes de elegir la aserción

La interfaz tiene una cuadrícula en `#articlesGrid` y un resumen de destacados encima. Ambos pueden mostrar el mismo título. La búsqueda modifica la cuadrícula y mantiene los destacados del resumen. Una aserción que busca en toda la página puede encontrar un enlace del resumen y pasar aunque la tarjeta haya desaparecido. También ocurre al revés. Si la aserción espera que el título desaparezca de toda la página, falla cuando el resumen todavía lo muestra aunque la búsqueda sea correcta.

En el [HTML del Agregador](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/src/public/index.html), `carregarArtigos()` crea una URL con `limit=60` y agrega `categoria`, `busca` y `favoritos=true` según el estado de la interfaz. El resumen usa otra ruta. Ese contrato determina qué debe comprobar la prueba.

| Elemento o ruta | Qué representa | Cómo usarlo en el guion |
| --- | --- | --- |
| `#searchInput` | Texto que la persona escribe para filtrar | Usa el campo del navegador y espera a que se actualice la cuadrícula |
| `#articlesGrid` | Resultados de la consulta actual con filtros | Comprueba aquí la presencia y la ausencia de títulos |
| `#digestList` | Destacados calculados por separado | Puede mostrar un título que salió de la cuadrícula |
| `#btnToggleFavoritos` | Preferencia temporal de la página | Actívala de nuevo después de recargar |
| `GET /favoritos` | Lectura de los artículos marcados en la base | Compara el conjunto de títulos después de cada escritura |

El tiempo de espera importa. El buscador espera **300 ms** desde la última pulsación antes de aplicar el filtro. Ese retraso está en el código de la aplicación. La prueba puede esperar la condición que le interesa, como la salida del artículo de control de la cuadrícula. Una pausa fija hace más lenta la automatización en un equipo rápido y todavía puede leer el estado anterior en uno lento.

La escritura también tiene varios pasos. `toggleFavorito` envía un `POST` o un `DELETE`, vuelve a cargar la cuadrícula, actualiza los datos del resumen y muestra un aviso. La [ruta de artículos](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/src/routes/artigos.js) llama a `setFavorito` y la [ruta de favoritos](../../0005_sdd_do_vibe_coding_a_engenharia_deterministica/src/routes/favoritos.js) lee los artículos marcados. La prueba recorre ese camino. Enviar primero el `POST` desde Python cambiaría el estado antes del clic que se intenta verificar.

## Elige la herramienta que pueda responder tu pregunta

Si quieres saber por qué una tarjeta aparece sin título, MCP permite inspeccionar la estructura de la página y explorar el error sin escribir de entrada toda una batería de pruebas. Si el equipo ya conoce el contrato y ejecuta la misma verificación en cada PR, una prueba directa de Playwright suele ofrecer mensajes de error más controlados y un costo predecible. Una prueba HTTP de la ruta es más sencilla si la duda se limita a SQLite o al contrato JSON.

| Pregunta | Herramienta que suele responder más rápido | Qué puede dejar escapar |
| --- | --- | --- |
| ¿El servicio modificó la fila correcta? | Una prueba HTTP del contrato de respuesta | El renderizado y la interacción con la interfaz |
| ¿Salió de la cuadrícula la tarjeta correcta? | Una aserción del estado en el navegador | La causa del fallo sin consultar las peticiones o la API |
| ¿Cómo reproduzco un fallo que aún no conozco? | Una sesión con Playwright MCP e investigación guiada | La repetibilidad si los recorridos exploratorios toman caminos distintos |
| ¿Podemos verificar la entrega todos los días? | Código y datos de prueba fijos, con aserciones e informes | Comportamientos que aparecen fuera de los estados simplificados |

El verificador del artículo se sitúa entre las dos últimas opciones. Usa la integración real con Playwright MCP con una secuencia y criterios fijos. Así sirve para enseñar el protocolo y comprobar la demostración. En un repositorio con decenas de escenarios, considera un ejecutor de pruebas que gestione en un lugar común los procesos, el aislamiento, las trazas y la ejecución en paralelo. [Aserciones de Playwright](https://playwright.dev/docs/test-assertions).

## Prepara una copia que puedas desechar y volver a crear

El [script de preparación](../../tools/prepare_aggregator_lab.py) copia el código fuente, las pruebas y los manifiestos del Agregador a otro directorio. La demostración usa Node.js 22 porque la aplicación depende de un módulo nativo de SQLite. Usa el mismo entorno de ejecución para instalar las dependencias e iniciar el proceso. El verificador requiere Python 3.10 o posterior, npm y Google Chrome. La opción interactiva también requiere Claude Code instalado y autenticado.

Usa un intérprete de comandos compatible con Bash desde la raíz del repositorio. Esta terminal ejecuta la aplicación.

```bash
repo="$(pwd -P)"
lab="$(mktemp -d)"
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci

cp "$repo/0010_playwright_mcp_agregador/examples/.mcp.json" .mcp.json
export HOST=127.0.0.1 PORT=19810 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
printf 'Pasta do laboratório: %s\n' "$PWD"
npm start
```

Anota el directorio que imprime el script. Abre una segunda terminal en la raíz del repositorio para ejecutar el verificador o en el directorio de la aplicación para abrir Claude Code. Si usas otro puerto, actualiza la URL del navegador, las peticiones HTTP y el argumento `--url` del verificador. Una respuesta válida de otro Agregador en el mismo equipo puede llevar la prueba al servidor equivocado.

La carga de datos solo funciona en una copia creada por el script de preparación. Escribe en `data/lab.sqlite` dentro de ese directorio. La base contiene estos artículos.

- **MCP no Agregador** empieza sin la estrella marcada y es el artículo objetivo del guion.
- **Roteamento no OpenCode** empieza fuera de Favoritos y permite distinguir la búsqueda de la lista completa.
- **=Arquitetura, "em prática"** empieza con la estrella marcada y debe seguir así después de retirar el artículo objetivo.

El script escribe esos registros directamente, con enlaces de ejemplo. La automatización verifica las tarjetas sin abrir los enlaces. La copia incluye los mismos botones de importación y generación de resúmenes. El guion de Favoritos deja esos controles intactos. Indica al agente la ruta exacta del laboratorio para que la sesión use los datos de demostración.

Antes de pedir a cualquier cliente que haga clic, lee la lista inicial desde otra terminal.

```bash
curl -fsS http://127.0.0.1:19810/favoritos |
  python3 -c 'import json, sys; print([item["titulo"] for item in json.load(sys.stdin)])'
```

El conjunto debe contener solo el favorito de control. Si el artículo objetivo ya está en la lista, la primera transición no se puede comprobar. Puede ocurrir cuando una ejecución se interrumpe después de la escritura y antes de la eliminación. Usa una copia nueva para repetir el caso en las mismas condiciones. El verificador detecta ese estado antes de interactuar con la interfaz.

## Registra el servidor MCP en el directorio de la aplicación

Copia [.mcp.json](../examples/.mcp.json) a la raíz de la copia. El verificador usa esa misma configuración. La versión fija del paquete mantiene los nombres y los argumentos de las herramientas tal como aparecen en este artículo.

```json
{
  "mcpServers": {
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@0.0.86", "--browser", "chrome", "--isolated", "--headless"]
    }
  }
}
```

`stdio` indica que el cliente inicia el servidor e intercambia mensajes usando la entrada y la salida del proceso. `--browser chrome` selecciona la instalación de Chrome del equipo. `--isolated` usa un perfil separado para el ejercicio. `--headless` ejecuta el navegador sin ventana y sigue cargando páginas completas. Puedes seguir el recorrido con instantáneas o pedir una captura del paso que observas. La configuración del proyecto permanece en el proyecto. Al abrir la sesión, el cliente puede pedir que confíes en el espacio de trabajo y apruebes el servidor. Revisa los argumentos que muestra antes de aprobar. [Configuración de proyecto en Claude Code](https://code.claude.com/docs/en/mcp).

Una vez iniciada la aplicación, abre otra terminal en el directorio del laboratorio y ejecuta estos comandos.

```bash
claude mcp get playwright
claude
```

Si el primer comando indica que la aprobación está pendiente, aprueba el servidor en la sesión interactiva. Consultar la configuración y aprobar el servidor son pasos distintos. Confirma que abriste Claude Code desde la copia. Ahí están juntos el archivo de configuración del proyecto y el código del ejercicio.

El perfil aislado mantiene las cookies y el estado de tu navegador personal fuera del ejercicio. El navegador todavía puede acceder a otras direcciones. Mantén el proceso en el entorno de laboratorio y usa la URL del Agregador en las instrucciones. Para una aplicación con autenticación, prepara datos y cuentas de prueba. Usar tu cuenta real cambia el alcance de la sesión aunque el código de la prueba sea el mismo.

## De la instantánea al clic en la tarjeta correcta

Una instantánea de accesibilidad representa los controles, encabezados, enlaces y texto que expone el navegador. Le da al modelo una representación más pequeña que todo el HTML. También difiere de una imagen. Dos botones pueden verse idénticos. La instantánea ayuda a comprobar si tienen nombres distintos, y el texto visible no siempre se convierte en el nombre accesible que esperabas.

En el Agregador, el atributo de título del botón es `Favoritar` o `Remover dos favoritos`, según su estado. El contenido visible es una estrella. La instantánea puede mostrar ese símbolo como texto del botón. En una cuadrícula de tres tarjetas, “haz clic en la primera estrella” es frágil. El orden puede cambiar, el filtro puede sustituir las tarjetas y la primera estrella puede ser la del artículo de control.

El verificador identifica la tarjeta antes de localizar su botón.

```text
#articlesGrid .article-card:has(a[href="https://example.org/mcp"]) .btn-fav
```

La primera parte limita la búsqueda a la cuadrícula. La parte central identifica la tarjeta por el enlace fijo de la noticia de ejemplo. La última parte selecciona el control dentro de esa tarjeta. La prueba permanece en el panel. En tu producto, considera un nombre accesible que incluya el título del artículo o un identificador estable del componente. Si ya existe un contrato para localizar el elemento, úsalo para que la prueba resista cambios de estilos o del orden entre elementos hermanos. [Localizadores de Playwright](https://playwright.dev/docs/locators).

El filtro vuelve a renderizar `#articlesGrid`. El navegador puede haber eliminado el botón de la instantánea anterior y creado uno nuevo. Si la referencia caduca, toma otra instantánea y vuelve a buscar la tarjeta. Reutilizar la misma referencia en todos los pasos depende de que la implementación de la página siga igual. La identidad del artículo pertenece al escenario. El número de referencia pertenece a una observación concreta.

![Cuadrícula esperada después de buscar el título MCP no Agregador](../assets/02_busca_grade.png)

> **Figura 2.** La búsqueda encuentra el artículo objetivo en la cuadrícula. El resumen superior tiene un alcance distinto y puede seguir mostrando las otras noticias.

## El guion que recibe el agente

Primero verifica que tienes la aplicación correcta. Después registra la evidencia en orden. El [guion](../examples/scenario.es.md) separa esas tareas y se puede pegar en Claude Code después de aprobar la integración. A continuación aparece la instrucción original en portugués de Brasil. Le da al agente el mismo alcance de observación que al verificador.

```text
Use o Playwright MCP para verificar o Agregador em http://127.0.0.1:19810/.
Trabalhe apenas na página local e nos artigos de demonstração.

1. Confirme o título e localize a grade de cartões, separada do digest.
2. Na busca, digite MCP no Agregador. Espere o estado da grade e registre
   o título encontrado e o título de controle que saiu da grade.
3. Favorite o cartão certo. Registre o aviso que o navegador mostrou.
4. Ligue Apenas Favoritos. Recarregue a página, ligue o filtro novamente
   e registre os dois favoritos presentes na grade.
5. Remova somente MCP no Agregador enquanto o filtro está ativo.
   Confirme que o cartão alvo saiu e o favorito de controle ficou.
6. Entregue uma tabela com passo, observação e evidência. Se houver falha,
   registre o estado e pare para diagnóstico.

Deixe o código e as fontes externas fora da execução.
```

Conviene distinguir entre dos informes durante la revisión. “Hice clic en el botón y tomé una instantánea” describe una acción. “La instantánea nueva muestra el artículo objetivo y el de control en la cuadrícula, y el tercero no está dentro de ella” describe un resultado. Si el modelo informa solo de la acción, pide la observación y la región que la respalda.

![Tarjeta del artículo objetivo marcada como favorita mientras sigue activa la búsqueda](../assets/03_favorito_adicionado.png)

> **Figura 3.** Con el texto de búsqueda aún presente, el filtro muestra solo el artículo objetivo marcado. La API devuelve dos favoritos porque el artículo de control sigue guardado aunque quede fuera de la búsqueda.

### Qué cambia en Favoritos al recargar

Durante la sesión, el navegador conserva la preferencia temporal en el JavaScript de la página. La variable `apenasFavoritos` empieza en `false`. La recarga desactiva el filtro. La fila de SQLite sigue marcada. Por eso, después de recargar hay dos observaciones que hacer. Primero comprueba que vuelve la cuadrícula completa. Luego activa otra vez el filtro y confirma el conjunto de favoritos con una consulta nueva.

| Evento | Texto de búsqueda | Filtro de favoritos | Filas de favoritos guardadas |
| --- | --- | --- | --- |
| Justo después de marcar | Artículo objetivo | Desactivado hasta el clic del guion | Artículo objetivo y de control |
| Después de activar el filtro sin borrar la búsqueda | Artículo objetivo | Activado | Artículo objetivo y de control, con solo el objetivo visible en la cuadrícula |
| Después de recargar | Vacío | Desactivado | Artículo objetivo y de control |
| Después de activar de nuevo el filtro | Vacío | Activado | Artículo objetivo y de control, ambos visibles |
| Después de quitar el artículo objetivo | Vacío | Activado | Artículo de control |

![Cuadrícula completa tras recargar, con la búsqueda vacía y el filtro desactivado](../assets/04_pagina_recarregada.png)

> **Figura 4.** La recarga restaura la cuadrícula completa. Los iconos de favoritos reflejan los datos guardados, y el buscador y el filtro vuelven a su estado inicial.

![Cuadrícula con el artículo objetivo y el de control tras recargar y activar de nuevo el filtro](../assets/05_apos_recarregar.png)

> **Figura 5.** Con “Apenas Favoritos” (solo favoritos) activado otra vez, aparecen ambos artículos marcados. “Roteamento no OpenCode” puede seguir en el resumen de destacados.

![Cuadrícula después de quitar el artículo objetivo y conservar el favorito de control](../assets/06_remocao_preserva_controle.png)

> **Figura 6.** Quitar el artículo objetivo devuelve la cuadrícula filtrada al conjunto inicial. El título de control con comillas y una coma sigue visible. La API vuelve a listar solo ese artículo.

Esta distinción también afecta a la especificación. Si el producto debe preservar la preferencia del filtro en la URL o en el almacenamiento del navegador, escribe un requisito aparte. El guion describe el funcionamiento de esta versión del Agregador. Dar por supuesta la persistencia de esa preferencia a partir de la prueba mezclaría dos comportamientos.

## Show-Me-The-Code

### Opción 1 con una sesión interactiva

1. Inicia el Agregador desechable según la [guía del módulo](../README.es.md) y comprueba la lista inicial con `curl`.
2. Abre Claude Code desde la copia y aprueba el servidor Playwright MCP del proyecto después de revisar el comando.
3. Pega el guion. Pide al modelo que conserve la última instantánea de la cuadrícula en cada cambio observado y que identifique los títulos de control.
4. Lee `GET /favoritos` después de marcar el artículo como favorito y después de quitarlo. El diagnóstico de cada paso termina cuando la interfaz y la API coinciden para esa etapa.

Si intentas reproducir un fallo, detente ante la primera diferencia entre el estado esperado y el observado. La pantalla en ese momento aporta evidencia. Hacer clic varias veces puede corregir temporalmente el comportamiento y borrar la secuencia que explicaba el error.

### Opción 2 con el mismo servidor MCP y aserciones fijas

Con la aplicación en marcha desde la copia, ejecuta este comando en la raíz del repositorio.

```bash
python3 0010_playwright_mcp_agregador/examples/verify_dashboard.py
```

La secuencia imprime estas líneas.

```text
Search narrowed the article grid.
Favoriting updated the UI and the server list.
Favorite persisted after a new page load.
Removal preserved the control favorite.
```

Los mensajes del verificador están en inglés. La aplicación usa portugués de Brasil. El script imprime cada uno de los cuatro puntos de control independientes después de que pasen sus aserciones. La segunda línea, por ejemplo, depende del aviso del navegador y del conjunto devuelto por HTTP. La tercera exige abrir de nuevo la página. El mismo conjunto en la memoria de la primera pestaña no aporta evidencia suficiente.

Este fragmento implementa la espera de la cuadrícula. Comprueba los títulos dentro de ella, de modo que un recuento o la ausencia de un título en cualquier parte de la página no bastan.

```python
def wait_for_grid(mcp, *, present, absent=()):
    deadline = monotonic() + 10
    while monotonic() < deadline:
        snapshot = mcp.tool("browser_snapshot", target=GRID)
        if all(title in snapshot for title in present) and all(title not in snapshot for title in absent):
            return
        sleep(0.1)
    raise AssertionError(snapshot)
```

El verificador consulta el estado cada 100 ms. Ese intervalo es la frecuencia de lectura. El plazo limita los intentos de obtener una instantánea. Si la llamada al servidor MCP se bloquea, el transporte necesita su propio límite. En CI, combina el plazo de la aserción con un tiempo máximo para el proceso o el job. Así la ejecución también puede terminar ante un fallo de infraestructura.

La aserción HTTP inicial espera exactamente un favorito de control. La última espera el mismo resultado. Puedes repetir la prueba después de una ejecución completa y exitosa. Si se detiene entre la adición y la eliminación del favorito, crea una base nueva. El script de carga conserva el estado de los registros existentes, de modo que ejecutarlo sobre el mismo archivo no revierte una ejecución interrumpida.

### Rompe a propósito la precondición

Una verificación útil falla si cambia el estado inicial. En la aplicación de la copia, marca primero “MCP no Agregador” como favorito. Ahora ejecuta el verificador completo. Debe detenerse en la lectura inicial de `GET /favoritos` porque encontró dos favoritos donde esperaba uno. Después quita el artículo desde la interfaz o prepara una copia nueva.

El ejercicio evita que una base reutilizada produzca un éxito falso. También explica por qué hay un artículo de control y por qué el verificador usa explícitamente la interfaz de loopback por defecto. El comando acepta `--url http://127.0.0.1:PORTA` para otra instancia desechable de tu equipo. Apunta el verificador a un laboratorio porque el guion modifica la lista de favoritos.

## Localiza el fallo en la capa que todavía responde

Un escenario reproducible es especialmente valioso cuando falla. Sin un estado inicial conocido, cualquier fallo puede parecer un problema de red. Con una base y un guion estables, investiga la capa más cercana a lo que observaste.

| Síntoma | Comprobación inmediata | Qué permite distinguir |
| --- | --- | --- |
| MCP no aparece en la sesión | Revisa el directorio actual, ejecuta `claude mcp get playwright` y comprueba la aprobación | Configuración de la integración o página no disponible |
| El navegador informa de un error de conexión | Ejecuta `curl -i http://127.0.0.1:19810/` fuera de la sesión | Servidor detenido, puerto distinto u origen incorrecto |
| La página abre, pero la cuadrícula nunca muestra los tres títulos | Lee `/artigos` y compara la ruta SQLite usada al cargar y al servir los datos | Base vacía, filtro activo o fallo de lectura |
| La búsqueda parece fallar porque el título de control sigue arriba | Compara el resumen de destacados con `#articlesGrid` | Aserción en la región equivocada o filtro incorrecto |
| La estrella del artículo objetivo cambia, pero desaparece tras recargar | Compara `GET /favoritos` con la cuadrícula después de volver a activar el filtro | Fallo de escritura o de la interfaz |
| Desaparecen tanto el artículo retirado como el de control | Compara los identificadores de la petición de eliminación y la lista completa que devuelve el servidor | Una operación demasiado amplia o un problema del filtro |
| El verificador se detiene en la primera lectura de favoritos | Prepara una base de demostración nueva | Si una ejecución anterior cambió el estado inicial |

Si HTTP devuelve un error y la tarjeta cambia de todos modos, investiga el manejo de la respuesta antes de ajustar la espera. Si HTTP indica éxito y la siguiente lectura devuelve la fila correcta, revisa el JavaScript y el filtro. Usa un mensaje que describa el estado observado para decidir qué probar ahora. “La prueba falló, inténtalo otra vez” solo da otra oportunidad de pasar por alto el defecto.

## Convierte lo que descubriste en una verificación que el equipo pueda repetir

Un guion exploratorio puede decidir qué botón buscar y qué estado merece una captura. Esa flexibilidad ayuda mientras entiendes el defecto. Cuando el equipo acuerde los criterios, lleva al código los puntos que comprueban el contrato. En Playwright Test, por ejemplo, `expect(locator).toBeVisible()` repite la lectura hasta observar el estado esperado o alcanzar el plazo de la prueba. Puedes usar el mismo mecanismo para verificar la ausencia en la cuadrícula. Trabaja con los localizadores del producto y registra el estado relevante antes del clic.

Al llevar esta prueba a integración continua, conserva la arquitectura del laboratorio.

1. Inicia la versión exacta del Agregador que vas a evaluar.
2. Usa una base y un puerto por ejecución. Elige un nombre que identifique el proceso que respondió.
3. Comprueba que la aplicación está lista antes de abrir el navegador. Obtener una respuesta en la raíz y encontrar los títulos esperados en la base son comprobaciones distintas.
4. Asocia la traza al escenario que falló si el ejecutor la recopila. Conserva los datos de prueba y transfiere solo los artefactos necesarios para el diagnóstico.
5. Cierra el navegador y el proceso de la aplicación después de ejecutar los casos. Las pruebas en paralelo necesitan listas de favoritos propias para observar estados independientes.

El contrato cubre la búsqueda, el marcado, la recarga, la eliminación y la conservación del favorito de control. Varias cuentas, acciones concurrentes, otros navegadores y la accesibilidad del control requieren casos propios. Por ejemplo, una prueba con dos usuarios debe demostrar que sus datos se mantienen separados y usar la autenticación de prueba de la aplicación. Tomar la misma captura dos veces no demuestra esa separación.

## Dónde encaja en la serie de Pathbit

En [0006](../../0006_openspec_claude_code/article/ARTICLE.es.md), una change de OpenSpec registra la decisión y los criterios. En [0007](../../0007_skills_claude_code/article/ARTICLE.es.md), una Skill lleva al agente a los archivos y preguntas adecuados. En [0008](../../0008_claude_code_worktrees/article/ARTICLE.es.md), el código de dos tareas puede reunirse en un árbol integrado mientras sus ejecuciones siguen separadas. El [0009](../../0009_opencode_9router_ollama/article/ARTICLE.es.md) ayuda a saber qué modelo respondió en la sesión. Aquí la secuencia llega a la persona que usa el producto. La evidencia viene del comportamiento que la aplicación realmente mostró.

Cuando alguien diga que Favoritos está terminado, pide la secuencia que lo demuestra. Una tarjeta de control, una consulta nueva y un estado final conocido permiten a otra persona revisar la ejecución sin abrir la terminal del primer agente. Así la prueba se puede usar en todo el equipo.

## Referencias

- [Playwright MCP y las opciones del servidor oficial](https://github.com/microsoft/playwright-mcp)
- [Configuración de servidores MCP en Claude Code](https://code.claude.com/docs/en/mcp)
- [Localizadores y alcance en Playwright](https://playwright.dev/docs/locators)
- [Aserciones de Playwright y reintentos automáticos](https://playwright.dev/docs/test-assertions)
- [Guion, configuración y verificador del laboratorio](../examples/README.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
