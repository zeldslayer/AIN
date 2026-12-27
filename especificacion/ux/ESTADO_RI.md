# Estado RI — auditoría actual

> **Estado vigente:** WF-UX-08 cerrado exclusivamente en planificación por WF-UX-08-CIERRE. RI-14 y RI-11/13 cerrados documentalmente; RI-06/07 con reservas históricas ratificadas; M04 preservada. SPEC-001 v1.1 definitiva para planificación. 129 obligaciones funcionales vigentes, 0 aceptaciones funcionales de esas obligaciones. 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones intactos. AIN-01/02 cerrados, AIN-03 protegido; ninguna nueva ejecución autorizada. Consultar `INICIO_SIGUIENTE_CHAT.md` (desde raíz). Los estados de fase anteriores son históricos; las obligaciones no sustituidas permanecen vigentes.

## Matriz vigente ratificada por WF-UX-08-CIERRE

Rutas UX relativas a especificacion/ux/ salvo indicación.

| RI | Criterio original | Decisiones | Dictamen | Evidencia y límite |
|---|---|---|---|---|
| RI-01 | Conservar los 32 identificadores originales. | P166/P194 | Conforme | DEPENDENCIAS.json: conjunto AIN-01–32 completo (32/32); nueve agregadores preservan identidad, no son ejecutables. |
| RI-02 | Preservar AIN-01 y AIN-02 cerrados. | P167/P194 | Conforme | Ambos closed, autorización historical-completed; huellas de ambos tickets intactas. No se reabrieron ni repitieron pruebas. |
| RI-03 | Proteger el alcance de AIN-03. | P168/P195 | Conforme | AIN-03 in-progress, existing-authorization-only-no-execution-this-session; ticket y código protegidos coinciden con baseline. Aceptación Windows v1.100 (30/30 y control manual) sigue pendiente, fuera del cierre documental. |
| RI-04 | Asignar propietarios a las capacidades transversales. | P170/P194 | Conforme | AIN-S01–S06 presentes, objetivos, casos y dependencias definidos. R3A y ratificaciones R7/R7.1; capacidad S01 levantada para planificación, no demostrada funcionalmente. |
| RI-05 | Separar los cinco editores especializados. | P172/P184/P185 | Conforme documental | CONTRATO_MODELO_DOMINIO.md, CONTRATO_UI_UX.md, AUDITORIA_SEMANTICA_FRONTERAS.md, R3B/C y tickets: Roads en núcleo vial, 07B Quays, 07C Flood Walls, 07D Canals, 07E Fences. AIN-S01 gobierna familia/AI/shader independiente; 07A biblioteca común, no sexto editor. Catálogo/AS comunes; modelos/cálculos/validadores propios. Quays como referencia condicionada a evidencia; comprobar fronteras al implementar. |
| RI-06 | Eliminar dependencias innecesarias. | P182/P194; R1–R5, R7/R7.1, R8 | Cerrado con reserva ratificada | RI06_DICTAMEN_INDIVIDUAL.md, RI06_SUFICIENCIA.md, RATIFICACION_R8.md: cinco integraciones reclasificadas y 159 bloqueos preservados, 137 candidatos sin suficiencia demostrada; 22 restantes conservados. No declarar eliminación exhaustiva. R7-C1–C5 condicionan S06→26A, no alteran extremos del grafo. |
| RI-07 | Mantener las 97 US y los 24 AT trazables. | P188/P189/P194; R9 | Cerrado con reserva histórica | 97/97 US y 24/24 AT, IDs únicos y presentes en su propietario. R3 A–D, RI07_DISPOSICION_INTEGRAL.md y RATIFICACION_R9.md. R9: 301 elementos, 172 E / 96 P / 33 D; 129/129 reservas posteriormente levantadas para planificación por RI-11, ninguna aceptada funcionalmente. |
| RI-08 | Incorporar CV-01–CV-14. | P120/P190/P194 | Conforme documental | 14/14 únicos en propietario; 11 E, 1 P, 2 D históricos. COTEJO_CV_CP_RI_047.md, CONTRATO_VISUAL.md, R3 y RI07_CONTRASTE_RESIDUAL76.md. Casos funcionales futuros preservados. |
| RI-09 | Incorporar CP-01–CP-18. | P162/P190/P194 | Conforme documental | 18/18 únicos en propietario; 15 E, 3 P históricos. COTEJO_CV_CP_RI_047.md, CONTRATO_PRODUCCION_CS1.md, R3 y RI07_CONTRASTE_RESIDUAL76.md. No aceptación de producción real. |
| RI-10 | Recuperar las 104 propuestas históricas. | P192/P194 | Conforme | INVENTARIO_UX_ORIGINAL.md: 104/104 IDs y títulos cotejados exactamente con transcripción; MATRIZ_UX_104.md y RC104: 104/104 RC en propietario. Recuperación no equivale a aprobación de todos los detalles históricos. |
| RI-11 | Consolidar las decisiones ratificadas. | P191/P194; RI11-S18-CIERRE-R2 | Cerrado documentalmente con limitación aceptada | P01–195 presentes en cotejos, SPEC v1.0 protegida, SPEC v1.1 y precedencias complementadas, RI11_G6_01_VIGENTE.json: 129 casos sin reserva de planificación, obligación vigente y aceptación funcional false. RI11_CIERRE_DEFINITIVO.md, S18_R2_DICTAMEN: M01–M03 remediados según expediente, M04 aceptada sin acreditar presellado histórico. |
| RI-12 | Verificar que el grafo de dependencias no contiene ciclos. | P193/P194 | Conforme | Verificador PQA y orden topológico independiente: 64/64 ejecutables, 159 bloqueos, cinco integraciones y gate AIN-32 de siete unidades; 9 agregadores. Sin ciclos ni referencias inválidas. |
| RI-13 | Publicar el tracker Markdown revisado. | P193/P194; RI13-CIERRE | Conforme | RI13_CIERRE.md; .scratch/ain-vanilla-edition/revision_ux/INDICE.md: publicación local ratificada, 73 registros cotejados conforme a expediente y verificador. No publicación externa. |
| RI-14 | Actualizar los archivos de continuidad. | P191/P194; RI14-CIERRE | Conforme | RI14_CIERRE.md, RI14_VALIDACION.md, verificador RI14: 7/7 apuntadores, 21/21 rutas y seis fuentes, SHA y CRC PASS; respaldo físico externo no acreditado y enlaces históricos no auditados exhaustivamente. |
| RI-15 | Mantener la autorización explícita de implementación. | P195/P194 | Conforme (control permanente) | 61 ejecutables not-started/not-authorized, 2 closed/historical-completed, 1 in-progress bajo permiso previo sin ejecución en esta sesión; 9 agregadores no autorizados. WF-UX-08 cerrado documentalmente. No se otorga permiso por cierre documental. |


## Antecedentes históricos

> RI-14: cerrado documentalmente por RI14-CIERRE; estado operativo exclusivamente en `INICIO_SIGUIENTE_CHAT.md` (ruta desde raíz). RI-11 y RI-13 cerrados documentalmente; WF-UX-08 abierto. Los estados de fase, próximos pasos y apuntadores anteriores que siguen son históricos; no reabren decisiones ni habilitan ejecución. Conservar los requisitos normativos no sustituidos.

> HISTÓRICO — Estado operativo único: `INICIO_SIGUIENTE_CHAT.md` (R4.4b). Los checkpoints anteriores consignan el estado en su fecha; no sustituyen R7/R7.1 ni reabren decisiones.

Detalle y evidencia: [COTEJO_CV_CP_RI_047.md](COTEJO_CV_CP_RI_047.md).

- RI-01: 32 IDs originales presentes. Verificar AIN-01–32 en grafo; no equivale a ratificación de detalle.
- RI-02: Estados preservados. AIN-01/02 closed en grafo; no reabrir sin incompatibilidad demostrada.
- RI-03: Protección documental. AIN-03 in-progress; código intacto; aceptación Windows pendiente.
- RI-04: Asignación propuesta. S01–S06 presentes; auditar criterios y dependencias.
- RI-05: Parcial. Cuatro auxiliares separados y Roads en unidades viales; falta auditoría de fronteras.
- RI-06: Pendiente. Aciclicidad no prueba necesidad de aristas; justificar cada dependencia.
- RI-07: Parcial. 97 US y 24 AT con propietarios y cotejos; equivalencia RC/tickets pendiente.
- RI-08: Incorporado documentalmente. 14 CV con casos y propietarios propuestos; integración de tickets pendiente.
- RI-09: Incorporado documentalmente. 18 CP con casos y propietarios propuestos; integración de tickets pendiente.
- RI-10: Recuperación documental. 104 originales y matriz/RC presentes; auditoría semántica pendiente.
- RI-11: Parcial. 195 cotejos presentes; SPEC definitiva y discrepancias pendientes.
- RI-12: Verificado estructuralmente. Comprobar grafo ejecutable sin ciclos ni referencias inexistentes.
- RI-13: Publicado como propuesta. Tracker local presente; publicación definitiva pendiente de auditoría y ratificación.
- RI-14: Actualizado en este paquete. Manifiesto, mapa, ticket e instrucciones actualizados; conservar originales.
- RI-15: Vigente. No autorizar ni ejecutar nuevas unidades; AIN-03 protegido.

## Tramo tracker — parcial
73 registros indexados, obligaciones incorporadas en tickets no protegidos, 164 aristas clasificadas preliminarmente; revisar necesidad individual de D1/D3 y propuestas D2 antes de ratificar. Consultar AUDITORIA_SEMANTICA_TRACKER_073.md, AUDITORIA_DEPENDENCIAS_164.md, MATRIZ_COBERTURA_SEMANTICA.md y DISCREPANCIAS_PENDIENTES_RATIFICACION.md en especificacion/ux. Grafo intacto; no cerrar RI-06/07/11/13 ni iniciar implementación.

Resolución grafo: 47 caminos alternativos revisados con contratos candidatos; RI-06/07/11/13 pendientes de ratificación y validación semántica. No se declara aceptación de producto.

## Reevaluación tras RAT-01
RI-01/02/03 preservados; RI-04 asignación existente, no equivalencia certificada; RI-05 fronteras parciales; RI-06 cinco reclasificaciones ratificadas, necesidad de otras aristas aún candidata; RI-07 cobertura literal 293/293, semántica pendiente; RI-08/09 incorporación documental; RI-10 originales recuperados; RI-11 SPEC pendiente; RI-12 grafo acíclico verificado; RI-13 grafo publicado y ratificado, cierre integral pendiente; RI-14 continuidad actualizada; RI-15 sin autorización nueva.

## Consolidación normativa candidata — tramo vigente
Leer especificacion/AIN_SPEC_v1.1.md, PRECEDENCIA_NORMATIVA.md, DECISIONES_SUSTITUIDAS.md, MATRIZ_TRAZABILIDAD_v1.1.md, DISCREPANCIAS_MATERIALES.md y AUDITORIA_SPEC_v1.1.md. Validar equivalencias semánticas pendientes y criterios RI antes de cierre; no volver a solicitar fuentes ni RAT-01. No iniciar implementación.

## Bloque A — depuración textual US/AT
Registro especificacion/BLOQUE_A_US_AT.md: 97 US y 24 AT contrastados con baseline y cotejos; precisiones R incorporadas en texto, propuestas M/A separadas. No certifica equivalencia semántica integral. Siguiente: bloque B, 34 RC parciales, y después contraste con tickets/RI. No iniciar implementación ni cerrar WF-UX-08.

## Actualización histórica — bloque B
RI-06: R1–R5 ratificadas, 159 bloqueos y cinco integraciones; necesidad residual pendiente. RI-07/11: 34 RC P contrastados como candidatos, ocho resoluciones aprobadas; RC-095 responsabilidad pendiente. RI-13: tracker ratificado, cierre documental pendiente. RI-14: paquete y manifiesto actualizados.

## Estado histórico — bloque C parcial
- RI-01: 32 IDs presentes
- RI-02: AIN-01/02 cerrados
- RI-03: AIN-03 intacto, Windows pendiente
- RI-04: S01–S06 presentes; R6 transversal incorporada
- RI-05: Parcial: fronteras funcionales no certificadas
- RI-06: Parcial: R1–R5 vigentes, necesidad residual no demostrada
- RI-07: Parcial: 293 IDs únicos, equivalencia pendiente
- RI-08: 14 CV referenciados, aceptación no ejecutada
- RI-09: 18 CP referenciados, aceptación no ejecutada
- RI-10: 104 RC conservados, originales en paquete
- RI-11: Parcial: RAT-03 incorporada, depuración semántica pendiente
- RI-12: Orden topológico válido, 159 aristas
- RI-13: Tracker actualizado R6; cierre integral pendiente
- RI-14: Manifiesto e instrucciones actualizados
- RI-15: Sin autorización nueva


## Actualización semántica histórica
Tramo semántico: RI-05 fronteras documentales precisadas en siete unidades; RI-06 necesidad residual pendiente; RI-07/11 contraste parcial, ver AUDITORIA_SEMANTICA_FRONTERAS.md. No cierre.

## Actualización residual — checkpoint R2
RI-06: registro de 159 bloqueos y cinco integraciones en `especificacion/ux/RI06_REGISTRO_RESIDUAL.md`; 47 contratos transitivos particularizados. Necesidad de bloqueo completo aún no demostrada; R3 se conserva. RI-07: 293/293 IDs presentes en propietario, rutas de matriz corregidas, equivalencia semántica aún parcial. RI-11: precedencia y R1–R6 conservadas; SPEC candidata. RI-05: cinco editores separados documentalmente, sin certificación integral de fronteras. RI-13: tracker publicado y ratificado, cierre integral pendiente. No nueva decisión material identificada que requiera ratificación inmediata. No implementación.


## Checkpoint R3-A/B — avance histórico

R2 local comprobado: 368 hashes y CRC. R3-A compatible con R2 (tickets y grafo idénticos al consolidado utilizado en R3-A). Se incorporan los informes `especificacion/ux/AIN_WF-UX-08_R3A_Contraste_Transversal.md` y `especificacion/ux/AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md` y precisiones en 22 tickets no protegidos. R3-A: 31 primarios (8 E, 20 P, 3 D) y capacidad S01; R3-B: 116 primarios (71 E, 32 P, 13 D). Total 147/293 criterios primarios; 79 E, 52 P, 16 D. Los P tienen casos precisados candidatos; D requiere evidencia por contexto. No se certifica producto. RI-06: 84/159 bloqueos con entrega mínima contrastada, cinco de cinco integraciones analizadas. No se demuestra cierre íntegro de proveedores; R7 candidata S06→26A sin ratificación ni cambio de grafo. RI-05/07/11/13 siguen parciales. P122 eje Z vertical prevalece sin migración de código; P101 rutas corrigidas en núcleo vial. US-048 evidencia contextual pendiente. RI-15 sin nueva autorización.

Siguiente: R3-C inventario/biblioteca/recursos/catálogo/fichas y auxiliares (AIN-07A–E,16,17,18,19A–G,20,21A–B); después R3-D vistas, revisión, render, intercambio, producción y cierre. Cotejar propietarios e interfaces aún no revisadas, no repetir R3-A/B. AIN-01/02/03 protegidos: contraste externo final sin editar ni ejecutar. No cerrar WF-UX-08 ni SPEC candidata sin auditoría residual y aprobación.


## Checkpoint R3-C — avance histórico

R3AB recuperado localmente y validado CRC/370 SHA-256. R3-C: 18 unidades, 73 primarios (42 E/22 P/9 D), cuatro filas de capacidad fuera de cómputo; 43 aristas adicionales. Acumulado 220/293 primarios (121 E/74 P/25 D), 127/159 bloqueos con entrega mínima, 5/5 integraciones. Restantes 73 primarios y 32 bloqueos. Informe `especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. P son precisiones candidatas y D evidencia condicionada. R7 sin aprobar, grafo intacto; sin pruebas ni implementación, RI-05/06/07/11/13 parciales, WF-UX-08 abierto. Siguiente R3-D y control externo protegido AIN-01/02/03.


## Checkpoint R3-D — avance histórico

R3ABC validado 371 SHA-256 y CRC. R3-D: 21 unidades no protegidas más control externo 01/02/03, 73 primarios (48 E/21 P/4 D) y 3 capacidades sin IDs; 32 aristas restantes. Acumulado 293/293 primarios (169 E/95 P/29 D), 64/64 unidades, 159/159 bloqueos con contrato mínimo y 5/5 integraciones. Informe `especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. No certifica equivalencia normativa definitiva ni aceptación del producto. R7 sin ratificar y grafo intacto; 01/02 cerrados, 03 protegido Windows v1.100 pendiente. Siguiente: consolidación residual normativa y reevaluación RI-01–15, resolución expresa R7 y propuesta de cierre con reservas. No iniciar implementación ni cerrar WF-UX-08 automáticamente.


## R4.2 — R7 y R7.1 ratificadas
Contrato vinculante: `especificacion/ux/RATIFICACION_R7_R7_1.md`. AIN-S06 → AIN-26A conserva la arista, pero su condición de inicio es la satisfacción verificable de R7-C1–C5, no el cierre completo de S06. S03 y 19A conservan bloqueo completo; S06 → AIN-32 conserva exigencia completa. No se añade unidad ni se autoriza ejecución. La evidencia de satisfacción es futura, no ejecutada.
Base R3ABCD recuperada y fusionada en R4.3: 293/293 criterios, 159/159 bloqueos y 5/5 integraciones contrastados. WF-UX-08 abierto; ver evaluación R4.3.


## R4.3 — estado histórico
R3ABCD recuperado y fusionado con R7/R7.1. Consultar `especificacion/ux/R4_REEVALUACION_RI.md` y `especificacion/ux/R4_4_INDICE_COMPLETO.md`. WF-UX-08 abierto, SPEC candidata. Las reservas anteriores sobre ausencia de R3-D son históricas. No iniciar implementación.

## R8 ratificada — estado vigente
RI-06 cerrado con reserva según RATIFICACION_R8.md, condicionado a PASS de salida. RI-07 iniciado: RI07_TRAZABILIDAD_LITERAL.md contiene primera pasada de 121 IDs; revisar diferencias y equivalencia semántica RC/tickets. RI-11/13 abiertos, WF-UX-08 abierto, SPEC candidata. No iniciar implementación ni alterar grafo o tickets protegidos.

## RI-07 — contraste RC104
Consultar `especificacion/ux/RI07_CONTRASTE_RC104.md`: 104 RC vinculados a propietarios y dictámenes R3 (40 E, 45 P, 19 D), 45 precisiones RC R4.5 enlazadas. No se declara equivalencia de las brechas P ni de los casos D. Próximo paso: disposición de brechas y contraste CV/CP/RI y capacidades sin ID. RI-07 abierto; no iniciar implementación ni RI-11/13.

## RI-07 — contraste residual 76 y disposición RC64
Consultar `especificacion/ux/RI07_CONTRASTE_RESIDUAL76.md` y `especificacion/ux/RI07_DISPOSICION_RC64.md`. Cobertura acumulada 301/301; CV/CP 32 coincidencias literales, P101 36 referencias, ocho capacidades sin ID. Dictámenes residuales 58 E/8 P/10 D; RC 45 P y 19 D preservados. RI-07 abierto: falta contraste integral de precedencia y disposición final de brechas; no iniciar RI-11/13 ni implementación.

## RI-07 — disposición integral candidata
Consultar `especificacion/ux/RI07_DISPOSICION_INTEGRAL.md`. 95 P con ID cotejados por pertenencia exacta con R4.5; S01 P sin ID separado; 129 reservas registradas. RI-07 abierto hasta ratificación R9. RI-11/13 e implementación no iniciados.

## R9 ratificada — RI-11 iniciado (vigente)
RI-07 cerrado con reserva tras PQA-01 salida PASS; ver especificacion/ux/RATIFICACION_R9.md. R8 y R9 complementan SPEC candidata por referencia, sin editarla. RI-11 primera pasada: RI11_CONSOLIDACION_PARCIAL.md; 195 IDs inventariados, contraste focal realizado; falta contraste individual de disposiciones y resolución de discrepancias. RI-13 abierto, no iniciado. WF-UX-08 abierto. No implementar ni modificar tickets/grafo.


## RI-13 — estado operativo
RI-13 cerrado documentalmente por RI13-CIERRE. Tracker Markdown publicado definitivamente en .scratch/ain-vanilla-edition/revision_ux/INDICE.md (publicación local). P193 validado: 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones preservados. RI-11 cerrado; WF-UX-08 abierto; sin implementación ni cambios de grafo, tickets propietarios o estados de ejecución. Los estados de fase anteriores son históricos. 129 obligaciones funcionales vigentes; cero aceptaciones funcionales.
