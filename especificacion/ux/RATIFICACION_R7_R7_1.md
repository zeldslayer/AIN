# R4 — R7 y R7.1 ratificadas; historial del contrato mínimo

> Estado operativo único: `INICIO_SIGUIENTE_CHAT.md` (R4.4b). Los checkpoints anteriores consignan el estado en su fecha; no sustituyen R7/R7.1 ni reabren decisiones.

Fuente de aprobación: mensaje del propietario «Apruebo R7, continuemos» (20-12-2026), respuesta a la propuesta R7 del turno anterior. R1–R6 preservadas.

## Disposición aprobada
Delimitar contrato mínimo verificable de recuperación y estado de borradores; mantener bloqueo S06→26A hasta definición y ratificación del contrato; no exigir temas, atajos ni preferencias para iniciar 26A una vez satisfecho el contrato; mantener integración completa S06→32 y demás dependencias. No equivale a autorización de implementación.

## Contrato presentado para ratificación específica (histórico; aprobado por R7.1)
Fuentes: AIN-S06 (RC-026, RC-027; P79), AIN-26A (US-097, RC-102, CV-13; P73/P79/P135/P155), AIN-32. No se define API ni almacenamiento.

| Caso | Entrada y acción | Resultado observable requerido |
|---|---|---|
| R7-C1 | Revisión confirmada A; editar sin confirmar | Borrador distinguible de A; indicador de cambios pendientes; A intacta |
| R7-C2 | Cierre inesperado con borrador disponible; reabrir | Se ofrece recuperación; no se sustituye silenciosamente A |
| R7-C3 | Recuperar borrador asociado a candidato existente | Se conserva identidad del candidato y referencia a revisión base; no se presenta borrador como revisión confirmada |
| R7-C4 | Confirmar o cancelar edición | Estado pendiente coherente con resultado; historial confirmado preservado; confirmación sujeta a contrato de revisiones de 26A, no se exige implementarlo en S06 |
| R7-C5 | No existe borrador recuperable | No se inventa borrador ni se altera revisión confirmada |

Proveedor S06: estado y recuperación; consumidor 26A: referencias versionadas, transacción e historial. S03 y 19A conservan sus bloqueos. S06 completo sigue siendo requisito de AIN-32. Evidencia futura: casos reproducibles con estado inicial/final y referencias de identidad; no ejecutados. El hito no constituye unidad ejecutable adicional. Tras ratificación específica, actualizar condición de arista sin perder integración final; hasta entonces grafo intacto.

## Reserva de continuidad histórica (superada por R4.3)
Base materializada R2, no R3ABCD. Los cuatro informes R3 están localizados como referencias de Biblioteca, no como bytes incorporados. No reconstruirlos ni sustituir checkpoint posterior. Este suplemento conserva aprobación nueva y propuesta de contrato; debe fusionarse sobre R3ABCD verificado. RI-06/07/11/13 y cierre integral siguen pendientes. No implementación.

## Ratificación definitiva del contrato
Fuente: mensaje del propietario «R7.1 Si lo apruebo.» en respuesta a R7-C1–C5. Los cinco casos quedan ratificados. La reserva anterior es histórica: base actual R3ABC verificada; R3-D no incorporado.


## R4.3 — estado histórico
R3ABCD recuperado y fusionado con R7/R7.1. Consultar `especificacion/ux/R4_REEVALUACION_RI.md` y `especificacion/ux/R4_4_INDICE_COMPLETO.md`. WF-UX-08 abierto, SPEC candidata. Las reservas anteriores sobre ausencia de R3-D son históricas. No iniciar implementación.
