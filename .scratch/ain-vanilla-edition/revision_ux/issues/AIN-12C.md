# Double Length y Double Decker (AIN-12C)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-12C  
Parent: AIN-12  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-12A, AIN-S02

## Objective / Scope
Distinguir Double Length nativo de Double Decker opcional; sin segunda red automática; gate de donantes y AT-10 con 11.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P98 P150–151. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/12-apoyos-monorrail.md)

## User Stories
- US-043: Como autor, quiero considerar pilar Doubledecker básico opcional, para facilitar redes superpuestas con mods. **CA:** No generar segunda red automática; distinguir Double Length de Doubledecker; dimensiones pendientes.

## Acceptance Tests
- AT-10: Slope AAH y soporte Doubledecker como referencia | Sin imponer 64×12 universal, sin nodos físicos internos; Double Length no dos tableros; no prueba juego.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-043
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-12C.
- Historia original: Como autor, quiero considerar pilar Doubledecker básico opcional, para facilitar redes superpuestas con mods.
- CA original: No generar segunda red automática; distinguir Double Length de Doubledecker; dimensiones pendientes.
- Decisiones de contraste: P151.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Registrar Double Decker como configuración estructural independiente, no Double Length ni segunda red automática.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-10
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Slope AAH y soporte Doubledecker como referencia

- Resultado original: Sin imponer 64×12 universal, sin nodos físicos internos; Double Length no dos tableros; no prueba juego.

- Propietario primario: AIN-12C.

- Decisiones de contraste: P150,P151.

- UX relacionadas (no equivalencia total): UX-82.

- US candidatas de matriz: sin enlace histórico.

- Criterio consolidado: Distinguir soporte físico de Pillar/Middle Pillar; Double Length y Double Decker independientes.

- Estado: propuesto; sin ejecución.

### CP-09
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Double Length y Double Decker permanecen independientes. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P150, P151; P190.
- Propietario principal propuesto: AIN-12C; colaboradores: —.
- Dependencias actuales del principal: AIN-12A, AIN-S02.
- RC explícitos: sin enlace explícito; US/AT candidatos por decisión: US-041, US-043, AT-10.
- Caso verificable: Registrar Double Length y Double Decker por separado; cambiar uno sin modificar automáticamente el otro.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-043 — D**. P151 Doubledecker estructural opcional, dimensiones pendientes. Caso propuesto: Registrar apoyo candidato, no crear segunda red; distinguir Double Length y dependencia mod.
- **AT-10 — E**. P150/151 ejemplo AAH y soporte, no prueba juego; requiere 11. Caso propuesto: Conservar 64×12 como referencia; sin nodos físicos internos, Double Length no equivale a dos tableros.
- **CP-09 — E**. P150/151/190 independencia exacta. Caso propuesto: Cambiar registro Double Length sin alterar Double Decker y viceversa.

## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P150: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p150).


## RI-11/S1.4 — delimitación técnica

Complementa únicamente el Scope/criterios propios existentes. Evidencia pendiente; no modifica gates, dependencias, propietarios ni autorización.

- P151: [condición y evidencia](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p151).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P150 (S1.3; Scope/Acceptance Tests existentes)** — Distinguir estructuras físicas de soporte y referencias nativas Pillar/Middle Pillar; no asumir equivalencia automática. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p150).
- **P151 (S1.4; CP-09, US-043, AT-10.)** — Distinguir Double Length nativo de soporte Double Decker básico opcional; no generar segunda red automática ni exigir mods. Mantener dimensiones pendientes hasta evidencia aplicable. **Evidencia pendiente / fallo:** Documentación/observación de donante y configuración, dimensiones aplicables y contraste AT-10; no presentar prueba de juego como ejecutada ni certificar configuración sin evidencia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p151).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-043 — AIN-12C; R9 D, Técnica.** P151: donante/configuración de apoyo Double Decker, dimensiones y dependencia mod acreditadas, contraste AT-10; distinguir Double Length; sin crear segunda red automáticamente. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-043).



## Complemento RI-11 — propagación final ratificada

### Propagación RI-11 — US-043

RI11-G4-01/B-R2; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: AIN-12C: identificar donante/configuración, dimensiones, niveles, gálibos y procedencia; verificar en entorno externo concreto la superposición manual; cotejar AIN-11 y AT-10, sin automatizar segunda Network.. Propietario, dependencias y aceptación funcional sin cambios.
