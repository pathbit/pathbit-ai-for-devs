# Prueba el respaldo antes de depender de otro modelo

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/article/ARTICLE_LINKEDIN.en.md) · **Español**

Una petición falla antes del primer fragmento. Otra se interrumpe después de que una herramienta produce un efecto en la aplicación. Cada una requiere su propia decisión sobre reintentos.

## Requisitos previos

Consulta los enlaces oficiales de instalación en la [guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/README.es.md).

## Define qué se puede repetir

Usa modelos documentados y credenciales aprobadas. Prueba texto, streaming y una llamada pequeña de solo lectura en cada ruta. El respaldo puede probar una ruta compatible si queda presupuesto de tiempo y costo. Prueba una interrupción parcial por separado.

La lista original de grupos de 9Router es histórica. Elige rutas en catálogos autorizados vigentes. En el ejemplo práctico, dos rutas devuelven respuestas controladas y el flujo señala cuándo una llamada con efectos requiere revisión antes de repetirse.

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/README.es.md)

### Opción 2. Prueba el ejemplo aislado

[ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/article/ARTICLE.es.md)

### Cómo comprobar el resultado

La primera ruta simulada devuelve `429` y la segunda responde en SSE. El diagnóstico conserva el primer fallo y reconoce el texto de la segunda respuesta. Esto comprueba cómo el cliente local lee cada nivel. La conmutación del gateway se prueba en el ejercicio de integración con rutas autorizadas.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0003_fallback_modelos_gratuitos_9router/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
