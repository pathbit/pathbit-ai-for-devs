# Cenário isolado

**Português (Brasil)** · [English](README.en.md) · [Español](README.es.md)

Compare o mesmo chamado sintético com três limites. Mantenha o arquivo de entrada e altere somente `--max-bytes`.

## Pré-requisitos

- [Python 3.10 ou posterior](https://www.python.org/downloads/). É a única instalação obrigatória. Para uma instalação nova, use a atualização mais recente da série 3.14.
- [Guia do módulo](../README.md).

## Entradas do laboratório

[Chamado sintético](ticket.json.example), com campos obrigatórios, itens opcionais e dados internos fictícios.

## Começo rápido

Rode o comando na raiz do repositório.

```sh
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 200
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 300
python3 laboratorios/0010_contexto_minimo/src/build_context.py 0010_contexto_minimo/examples/ticket.json.example --max-bytes 140
```

No PowerShell, use `py -3` no lugar de `python3`. Se ativar o ambiente virtual, use `python`.

## O que observar

Com 300 bytes, a saída inclui os dois campos opcionais. Com 140, o comando retorna `1` e a saída padrão fica vazia, pois os campos obrigatórios precisam de 141 bytes. Um chamado malformado retorna `2`. Confira o código logo depois com `echo $?` no macOS ou Linux ou com `$LASTEXITCODE` no PowerShell.

[Guia do módulo](../README.md) · [Artigo completo](../article/ARTICLE.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
