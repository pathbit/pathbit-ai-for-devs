# Laboratorios complementarios

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Estos ejercicios aplican contratos, revisión, fixtures y prácticas de fiabilidad a cambios pequeños que puedes ejecutar localmente.

Instala [Python 3.10 o posterior](https://www.python.org/downloads/) y [Git](https://git-scm.com/downloads/). El control del Agregador también utiliza [Node.js 22 con npm](https://nodejs.org/en/download).

- [Control de release con criterios de aceptación ejecutables](0006_gate_de_release_de_contratos/README.es.md)
- [Revisión de Git con alcance verificable](0007_revisao_git_com_escopo/README.es.md)
- [Fixtures reproducibles para pruebas de integración](0008_fixtures_reproduziveis/README.es.md)
- [Diagnóstico de CI con informes JUnit](0009_diagnostico_ci_com_junit/README.es.md)
- [Contexto mínimo para tareas de agentes](0010_contexto_minimo/README.es.md)
- [Registros de herramientas con campos limitados](0011_logs_sem_dados_sensiveis/README.es.md)
- [Reproducción de llamadas a herramientas](0012_replay_de_ferramentas/README.es.md)
- [0013 - Compatibilidad de contratos de herramientas](0013_contratos_de_ferramentas/README.es.md)
- [0014 - Reintentos sin duplicar efectos](0014_retentativas_idempotentes/README.es.md)
- [0015 - Ejecución en sombra para comparar decisiones de agentes](0015_execucao_em_sombra/README.es.md)

## Cómo comprobar los ejercicios

Ejecuta las pruebas locales desde la raíz del repositorio.

```bash
python3 tools/test_engineering_articles.py -v
python3 tools/test_reliability_articles.py -v
```

Ambas suites deben terminar con `OK`.

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
