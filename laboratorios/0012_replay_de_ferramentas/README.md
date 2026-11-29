# Replay de chamadas de ferramentas

**Português (Brasil)** · [English](README.en.md) · [Español](README.es.md)

Execute um fluxo de inventário com respostas sintéticas e verifique se as chamadas observadas coincidem com a sequência registrada no cenário local.

## Pré-requisitos

- [Python 3.10 ou posterior](https://www.python.org/downloads/). É a única instalação obrigatória. Para uma instalação nova, use a atualização mais recente da série 3.14.

## Começo rápido

Rode o comando na raiz do repositório.

```sh
python3 laboratorios/0012_replay_de_ferramentas/src/replay_tools.py 0012_replay_de_ferramentas/examples/inventory.json.example --sku BOOK
```

A saída tem `status` igual a `matched`, SKU `BOOK` e `available` igual a `7`.

No PowerShell, use `py -3` no lugar de `python3`. Se ativar o ambiente virtual, use `python`.

## Ambiente virtual opcional

O laboratório usa a biblioteca padrão. O ambiente virtual é opcional. Para criá-lo na raiz do repositório, use os comandos do seu sistema.

macOS ou Linux

```sh
python3 -m venv .venv
. .venv/bin/activate
```

Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Verificar o laboratório

Rode os testes deste módulo na raiz do repositório.

```sh
python3 tools/test_engineering_articles.py ToolReplayTests -v
```

[Artigo completo](article/ARTICLE.md) · [Exemplo prático](examples/README.md) · [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post de divulgação](article/POST_LINKEDIN.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
