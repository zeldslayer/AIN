# Compatibilidad de extremos y niveles (AIN-13)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-13  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-10, AIN-11, AIN-12A, AIN-12B, AIN-12C

## Objective / Scope
Consultar una matriz de extremos por familia y nivel existente, comparar W/PW, continuidad, barreras y apoyos, y registrar evidencia o límite de conexión.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/13-extremos.md)

## User Stories
- US-045: Como autor, quiero documentar extremos y compatibilidad de nivel, para evitar prometer nodos funcionales. **CA:** Matriz por familia/nivel existente, W/PW/continuidad/barreras/apoyos; C igual no prueba conexión.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-045
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-13.
- Historia original: Como autor, quiero documentar extremos y compatibilidad de nivel, para evitar prometer nodos funcionales.
- CA original: Matriz por familia/nivel existente, W/PW/continuidad/barreras/apoyos; C igual no prueba conexión.
- Decisiones de contraste: P139,P140,P141.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Relacionar extremos con definiciones Segment/Node y condiciones nativas sin prometer conexión.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.


## Ratificación WF-UX-08-RAT-01
- AIN-13 → AIN-18: integración obligatoria antes de aceptación AIN-32; no bloquea inicio. Verificar interoperabilidad mediante los criterios de ambas unidades y registrar evidencia de revisión exacta.


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-045 — P**. P139–141 condiciones Segment/Node no están explícitas en CA. Caso propuesto: Matriz familia/nivel, W/PW, continuidad, barrera, apoyo y condición Segment/Node documentada; C igual no prueba conexión.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-045 — AIN-13; R9 P, Parcial.** P139–141/P153: relacionar Segment/Node Definitions múltiples y condiciones Native Flags con familia/nivel y matriz de transición; comparar W/PW/continuidad/barrera/apoyo; C igual no demuestra conexión. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-045).

