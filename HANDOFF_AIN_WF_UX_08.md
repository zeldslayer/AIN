# Traspaso consolidado — AIN Vanilla Edition / WF-UX-08

> **Estado vigente:** WF-UX-08 cerrado exclusivamente en planificación por WF-UX-08-CIERRE. RI-14 y RI-11/13 cerrados documentalmente; RI-06/07 con reservas históricas ratificadas; M04 preservada. SPEC-001 v1.1 definitiva para planificación. 129 obligaciones funcionales vigentes, 0 aceptaciones funcionales de esas obligaciones. 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones intactos. AIN-01/02 cerrados, AIN-03 protegido; ninguna nueva ejecución autorizada. Consultar `INICIO_SIGUIENTE_CHAT.md` (desde raíz). Los estados de fase anteriores son históricos; las obligaciones no sustituidas permanecen vigentes.

> RI-14: cerrado documentalmente por RI14-CIERRE; estado operativo exclusivamente en `INICIO_SIGUIENTE_CHAT.md` (ruta desde raíz). RI-11 y RI-13 cerrados documentalmente; WF-UX-08 abierto. Los estados de fase, próximos pasos y apuntadores anteriores que siguen son históricos; no reabren decisiones ni habilitan ejecución. Conservar los requisitos normativos no sustituidos.

> HISTÓRICO — Estado operativo único: `INICIO_SIGUIENTE_CHAT.md` (R4.4b). Los checkpoints anteriores consignan el estado en su fecha; no sustituyen R7/R7.1 ni reabren decisiones.

## Punto de partida
Paquete base: AIN_WF-UX-08_C_Semantica_Parcial.zip. Su manifiesto SHA-256 fue comprobado antes de preparar este traspaso. Este paquete consolidado conserva su contenido, incluidas fuentes originales, código, tracker y antecedentes. No es una nueva auditoría ni una autorización de implementación.

## Estado histórico
- WF-UX-08 abierto; SPEC-001 v1.1 candidata, no definitiva.
- Bloque A: cotejo de 97 US y 24 AT; equivalencia integral aún pendiente. Ver `especificacion/BLOQUE_A_US_AT.md`.
- Bloque B: 104 RC conservados (51 C, 34 P, 19 D); las 34 resoluciones P aprobadas. Ver `especificacion/ux/BLOQUE_B_RC034.md` y `RATIFICACION_RC_R6.md` en el mismo directorio.
- RAT-01: R1–R5; RAT-02: primeras ocho resoluciones RC; RAT-03: aprobación literal «Apruebo las 26 resoluciones restantes y R6. Continúa con el bloque C». R6 asigna RC-095 a AIN-26A, con integración específica AIN-25E y soporte AIN-S05. No volver a pedir ratificación de estas decisiones.
- Bloque C: auditoría estructural de 64 unidades, 293 identificadores (97 US, 24 AT, 104 RC, 14 CV, 18 CP, 36 P101). Ver `especificacion/ux/BLOQUE_C_AUDITORIA.md`. Cobertura literal no equivale a cobertura semántica.
- Último avance efectivo: siete unidades precisadas (AIN-07B/C/D/E, S01, 22B, 21B). Ver `especificacion/ux/AUDITORIA_SEMANTICA_FRONTERAS.md`. RI-05 precisado documentalmente, no certificado integralmente.
- Grafo ratificado: 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones. Mantenerlo salvo discrepancia material demostrada y ratificada.
- AIN-01/02 cerrados; AIN-03 protegido, Windows v1.100 pendiente (30/30 sin omisiones y aceptación manual). No ejecutar código, pruebas ni nuevas unidades en este tramo documental.

## Siguiente trabajo efectivo (no repetir planificación)
1. Validar `SHA256SUMS_WF_UX_08.txt`; leer `PROTOCOLO_CONTINUIDAD.md`, `tickets/WF-UX-08.md`, `MAP_UX.md` y últimas secciones de `especificacion/ux/ESTADO_RI.md`.
2. RI-06: contrastar cada bloqueo vigente contra el contrato que exige el consumidor y la salida verificable del proveedor. Usar `.scratch/ain-vanilla-edition/revision_ux/DEPENDENCIAS.json`, `especificacion/ux/AUDITORIA_DEPENDENCIAS_164.md`, `RESOLUCION_DEPENDENCIAS_047.md`, `CONTRATOS_ENTRE_UNIDADES.md` y `RATIFICACION_GRAFO_R1_R5.md` (todos estos últimos en especificacion/ux). Distinguir bloqueo de inicio, integración obligatoria y mera conveniencia; registrar evidencia y brechas por arista. La auditoría residual RI-06 NO se ha ejecutado en el último turno.
3. RI-07/11: contrastar las unidades restantes con obligaciones originales y criterios observables; depurar textos provisionales obsoletos sin promover propuestas no ratificadas. Ver `especificacion/AIN_SPEC_v1.1.md`, `MATRIZ_TRAZABILIDAD_v1.1.md`, `PRECEDENCIA_NORMATIVA.md`, `DECISIONES_SUSTITUIDAS.md`, cotejos P01–195, US/AT y CV/CP/RI en especificacion/ux. Distinguir evidencia nativa pendiente de obligación de diseño. No confundir referencias con equivalencia.
4. Reevaluar RI-05/06/07/11/13, actualizar tracker, SPEC, matriz, mapa, ticket y continuidad. Presentar al usuario únicamente discrepancias materiales nuevas. Cerrar WF-UX-08 solo si existe evidencia suficiente. Generar ZIP autocontenido y verificar CRC, manifiesto, IDs, grafo y protección de código y AIN-01/02/03.

## Fuentes y restricciones
Originales recuperados en `fuentes_ux/` (AIN.docx, transcripción, decisiones, PropertiesC.txt, addons.zip, CSBlankRoadBuilder-main.zip). No volver a solicitarlos. Los documentos históricos pueden contener instrucciones superadas: prevalece este traspaso y las ratificaciones posteriores. No inventar evidencia ni declarar pruebas ejecutadas. El usuario solicita trabajo documental efectivo, no sucesivos mensajes de estado sin cambios.

## Skills sugeridas
- `wayfinder`: continuar el ticket WF-UX-08 existente, sin abrir otro mapa.
- `handoff`: preparar el siguiente paquete si la auditoría no concluye.
- `domain-modeling` y `codebase-design`: solo si una discrepancia material de contratos o responsabilidades lo requiere.

## Actualización residual — checkpoint R2
RI-06: registro de 159 bloqueos y cinco integraciones en `especificacion/ux/RI06_REGISTRO_RESIDUAL.md`; 47 contratos transitivos particularizados. Necesidad de bloqueo completo aún no demostrada; R3 se conserva. RI-07: 293/293 IDs presentes en propietario, rutas de matriz corregidas, equivalencia semántica aún parcial. RI-11: precedencia y R1–R6 conservadas; SPEC candidata. RI-05: cinco editores separados documentalmente, sin certificación integral de fronteras. RI-13: tracker publicado y ratificado, cierre integral pendiente. No nueva decisión material identificada que requiera ratificación inmediata. No implementación.

Siguiente: contrastar individualmente criterios de cada propietario con fuentes literales y precisar interfaces de bloqueo completo; no repetir el inventario de IDs ni el registro de aristas. Los controles realizados no constituyen auditoría semántica completa.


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


## R4.4 — checkpoint histórico
# R4.4 — Resultado y límites

- 293 IDs únicos: 97 US, 24 AT, 104 RC, 14 CV, 18 CP, 36 P101. Índice íntegro nuevo; índice R4 histórico preservado.
- 95 P: registro individual con fundamento, fuente y disposición conservadora; no se eleva ningún caso candidato a obligación nueva. No constituye verificación independiente de equivalencia normativa.
- 159 bloqueos cotejados exactamente contra extremos del grafo; cinco integraciones recuperadas. R7.1 vigente.
- RI-06 sigue parcial: el contrato mínimo no demuestra necesidad de cierre completo; no se modifica la decisión ratificada. RI-07: cobertura íntegra de IDs, equivalencia pendiente. RI-11: precedencia explícita, equivalencia de precisiones pendiente. RI-13: tracker no definitivo.
- SPEC candidata; WF-UX-08 abierto. No implementación ni modificación de tickets protegidos.

Siguiente: contrastar las precisiones candidatas con el texto normativo literal, resolver únicamente conflictos materiales; decidir si el criterio RI-06 exige reclasificaciones adicionales o conservar explícitamente los bloqueos como política de planificación. No confundir esta decisión con evidencia técnica.

## R4.4a — control de regresión documental histórico
Antes de R4.5, leer `especificacion/ux/R4_4_CORRECCION_EXTRACTOR.md` y ejecutar sus dos controles. R4.4a no cambia criterios ni ratificaciones.
