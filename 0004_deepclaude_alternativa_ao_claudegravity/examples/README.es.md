# Ejemplo práctico

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

## Requisitos previos

- [Python 3.10 o posterior](https://www.python.org/downloads/) para el verificador local.
- Para peticiones en línea, [Claude Code](https://code.claude.com/docs/en/setup) y una clave autorizada de [DeepSeek Platform](https://platform.deepseek.com/sign_in) u [OrcaRouter](https://www.orcarouter.ai/login). Comprueba disponibilidad, datos permitidos y facturación antes de la primera petición.

## Inicio rápido

Elige un proveedor según su documentación actual. En los siguientes comandos se usa el ejemplo de DeepSeek. Para probar OrcaRouter, elige `settings.local.json.orcarouter.example` como archivo de origen y usa la credencial de ese proveedor.

```sh
cd 0004_deepclaude_alternativa_ao_claudegravity/examples
cp .claude/settings.local.json.deepseek.example .claude/settings.local.json
```

En PowerShell, usa la orden equivalente.

```powershell
cd 0004_deepclaude_alternativa_ao_claudegravity/examples
Copy-Item .claude/settings.local.json.deepseek.example .claude/settings.local.json
```

Configura `ANTHROPIC_AUTH_TOKEN` en la copia local ignorada. Conserva la plantilla original con su valor ficticio. Comprueba el modelo desde tu cuenta y que la base coincida con el endpoint Messages del proveedor. Revisa los permisos del espacio desechable antes de iniciar la sesión.

Comprueba que el JSON local se pueda leer. En PowerShell, usa `py -3` donde aparece `python3`.

```sh
python3 -c "import json; json.load(open('.claude/settings.local.json', encoding='utf-8'))"
```


```sh
claude --settings .claude/settings.local.json -p "Reply with one word: OK." --max-turns 1
```

Para la verificación opcional en vivo, vuelve a la raíz del repositorio y ejecuta el comando siguiente. Envía una petición que cuenta para tu cuota.

```sh
python3 0004_deepclaude_alternativa_ao_claudegravity/src/verify_deepclaude.py --online
```

Si difieren la lista de modelos o el comportamiento de la CLI, anota la versión de Claude Code y la ruta del proveedor. Una respuesta de texto confirma inferencia básica para esa cuenta y momento. Comprueba streaming y llamadas inocuas de herramientas por separado cuando corresponda.

[Guía del módulo](../README.es.md) · [Artículo completo](../article/ARTICLE.es.md)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
