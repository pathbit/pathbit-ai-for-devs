# Escenario aislado

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Compara el mismo ticket sintético con tres límites. Conserva el archivo de entrada y cambia solo `--max-bytes`.

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/). Es la única instalación obligatoria. Para una instalación nueva, usa la actualización más reciente de la serie 3.14.
- [Guía del módulo](../README.es.md).

## Entradas del laboratorio

[Ticket sintético](ticket.json.example), con campos obligatorios, elementos opcionales y datos internos ficticios.

## Inicio rápido

Ejecuta el comando desde la raíz del repositorio.

```sh
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 200
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 300
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 140
```

En PowerShell, usa `py -3` en lugar de `python3`. Si activas el entorno virtual, usa `python`.

## Qué observar

Con 300 bytes, la salida incluye los dos campos opcionales. Con 140, el comando termina con `1` y deja vacía la salida estándar porque los campos obligatorios requieren 141 bytes. Un ticket mal formado termina con `2`. Consulta el código inmediatamente con `echo $?` en macOS o Linux o `$LASTEXITCODE` en PowerShell.

[Guía del módulo](../README.es.md) · [Artículo completo](../article/ARTICLE.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
