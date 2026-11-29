# Exemplo prático - Compatibilidade de contratos de ferramentas

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Na pasta do laboratório, execute.

```bash
python3 src/check_contract.py
python3 src/check_contract.py --consumer v2 --input examples/compatible-v2.json
```

Os casos de falha abaixo retornam código de saída 1 de propósito.

```bash
python3 src/check_contract.py --consumer v1 --input examples/breaking.json
```

As gravações correspondentes passam na v1 e na v2. O lote de quebra, avaliado pela v1, aponta versão incompatível, campo desconhecido e valor inválido.

Leia a gravação de quebra na ordem. O primeiro caso muda a versão. O segundo declara a versão antiga e acrescenta um campo. O terceiro mantém os nomes, mas muda o tipo. Cada erro precisa apontar para uma causa diferente.

[Guia do laboratório](../README.md) · [Artigo completo](../article/ARTICLE.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
