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

O Laya baixa os pesos multilíngues na primeira execução. Para Jev, configure `TYPESAFE_API_KEY` no ambiente. Comece com dados sintéticos. No PowerShell, use `.venv\Scripts\python.exe` no lugar de `.venv/bin/python`.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install 'laya==0.5.6'
.venv/bin/python tools/decision_labs.py issue --case stale-search --backend laya
python3 tools/decision_labs.py issue --case stale-search --backend jev
```

## Material do módulo

- [Artigo completo](article/ARTICLE.md)
- [Pergunta e opções](examples/choice.json)
- [Entradas, respostas controladas e resultados esperados](examples/cases.json)
- [LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post](article/POST_LINKEDIN.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
