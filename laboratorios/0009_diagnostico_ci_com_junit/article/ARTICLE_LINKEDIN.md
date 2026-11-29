# Como ler a evidência de um CI vermelho

**Português (Brasil)** · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE_LINKEDIN.es.md)

![Relatórios JUnit resultam em aprovação, falha ou evidência insuficiente](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0009_diagnostico_ci_com_junit/assets/00_cover_ci_junit.png)

Um job registrou uma asserção falha e outro ficou sem XML. O que cada um precisa para voltar a avançar?

## Pré-requisitos

Python. Consulte os [pré-requisitos e downloads](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/README.md#pr%C3%A9-requisitos).

O resumo do artigo 0009 começa pela lista de jobs obrigatórios. Lê os XMLs locais, conta os casos e registra o resultado de cada job. O código 0 exige evidência de aprovação em todos. Falha observada retorna 1. Evidência insuficiente sem falha registrada retorna 2.

## O que o laboratório mostra

No cenário com falha, o JSON mantém `test-failures` para `api` e `missing-report` para `storage`. O primeiro aponta para a asserção. O segundo aponta para a coleta de evidência. A automação preserva os dois fatos no mesmo resumo.

Anexe a constatação ao commit e ao identificador da execução. Em uma revisão com agentes, entregue o motivo, o artefato correspondente e a informação que falta.

## Show-Me-The-Code

### Opção 1. Confira o guia de execução

[Guia de execução](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/README.md)

### Opção 2. Reproduza no cenário isolado

[Exemplo prático](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/examples/README.md)

[Artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE.md)

### Como conferir o resultado

Dois relatórios completos e aprovados permitem passar. Se faltar um relatório, o resultado fica inconclusivo. Se o relatório disponível registra falha, essa falha prevalece, mesmo com o outro arquivo ausente. Assim a ausência de evidência nunca vira aprovação.

Confira o procedimento e o resultado esperado no [artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE.md#como-conferir-o-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
