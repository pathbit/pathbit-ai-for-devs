# Ejemplo práctico - Reintentos sin duplicar efectos

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

Ejecuta desde la carpeta del laboratorio.

```bash
python3 src/retry_tool.py
```

Los casos de fallo siguientes devuelven el código 1 de forma intencionada.

```bash
python3 src/retry_tool.py --attempts 1
python3 src/retry_tool.py --scenario unavailable
```

El escenario predeterminado confirma en dos intentos y guarda una reserva. Con un intento, devuelve `unconfirmed` aunque haya un efecto. Con `unavailable` también devuelve `unconfirmed` y el simulador registra cero efectos.

Compara ambos resultados inconclusos. El laboratorio conoce el número de escrituras. En producción, decide al obtener el comprobante o el estado y conserva el identificador durante la investigación.

[Guía del laboratorio](../README.es.md) · [Artículo completo](../article/ARTICLE.es.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
