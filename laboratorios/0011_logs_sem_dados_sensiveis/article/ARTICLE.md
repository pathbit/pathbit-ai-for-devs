# Logs de ferramentas com campos limitados

**Português (Brasil)** · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

![A projeção preserva operação, resultado e duração de um evento de ferramenta](../assets/00_cover_safe_tool_logs.png)

Uma ferramenta de busca termina com erro. A equipe precisa descobrir qual operação falhou e quanto ela demorou. Para investigar esse sinal, registre o resultado e a duração em um formato fixo. Entradas, respostas e exceções brutas podem carregar dados de clientes, texto de prompts ou credenciais.

## Pré-requisitos

- [Python 3.10 ou posterior](https://www.python.org/downloads/). É a única instalação obrigatória. Para uma instalação nova, use a atualização mais recente da série 3.14.
- [Guia do módulo](../README.md#pré-requisitos).

## Escolha os campos pela decisão que eles ajudam a tomar

Para saber se o problema está na busca ou no resumo, use o nome da operação. Use resultado e duração para distinguir falhas de operações lentas. Cabeçalhos de autorização, endereços de e-mail e texto livre de respostas ou exceções ficam fora deste evento. Defina os campos a partir do uso do registro e revise cada adição antes de coletar. [OWASP Logging Cheat Sheet, dados a excluir](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html#data-to-exclude).

| Campo de saída | Valores aceitos no laboratório |
| --- | --- |
| `event` | Valor fixo `tool_completed` |
| `operation` | `lookup` ou `summarize` |
| `outcome` | `ok`, `failed` ou `skipped` |
| `duration_ms` | Inteiro de 0 a 600000 |
| `invalid_fields` | Nomes fixos de campos obrigatórios que faltaram ou tinham valor inválido |

Em produção, defina a unidade e o intervalo de cada medida e confirme que os valores vêm da instrumentação prevista. Campos de diagnóstico que precisam de texto livre pedem um fluxo separado com controle de acesso e retenção.

## Construa um novo evento antes de registrar

O [script do laboratório](../src/project_events.py) cria um novo dicionário usando a estrutura da tabela. Ele descarta os valores que o esquema rejeita e registra os nomes dos campos inválidos. Assim o último evento ainda informa `skipped`, mesmo com operação desconhecida e duração booleana. Cada objeto é serializado em uma linha JSON.

Aplique a projeção antes do primeiro destino de telemetria, incluindo logs de depuração e exportadores. Revise também as bibliotecas que podem capturar entradas ou respostas automaticamente. Mantenha os dados brutos do laboratório fora da coleta quando reproduzir o exemplo.

## Teste o que aparece e o que fica de fora

Os testes comparam a saída completa e procuram marcadores sintéticos que devem permanecer apenas na entrada. Ao ampliar o esquema, inclua um evento válido, valores inesperados e um dado fictício que só possa existir na entrada. Confira a saída de erro com o mesmo cuidado. O laboratório valida a estrutura do lote antes de imprimir a primeira linha e usa uma mensagem fixa se não conseguir ler o lote.

## Show-Me-The-Code

### Opção 1. Projete eventos no seu ambiente

O [guia do módulo](../README.md) executa o arquivo de exemplo e mostra como repetir os testes.

### Opção 2. Examine as três linhas no laboratório isolado

O [exemplo prático](../examples/README.md) explica quais valores foram preservados e quais campos inválidos aparecem na terceira linha.

### Como conferir o resultado

O teste passa um evento com dados sensíveis sintéticos. A saída deve conter a operação, o resultado e a duração permitidos, omitindo os campos privados. Um lote inválido deve ser recusado antes que qualquer evento parcial seja emitido.

[Código do teste](../../../tools/test_engineering_articles.py)

Na raiz do repositório, execute.

```bash
python3 tools/test_engineering_articles.py SafeLogTests -v
```

## Continue a revisão

Aplique [contexto mínimo](../../0010_contexto_minimo/article/ARTICLE.md) antes de enviar dados ao agente. Para reproduzir uma sequência de chamadas, crie [uma fixture sintética de replay](../../0012_replay_de_ferramentas/article/ARTICLE.md) à parte dos logs operacionais.

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
