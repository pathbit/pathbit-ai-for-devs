# Cómo comprobar el alcance de un cambio de un agente

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/article/ARTICLE_LINKEDIN.en.md) · **Español**

![El índice, el árbol de trabajo y los archivos nuevos convergen en una decisión basada en una política de rutas](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0007_revisao_git_com_escopo/assets/es/00_cover_revisao_git.png)

El agente corrigió la búsqueda y las pruebas pasaron. ¿El cambio también tocó un archivo que la tarea pedía conservar?

## Requisitos

Python y, para el artículo 0007, Git. Consulta [requisitos y descargas](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/README.es.md#requisitos).

Una política de rutas convierte la pregunta en algo verificable. El laboratorio permite cambios en `src/`, `tests/` y `README.md`, con excepciones explícitas para código generado y workflows. El verificador consulta el índice, los cambios locales y los archivos nuevos. Evalúa el origen y el destino de un cambio de nombre.

## Qué muestra el laboratorio

El caso permitido crea `src/app.py`. Después, el laboratorio añade un archivo ficticio bajo `.github/workflows/` y observa una infracción `protected`. Presenta las dos decisiones en JSON y conserva el checkout del artículo.

Guarda la política aprobada fuera del alcance de edición de la tarea. Usa el resultado para orientar la revisión del diff y ejecuta las pruebas de comportamiento antes de promover el cambio.

## Show-Me-The-Code

### Opción 1. Sigue la guía de ejecución

[Guía de ejecución](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/README.es.md)

### Opción 2. Reproduce el caso aislado

[Ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/article/ARTICLE.es.md)

### Cómo comprobar el resultado

Un cambio en un archivo autorizado pasa. Los cambios en rutas protegidas o fuera del alcance se señalan, incluidos ambos lados de un renombre. La prueba también confirma que la revisión deja intactos el índice y el árbol de trabajo.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0007_revisao_git_com_escopo/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
