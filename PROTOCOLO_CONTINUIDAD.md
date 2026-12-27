# Protocolo obligatorio de continuidad documental

1. Antes de cerrar cada sesión, guardar preguntas, respuestas literales, correcciones y ratificaciones con identificador estable y referencia a fuente. Separar propuesta, ratificación, sustitución y evidencia de ejecución.
2. Conservar fuentes originales completas (incluidos adjuntos disponibles), no solo resúmenes. Si no se dispone de bytes, registrar el faltante y no declarar cierre íntegro.
3. Mantener un índice de decisiones, requisitos, criterios y tickets; cada cambio debe indicar propietario y dependencias. Registrar contradicciones y decisiones sustituidas sin borrar historia.
4. Generar un paquete autocontenido con mapa, tracker, contratos, fuentes, registro, instrucciones de inicio y manifiesto SHA-256. Verificar CRC, hashes, referencias y cobertura de IDs antes de entregar.
5. El siguiente chat debe validar el manifiesto y leer el estado de pendientes antes de trabajar. No depender del historial accesible por memoria ni de enlaces a archivos de otra sesión.
6. Si falla un control, marcar el paquete parcial, explicar el bloqueo y conservar lo recuperado. Nunca reconstruir textos ausentes ni autorizar implementación por cierre documental.

7. Aplicar la puerta obligatoria [CONTROL_CALIDAD.md](CONTROL_CALIDAD.md) en entrada y salida de cada fase. Ante defecto, señal roja, corrección, regresión y dos ejes de revisión; sin PASS de salida no se habilita la fase siguiente.

AGENTS.md activa este protocolo para cada agente que trabaje en el proyecto.

## C01 — control acumulativo de evidencia
Antes de presentar cualquier bloque nuevo y al recibir su respuesta, ejecutar [continuidad/README.md](continuidad/README.md), incluidos los checkpoints de espera y cierre por lote. C01 integrado en PQA-01 entrada/salida; si el plan no está persistido o la respuesta no está incorporada, detener la siguiente ronda. Toda corrección se añade como registro nuevo. Mantener el ZIP y hash anterior y guardar una copia independiente.

## Disposición histórica RI11-M04
M04 resuelta por aprobación literal A. Se acepta evidencia retrospectiva, sin acreditar presellado ni autenticidad ausentes. Conservar fuentes y respuestas, no reconstruir enunciados faltantes ni repetir ratificaciones. Exigir C01 prospectivo antes de presentar cada nueva ronda. La propia aprobación M04 se registra retrospectivamente. No equivale a aceptación funcional.
