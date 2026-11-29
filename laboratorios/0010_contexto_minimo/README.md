# Contexto mínimo para tarefas de agentes

**Português (Brasil)** · [English](README.en.md) · [Español](README.es.md)

Monte um pacote de contexto por tarefa, usando campos selecionados e um limite de bytes. O laboratório deixa de fora os dados de exemplo marcados como internos e mede a saída UTF-8.

## Pré-requisitos

- [Python 3.10 ou posterior](https://www.python.org/downloads/). É a única instalação obrigatória. Para uma instalação nova, use a atualização mais recente da série 3.14.

## Começo rápido

Rode o comando na raiz do repositório.

```sh
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 200
```

O pacote tem 171 bytes. Inclui `task`, `acceptance_criteria` e `reference`. A nota de implementação fica fora do orçamento de 200 bytes.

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
python3 tools/test_engineering_articles.py ContextPacketTests -v
```

[Artigo completo](article/ARTICLE.md) · [Exemplo prático](examples/README.md) · [Artigo para LinkedIn](article/ARTICLE_LINKEDIN.md) · [Post de divulgação](article/POST_LINKEDIN.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
