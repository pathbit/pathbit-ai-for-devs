# OpenCode con 9Router y Ollama

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Reutiliza el gateway de los primeros artículos y añade un destino local a OpenCode. Comprueba la ruta y el ID de cada sesión con una sonda compatible con OpenAI.

## Inicio rápido

### Requisitos previos

- OpenCode 2.4.x y Python 3.10+.
- Para el ejercicio con servicios reales, configura 9Router como en los artículos anteriores y descarga un modelo en Ollama. La sonda local funciona de forma independiente.

### Comprueba primero el enrutamiento

En la raíz del repositorio, deja la sonda en ejecución en una terminal.

```bash
python3 0009_opencode_9router_ollama/examples/probe_server.py --port 19809
```

En otra terminal, parte de la raíz del repositorio y crea un directorio independiente.

```bash
lab=$(mktemp -d)
cp 0009_opencode_9router_ollama/examples/opencode.json.example "$lab/opencode.json"
cd "$lab"
export PATHBIT_ROUTER_BASE=http://127.0.0.1:19809/router/v1
export PATHBIT_ROUTER_KEY=lab-only
export PATHBIT_OLLAMA_BASE=http://127.0.0.1:19809/local/v1
opencode --standalone run --model router/pathbit-code 'Return only a route receipt.'
opencode --standalone run --model local/qwen2.5-coder:7b 'Return only a route receipt.'
```

Los resultados incluyen `PATHBIT_ROUTER_OK` y `PATHBIT_LOCAL_OK`. En el registro de la sonda, revisa qué rutas recibieron las solicitudes. Sigue el [ejercicio con servicios reales](examples/README.es.md) para cambiar las URL, elegir un combo existente y repetir la comprobación con una petición del Agregador.

## Material del módulo

- [Artículo completo](article/ARTICLE.es.md)
- [Archivos y pasos del ejercicio](examples/README.es.md)
- [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md)
- [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)
- [Figuras y notas del ejercicio](assets/figuras.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
