# Cenário isolado

**Português (Brasil)** · [English](README.en.md) · [Español](README.es.md)

O cenário inclui três eventos sintéticos, um com operação e duração inválidas. Leia cada linha da saída e procure somente os campos aprovados.

## Pré-requisitos

- [Python 3.10 ou posterior](https://www.python.org/downloads/). É a única instalação obrigatória. Para uma instalação nova, use a atualização mais recente da série 3.14.
- [Guia do módulo](../README.md).

## Entradas do laboratório

[Eventos sintéticos](events.json.example), incluindo cabeçalhos, um endereço fictício e textos de exemplo que devem ficar fora da saída.

## Começo rápido

Rode o comando na raiz do repositório.

```sh
python3 laboratorios/0011_logs_sem_dados_sensiveis/src/project_events.py 0011_logs_sem_dados_sensiveis/examples/events.json.example
```

No PowerShell, use `py -3` no lugar de `python3`. Se ativar o ambiente virtual, use `python`.

## O que observar

As três linhas são objetos JSON. A última preserva `outcome` como `skipped` e lista `operation` e `duration_ms` em `invalid_fields`. Encontre os valores excluídos olhando o arquivo de entrada, sem usá-lo como artefato de diagnóstico. Um JSON inválido ou lote com registro fora do formato aceito retorna `2` e não emite linhas.

[Guia do módulo](../README.md) · [Artigo completo](../article/ARTICLE.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
