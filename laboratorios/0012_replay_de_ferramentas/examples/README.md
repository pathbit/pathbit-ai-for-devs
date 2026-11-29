# Cenário isolado

**Português (Brasil)** · [English](README.en.md) · [Español](README.es.md)

Rode os dois cenários. O segundo muda o depósito devolvido pela primeira ferramenta e mantém o argumento esperado na segunda chamada.

## Pré-requisitos

- [Python 3.10 ou posterior](https://www.python.org/downloads/). É a única instalação obrigatória. Para uma instalação nova, use a atualização mais recente da série 3.14.
- [Guia do módulo](../README.md).

## Entradas do laboratório

[Sequência compatível](inventory.json.example) e [sequência com divergência](warehouse_changed.json.example). Ambas usam registros sintéticos.

## Começo rápido

Rode o comando na raiz do repositório.

```sh
python3 laboratorios/0012_replay_de_ferramentas/src/replay_tools.py 0012_replay_de_ferramentas/examples/inventory.json.example --sku BOOK
python3 laboratorios/0012_replay_de_ferramentas/src/replay_tools.py 0012_replay_de_ferramentas/examples/warehouse_changed.json.example --sku BOOK
```

No PowerShell, use `py -3` no lugar de `python3`. Se ativar o ambiente virtual, use `python`.

## O que observar

O primeiro comando retorna `0`. O segundo retorna `1` com `reason` igual a `unexpected-call` e `call` igual a `2`. A mensagem mostra a posição da divergência e omite os argumentos. Um arquivo malformado retorna `2`.

[Guia do módulo](../README.md) · [Artigo completo](../article/ARTICLE.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
