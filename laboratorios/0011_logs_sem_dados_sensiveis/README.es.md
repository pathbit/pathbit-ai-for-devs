# Registros de herramientas con campos limitados

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Proyecta eventos locales a JSON Lines con los campos y valores necesarios para operar y diagnosticar una herramienta.

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/). Es la única instalación obligatoria. Para una instalación nueva, usa la actualización más reciente de la serie 3.14.

## Inicio rápido

Ejecuta el comando desde la raíz del repositorio.

```sh
python3 laboratorios/0011_logs_sem_dados_sensiveis/src/project_events.py 0011_logs_sem_dados_sensiveis/examples/events.json.example
```

La salida contiene tres registros. Los dos primeros conservan operación, resultado y duración. El tercero indica los campos inválidos en `invalid_fields`.

En PowerShell, usa `py -3` en lugar de `python3`. Si activas el entorno virtual, usa `python`.

## Entorno virtual opcional

El laboratorio usa la biblioteca estándar. El entorno virtual es opcional. Para crearlo en la raíz del repositorio, usa los comandos de tu sistema.

macOS o Linux

```sh
python3 -m venv .venv
. .venv/bin/activate
```

Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Verificar el laboratorio

Ejecuta las pruebas de este módulo desde la raíz del repositorio.

```sh
python3 tools/test_engineering_articles.py SafeLogTests -v
```

[Artículo completo](article/ARTICLE.es.md) · [Ejemplo práctico](examples/README.es.md) · [Artículo de LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación de LinkedIn](article/POST_LINKEDIN.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
