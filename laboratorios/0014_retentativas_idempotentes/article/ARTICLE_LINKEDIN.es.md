# Reintentos sin duplicar efectos

[Português (Brasil)](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/ARTICLE_LINKEDIN.es.md)

Un agente solicita una reserva de inventario y se agota el tiempo de espera. La reserva podría existir. Si el agente genera un ID nuevo al reintentar, la herramienta puede contar la misma intención dos veces.

## Requisitos obligatorios

Instala [Python 3.10 o posterior](https://www.python.org/downloads/). La CLI usa la biblioteca estándar y funciona sin conexión. En Windows, usa `py -3` en lugar de `python3`.

## Conserva el identificador entre intentos

El cliente elige un ID por intención y lo reutiliza mientras busca confirmación. En el caso predeterminado, la herramienta guarda una reserva y pierde el comprobante. La segunda llamada recupera el ID registrado. Si la cantidad cambia para ese mismo ID, hay un conflicto.

## Deja abiertas las operaciones sin confirmación

El ejemplo limita las llamadas y devuelve `unconfirmed` cuando se agota el presupuesto. Compara una respuesta perdida tras escribir y una herramienta indisponible antes de escribir. Ambos resultados son inconclusos para el cliente. Un servicio real puede consultar el estado por el mismo ID y aplicar plazos y límites de reintento.

## El mismo timeout puede ocultar dos estados

Con `--attempts 1`, la herramienta guarda la reserva y se pierde la confirmación. Con `--scenario unavailable`, la reserva nunca se guarda. Ambas rutas devuelven `unconfirmed`. El campo `effects` permite ver la diferencia en el simulador. En producción, consulta un comprobante confiable con la misma clave antes de afirmar que la reserva existe o repetirla como operación nueva.

## Show-Me-The-Code

### Opción 1. Ejecuta con la guía del laboratorio

[Guía del laboratorio](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/README.es.md)

El escenario predeterminado confirma en dos intentos y guarda una reserva. Con un intento, devuelve `unconfirmed` aunque haya un efecto. Con `unavailable` también devuelve `unconfirmed` y el simulador registra cero efectos.

### Opción 2. Comprueba el caso aislado

Ejecuta esta prueba desde la raíz del repositorio.

```bash
python3 tools/test_reliability_articles.py -k retry -k unconfirmed -k idempotency
```

[Pruebas automatizadas](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/tools/test_reliability_articles.py)

### Cómo comprobar el resultado

Compara ambos resultados inconclusos. El laboratorio conoce el número de escrituras. En producción, decide al obtener el comprobante o el estado y conserva el identificador durante la investigación.

[Artículo completo](https://github.com/pathbit/pathbit-ai-for-devs/blob/master/laboratorios/0014_retentativas_idempotentes/article/ARTICLE.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
