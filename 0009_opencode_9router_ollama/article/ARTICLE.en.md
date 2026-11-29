# OpenCode with 9Router and Ollama — How to tell where your request went

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

![Cover for the article on selecting models in OpenCode](../assets/00_capa.png)

← [0008 · Claude Code and Git Worktrees](../../0008_claude_code_worktrees/article/ARTICLE.en.md) · [Series index](../../README.en.md) · [0010 · Playwright MCP in the Aggregator](../../0010_playwright_mcp_agregador/article/ARTICLE.en.md) →

## The response arrived. Where did it come from?

You configure OpenCode to use a 9Router combo and connect a local Ollama model. You open the Aggregator and ask it to explain the favorites route. The terminal shows a perfectly plausible response. The text describes the route you know. One operational question remains. Which endpoint received the file?

Three decisions are involved. OpenCode selects a provider and a model ID. 9Router may apply its own policy after receiving the request. Ollama loads and runs the model for the requested tag. A natural-language answer shows what was generated. To determine the route, the operator needs evidence from the transport.

[Article 0003](../../0003_fallback_modelos_gratuitos_9router/article/ARTICLE.en.md) covers the provider fallback chain. The focus here is the boundary just before it. We will set up two routes in the same client and check the HTTP path and ID sent to each before connecting live services. The first stage takes Python and OpenCode. You can complete it without buying model credits or sharing project code.

## Selection, routing, and execution

![Flow from model selection to HTTP receipt](../assets/01_roteamento_modelos.png)

| Decision | Where it happens | Practical evidence |
| --- | --- | --- |
| Which provider was selected | OpenCode reads `--model provedor/id` and the project configuration | The provider entry and the name selected in the command |
| Which URL received the request | The client builds the URL from `baseURL` | The receiving service's log or a local probe |
| Which ID arrived | The generation request's JSON body | The probe contract or a request log with the `model` field |
| Which combo member handled the request | 9Router policy and state | Telemetry from that instance for the specific request |
| Which model weights were loaded locally | Ollama resolves the installed tag | The Ollama catalog, loaded models, and runtime information |
| Which answer serves the task | Developer evaluation, tests, and task metrics | A reviewed diff or an answer checked against the project contract |

The ID `router/pathbit-code` means OpenCode selected the `router` provider and sent `pathbit-code` as the model. On a real instance, that ID may designate a combo with several members. The CLI sees the address and the initial ID. The gateway trace is where you can verify a fallback.

`local/qwen2.5-coder:7b` selects another configuration entry. The part with the colon belongs to the Ollama tag. An installation with `qwen2.5-coder:3b`, for example, has a different tag and must use that same value in the call and the configuration.

## What a compatible API provides

The [configuration file](../examples/opencode.json.example) registers two `providers` entries. Both use the `@opencode/ai/providers/openai-compatible` adapter. That gives the client a common way to build completion requests. Actual deployments can still offer different catalogs, tool calls, and streaming behavior.

| Entry | Session identifier | Lab base URL | Connecting the real service |
| --- | --- | --- | --- |
| `router` | `router/pathbit-code` | `http://127.0.0.1:19809/router/v1` | `PATHBIT_ROUTER_BASE` points to the gateway API, and `PATHBIT_ROUTER_KEY` comes from the session |
| `local` | `local/qwen2.5-coder:7b` | `http://127.0.0.1:19809/local/v1` | `PATHBIT_OLLAMA_BASE` points to the loopback API, and the default local service uses the value `ollama` |

The full configuration uses the provider name as the key and lists only the model each destination should receive. It is identical to the versioned example.

```json
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "router": {
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "{env:PATHBIT_ROUTER_BASE}",
        "apiKey": "{env:PATHBIT_ROUTER_KEY}"
      },
      "models": {
        "pathbit-code": { "name": "Pathbit Code" }
      }
    },
    "local": {
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "{env:PATHBIT_OLLAMA_BASE}",
        "apiKey": "ollama"
      },
      "models": {
        "qwen2.5-coder:7b": { "name": "Qwen 2.5 Coder 7B" }
      }
    }
  }
}
```

Read each entry from the outside in. For `router/pathbit-code`, `router` resolves to `providers.router` and `pathbit-code` resolves to the key under `models`. The display name `Pathbit Code` helps you recognize the option in the interface. You can change it while keeping the ID the endpoint accepts. The `{env:PATHBIT_ROUTER_BASE}` interpolation keeps the address out of the versioned file, and `{env:PATHBIT_ROUTER_KEY}` does the same for the credential.

To adapt the example to another project, use distinct provider names and start with one tag for each. If two entries target different endpoints, select explicitly with `--model provedor/id` when diagnosing a problem. Two entries can expose the same model ID. The provider key identifies the transport configuration.

The `--standalone` option keeps this invocation in the CLI's local execution mode. Run from the directory containing `opencode.json`. If your workspace already sets up plugins or other configuration sources, start by reproducing the issue in the temporary directory. If the probe responds there and the project still fails, compare the selected model, the resolved URL, and the configuration loaded in each environment.

The lab's URI layout keeps the destinations distinct on one port. The adapter appends `/chat/completions`. For a real instance, the base usually ends in `/v1`. Keep only variable names in the example and set the actual key in the session environment. If your Ollama instance sits behind an authenticated proxy, use the authentication it requires.

It may be tempting to edit your global file to make the combo available in every project. This first exercise keeps the configuration in a temporary directory. You can reproduce the requests with an isolated set of plugins, settings, and keys. Once you have validated the contracts, use project configuration where it helps and keep credentials out of Git. [OpenCode provider documentation](https://opencode.ai/docs/providers/) · [Ollama OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)

## Step 1 · Start a destination with known responses

Use Python 3.10+ and OpenCode 2.4.x. The screenshots use OpenCode 2.4.1. Start the probe in a terminal at the root of the series repository.

```bash
python3 0009_opencode_9router_ollama/examples/probe_server.py --port 19809
```

The probe listens on `127.0.0.1`. It knows two pairs and rejects unrecognized combinations. Each path has an expected model and a fixed receipt. Checking the pair is what matters. A server that always returned `OK` would give a false positive if the client sent the wrong tag to the correct route.

| Received path | Expected `model` field | Returned content |
| --- | --- | --- |
| `/router/v1/chat/completions` | `pathbit-code` | `PATHBIT_ROUTER_OK` |
| `/local/v1/chat/completions` | `qwen2.5-coder:7b` | `PATHBIT_LOCAL_OK` |

The probe returns `404` for paths outside this list. Invalid bodies and models that do not match the path produce `400`. The probe supports JSON and SSE so the same experiment handles both a non-streaming request and one that asks for events. The code fits in one file that you can read alongside the terminal output. [Probe source](../examples/probe_server.py)

## Step 2 · Open the client in a lab directory

In another terminal, start at the root of the series and create the project configuration. `lab-only` is a fictitious demo credential. The lab URLs use the local server you just started.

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

The first run returned `PATHBIT_ROUTER_OK`. The second returned `PATHBIT_LOCAL_OK`. Both sessions used the same prompt. Provider selection and the server-side check account for the difference. The capture assigned the probe's port dynamically. The paths are the same as in the example.

![OpenCode showing the router and local receipts](../assets/02_respostas_cli.png)

The HTTP log records the path and status code. This client version made two `POST` requests to each path in the captured run. To validate your own configuration, check that route, ID, and receipt agree. Internal call counts can vary by client version.

![Expected sample HTTP routes under each prefix](../assets/03_trafego_sonda.png)

## Watch the probe fail before switching destinations

The two receipts show the successful paths. A control check helps identify what the lab can distinguish. With the Step 1 probe running, send the local model to the known router path. You can also send the correct model ID to a deliberately nonexistent route.

```bash
probe=http://127.0.0.1:19809
curl -sS -i -H 'Content-Type: application/json' \
  -d '{"model":"pathbit-code"}' "$probe/router/v1/chat/completions"
curl -sS -i -H 'Content-Type: application/json' \
  -d '{"model":"qwen2.5-coder:7b"}' "$probe/router/v1/chat/completions"
curl -sS -i -H 'Content-Type: application/json' \
  -d '{"model":"pathbit-code"}' "$probe/invalido/v1/chat/completions"
```

![Expected HTTP responses for an accepted request, a wrong model, and an unknown route](../assets/04_controles_sonda.png)

The three requests returned `200`, `400` with `Expected model pathbit-code`, and `404` with `Unknown route`. The second error means the path reached the correct handler and the body failed its contract. The third stops the request before the handler interprets the model. Use this distinction to decide whether to check the `models` entry or the URL.

### What the receipt proves when the response arrives in pieces

The client and server can negotiate an event stream. The probe emits `text/event-stream` and ends the sequence with `[DONE]` if the request contains `stream:true`. In JSON mode it returns a completion response with one message. It checks the `model` before choosing a representation. The error codes therefore apply to both request modes.

A live service can return `200` with no visible text if the adapter fails to interpret the last event. That calls for inspecting streaming compatibility and the client logs. A probe model error occurs before the server produces any events. Small, focused controls make it easier to find which layer failed.

## Step 3 · Switch one destination at a time

Once the probe setup works, switch the gateway or Ollama to a live service. Leave the other pointing at the probe so you can examine one new result at a time. The [live-service walkthrough](../examples/README.en.md) includes catalog lookup commands and sample sessions.

### Connect 9Router

Use the address of the instance you administer and a key scoped to the combo. The local example uses the API at `http://127.0.0.1:20128/v1`. Query the catalog before starting the session. You can check the ID while keeping the key out of logs and project files.

```bash
export PATHBIT_ROUTER_BASE=http://127.0.0.1:20128/v1
curl -fsS -H "Authorization: Bearer $PATHBIT_ROUTER_KEY" "$PATHBIT_ROUTER_BASE/models"
opencode --standalone run --model router/pathbit-code 'Responda apenas OK.'
```

These commands assume you have set `PATHBIT_ROUTER_KEY` for your instance. Replace the demo value using the protected prompt in the walkthrough. If the catalog exposes a different combo ID, change the key under `providers.router.models` and the value given to `--model`. After a successful run, look up the same transaction in the gateway instance, including the combo member that handled it.

### Connect Ollama

Ollama must be running at the configured loopback address. Check that the tag exists before requesting inference. `ollama pull` downloads the model and takes time and disk space.

```bash
export PATHBIT_OLLAMA_BASE=http://127.0.0.1:11434/v1
ollama pull qwen2.5-coder:7b
ollama list
opencode --standalone run --model local/qwen2.5-coder:7b 'Responda apenas OK.'
```

Quality, speed, memory requirements, and tool compatibility can vary by model, hardware, and client. Try a simple request before opening code or enabling tools. If you switch projects on the same machine, check which model is loaded. Running out of memory during loading calls for a different diagnosis than a catalog entry missing its tag.

## Step 4 · Ask the same code question at both destinations

Once both approved destinations are working, prepare an [Aggregator lab copy](../../0006_openspec_claude_code/README.en.md). Copy `opencode.json` into it. Use the same question, an authorized file, and criteria you can check against the code.

```bash
opencode --standalone run --model router/pathbit-code \
  'Quais métodos e formatos o módulo de favoritos expõe? Cite a informação que confirma cada um.' \
  --file src/routes/favoritos.js
opencode --standalone run --model local/qwen2.5-coder:7b \
  'Quais métodos e formatos o módulo de favoritos expõe? Cite a informação que confirma cada um.' \
  --file src/routes/favoritos.js
```

Use `--file` only with destinations authorized to receive that file. A proxy on `127.0.0.1` can forward requests to another service. The network path and gateway policy tell you what data leaves the machine. Run the sessions separately to associate each answer with its own configuration and keep conversation history from affecting the comparison.

| Criterion | How to evaluate it in the Aggregator |
| --- | --- |
| Correctness | Compare the methods and formats named in the answer with the registered routes and actual responses |
| Specificity | Look for files, handlers, and conditions a reviewer can open |
| Cost and latency | Measure both sessions under the same conditions and record the method before drawing conclusions |
| Context sent | Use the authorized destination and record which files and tools had permission |
| Availability | Check that the receiving instance was healthy and whether the gateway used a fallback |

The probe lab verified both addresses and IDs with deterministic responses. The preceding step is the evaluation to run on your own instances and models. Separating the steps keeps response quality out of the transport test.

## Diagnose the problem without guessing from the answer text

| Symptom | First check | What the observation isolates |
| --- | --- | --- |
| `model not found` before traffic appears in the probe | Provider name, ID, and the directory containing `opencode.json` | Client validation and configuration resolution |
| `404` from the probe | Received URL and `baseURL` with `/v1` | Wrong prefix or missing HTTP path |
| `400` with `Expected model` from the probe | Path and value sent in `model` | The client reached the server with the wrong ID |
| `401` or `403` from the live gateway | Key, scope, and configured instance | API or combo permissions |
| Model answers without a requested tool | Capability advertised by the model and its adapter | Capability limitation after transport |
| Local session stalls or exits while loading | `ollama list`, `ollama ps`, and available hardware resources | Installed versus loaded model |
| The gateway responds but fallback is unclear | The request trace in 9Router | Gateway ingress alone does not show which upstream handled the request |

The two routes serve different needs that can coexist. The gateway centralizes policy, observability, and provider selection. The local endpoint lets you pick a model installed on your machine, where you manage resource and hardware compatibility. Once the path is verified, choose a route per task and assess the result against the code. In [article 0010](../../0010_playwright_mcp_agregador/article/ARTICLE.en.md), the same practice of checking boundaries moves from transport to the interface and server state.

## References

- [Providers in OpenCode](https://opencode.ai/docs/providers/)
- [OpenAI compatibility in Ollama](https://docs.ollama.com/api/openai-compatibility)
- [Python probe](../examples/probe_server.py) · [OpenCode configuration](../examples/opencode.json.example) · [Exercise figures](../assets/figuras.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
