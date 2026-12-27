# Entrega de asset, selección o colección (AIN-31)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-31  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-27, AIN-29, AIN-30C, AIN-20, AIN-22C, AIN-26C

## Objective / Scope
Exportar diseño, borrador diagnóstico o paquete publicable de una revisión, selección o colección, con manifiesto reproducible y formatos pertinentes.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/31-exportacion-lote.md)

## User Stories
- US-096: Como curador, quiero exportar asset, selección o colección, para producir entregas reproducibles. **CA:** Manifiesto con ID/revisión, fecha, versión de plantilla, salida, estado, advertencias y archivos relativos; no CRP.

## Acceptance Tests
- AT-17: Salidas de lote de dos revisiones | Manifiesto coherente, archivos relativos, formato real y diagnóstico; PNG/SVG técnico, XLSX/CSV/JSON; sin CRP.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-096
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-31.
- Historia original: Como curador, quiero exportar asset, selección o colección, para producir entregas reproducibles.
- CA original: Manifiesto con ID/revisión, fecha, versión de plantilla, salida, estado, advertencias y archivos relativos; no CRP.
- Decisiones de contraste: P154,P155,P156,P157.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Distinguir paquete de producción y biblioteca; manifiesto de recursos/versiones e integridad; sin CRP.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-17
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Salidas de lote de dos revisiones

- Resultado original: Manifiesto coherente, archivos relativos, formato real y diagnóstico; PNG/SVG técnico, XLSX/CSV/JSON; sin CRP.

- Propietario primario: AIN-31.

- Decisiones de contraste: P148,P157–P159.

- UX relacionadas (no equivalencia total): UX-34, UX-88, UX-103.

- US candidatas de matriz: US-067.

- Criterio consolidado: Manifiesto identifica revisión y recursos esperados, presentes y faltantes; sin CRP automático.

- Estado: propuesto; sin ejecución.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-096 (P)** — P154–157: paquete distinto de biblioteca y salida por revisión. Comprobación propuesta: Manifiesto ID/revisión, fecha, plantilla, salida/estado, advertencias, archivos relativos y versiones/hash; distinguir faltante, no CRP.
- **AT-17 (P)** — P148/P157–159: lote y formato real, diagnóstico por revisión. Comprobación propuesta: Exportar dos revisiones con PNG/SVG técnico, XLSX/CSV/JSON pertinentes; manifiesto coherente, presentes/faltantes y diagnóstico, no CRP.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-096 — AIN-31; R9 P, Parcial.** P154–157: exportar asset/selección/colección con manifiesto ID/revisión, fecha, plantilla, salida/estado, advertencias y archivos relativos; integridad/disponibilidad y biblioteca separada; no CRP ni hash obligatorio. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-096).
- **AT-17 — AIN-31; R9 P, Parcial.** Conservar lote de dos revisiones con manifiesto coherente, archivos relativos, formatos reales PNG/SVG técnico y XLSX/CSV/JSON, diagnóstico por revisión; no CRP ni exigir todos los formatos en cada exportación ordinaria. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-17).

