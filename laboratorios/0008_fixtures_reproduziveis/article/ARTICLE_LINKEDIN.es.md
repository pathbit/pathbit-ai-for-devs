# Cómo repetir datos de prueba sin reescribir la fixture

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE_LINKEDIN.en.md) · **Español**

![La semilla y los IDs de cliente generan valores estables para tres pedidos](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0008_fixtures_reproduziveis/assets/es/00_cover_fixtures.png)

Si cada fallo de integración trae un conjunto nuevo de pedidos, ¿cómo confirmas que resolviste el mismo problema?

## Requisitos

Python. Consulta [requisitos y descargas](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/README.es.md#requisitos).

En el laboratorio, la fecha UTC y la semilla forman parte de la entrada. El ID identifica el pedido y determina su valor en centavos. Insertar otro cliente conserva por tanto los registros existentes. El generador ordena IDs, da un formato estable al JSON y mantiene la salida esperada bajo revisión.

## Qué muestra el laboratorio

La comparación inicial pasa. Invierte los clientes en una copia de la entrada y los bytes siguen iguales. Cambia la semilla y el verificador devuelve 1, dejando la referencia disponible para revisar el diff.

Usa una fixture reproducible para repetir el fallo. Añade casos explícitos para los límites de negocio que deben aparecer en todas las ejecuciones.

## Show-Me-The-Code

### Opción 1. Sigue la guía de ejecución

[Guía de ejecución](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/README.es.md)

### Opción 2. Reproduce el caso aislado

[Ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE.es.md)

### Cómo comprobar el resultado

Cambia el orden de las entradas y compara los bytes con la referencia. Deben seguir iguales. Una divergencia debe devolver un error sin reescribir la referencia, para que los cambios se revisen.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
