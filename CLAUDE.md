# Instruções do projeto

As regras deste repositório valem para qualquer agente de código e estão em **[AGENTS.md](./AGENTS.md)**. Leia esse arquivo antes de trabalhar aqui.

Este arquivo existe porque o Claude Code carrega `CLAUDE.md` e, quando os dois arquivos existem no mesmo diretório, **não** carrega o `AGENTS.md`. As três regras inegociáveis estão repetidas abaixo para não dependerem de uma leitura extra; o `AGENTS.md` é a fonte completa.

---

## Regras de autoria

**1. Agentes de código nunca assinam commits.** Isso inclui assinatura GPG ou SSH, `Co-Authored-By` de agente, `Claude-Session`, `Generated-by`, `AI-Generated`, `Assisted-by` e links de sessão. A mesma regra vale para atribuições a agentes em tags, releases e descrições de PR.

**2. Preserve a identidade humana.** Use a identidade Git do responsável pelo trabalho. Quando uma branch exigir assinatura criptográfica, o mantenedor humano assina.

**3. Contas de agentes ficam fora da lista de colaboradores.** A instalação de um aplicativo com permissão de escrita exige autorização explícita do responsável pelo repositório.

## Verificação local

```bash
make setup
make valida-consistencia
```

Consulte as instruções de configuração e correção de mensagens em [AGENTS.md](./AGENTS.md).

## Convenções

Português em artigos, documentação, comentários e mensagens de commit. *Conventional Commits*, com o corpo explicando **por que** a mudança existe. Nenhuma credencial real versionada: só arquivos `.example`.

Leia também as [instruções compartilhadas dos agentes](.pbai4devs/INSTRUCTIONS.md).
