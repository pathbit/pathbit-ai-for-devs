# La estrella cambió. ¿Tu agente comprobó que el favorito quedó guardado?

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/article/ARTICLE_LINKEDIN.en.md) · **Español**

![Playwright MCP sigue la búsqueda, el marcado de favoritos y la recarga en el Agregador](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0010_playwright_mcp_agregador/assets/00_capa.png)

Pídele a un agente que compruebe la función de favoritos y quizá te entregue un informe impecable. Abrió la pantalla, hizo clic en la estrella y tomó una captura. La imagen muestra la estrella marcada y explica qué se veía en ese momento. Ahora cierra la página, vuelve a abrirla y encuentra el artículo exacto que querías guardar. El clic por sí solo deja abierta esa parte de la historia.

En un artículo anterior sobre **Spec-Driven Development**, construimos un Agregador de Noticias con Express, SQLite y un panel web. El contrato de favoritos parece sencillo hasta que sigues el recorrido. El botón de la tarjeta desencadena una escritura HTTP que actualiza la columna `favorito` de la base, y el panel lee ese valor en una consulta posterior. Una prueba de una sola etapa da un diagnóstico parcial. Aquí repetimos el recorrido de quien usa el panel con **Claude Code y Playwright MCP** y comparamos lo que aparece en el navegador con lo que devuelve el servidor.

## La especificación necesita un antes y un después

Nuestro escenario le da a la implementación varias oportunidades concretas de fallar. Empezamos con tres artículos de demostración.

| Registro | Estado inicial | Para qué está en la prueba |
| --- | --- | --- |
| `MCP no Agregador` | Sin marcar | Es el artículo que vamos a buscar, marcar, volver a encontrar y quitar |
| `Roteamento no OpenCode` | Sin marcar | Permite detectar si la búsqueda o el filtro muestra artículos de más |
| `=Arquitetura, "em prática"` | Marcado | Tiene que seguir entre los favoritos cuando retiremos el artículo objetivo |

La tercera fila dice más que una captura cuidada. Si la base tuviera un solo favorito, un error que borrara todos los favoritos pasaría la prueba de eliminación. La pantalla quedaría vacía y la prueba concluiría que retiró el artículo correcto. Con un favorito de control guardado tenemos dos condiciones que comprobar juntas. El artículo objetivo desaparece y el de control permanece.

También necesitamos conocer la lista inicial. Si una ejecución previa ya marcó como favorito el artículo objetivo, la demostración comienza después de la escritura que debía verificar. Activar el filtro y ver dos artículos no demuestra que haya cambiado algo en esa sesión. El verificador empieza leyendo la API. Solo continúa si el artículo de control es el único favorito.

## ¿Qué componente hizo clic y cuál guardó el dato?

MCP conecta al cliente con el proceso que ofrece las herramientas. El cliente pide una instantánea o un clic. Playwright ejecuta la acción en el navegador. El navegador se comunica con Express por la red local. Express actualiza SQLite cuando recibe la operación. Cada parte devuelve su propia respuesta.

```text
Claude Code
   │ ferramenta MCP
Playwright MCP
   │ operação no navegador
Chrome isolado
   │ POST /artigos/<id>/favoritar
Express
   │ persiste alteração
SQLite
```

La herramienta puede informar que hizo clic aunque la escritura de la aplicación haya fallado. La estrella puede cambiar por un momento y la lista puede reaparecer vacía después de recargar. El guion escribe a través del navegador y comprueba el resultado en la API. Si la prueba marcara el artículo desde la terminal primero, ya habría cambiado el estado antes del paso que intenta verificar.

Para localizar un problema, empieza por la última conexión que haya respondido. Si `claude mcp get playwright` muestra una configuración pendiente, revisa el cliente y el servidor de herramientas. Si MCP está conectado y el navegador no llega a la dirección, comprueba el origen y el puerto HTTP. Si la página abre y la API devuelve favoritos, investiga la cuadrícula y el estado del filtro. Así cada síntoma te lleva a un lugar concreto. [MCP en Claude Code](https://code.claude.com/docs/en/mcp) · [Servidor oficial de Playwright MCP](https://github.com/microsoft/playwright-mcp).

## Un fallo de búsqueda puede venir de la propia aserción

La misma noticia puede aparecer en dos lugares del panel del Agregador. Arriba está el resumen de destacados. Abajo, la cuadrícula de tarjetas que responde a los filtros. La búsqueda actualiza la cuadrícula, de modo que “Roteamento no OpenCode” puede seguir en el resumen aunque su tarjeta ya haya desaparecido.

Una aserción que busca un título en toda la página mezcla dos regiones. A veces falla con el producto funcionando y pasa cuando el producto está roto. Para comprobar la búsqueda, limita la observación a `#articlesGrid` y compara los títulos de ese componente.

Elegir el botón tiene una dificultad parecida. Cada tarjeta tiene una estrella. “Haz clic en la primera estrella” depende del orden actual del HTML. El verificador del laboratorio identifica primero la tarjeta y después elige el botón que contiene.

```text
#articlesGrid .article-card:has(a[href="https://example.org/mcp"]) .btn-fav
```

La URL forma parte de los datos desechables e identifica la tarjeta. La prueba permanece en la página del Agregador. Si tu proyecto define un nombre accesible claro para la acción, busca el botón por rol y nombre dentro del componente. Si la aplicación vuelve a renderizar la cuadrícula, pide una instantánea nueva antes de reutilizar referencias de elementos. [Localizadores de Playwright](https://playwright.dev/docs/locators).

### Qué cambia al recargar la página

En esta versión, `apenasFavoritos` es una variable JavaScript inicializada en `false`. La recarga borra el filtro y el texto de búsqueda de la memoria de la página. El valor `favorito` que se guardó permanece en SQLite. Para comprobar el requisito, recargamos, observamos la cuadrícula sin filtrar, volvemos a activar el filtro y comparamos los dos artículos con una lectura nueva del servidor.

![Mapa del panel con la búsqueda, el resumen de destacados y la cuadrícula](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0010_playwright_mcp_agregador/assets/01_dashboard_favorites.png)

> El diagrama indica dónde observar las tarjetas. Para comprobar la persistencia en tu entorno, recarga la página y consulta la API de nuevo.

Esa distinción afecta a la especificación. Si el equipo también quiere conservar la **preferencia del filtro** tras recargar, debe definir dónde guardarla y durante cuánto tiempo, y añadir otro escenario. Este caso verifica que el artículo siga marcado como favorito. La preferencia de la interfaz vuelve a su estado inicial.

## Prepara el laboratorio con el código del artículo 0005

La serie incluye un script que copia el Agregador original, las pruebas y los manifiestos a un directorio temporal. La copia usa Node.js 22 e instala el módulo nativo de SQLite para ese entorno. El script de carga de datos agrega las tres noticias a la base del ejercicio sin consultar fuentes externas. Necesitarás Python 3.10+, npm y Google Chrome. Para usar el chat también necesitarás una sesión autenticada en Claude Code.

Desde la raíz del repositorio, inicia la aplicación en una terminal.

```bash
repo="$(pwd -P)"
lab="$(mktemp -d)"
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
npm ci
cp "$repo/0010_playwright_mcp_agregador/examples/.mcp.json" .mcp.json
export HOST=127.0.0.1 PORT=19810 DATABASE_PATH="$PWD/data/lab.sqlite"
node "$repo/tools/seed_aggregator_lab.mjs"
npm start
```

El archivo de integración usa `@playwright/mcp@0.0.86` a través de `stdio` y abre Chrome con un perfil aislado. Abre Claude Code en el directorio de la copia y verifica que el servidor esté aprobado. El perfil separado evita que las cuentas de tu navegador personal se mezclen con los datos del ejercicio. El guion se limita a la dirección del laboratorio local. Para adaptarlo a otro sistema, especifica qué cuentas, operaciones y datos están en el alcance antes del primer clic.

## Los cuatro puntos de verificación

**Búsqueda.** Escribe el título objetivo y revisa la cuadrícula después de que se actualice. El Agregador usa una espera de 300 ms después de la última entrada. Espera a ver el resultado y deja fuera de la aserción el resumen de destacados y las referencias antiguas de elementos.

**Escritura.** Marca la estrella en la tarjeta correcta. Observa “Adicionado aos favoritos” (añadido a favoritos) y consulta `GET /favoritos`. La lista tiene que contener el artículo objetivo y el de control. Así tienes un punto de diagnóstico antes de recargar.

**Persistencia.** Abre el panel de nuevo, activa “Apenas Favoritos” (solo favoritos) y busca las dos tarjetas. Compara la cuadrícula con una lectura nueva del servidor para distinguir un fallo de escritura de un fallo del filtro.

**Eliminación.** Con el filtro activo, quita solo el artículo objetivo. La cuadrícula vuelve a mostrar únicamente el de control. La API devuelve el mismo conjunto. El estado final coincide con el inicial, lo que permite comparar ejecuciones.

Pide a Claude Code un informe con el paso, la observación y la evidencia de cada transición. Si la primera diferencia aparece en la búsqueda, detente en ese punto y conserva la instantánea. Tratar un fallo temprano como si el recorrido hubiera funcionado hasta la eliminación dificulta identificar dónde se desvió.

![Favorito de control en la cuadrícula después de retirar el artículo objetivo](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0010_playwright_mcp_agregador/assets/06_remocao_preserva_controle.png)

> La figura muestra el estado esperado después de retirar el artículo objetivo. El filtro sigue activo y la cuadrícula contiene solo el de control. Haz también una consulta independiente a `GET /favoritos`.

## El mismo experimento sin una sesión con el modelo

Desde la raíz del repositorio de la serie, con la aplicación todavía en marcha, ejecuta el verificador.

```bash
python3 0010_playwright_mcp_agregador/examples/verify_dashboard.py
```

El script inicia el mismo servidor MCP, envía las operaciones de navegador en orden y verifica los datos que devuelve Express. Imprime una línea después de completar cada grupo de aserciones.

```text
Search narrowed the article grid.
Favoriting updated the UI and the server list.
Favorite persisted after a new page load.
Removal preserved the control favorite.
```

Compara el resultado del guion en el chat con el del verificador. Si el agente reporta que pasó y el script discrepa, revisa qué condiciones observó cada uno realmente. El verificador necesita el estado inicial de la base del laboratorio. Si te detienes después de marcar un favorito, prepara una copia nueva para repetir el escenario completo.

## Cómo interpretar un fallo del escenario

Si MCP abre la URL y la cuadrícula sigue vacía, revisa la terminal de la aplicación y consulta `/artigos`. El servidor puede estar usando otra base. Una petición fallida también puede dejar el filtro con una lista vacía aunque se cargue el HTML del panel. Empieza por el contrato que puedes comprobar directamente.

Si la estrella cambia y `GET /favoritos` sigue devolviendo solo el artículo de control, espera a que termine la escritura y revisa la respuesta HTTP de la acción. Una animación local puede ejecutarse antes de que el backend confirme el cambio. Si la API devuelve ambos favoritos después de recargar y el filtro oculta uno de ellos, revisa la búsqueda, la URL consultada y el alcance de la instantánea. Así puedes acotar el diagnóstico a la lectura o al renderizado de la pantalla.

Si el artículo de control desaparece junto con el objetivo, comprueba qué elemento se seleccionó y cuál es el contenido del nuevo conjunto. Contar elementos aporta menos información. Dos listas con un elemento pueden contener artículos distintos. Por eso el verificador compara los títulos y también observa la estrella.

### Dónde encaja en un proyecto real

Usa MCP para explorar comportamientos nuevos, reproducir errores reportados e identificar qué elementos muestran cada transición. Cuando el equipo esté de acuerdo sobre la evidencia, incorpora los puntos críticos a una batería con aserciones, datos fijos y un entorno independiente para cada ejecución. Si dos pruebas modifican en paralelo la misma lista de favoritos, hasta una aserción correcta puede acabar observando una base con un estado inconsistente.

Empieza con una sola acción de tu producto que guarde datos. Describe qué debe aparecer antes, justo después y al volver a cargar la página. Añade un elemento de control que deba permanecer igual. Seguir la estrella hasta el estado que se lee al día siguiente te permite comprobar el contrato completo.

[Lee el artículo completo y abre el laboratorio de Pathbit en GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0010_playwright_mcp_agregador/README.es.md)

#Playwright #MCP #ClaudeCode #SpecDrivenDevelopment #IngenieríaDeSoftware #Pathbit
