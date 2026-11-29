# Escenario aislado

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

El escenario incluye tres eventos sintéticos, uno con operación y duración inválidas. Lee cada línea y busca los campos aprobados.

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/). Es la única instalación obligatoria. Para una instalación nueva, usa la actualización más reciente de la serie 3.14.
- [Guía del módulo](../README.es.md).

## Entradas del laboratorio

[Eventos sintéticos](events.json.example), con encabezados, una dirección ficticia y textos de ejemplo que deben quedar fuera de la salida.

## Inicio rápido

Ejecuta el comando desde la raíz del repositorio.

```sh
python3 laboratorios/0011_logs_sem_dados_sensiveis/src/project_events.py 0011_logs_sem_dados_sensiveis/examples/events.json.example
```

En PowerShell, usa `py -3` en lugar de `python3`. Si activas el entorno virtual, usa `python`.

## Qué observar

Las tres líneas son objetos JSON. La última conserva `outcome` como `skipped` y enumera `operation` y `duration_ms` en `invalid_fields`. Consulta los valores excluidos en el archivo de entrada y mantenlo fuera de los artefactos de diagnóstico. Un JSON inválido o un lote con un registro de formato no admitido termina con `2` y emite cero líneas.

[Guía del módulo](../README.es.md) · [Artículo completo](../article/ARTICLE.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
