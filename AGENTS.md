# Instruções para agentes de código

Este arquivo vale para **qualquer** agente de código que opere neste repositório — Claude Code, Codex, Cursor, Copilot, Devin, Windsurf, Aider, Cline, Gemini/Antigravity ou qualquer outro.

---

## 1. Autoria e assinatura de commits

**Agentes de código nunca assinam commits**, incluindo assinatura criptográfica GPG ou SSH e identificação por trailers. O autor e o committer são o responsável humano. Se a branch exigir assinatura criptográfica, o mantenedor humano assina o commit de acordo com a política do repositório.

Mantenha mensagens de commit, tags, releases e descrições de pull requests livres de atribuições a agentes. Exemplos de linhas proibidas:

```text
Co-Authored-By: <qualquer agente ou noreply@ de provedor de IA>
Signed-off-by: <idem>
Authored-by:   <idem>
Claude-Session: ...
Session-ID: ...
Generated-by: ...
AI-Generated: ...
Assisted-by: ...
🤖 Generated with [<qualquer ferramenta>]
https://claude.ai/code/session/...
```

O GitHub usa trailers de coautoria para atribuir contribuições às contas associadas aos e-mails. Revise a mensagem final antes de publicar.

## 2. Conta de agente nunca é colaboradora

Não adicione, não convide e não aceite como **colaborador** ou membro deste repositório qualquer conta de agente de código (`claude`, `devin`, `copilot`, contas `[bot]` de assistentes, etc.).

Instalar um GitHub App que precise de permissão de escrita exige autorização explícita do responsável pelo repositório, registrada antes da instalação.

> Bots de infraestrutura que não são agentes de código — `dependabot[bot]`, CI da própria organização — não estão cobertos por esta proibição.

## 3. Identidade do commit

Todo commit usa a identidade humana de quem conduz o trabalho:

```bash
git config user.name  "Seu Nome"
git config user.email "seu.email@dominio"
```

Nunca configure `user.name` ou `user.email` com identidade de agente, nem use uma conta de agente para autenticar `push`.

---

## Como verificar

No Claude Code, defina os campos abaixo em `~/.claude/settings.json` para sua conta ou em `.claude/settings.json` para o projeto. Preserve as demais configurações do arquivo.

```json
{
  "attribution": {
    "commit": "",
    "pr": "",
    "sessionUrl": false
  }
}
```

A chave antiga `includeCoAuthoredBy` continua disponível para configurações legadas. A referência descreve a precedência e o comportamento dos três campos. [Configuração de atribuição do Claude Code](https://code.claude.com/docs/en/settings-reference#attribution)

Ative o hook versionado neste clone. O `commit-msg` remove as linhas de atribuição a agentes que reconhece na mensagem.

```bash
make setup
```

Antes de publicar, execute:

```bash
make valida-consistencia
```

O alvo confere o histórico, o hook local, a configuração de atribuição do Claude Code e a consistência dos artigos.

## Correção de atribuição publicada

Se o commit ainda está local, o responsável humano corrige a mensagem antes da publicação e verifica o resultado. Se a publicação já ocorreu, registre o SHA e encaminhe o caso ao mantenedor. A reescrita de histórico compartilhado exige coordenação, backup e conferência da árvore antes de republicar.

## Convenções do repositório

- **Branches:** mantenha somente `master` neste repositório. Contribuições externas podem vir de um fork.

- **Idioma:** escreva a documentação e os artigos em **português do Brasil** por padrão. Mantenha versões equivalentes em inglês e espanhol. Escreva código, identificadores e comentários de código em **inglês**. Use português do Brasil nas mensagens de commit.
- **Mensagens de commit:** *Conventional Commits* (`feat`, `fix`, `docs`, `chore`, `test`, `refactor`), com corpo explicando **por que** a mudança existe, não apenas o que mudou.
- **Segredos:** nunca commite credencial real. Só arquivos `.example` são versionados; a cópia ativa fica no `.gitignore`. O validador recusa um token real dentro de um template.
- **Artigos:** o bloco `json` de configuração publicado em um `ARTICLE.md` deve ser **idêntico** ao arquivo `.example` correspondente — `make valida-consistencia` verifica isso.
- **Validação didática:** preserve a voz do artigo e explique o problema, o mecanismo e seus limites. Na seção `Show-Me-The-Code`, dê ao leitor um teste reproduzível com entrada, ação, resultado esperado e o que esse resultado permite concluir. Use casos controlados para asserções determinísticas e identifique as verificações que dependem de modelos ou serviços. Mantenha os mesmos comandos e resultados nos três idiomas.

Leia também as [instruções compartilhadas dos agentes](.pbai4devs/INSTRUCTIONS.md).
