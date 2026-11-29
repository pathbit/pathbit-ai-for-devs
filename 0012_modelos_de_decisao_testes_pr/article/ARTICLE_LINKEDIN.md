# O PR mexeu na API. E o navegador?

O arquivo alterado é a rota de favoritos. O efeito da mudança só fica completo quando o dashboard mostra a remoção e preserva o favorito de controle. O plano mistura duas fontes de evidência, o caminho alterado e o comportamento descrito.

O exemplo usa Git para listar os caminhos e uma escolha tipada para sugerir um teste adicional. A sugestão complementa o que o projeto já exige. Dá para comparar regras e modelo no mesmo PR e conferir a lista antes de rodar os comandos.

Experimente na raiz do projeto.

```bash
python3 tools/decision_labs.py pr --case favorite-route
```

[Artigo e exemplos para reproduzir](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/0012_modelos_de_decisao_testes_pr/README.md).
