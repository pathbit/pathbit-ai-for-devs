# De la sonda local a 9Router y Ollama reales

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Empieza con la [sonda](../README.es.md) y comprueba los recibos antes de cambiar los destinos. Usa una clave de tu instancia con el alcance adecuado. Escríbela en la terminal y guárdala en el entorno de la sesión. El ejemplo mantiene las credenciales fuera del control de versiones.

## Gateway

Usa la dirección y el puerto que expone tu stack. En Bash, estos comandos consultan primero el catálogo. Si tu combo tiene otro ID, sustituye `pathbit-code` en [opencode.json.example](opencode.json.example) y en el comando.

```bash
export PATHBIT_ROUTER_BASE=http://127.0.0.1:20128/v1
read -r -s -p 'Chave do 9Router: ' PATHBIT_ROUTER_KEY
printf '\n'
export PATHBIT_ROUTER_KEY
curl -fsS -H "Authorization: Bearer $PATHBIT_ROUTER_KEY" "$PATHBIT_ROUTER_BASE/models"
opencode --standalone run --model router/pathbit-code 'Responda apenas OK.'
```

## Ollama

Ollama debe escuchar en la interfaz de loopback. Si la aplicación aún no está en ejecución, iníciala antes del `pull`. Comprueba la etiqueta instalada en la máquina.

```bash
export PATHBIT_OLLAMA_BASE=http://127.0.0.1:11434/v1
ollama pull qwen2.5-coder:7b
ollama list
opencode --standalone run --model local/qwen2.5-coder:7b 'Responda apenas OK.'
```

Ejecuta OpenCode desde el directorio que contiene la configuración. Para comparar los destinos con el Agregador, copia la configuración a la copia de trabajo descrita en el [artículo 0006](../../0006_openspec_claude_code/README.es.md). Adjunta `src/routes/favoritos.js` mediante `--file` solo si el destino está autorizado para recibir los datos del proyecto.
