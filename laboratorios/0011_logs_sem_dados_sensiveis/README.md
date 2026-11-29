# Logs de ferramentas com campos limitados

**Português (Brasil)** · [English](README.en.md) · [Español](README.es.md)

Transforme eventos locais em JSON Lines, aceitando apenas os campos e valores previstos para operar e diagnosticar uma ferramenta.

## Pré-requisitos

- [Python 3.10 ou posterior](https://www.python.org/downloads/). É a única instalação obrigatória. Para uma instalação nova, use a atualização mais recente da série 3.14.

## Começo rápido

Rode o comando na raiz do repositório.

```sh
python3 laboratorios/0011_logs_sem_dados_sensiveis/src/project_events.py 0011_logs_sem_dados_sensiveis/examples/events.json.example
```

A saída tem três registros. Os dois primeiros preservam operação, resultado e duração. O terceiro registra quais campos estavam inválidos por meio de `invalid_fields`.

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
python3 tools/test_engineering_articles.py SafeLogTests -v
```

[Artigo completo](article/ARTICLE.md) · [Exemplo prático](examples/README.md) · [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post de divulgação](article/POST_LINKEDIN.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
