# AIN-S02.1-RAT-CIERRE — ratificación documental (2026-12-28 Lima)

Base exacta c954c971f35e53b1bb768951459dda12196b1af1, árbol 44cbf677144ff37f8b0265a76216764288cf35c5; run 52420191155, Ubuntu 162153886621 y Windows 162153886165, PASS bilateral 518 controles, C01 93/416/6. La autoridad es la respuesta literal [C01](../../continuidad/fuentes/AIN-S02-1-DP-R1_RESPUESTA.md), el [plan prospectivo](../../continuidad/planes/AIN-S02-1-DP-R1.json) y [su cierre](../../continuidad/cierres/AIN-S02-1-DP-R1.json). Los seis DP quedan expresamente ratificados; el contrato candidato histórico AIN-S02_1_DISENO.md se conserva byte a byte. Cierre de fase condicionado a PQA bilateral del SHA exacto de este checkpoint. No es aceptación funcional.

| ID | Disposición ratificada | Criterio |
|---|---|---|
| DP01 | 108 propiedades + 80 descripciones de flags como evidencia candidata, sin exhaustividad ni identidad interna demostrada | CA03 |
| DP02 | Property ID opaco y estable; clave entidad + literal exacto + discriminador acreditado; ocurrencias de opción separadas, no enums inferidos | CA01/03 |
| DP03 | Contexto AI/familia/elevación separado de identidad; coincidencia explícita, no herencia ni clasificación implícita | CA01/05 |
| DP04 | Ejes independientes de disponibilidad, aplicabilidad, valor, evidencia/verificación y efecto; cero, false, None nativo, ausencia, desconocido, no aplicable y pendiente distinguibles | CA02/05 |
| DP05 | Fuente y orden inmutables, correcciones como revisiones, donante vs adaptación, lectura de revisión solicitada | CA02/03 |
| DP06 | Diccionario central compartido y versionado en SQLite maestro, separado del payload Candidate, JSON de intercambio; DDL y migración reservados a autorización posterior | CA01/05 |

B01 identidad interna/bit de duplicados; B02 unidades/factores sin acreditar; B03 evidencia funcional Map Theme G1; B04 efecto contextual y Double Length, propietario AIN-12C; B05 consumidores futuros: todas conservadas. CA04/06/07/08 no reabiertos. 13 ratificaciones S02.0, 518 controles, schema_version 2, código, pruebas, main, PR #9 y reservas intactos. No iniciar implementación, S02.2, AIN-S04 ni AIN-04 ni fusionar PR #9.

## Preparación opcional de evidencia ModTools (no ejecución de etapas posteriores)

El addon donante previo contiene siete archivos; Master_v2, Lanes, LaneProps, Nodes y Segments ya contienen valores raw y relaciones básicas, pero no prueba identidad interna de enums, unidad o efecto. No repetir la exportación completa existente. Prioridad B01: inventario de tipos/campos reales y constantes enum/flags con nombre literal, tipo cualificado, valor numérico decimal/hex exacto, aliases sin deduplicar e indicación de [Flags] cuando observable; por separado campo propietario, tipo declarado/real y contexto. Exportar únicamente desde instancia local autorizada, sin modificar prefabs, sin decompilación masiva ni código del juego. No afirmar identidad interna por coincidir textos. B02: raw de campos ambiguos (Max Slope, SpeedLimit, offsets) y controles comparables editor/juego con unidad mostrada, versión y evidencia; no inferir factor. B03: mismo prefab/shader, mapas _r/_p, tema y configuración comparable, observación visual registrada; no extraer texturas para publicación. B04: muestra controlada de cinco familias, AI y elevaciones reales, valores y ausencia de campos, sin extrapolación; Double Length/Double Decker como observaciones separadas, sin iniciar AIN-12C. B05 consumidores es reserva de integración, no se resuelve por dump. Registrar metadatos versión CS1/ModTools, DLC, mods/assets, entorno Asset Editor/juego, fecha, método y SHA-256. Adjuntos privados por separado; no publicar donantes en el repositorio. La preparación no levanta ninguna reserva ni autoriza S02.2.

## PQA sucesor

Entrada C01 93/416/6; salida 93/416/0, los seis IDs del mismo plan exacto, no seis registros nuevos. Reproducir PQA S02.1 completo desde el checkpoint exacto de espera con clon hermano (conserva 518 controles), comparar inventario, huellas y cierre individual. La pregunta adicional del propietario se conserva como texto, no decisión. No alterar fuentes, planes, cierres previos ni perfil histórico. Exigir salida Ubuntu y Windows en SHA exacto.
