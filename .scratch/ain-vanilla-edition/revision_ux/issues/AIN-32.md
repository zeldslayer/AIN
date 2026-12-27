# Flujo completo Windows y cierre de aceptación (AIN-32)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-32  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-31, AIN-18, AIN-08D, AIN-12B, AIN-19G, AIN-S06

## Objective / Scope
Demostrar flujo local completo desde catálogo a edición, diagnóstico, ficha, exportación y reapertura; verificar todos los AT y criterios de tickets previos, sin certificar assets reales.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/32-flujo-windows.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
- AT-24: Flujo GUI Windows de catálogo a exportación | Edición numérica y sincronía frontal/planta, flechas/modos/inspector, diff PW/Excel, selección/lote, reapertura sin servidor.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.

Cierre integrado: todos los 63 ancestros y 24 AT; ninguna validación de un asset real por mera prueba de app.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### AT-24
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Flujo GUI Windows de catálogo a exportación

- Resultado original: Edición numérica y sincronía frontal/planta, flechas/modos/inspector, diff PW/Excel, selección/lote, reapertura sin servidor.

- Propietario primario: AIN-32.

- Decisiones de contraste: P54,P65–P81,P163,P184.

- UX relacionadas (no equivalencia total): UX-04, UX-07, UX-08, UX-13, UX-17, UX-24, UX-29, UX-34, UX-56.

- US candidatas de matriz: US-002, US-009, US-012, US-013, US-031, US-032, US-033, US-046, US-047, US-064, US-067, US-068, US-073, US-074.

- Criterio consolidado: Conservar flujo Windows histórico; añadir flujos especializados por familia en aceptación final, no en AIN-03.

- Estado: propuesto; sin ejecución.


## Ratificación WF-UX-08-RAT-01
- Gate obligatorio de aceptación: AIN-04, AIN-10, AIN-11, AIN-12C, AIN-13, AIN-14, AIN-15. Exigir aceptación documentada de cada unidad y evidencia de las cinco integraciones; si falta alguna, no cerrar AIN-32. No equivale a autorización de inicio.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **AT-24 (P)** — P54/P65–81/P163/P184: flujo histórico más cinco editores, gates y aceptación global. Comprobación propuesta: Windows local catálogo→edición numérica frontal/planta, flechas/modos/inspector, diff PW/Excel, selección/lote, reapertura; rutas especializadas, verificar AT/CV/CP aplicables y 5 integraciones; no certificar assets.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **AT-24 — AIN-32; R9 P, Parcial.** Conservar flujo GUI Windows local catálogo→exportación y reapertura sin servidor; edición numérica, frontal/planta sincronizadas, flechas/modos/inspector, diff PW/Excel y selección/lote; P54/P163/P184 cinco editores y catálogo común; gates globales intactos, no certificar sin prueba. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-24).

