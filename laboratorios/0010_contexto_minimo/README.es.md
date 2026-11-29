# Contexto mínimo para tareas de agentes

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Prepara un paquete de contexto para cada tarea con campos seleccionados y un límite de bytes. El laboratorio excluye los datos de ejemplo marcados como internos y mide la salida en UTF-8.

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/). Es la única instalación obligatoria. Para una instalación nueva, usa la actualización más reciente de la serie 3.14.

## Inicio rápido

Ejecuta el comando desde la raíz del repositorio.

```sh
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 200
```

El paquete ocupa 171 bytes. Incluye `task`, `acceptance_criteria` y `reference`. La nota de implementación queda fuera del límite de 200 bytes.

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
python3 tools/test_engineering_articles.py ContextPacketTests -v
```

[Artículo completo](article/ARTICLE.es.md) · [Ejemplo práctico](examples/README.es.md) · [Artículo de LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación de LinkedIn](article/POST_LINKEDIN.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
