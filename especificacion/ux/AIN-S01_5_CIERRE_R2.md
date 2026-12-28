# AIN-S01.5-CIERRE-R2 — suficiencia documental posterior a F01

Base 9d8cfd4d3a9a53130ab62dd1061dd1289df45013; CI 52381768433, ambos jobs PASS. F01 resuelta: conexión temporal cerrada y commit/rollback preservados; 108 producto + 243 controles = 351 por plataforma; C01 82/374/0. La evidencia roja original permanece en su rama y extracto F01.

Autoridad: AIN-S01-RATIFICACION_PROPUESTA.md (CA06/09); AIN-S01_5_PLAN.md, AIN-S01_5_RATIFICACION.md (DP01 Sí, DP02 A, DP03 A, DP04 Sí); Issue #4.

| Caso | CA | SC | Dictamen | Evidencia y frontera |
|---|---|---|---|---|
| T05-01 | CA06 | SC01, SC02 | PASS | Cinco contratos, cuatro divisiones y neutral; Props/Decals no son familias; rechazo inválidos. |
| T05-02 | CA06 | SC01, SC02 | PASS | Misma consulta comparativa, HW semiancho/Corner Radius, PW aplicable/raw_only, W/C no aplicables a Quays; consulta sin escritura. |
| T05-03 | CA06 | SC02 | PASS | Flood Walls/Canals semiancho y PW raw; Fences HW/PW/W/C desconocidos; Ground ausente, sin motor auxiliar. |
| T05-04 | CA06, CA09 | SC01, SC02 | PASS | Ground sólo división real Roads y contexto Roads; W y diagnóstico PW exactos, familia ausente intacta; aux no Ground. |
| T05-05 | CA09 | SC01, SC03, SC05 | PASS | Cinco AS, dos revisiones cada uno, cinco referencias sintéticas no vacías sembradas en SQLite real; get/active/payload y estado Calificado histórico intactos. |
| T05-06 | CA09 | SC03 | PASS | Ausencia histórica distinta de desconocido, pendiente y no aplicable; Datum completo y gate sin certificación. |
| T05-07 | CA09 | SC03 | PASS | None/vacío/FIELD_ABSENT y fuente conservados, concordancia literal/caso diferente, conflicto prevalece; familia y contexto independientes, nunca certificado. |
| T05-08 | CA06, CA09 | SC01, SC04 | PASS | Revisión real exacta, rechazo inexistente/fabricada/ajena y payload bool/int distinto; N/S/W contextual y variante explícita; no generar niveles auxiliares. |
| T05-09 | CA09 | SC05 | PASS | Cinco familias; editor vial disponible sólo en ámbito vial, manual_future no producción; destinos S02/S05/07B–E/AIN-18/26A y alcances intactos. |
| T05-10 | CA06, CA09 | SC01, SC02, SC03, SC04, SC05 | PASS | Alternancia repetida en cinco familias y neutral; AS/revisión/payload, Ground, evidencia/referencias, publicación e historial preservados; variantes no persistidas por inspección de consulta read-only + prueba de declaración (sin aserción de relectura tras declaración), Props/Decals no reclasificados. |

## Dictámenes
- CA06: suficiente en ámbito S01.5. SC01/02 comparten consulta, no lógica de familia ni recursos. SC04 mantiene declaraciones de revisión, no crea niveles.
- CA09: suficiente en ámbito S01.5. SC03/04/05 devuelven datos/estados/observaciones y obligación futura, no certifican compatibilidad ni ejecutan producción.
- DP01–DP04: conservadas; única interfaz read-only, Catalog real, no migración SQLite 2 ni cambio de UI/producto. T05-10 se acredita por composición de casos de alternancia/preservación más declaración explícita: no se afirma una prueba única que ejercite todas las combinaciones.
- S01.5 candidato a cierre documental con 10/10 casos automatizables PASS; requiere PQA sucesor exacto Ubuntu/Windows. No es aceptación global S01 ni validación manual o nativa.

## Reservas y continuidad
T04-09 de S01.4 sigue reservado a S01.6: Windows real, área cliente efectiva 1100×650 y redimensionado; Linux Qt offscreen 1100×711 efectivo al solicitar 1100×650. Fallo: No alcanzar 1100×650 efectivos, recorte, control inaccesible o pérdida de estado. Evidencia: Tamaño solicitado/efectivo, DPI/escala, capturas cinco contextos y neutral; legibilidad, selector y borrador. F03 histórica no bloqueante, no reabierta. S01, Issue #4 abiertos; PR #7 borrador sin cambios; main intacto. No iniciar S01.6/AIN-04 ni fusionar.
