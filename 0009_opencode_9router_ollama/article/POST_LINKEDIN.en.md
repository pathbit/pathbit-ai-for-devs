# Where did OpenCode send your request? Check the server logs for the answer.

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/article/POST_LINKEDIN.md) · **English** · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/article/POST_LINKEDIN.es.md)

In module 0009, I configured two destinations in the same client, a 9Router combo and a local Ollama model. Before starting the live services, I pointed the client to a local probe.

The probe checks the HTTP path and the tag in the `model` field on every call. The first session returned `PATHBIT_ROUTER_OK`. The second returned `PATHBIT_LOCAL_OK`. The server log confirmed that both paths were used.

The exercise raises four questions that help diagnose different layers of the setup.

- Did the client select the configured provider?
- Did the endpoint receive a model tag it recognizes?
- If the request went to 9Router, which combo member handled it?
- Does the model's answer meet the needs of the task?

Try the first two in the lab. For the third, inspect the live gateway trace. For the fourth, compare the answers with your project's contract. The article uses the Agregador project's favorites module as a short code-reading exercise.

You can run the probe with Python and OpenCode before downloading a model or configuring a combo. [Article and examples on GitHub](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0009_opencode_9router_ollama/README.en.md)

![The local probe records the two paths used for generation requests](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/0009_opencode_9router_ollama/assets/03_trafego_sonda.png)

#OpenCode #9Router #Ollama #SoftwareDevelopment
