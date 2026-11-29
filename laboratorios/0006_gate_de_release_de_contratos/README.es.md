# Control de release con criterios de aceptación ejecutables

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

El laboratorio inicia el Agregador de Noticias del artículo 0005 y verifica sus contratos HTTP. El feed RSS, el puerto y la base SQLite son locales y desechables. El resumen usa la alternativa local de la aplicación.

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/) para ejecutar la verificación.
- [Node.js 22 con npm](https://nodejs.org/en/download) para instalar e iniciar el Agregador de Noticias.

## Inicio rápido

Desde la raíz, instala las dependencias y ejecuta el control de release.

```sh
npm ci --prefix 0005_sdd_do_vibe_coding_a_engenharia_deterministica
python3 laboratorios/0006_gate_de_release_de_contratos/src/verificar_release.py
```

Una ejecución aprobada imprime nueve resultados `OK` y termina con código `0`. Si falla un contrato o la aplicación no está disponible, termina con `1`. En Windows, usa `py -3` donde el ejemplo usa `python3`.

Guarda un informe JSON de la misma ejecución.

```sh
mkdir -p tmp
python3 laboratorios/0006_gate_de_release_de_contratos/src/verificar_release.py --relatorio tmp/gate-release.json
```

[Artículo completo](article/ARTICLE.es.md) · [Ejemplo práctico](examples/README.es.md) · [Artículo de LinkedIn](article/ARTICLE_LINKEDIN.es.md) · [Publicación de LinkedIn](article/POST_LINKEDIN.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
