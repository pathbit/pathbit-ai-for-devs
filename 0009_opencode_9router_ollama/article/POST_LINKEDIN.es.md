# ¿Adónde envió OpenCode tu solicitud? Compruébalo en el registro del servidor.

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/article/POST_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/article/POST_LINKEDIN.en.md) · **Español**

En el módulo 0009 configuré dos destinos en el mismo cliente, un combo de 9Router y un modelo local de Ollama. Antes de arrancar los servicios reales, conecté el cliente a una sonda local.

La sonda comprueba la ruta HTTP y la etiqueta del campo `model` en cada llamada. La primera sesión devolvió `PATHBIT_ROUTER_OK`. La segunda devolvió `PATHBIT_LOCAL_OK`. El registro del servidor confirmó las dos rutas.

El ejercicio plantea cuatro preguntas para diagnosticar distintas capas de la configuración.

- ¿El cliente seleccionó el proveedor configurado?
- ¿El endpoint recibió una etiqueta de modelo que reconoce?
- Si la solicitud fue a 9Router, ¿qué miembro del combo la atendió?
- ¿La respuesta del modelo sirve para la tarea?

Puedes responder las dos primeras preguntas en el laboratorio. Para la tercera, consulta la traza del gateway real. Para la cuarta, compara las respuestas con el contrato de tu proyecto. El artículo usa el módulo de favoritos del Agregador como ejercicio breve de lectura de código.

Puedes ejecutar la sonda con Python y OpenCode antes de descargar un modelo o configurar un combo. [Artículo y ejemplos en GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/README.es.md)

![La sonda local registra las dos rutas de las solicitudes de generación](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0009_opencode_9router_ollama/assets/03_trafego_sonda.png)

#OpenCode #9Router #Ollama #DesarrolloDeSoftware
