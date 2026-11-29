# 0011 · Triagem de bugs com Laya e Jev

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Combine o relato do bug com uma pergunta tipada para sugerir a primeira fila de investigação.

## Início rápido

Use [Python 3.10 ou posterior](https://www.python.org/downloads/) na raiz do repositório. No Windows, use `py -3` no lugar de `python3`. Os comandos reexecutam respostas controladas e usam somente a biblioteca padrão.

```bash
python3 tools/decision_labs.py issue --case stale-search
python3 tools/decision_labs.py issue --case no-reproduction
```

O primeiro caso sugere e seleciona `frontend`. O segundo termina em `human-review`.

## Modelos reais

### Laya local

Use [uv](https://docs.astral.sh/uv/getting-started/installation/) e Python 3.10 ou posterior. A primeira execução baixa os pesos multilíngues. Os comandos usam Bash ou Zsh. Se já houver uma `.venv` compatível, pule a criação.

```bash
uv venv --python "$(command -v python3)" .venv
uv pip install --python .venv/bin/python 'laya==0.5.6'
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python tools/decision_labs.py issue --case stale-search --backend laya --require-inference
```

### Jev hospedado

Com `TYPESAFE_API_KEY` configurada no ambiente, use o caso fictício para conferir a API.

```bash
python3 tools/decision_labs.py issue --case stale-search --backend jev --require-inference
```

### Ollama local

Instale o [Ollama](https://docs.ollama.com/quickstart). Abra o app ou rode `ollama serve` em outro terminal se o serviço ainda não estiver ativo. Na raiz do repositório, baixe o modelo e rode a triagem.

```bash
ollama pull qwen2.5:1.5b
python3 tools/decision_labs.py issue --case stale-search --backend ollama --require-inference
```

Confira `backend: ollama`, uma `proposal` da lista e `reason: unscored_local_choice`. A ação fica em `human-review` porque Qwen gera uma escolha restrita por esquema e o adaptador dispensa pontuações. `--require-inference` devolve código 1 quando a chamada falha. Se aparecer `inference_error`, confirme que o serviço atende em `127.0.0.1:11434` e que `ollama list` inclui `qwen2.5:1.5b`.

## Material do módulo

- [Artigo completo](article/ARTICLE.md)
- [Pergunta e opções](examples/choice.json)
- [Entradas, respostas controladas e resultados esperados](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
