# Ejecución en sombra para comparar decisiones de agentes

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Una versión nueva sigue respondiendo muchas consultas, pero ahora propone una acción donde la versión actual espera revisión. Antes de exponer sus decisiones, mide qué comportamientos cambian, en qué casos y con cuánta evidencia.

## Requisitos obligatorios

Instala [Python 3.10 o posterior](https://www.python.org/downloads/). La CLI usa la biblioteca estándar y funciona sin conexión. En Windows, usa `py -3` en lugar de `python3`.

## Empareja las decisiones principal y candidata

El laboratorio usa dos grabaciones con los mismos identificadores de caso. Compara la acción y el destino de cada propuesta. El informe solo muestra IDs sintéticos y razones de divergencia. En producción, usa entradas aprobadas para la muestra. Envía la decisión principal al flujo real y deja la candidata en un entorno que solo registre intenciones.

## Mide ausencia y diferencia por separado

El acuerdo se calcula con los pares. Las decisiones ausentes tienen una lista propia. Si no hay pares, la tasa queda indefinida. Revisa las diferencias con criterios etiquetados. La versión principal sirve de referencia y también puede equivocarse.

## Revisa los desacuerdos antes de decidir la publicación

En `requires-review`, la versión candidata pasa de abstenerse a proponer una acción. En `inventory`, ambas proponen una acción, pero cambia el destino. Si el primer caso exige revisión humana, su impacto es distinto del segundo, que puede enviar la decisión a otro equipo. Antes de elegir un umbral de publicación, define qué discrepancias requieren revisión individual y qué cobertura mínima permite interpretar la muestra.

## Show-Me-The-Code

### Opción 1. Ejecuta con la guía del laboratorio

[Guía del laboratorio](../README.es.md)

Hay cuatro casos en la versión principal y tres comparables. Uno coincide, dos difieren y `pending` está ausente. El denominador del acuerdo es tres.

### Opción 2. Comprueba el caso aislado

Ejecuta desde la raíz del repositorio.

```bash
python3 tools/test_reliability_articles.py -k shadow
```

[Código del laboratorio](../src/compare_decisions.py) · [Pruebas automatizadas](../../../tools/test_reliability_articles.py) · [Ejemplo práctico](../examples/README.es.md)

### Cómo comprobar el resultado

Vacía una copia de la grabación de sombra. El acuerdo debe ser `null` y todos los casos deben aparecer como ausentes. Es el resultado esperado cuando la muestra no permite comparar.

## Referencias y continuación

[Capítulo anterior](../../0014_retentativas_idempotentes/article/ARTICLE.es.md) · [Amazon SageMaker AI · Shadow tests](https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html) · [Continúa en el catálogo de la serie](../../../README.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
