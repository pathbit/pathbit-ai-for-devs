# OpenCode respondió. ¿Cómo comprobarías qué servidor recibió la solicitud?

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/article/ARTICLE_LINKEDIN.en.md) · **Español**

![De la selección del modelo en OpenCode a la confirmación en el servidor](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0009_opencode_9router_ollama/assets/01_roteamento_modelos.png)

Configuré dos destinos en el mismo cliente. Uno representaba un combo de 9Router y el otro una instancia local de Ollama. Si le preguntaba al modelo cuál era, me respondería con una frase. Antes de adjuntar un archivo del proyecto, necesitaba saber por qué endpoint había pasado la solicitud.

Para averiguarlo, hay que observar qué hizo el cliente además de lo que generó el modelo. OpenCode lee `--model provedor/id`, elige la configuración del proveedor y hace la llamada. El gateway puede elegir otro servicio de destino. Ollama puede recibir la etiqueta de un modelo que todavía tiene que cargar. Cada paso requiere su propia evidencia.

## Prueba dos destinos antes de arrancar los servicios

Usé una sonda HTTP local que reconoce dos prefijos compatibles con la API del cliente. Si el modelo del cuerpo coincide con el esperado para esa ruta, la sonda devuelve una confirmación fija. Un prefijo incorrecto devuelve `404`. Un modelo incorrecto en una ruta reconocida devuelve `400`. La prueba usa la misma configuración y se puede ejecutar sin llamar a un servicio de pago ni descargar un modelo.

| Selección en OpenCode | Ruta observada por la sonda | Confirmación |
| --- | --- | --- |
| `router/pathbit-code` | `/router/v1/chat/completions` | `PATHBIT_ROUTER_OK` |
| `local/qwen2.5-coder:7b` | `/local/v1/chat/completions` | `PATHBIT_LOCAL_OK` |

El archivo `opencode.json` del ejercicio usa el adaptador compatible para las dos entradas. Cada una tiene su propio `baseURL` y su propio modelo disponible. La configuración funciona en un directorio temporal. Envié la misma frase por ambas rutas, sin adjuntar archivos del Agregador.

![Confirmaciones fijas esperadas en el ejercicio de OpenCode](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0009_opencode_9router_ollama/assets/02_respostas_cli.png)

La terminal del servidor también registró las rutas. Es importante comprobar tanto la ruta como el cuerpo. Una sonda que devuelve `200` antes de verificar el modelo aceptaría la etiqueta de Ollama en la ruta del gateway. En un gateway real, para identificar al miembro del combo hace falta una observación adicional en el propio servicio.

## Comprueba por separado la ruta y el modelo

Después envié tres solicitudes deliberadas a la misma sonda. La primera usó `pathbit-code` en la ruta del gateway y recibió `200`. La segunda mantuvo la ruta, pero envió `qwen2.5-coder:7b` y recibió `400` con el nombre esperado. La tercera envió el modelo correcto a una ruta inválida y recibió `404`. Los dos casos negativos muestran que las confirmaciones anteriores dependían de ambas comprobaciones.

![Tres resultados HTTP distintos de la misma sonda](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0009_opencode_9router_ollama/assets/04_controles_sonda.png)

Si mantienes el cliente, estos resultados te ayudan a diagnosticar fallos. Si la solicitud llega al servidor con un cuerpo distinto del esperado, revisa el identificador seleccionado y su entrada de configuración. Si el servidor rechaza la ruta, revisa la URL base que usó el cliente antes de cambiar los nombres de modelo. Si el servicio genera texto pero la interfaz no lo muestra, comprueba el streaming y la compatibilidad del adaptador. Cada síntoma señala una parte distinta de la llamada.

El mismo método sirve para trabajar con varios proyectos en un portátil. Yo guardaría los nombres de las variables en la configuración del proyecto y proporcionaría sus valores a través del entorno. Empieza con una solicitud sin archivos para comprobar que el identificador del modelo se resuelve y que la conexión funciona. Antes de adjuntar un fragmento del proyecto, confirma que el destino real está autorizado para recibir ese contenido. Un servicio que escucha en la interfaz de loopback puede ser un proxy. La instancia que reenvía la solicitud puede confirmar el siguiente destino.

## Empieza por el catálogo al conectar los servicios reales

Después del laboratorio, consulta el catálogo del servicio real. En 9Router, busca el identificador del combo en el catálogo de tu instancia y configura la clave en el entorno. En Ollama, consulta qué modelos tienes en la máquina y confirma la etiqueta que vas a usar. En ambos casos, haz que el identificador del comando coincida con el que espera el servidor.

Si falla antes de que aparezca tráfico, revisa la selección o dónde buscó el cliente la configuración. Un `404` del destino puede indicar que el cliente construyó la ruta con una base incompleta. Un `401` o `403` del gateway apunta a la credencial o a sus permisos. Si Ollama tarda en responder por primera vez, comprueba el modelo cargado, la memoria y los recursos disponibles antes de cambiar el prompt.

## Haz la misma pregunta a dos modelos

En el Agregador, el archivo `src/routes/favoritos.js` tiene un alcance reducido. Podemos pedir a ambas sesiones que indiquen qué métodos HTTP expone el módulo, qué formatos usa y qué líneas respaldan la respuesta. Luego abrimos el archivo y comparamos las respuestas con criterios concretos. Es más fácil verificar una respuesta cuando remite a fragmentos de código precisos.

El ejercicio de transporte usó los endpoints de la sonda. Para evaluar la inferencia, usa tus instancias autorizadas y envía el mismo contenido a las dos sesiones. Compara la calidad de la respuesta, la latencia, los recursos locales y los datos enviados. Un gateway puede reenviar la solicitud a otro servicio. La URL de loopback identifica el primer salto y la política del gateway aclara el destino posterior.

Registrar qué capa respondió hizo más fácil corregir la configuración. Un laboratorio corto permite averiguar qué servidor recibió la solicitud. Para elegir el modelo que mejor resuelve la tarea, hace falta otro experimento con sus propias pruebas y criterios.

## Elige un destino según cómo funciona

Un gateway puede centralizar el descubrimiento de proveedores y la política de respaldo. El equipo necesita poder seguir el rastro de qué miembro del combo atendió la llamada y qué política se aplica cuando falla un destino. Al llamar a Ollama directamente, la decisión depende de los modelos instalados y disponibles y de lo que la máquina pueda ejecutar en ese momento. Los contratos de la API del cliente son el punto de partida en las dos opciones.

Para comparar con rigor, usa la misma tarea, los mismos archivos y criterios definidos de antemano. Al leer una ruta, comprobaría que la respuesta identifica los métodos, distingue JSON de otras representaciones y cita código que sigue presente. Para una edición, revisaría las pruebas, la calidad del diff y los cambios fuera del alcance pedido. Después mediría la latencia o el coste. La sonda ayuda a resolver la configuración antes de pasar al experimento con modelos reales.

[Inicio rápido, configuración y sonda en GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/README.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
