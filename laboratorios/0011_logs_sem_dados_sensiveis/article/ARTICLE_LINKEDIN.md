# Registre o necessário para diagnosticar uma ferramenta

**Português (Brasil)** · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE_LINKEDIN.es.md)

![Evento de ferramenta com operação, resultado e duração](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0011_logs_sem_dados_sensiveis/assets/00_cover_safe_tool_logs.png)

Uma operação de busca falhou. Para entender o incidente, a equipe precisa do tipo de operação, do resultado e do tempo observado.

## Pré-requisitos

[Python 3.10 ou posterior](https://www.python.org/downloads/).

## Defina o esquema antes de gravar

O laboratório lê três eventos sintéticos e gera uma linha JSON para cada um. Preserva operação, resultado e duração quando obedecem ao esquema. Para valores inválidos, registra os nomes dos campos afetados.

Compare o arquivo de entrada e o log. Cabeçalhos, e-mails e respostas brutas ficam fora da saída de exemplo. Na aplicação, aplique o mesmo controle antes do primeiro exportador. [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html#data-to-exclude).

## Show-Me-The-Code

### Opção 1. Siga o guia local

[Guia do módulo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/README.md)

### Opção 2. Rode o cenário isolado

[Exemplo prático](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/examples/README.md)

[Artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE.md)

### Como conferir o resultado

O teste passa um evento com dados sensíveis sintéticos. A saída deve conter a operação, o resultado e a duração permitidos, omitindo os campos privados. Um lote inválido deve ser recusado antes que qualquer evento parcial seja emitido.

Confira o procedimento e o resultado esperado no [artigo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0011_logs_sem_dados_sensiveis/article/ARTICLE.md#como-conferir-o-resultado).

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
