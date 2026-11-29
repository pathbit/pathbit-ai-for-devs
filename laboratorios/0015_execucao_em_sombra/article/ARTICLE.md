# Execução em sombra para comparar decisões de agentes

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Uma versão nova continua respondendo várias consultas, mas agora propõe uma ação onde a versão atual aguardava revisão. Antes de entregar a decisão ao usuário, vale medir quais comportamentos se separam, em quais casos e com quanta evidência.

## Pré-requisitos obrigatórios

Instale [Python 3.10 ou posterior](https://www.python.org/downloads/). A CLI usa a biblioteca padrão e roda offline. No Windows, use `py -3` no lugar de `python3`.

## Pareie a decisão principal com a decisão candidata

O laboratório usa dois arquivos gravados para os mesmos IDs de caso. Compara a ação e, se for proposta, seu destino. A saída apresenta apenas IDs sintéticos e razões de divergência. Em produção, use entradas aprovadas para a amostra. Encaminhe a versão principal para o fluxo real e mantenha a candidata em um ambiente que só registra intenções.

## Meça ausência e divergência em separado

A taxa de acordo usa só os pares comparáveis. Uma decisão ausente fica em uma lista própria. Se nenhum par existe, a taxa é indefinida. Ao investigar uma divergência, recorra a critérios rotulados, pois o comportamento da versão principal serve de referência e também pode estar errado.

## Leia o desacordo antes de decidir a liberação

No caso `requires-review`, a candidata passa de abstenção para proposta. Em `inventory`, ambas propõem, mas o destino muda. Se o primeiro caso exigir revisão humana, o impacto é diferente do segundo, que pode encaminhar a decisão para outra equipe. Antes de escolher um limiar de liberação, defina quais divergências exigem revisão individual e qual cobertura mínima torna a amostra analisável.

## Show-Me-The-Code

### Opção 1. Execute pelo guia do laboratório

[Guia do laboratório](../README.md)

Há quatro casos na versão principal e três comparáveis. Um par coincide, dois divergem e `pending` está ausente. O denominador do acordo é três.

### Opção 2. Confira o caso isolado

Execute este teste na raiz do repositório.

```bash
python3 tools/test_reliability_articles.py -k shadow
```

[Código do laboratório](../src/compare_decisions.py) · [Testes automatizados](../../../tools/test_reliability_articles.py) · [Exemplo prático](../examples/README.md)

### Como conferir o resultado

Torne vazia uma cópia do arquivo de sombra. O acordo deve sair como `null` e todos os casos devem aparecer como ausentes. Esse é o resultado esperado quando a amostra não permite uma comparação.

## Referências e continuidade

[Capítulo anterior](../../0014_retentativas_idempotentes/article/ARTICLE.md) · [Amazon SageMaker AI · Shadow tests](https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html) · [Continue no catálogo da trilha](../../../README.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
