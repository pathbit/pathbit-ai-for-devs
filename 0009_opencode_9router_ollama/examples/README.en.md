# From the local probe to live 9Router and Ollama

[Português (Brasil)](README.md) · **English** · [Español](README.es.md)

Start with the [probe](../README.en.md) and check the receipts before switching destinations. Use an appropriately scoped key for your instance. Enter it at the terminal and keep it in the session environment. The example keeps credentials out of version control.

## Gateway

Use the address and port exposed by your stack. In Bash, the commands below query the catalog first. If your combo uses a different ID, replace `pathbit-code` in [opencode.json.example](opencode.json.example) and in the command.

```bash
export PATHBIT_ROUTER_BASE=http://127.0.0.1:20128/v1
read -r -s -p 'Chave do 9Router: ' PATHBIT_ROUTER_KEY
printf '\n'
export PATHBIT_ROUTER_KEY
curl -fsS -H "Authorization: Bearer $PATHBIT_ROUTER_KEY" "$PATHBIT_ROUTER_BASE/models"
opencode --standalone run --model router/pathbit-code 'Responda apenas OK.'
```

## Ollama

Ollama must listen on loopback. Start the application before running `pull` if it is not already running. Check which tag is installed on the machine.

```bash
export PATHBIT_OLLAMA_BASE=http://127.0.0.1:11434/v1
ollama pull qwen2.5-coder:7b
ollama list
opencode --standalone run --model local/qwen2.5-coder:7b 'Responda apenas OK.'
```

Run OpenCode from the directory containing the configuration. To compare the destinations with the Aggregator, copy the configuration to the working copy described in [article 0006](../../0006_openspec_claude_code/README.en.md). Attach `src/routes/favoritos.js` with `--file` only when the destination is authorized to receive the project's data.
