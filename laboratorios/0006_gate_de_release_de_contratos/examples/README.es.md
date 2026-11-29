# Ejemplo práctico

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/) para ejecutar la verificación.
- [Node.js 22 con npm](https://nodejs.org/en/download) para instalar e iniciar el Agregador de Noticias.

## Inicio rápido

Ejecuta `npm ci` en el directorio del artículo 0005 del checkout candidato. Desde la raíz de este repositorio, ejecuta el comando siguiente y sustituye la ruta de ejemplo. En PowerShell, crea el directorio con `New-Item -ItemType Directory -Force tmp` y usa una sola línea con `py -3`.

```sh
mkdir -p tmp
python3 laboratorios/0006_gate_de_release_de_contratos/src/verificar_release.py \
  --app "/path/to/candidate/0005_sdd_do_vibe_coding_a_engenharia_deterministica" \
  --relatorio tmp/candidate-gate.json
```

Lee `aprovado` y los resultados de `contratos` en el JSON. Si faltó un proceso o una respuesta, consulta `erro` cuando aparezca. La automatización usa el código de salida y conserva el informe con el commit candidato y el identificador de ejecución.

[Guía del módulo](../README.es.md) · [Artículo completo](../article/ARTICLE.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
