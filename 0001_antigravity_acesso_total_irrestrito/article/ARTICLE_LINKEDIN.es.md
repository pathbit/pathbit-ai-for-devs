# Revisa los permisos de Google Antigravity por proyecto

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0001_antigravity_acesso_total_irrestrito/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0001_antigravity_acesso_total_irrestrito/article/ARTICLE_LINKEDIN.en.md) · **Español**

Un agente puede editar la documentación en segundos. Sus permisos determinan qué otras acciones requieren tu aprobación. Empieza con un espacio desechable pequeño e inspecciona el primer diff.

## Requisitos previos

Consulta los enlaces oficiales de instalación en la [guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0001_antigravity_acesso_total_irrestrito/README.es.md).

## Elige el modo de permisos para la tarea

La documentación vigente de Google describe `Default` para ejecutar comandos en sandbox y revisar lo que queda fuera. Usa `Request Review` cuando necesites aprobar cada comando. Confirma el modo por separado en la IDE y la CLI. El artículo original de Pathbit registra una configuración anterior. [Permisos actuales de Antigravity](https://antigravity.google/docs/permissions).

Revisa la ruta y la acción antes de autorizar. Una edición de una línea en un archivo de ejemplo basta para practicar y verificar el diff. Mantén las credenciales y los datos reales de clientes fuera del espacio de ejemplo.

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[guía del módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0001_antigravity_acesso_total_irrestrito/README.es.md)

### Opción 2. Prueba el ejemplo aislado

[ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0001_antigravity_acesso_total_irrestrito/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0001_antigravity_acesso_total_irrestrito/article/ARTICLE.es.md)

### Cómo comprobar el resultado

Las pruebas crean archivos temporales para los tres sistemas. Comprueban que el modo de simulación deja los archivos intactos y que la restauración recupera la configuración de prueba. Verifica las reglas de permisos de tu versión del cliente en un entorno de pruebas.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0001_antigravity_acesso_total_irrestrito/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
