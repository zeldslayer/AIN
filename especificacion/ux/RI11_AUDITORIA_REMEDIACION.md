# RI-11 — Auditoría integral: remediación documental M01–M03

Fecha: 2026-12-23. Base: AIN_RI11_G6_01_RATIFICADA.zip, SHA-256 7ee77c513129e6ef939e8d07fd5a49b3aaafac346a015bfbd296cc2d013e73ed.

## Dictamen

Apto para continuar la evaluación de cierre documental, no para cerrar RI-11 todavía. M01–M03 corregidos dentro de las disposiciones ya ratificadas; M04 permanece abierto como reserva de proceso. S1.8 no ratificada; WF-UX-08 y RI-11 abiertos. No RI-13, no implementación, no cambio de autorización.

| Hallazgo | Disposición | Resultado |
|---|---|---|
| M01 | Único estado operativo G6 en INICIO_SIGUIENTE_CHAT; apuntadores anteriores históricos; referencias convergentes en SPEC, índice de tracker, ticket padre y precedencia. | Corregido |
| M02 | Propagación identificada de 14 casos en 11 propietarios, con fuente, ratificación y obligaciones residuales. | Corregido |
| M03 | R2 de G2: no exigir modelo o lado de puertas BRT; conservar operación y acceso. R3 de B05.2: tooltip admite indicadores laterales de velocidad de calzada; thumbnail no. Las restricciones sustituidas se marcan históricas. | Corregido |
| M04 | C01 retrospectivo no equivale a presellado. G1, F-R2 de G2, G3-03, G4 y demás registros históricos conservan su limitación explícita. No inventar mensajes, no certificar captura previa. | Pendiente decisión del propietario |

## Cobertura M02

Ver RI11_PROPAGACION_FINAL_G2_G6.md y registro RI11_G6_01_VIGENTE.json. Destinos: AIN-08A (RC-055); AIN-10 (US-048, US-038); AIN-14 (P101.18); AIN-15 (P101.02, P101.23, P101.26); AIN-12C (US-043); AIN-07E, AIN-25B, AIN-25C, AIN-25D (capacidades sin ID); AIN-23 (CV-11); AIN-24 (CV-12).

## Verificación efectiva

- PQA-01 entrada de G6 PASS (741 archivos, 139 huellas protegidas, 41 pruebas); PQA-01 salida histórico de G6 contra G5 reproducido PASS.
- Cotejo de contenido de S1.7: 80 condiciones, 156 pares propietario, 129 identidades y categorías, 33 D, 50 pares S1.6.
- Cotejo de contenido de S1.8: 22 bloques P195, 171 enunciados exactos y dos correcciones; partición 135; 120 pares S1.6 y 227 anclas. Se ejecutaron secciones de contenido, no totalidad de scripts con referencias a bases históricas no disponibles.
- 73 metadatos de tickets idénticos (ID, padre, estados, autorización, dependencias), 130 filas de tablas AIN del índice idénticas. Grafo y protección se verifican nuevamente por PQA-01.
- Regresión específica nueva: 4/4 fallan al aplicarlas a la base G6, 4/4 pasan al aplicarlas al árbol remediado. Suite acumulada: 45/45 PASS; el mínimo histórico del validador permanece intacto, exigir además las cuatro pruebas nuevas en continuaciones.
- Evidencia de ejecución: herramientas_documentales/EVIDENCIA_RI11_AUDITORIA_REMEDIACION.txt. El registro de revisión delimita las dos revisiones y el diff. El PQA-01 de salida se entrega por separado, vinculado mediante SHA-256 al ZIP definitivo.

## Estado no alterado

96 P + 33 D = 129/129 reservas levantadas exclusivamente para planificación; 129 obligaciones de aceptación vigentes; 0 aceptaciones funcionales. 64 unidades ejecutables, 9 agregadores, 159 bloqueos, 5 integraciones; AIN-01/02 cerrados, AIN-03 protegido, ninguna autorización adicional. SPEC v1.0 y fuentes históricas intactos. No se ejecutaron pruebas de juego ni implementación.

## Próxima acción

Presellar y presentar al propietario una disposición específica sobre M04 (aceptación consciente de evidencia retrospectiva, o recuperación y ratificación explícita sin afirmar presellado histórico). No repetir decisiones ratificadas salvo brecha de evidencia identificada. Solo tras resolver M04 y contar con aprobación expresa evaluar S1.8 y cierre de RI-11; el PASS documental nunca es una aceptación funcional.
