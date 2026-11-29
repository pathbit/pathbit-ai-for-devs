# Escenario aislado

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Ejecuta los dos escenarios. El segundo cambia el almacén que devuelve la primera herramienta y conserva el argumento esperado en la segunda llamada.

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/). Es la única instalación obligatoria. Para una instalación nueva, usa la actualización más reciente de la serie 3.14.
- [Guía del módulo](../README.es.md).

## Entradas del laboratorio

[Secuencia compatible](inventory.json.example) y [secuencia con discrepancia](warehouse_changed.json.example). Ambas usan registros sintéticos.

## Inicio rápido

Ejecuta el comando desde la raíz del repositorio.

```sh
python3 laboratorios/0012_replay_de_ferramentas/src/replay_tools.py 0012_replay_de_ferramentas/examples/inventory.json.example --sku BOOK
python3 laboratorios/0012_replay_de_ferramentas/src/replay_tools.py 0012_replay_de_ferramentas/examples/warehouse_changed.json.example --sku BOOK
```

En PowerShell, usa `py -3` en lugar de `python3`. Si activas el entorno virtual, usa `python`.

## Qué observar

El primer comando termina con `0`. El segundo termina con `1`, `reason` igual a `unexpected-call` y `call` igual a `2`. El mensaje señala la posición de la discrepancia y omite los argumentos. Un archivo mal formado termina con `2`.

[Guía del módulo](../README.es.md) · [Artículo completo](../article/ARTICLE.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
