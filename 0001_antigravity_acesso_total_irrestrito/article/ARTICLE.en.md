# Google Antigravity permissions for coding projects

[Português (Brasil)](ARTICLE.md) · **English** · [Español](ARTICLE.es.md)

> **Compatibility.** The original Portuguese publication records a historical permission configuration. This edition uses the current controls for local coding work. [Google Antigravity permissions](https://antigravity.google/docs/permissions).

Use the workspace permission controls to keep reviews manageable during local coding tasks. The IDE and CLI expose their own controls, so confirm the selected mode for each surface you use.

## Prerequisites

- [Google Antigravity](https://antigravity.google/download) for the permission exercise. Choose the installer for your operating system.
- A disposable local workspace containing a small sample file. The exercise works with a plain text file.

## Choose the policy for the workspace

Agent sessions can read files, propose changes, call tools, and request terminal commands. The permission preset controls what requires review. Start with the project setting and use the session picker, where available, to confirm which mode applies. Your organization may manage some policies. [Project presets and supported actions](https://antigravity.google/docs/permissions).

| Situation | Settings to check |
| --- | --- |
| Sandbox available for a disposable local workspace | In the app, `Default` runs terminal commands inside the sandbox and asks for actions that need to run outside it. Workspace and temporary directories form the working boundary. |
| Explicit review for each terminal action | `Request Review` asks for terminal commands. Its workspace file access and available tools are documented separately. |
| CLI session | Check the active execution mode and terminal policy in the installed CLI. Review the IDE and CLI independently. |

## Verify the action and its target

A long coding task can involve both routine edits and operations with wider impact. Review the exact path, command, tool, or domain in a prompt before allowing it. Treat network access, dependency execution, and activity outside the project as separate decisions. Use a small workspace and synthetic data for a first run. Keep credentials outside the workspace.

The original study examined where settings were stored on macOS, Linux, and Windows, how allow, ask and deny were matched, and how scripts detected and restored local configuration. Those observations belong to the tested release. The current documentation describes presets, explicit matching rules, precedence, and terminal isolation for each surface. [Current Google policy reference](https://antigravity.google/docs/permissions).

## Check evidence in the right environment

Tests that simulate configuration paths establish what a script reads and writes. A disposable workspace demonstrates what the installed app actually permits. Inspect the resulting diff and exercise an operation that triggers review before trusting a new configuration in a real project. [Review changes in separate Git worktrees (PT-BR)](../../0008_claude_code_worktrees/article/ARTICLE.md).

## Show-Me-The-Code

### Option 1. Follow the module guide

[Module guide](../README.en.md).

### Option 2. Try in an isolated environment

Use a controlled project and compare the result with the exercise steps. [Practical example](../examples/README.en.md).

### How to verify the result

The tests construct temporary configuration files for all three operating systems. They check that simulation leaves files intact and restoration recovers the fixture configuration. Verify the installed client’s version-specific permission behavior in a test environment.

[Test source](../src/test_permissions.py)

Run from the repository root.

```bash
python3 0001_antigravity_acesso_total_irrestrito/src/test_permissions.py
```

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
