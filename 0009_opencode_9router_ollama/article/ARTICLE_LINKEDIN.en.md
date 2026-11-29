# OpenCode answered. How would you check which server got the request?

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/article/ARTICLE_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/article/ARTICLE_LINKEDIN.es.md)

![From model selection in OpenCode to confirmation on the server](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0009_opencode_9router_ollama/assets/01_roteamento_modelos.png)

I configured two destinations in the same client. One represented a 9Router combo and the other a local Ollama instance. If I asked the model to identify itself, I'd get a sentence back. Before attaching a project file, I needed to know which endpoint handled the request.

That means observing the client's behavior as well as the model's output. OpenCode reads `--model provedor/id`, picks the provider configuration, and makes the call. A gateway can choose a different upstream. Ollama might receive a model tag that it still needs to load. Each step requires its own evidence.

## Test two destinations before starting either service

I used a local HTTP probe that recognizes two path prefixes compatible with the client's API. If the model in the request body matches what that path expects, the probe sends a fixed receipt. An incorrect prefix returns `404`. An incorrect model on a recognized path returns `400`. The test uses the same configuration and needs neither a paid service nor a model download.

| OpenCode selection | Path observed by the probe | Receipt |
| --- | --- | --- |
| `router/pathbit-code` | `/router/v1/chat/completions` | `PATHBIT_ROUTER_OK` |
| `local/qwen2.5-coder:7b` | `/local/v1/chat/completions` | `PATHBIT_LOCAL_OK` |

The exercise's `opencode.json` uses the compatible adapter for both entries. Each entry has its own `baseURL` and available model. The configuration works in a temporary directory. Both runs used the same sentence and included no files from the Agregador project.

![Expected fixed receipts in the OpenCode exercise](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0009_opencode_9router_ollama/assets/02_respostas_cli.png)

The server terminal also captured the request paths. Matching both the path and the body matters because a probe that returns `200` before checking the model would accept the local tag on the gateway route. For a live gateway, identifying the combo member requires an observation at the gateway.

## Verify the route and the model separately

Next I sent three deliberate requests to the same probe. The first sent `pathbit-code` to the gateway route and got `200`. The second used the same path with `qwen2.5-coder:7b` and got `400` with the expected model name. The third put the correct model on an invalid path and got `404`. The two negative cases show that the earlier receipts depended on both checks.

![Three different HTTP outcomes from the same probe](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0009_opencode_9router_ollama/assets/04_controles_sonda.png)

If you maintain the client, these outcomes can guide your diagnosis. When the request reaches the server with the wrong body, check the selected identifier and its configuration entry. When the server rejects the path, review the base URL the client used before changing model names. When the service generates text but the interface displays nothing, check the streaming layer and adapter compatibility. Each symptom narrows the part of the call you need to inspect.

The same method helps when you work on several projects on one laptop. I would keep environment variable names in the project configuration and supply their values through the environment. Start with a request without project files to confirm that the selected model resolves and the connection works. Verify that the real destination is approved for the content before attaching a project excerpt. A service listening on loopback may be a proxy. The forwarding instance can confirm the next hop.

## Start with the catalog when connecting real services

After the lab, check the live service catalog. For 9Router, find the combo identifier in your instance's catalog and set the key in your environment. For Ollama, list the models on your machine and confirm the tag you intend to use. In each case, match the identifier in the command to what the server expects.

A failure before any traffic appears usually points to model selection or where the client looked for configuration. A `404` from the destination can mean the client joined the request path to an incomplete base URL. A `401` or `403` from the gateway points to the credential or its scope. If Ollama takes a while to return the first response, check the loaded model, memory, and available hardware before changing the prompt.

## Ask two models the same question

In the Agregador project, the file `src/routes/favoritos.js` has a narrow scope. We can ask both sessions which HTTP methods the module exposes, what formats it uses, and which lines support the answer. Then we can open the file and score both responses against concrete criteria. A reviewer can verify an answer more easily when it points to specific code.

The transport exercise used the probe endpoints. To evaluate inference, use your authorized instances and send the same content to both sessions. Compare response quality, latency, local resource use, and the data sent. A gateway may forward the request to a different service. The loopback URL identifies the initial connection, and the gateway policy explains the onward destination.

Recording which layer responded made the configuration easier to fix. A short lab can answer which server got the request. Finding the better model for the task calls for its own experiment and criteria.

## Choose a destination based on how it operates

A gateway can centralize provider discovery and fallback policy. The team needs to be able to trace which combo member took the call and which policy applies when a destination fails. When calling Ollama directly, the choice depends on the models installed and available, and on what the machine can run at the time. The client's API contracts define the starting point for both options.

A fair comparison uses the same task, the same files, and criteria agreed on before either run. When reading a route, I'd check that the answer identifies the methods, distinguishes JSON from other representations, and cites code that's still present. For edits, I'd check the tests, the quality of the diff, and changes outside the requested scope. Then I would measure latency or cost. The probe helps diagnose configuration before moving on to an experiment with real models.

[Quick start, configuration, and probe on GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/README.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
