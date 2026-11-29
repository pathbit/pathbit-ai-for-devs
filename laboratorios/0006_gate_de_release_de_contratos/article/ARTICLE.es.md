# Control de release con criterios de aceptación ejecutables

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · **Español**

![Una lista de tareas que pasan por la verificación de release](../assets/00_capa_gate_release.png)

El laboratorio inicia el Agregador de Noticias del artículo 0005 y verifica sus contratos HTTP. El feed RSS, el puerto y la base SQLite son locales y desechables. El resumen usa la alternativa local de la aplicación.

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/) para ejecutar la verificación.
- [Node.js 22 con npm](https://nodejs.org/en/download) para instalar e iniciar el Agregador de Noticias.

## Convierte cada criterio en comportamiento observable

Para comprobar la idempotencia, importa dos veces el feed. Busca dos artículos nuevos en la primera respuesta y cero en la segunda, y comprueba el total guardado desde el resumen diario. La aprobación exige tanto el efecto esperado como la respuesta HTTP.

| Contrato | Evidencia |
| --- | --- |
| Aislamiento de ejecución | La base nueva empieza vacía. |
| Importación e idempotencia | El mismo RSS genera dos artículos y después cero. |
| Búsqueda y clasificación | El filtro de Seguridad y la búsqueda con tilde devuelven el artículo esperado. |
| Paginación | Un límite inválido devuelve HTTP 422. |
| Resumen | La segunda llamada devuelve el mismo texto y una señal de caché. |
| Favoritos | El artículo entra en la lista al marcarlo y desaparece al quitar la marca. |
| Resumen diario | La API cuenta dos artículos, un resumen y cero favoritos. |

La fixture RSS tiene un título deliberadamente ambiguo. Las letras `ai` aparecen dentro de «Daily newsletter de autenticação». La categoría esperada es Seguridad. La prueba detecta implementaciones que eligen IA por subcadena antes de comprobar el tema de autenticación.

## Usa la aplicación en marcha en un entorno aislado

La aplicación usa los manejadores Express, el parser RSS y SQLite reales. El script sirve dos elementos sintéticos en loopback e inicia el Agregador en un puerto libre con una base temporal. Verifica el estado persistido y la caché con las credenciales externas vacías. Prepara pruebas específicas para el panel, la calidad de un modelo real y el estado después de reiniciar.

## Decide la publicación a partir de evidencia

La versión avanza cuando la aplicación se inicia y se ejecutan y aprueban los nueve contratos. Una ejecución incompleta falla. En CI, guarda el JSON junto al identificador del commit. Para comprobar el alcance de Git, sigue con [el artículo 0007](../../0007_revisao_git_com_escopo/article/ARTICLE.es.md).

## Show-Me-The-Code

### Opción 1. Sigue la guía del módulo

[Guía del módulo](../README.es.md).

### Opción 2. Prueba en un entorno aislado

[Ejemplo práctico](../examples/README.es.md).

### Cómo comprobar el resultado

El control inicia el Agregador con SQLite temporal y un feed sintético. La segunda importación debe conservar el número de artículos y la paginación inválida debe devolver `422`. El código de salida informa si pasaron los contratos.

[Código de la prueba](../src/verificar_release.py)

Ejecuta desde la raíz del repositorio.

```bash
make test-gate
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
