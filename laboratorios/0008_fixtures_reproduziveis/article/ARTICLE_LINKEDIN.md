# Como repetir dados de teste sem reescrever a fixture

**Português (Brasil)** · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE_LINKEDIN.es.md)

![A semente e os IDs dos clientes geram valores estáveis para três pedidos](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0008_fixtures_reproduziveis/assets/00_cover_fixtures.png)

Se cada falha de integração traz um conjunto novo de pedidos, como confirmar que você resolveu o mesmo problema?

## Pré-requisitos

Python. Consulte os [pré-requisitos e downloads](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/README.md#pr%C3%A9-requisitos).

No laboratório, a data UTC e a semente são parte da entrada. O ID identifica o pedido e deriva seu valor em centavos. Por isso inserir outro cliente não muda os registros existentes. O gerador ordena os IDs, formata o JSON de forma estável e mantém a saída esperada sob revisão.

## O que o laboratório mostra

A comparação inicial passa. Inverta os clientes em uma cópia da entrada e a saída mantém os mesmos bytes. Troque a semente e o verificador sai com 1, mantendo o esperado disponível para inspecionar o diff.

Use a fixture reproduzível para repetir a falha. Acrescente casos explícitos para os limites de negócio que precisam aparecer em toda execução.

## Show-Me-The-Code

### Opção 1. Confira o guia de execução

[Guia de execução](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/README.md)

### Opção 2. Reproduza no cenário isolado

[Exemplo prático](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/examples/README.md)

[Artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE.md)

### Como conferir o resultado

Troque a ordem das entradas e compare os bytes com a referência. O resultado deve continuar igual. Uma divergência precisa sair com erro sem regravar a referência, para que mudanças no fixture sejam revisadas.

Confira o procedimento e o resultado esperado no [artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0008_fixtures_reproduziveis/article/ARTICLE.md#como-conferir-o-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
