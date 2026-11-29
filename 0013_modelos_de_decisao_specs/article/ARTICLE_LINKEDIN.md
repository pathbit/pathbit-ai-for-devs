# O agente pode preparar um plano agora?

“Exportar do jeito que o pessoal usa na planilha” parece um pedido pequeno. Antes de gerar código, ainda é preciso saber quais itens entram, como são ordenados e o que a planilha espera ler.

O laboratório separa quatro primeiros passos. Um pedido com critério verificável pode ir para plano. Um pedido aberto vai para esclarecimento. Uma regressão precisa de reprodução e uma migração passa por revisão humana. Rode os quatro casos e veja o que a aplicação faz com a mesma sugestão do modelo.

Experimente na raiz do projeto.

```bash
python3 tools/decision_labs.py spec --case ambiguous-export
```

[Artigo e exemplos para reproduzir](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0013_modelos_de_decisao_specs/README.md).
