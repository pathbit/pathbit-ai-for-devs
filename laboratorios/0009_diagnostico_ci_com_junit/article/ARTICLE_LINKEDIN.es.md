# Cómo leer la evidencia de un CI que falla

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE_LINKEDIN.en.md) · **Español**

![Los informes JUnit resultan en aprobación, fallo o evidencia insuficiente](https://raw.githubusercontent.com/pathbit/pathbit-ai-for-devs/master/laboratorios/0009_diagnostico_ci_com_junit/assets/es/00_cover_ci_junit.png)

Un job registró una aserción fallida y otro se quedó sin XML. ¿Qué necesita cada uno para poder avanzar?

## Requisitos

Python. Consulta [requisitos y descargas](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/README.es.md#requisitos).

El resumen del artículo 0009 parte de la lista de jobs obligatorios. Lee XML locales, cuenta los casos y registra cada resultado. El código 0 exige evidencia de aprobación en todos. Un fallo observado devuelve 1. La evidencia insuficiente sin fallo registrado devuelve 2.

## Qué muestra el laboratorio

En el caso con fallo, el JSON mantiene `test-failures` para `api` y `missing-report` para `storage`. El primero apunta a la aserción. El segundo apunta a la recolección de evidencia. La automatización conserva los dos hechos en un mismo resumen.

Vincula el hallazgo con el commit y el identificador de ejecución. En una revisión asistida por agentes, comparte el motivo, el artefacto y la información que aún falta.

## Show-Me-The-Code

### Opción 1. Sigue la guía de ejecución

[Guía de ejecución](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/README.es.md)

### Opción 2. Reproduce el caso aislado

[Ejemplo práctico](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/examples/README.es.md)

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE.es.md)

### Cómo comprobar el resultado

Dos informes completos y aprobados permiten pasar. Si falta un informe, el resultado es inconcluso. Si el informe disponible registra un fallo, ese fallo prevalece aunque falte el otro archivo. Así la falta de evidencia nunca se convierte en aprobación.

Consulta el procedimiento y el resultado esperado en el [artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0009_diagnostico_ci_com_junit/article/ARTICLE.es.md#cómo-comprobar-el-resultado).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
