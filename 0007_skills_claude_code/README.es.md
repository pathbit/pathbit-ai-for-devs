# Skills de proyecto en Claude Code

[Português (Brasil)](README.md) · [English](README.en.md) · **Español**

Versiona un flujo para localizar rutas, redactar propuestas y definir criterios de aceptación. Ejecuta la misma Skill para una función nueva y para otra que el panel ya ofrece.

## Inicio rápido

### Requisitos previos

- Una sesión autenticada de Claude Code, Git y Python 3.10+.
- Node.js 22 para ejecutar la suite del Agregador cuando quieras verificar una implementación.

### Instala la Skill en la copia del proyecto

Ejecuta estos comandos desde la raíz del repositorio.

```bash
repo="$PWD"
lab=$(mktemp -d)
python3 tools/prepare_aggregator_lab.py "$lab/app"
cd "$lab/app"
mkdir -p .claude/skills
cp -R "$repo/0007_skills_claude_code/examples/.claude/skills/planejar-mudanca" .claude/skills/
git init -b main
git add .
git commit -m 'Record aggregator and planning skill baseline'
git status --short
claude --permission-mode plan
```

Sigue la [guía con dos peticiones](examples/prompts.es.md). Comprueba la ruta, los archivos citados y los criterios de aceptación. Compara la propuesta con el código y confirma que `git status --short` sigue limpio al salir. Para realizar el cambio, incorpora la propuesta aprobada al flujo de especificación del proyecto.

Para comprobar la diferencia entre el tamaño de la página, las coincidencias de la búsqueda y el total de la categoría, ejecuta el [ejercicio de las cuatro consultas](examples/README.es.md#reproduce-los-cuatro-recuentos). Este paso solo usa la API local y los datos de demostración.

## Material del módulo

- [Artículo completo](article/ARTICLE.es.md)
- [Archivos y guía del ejercicio](examples/README.es.md)
- [Artículo para LinkedIn](article/ARTICLE_LINKEDIN.es.md)
- [Publicación para LinkedIn](article/POST_LINKEDIN.es.md)
- [Figuras y guía del ejercicio](assets/figuras.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
