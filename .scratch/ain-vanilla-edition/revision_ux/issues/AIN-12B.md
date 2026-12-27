# Monorraíl y estructuras (AIN-12B)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-12B  
Parent: AIN-12  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-12A

## Objective / Scope
Monorraíl X0, apoyo según cabida; G/E/B sin S/T; conflicto visible.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P150. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/12-apoyos-monorrail.md)

## User Stories
- US-042: Como autor, quiero colocar monorraíl integrado centrado, para resolver soportes sin invadir otros modos. **CA:** Eje X0, central si cabe o pórtico lateral; conflicto si falta espacio; Ground/E/B, sin S/T.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-10.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.

## Filas históricas P101
P101.30. Aplicar condiciones exactas de RESOLUCION_P101.md; no son decisiones UX.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-042
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-12B.
- Historia original: Como autor, quiero colocar monorraíl integrado centrado, para resolver soportes sin invadir otros modos.
- CA original: Eje X0, central si cabe o pórtico lateral; conflicto si falta espacio; Ground/E/B, sin S/T.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar monorraíl centrado y restricciones de nivel.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### P101.30
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.30 del anexo; conservar condición, exclusión y evidencia.


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-042 — E**. X0, apoyo según cabida, G/E/B sin S/T. Caso propuesto: Caso central posible, pórtico si no cabe y conflicto si tampoco cabe; continuidad no certificada.
- **P101.30 — E**. monorraíl integrado E/B y continuidad Ground; sin S/T. Caso propuesto: Comparar niveles habilitados y soporte; no prometer conexión.

## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P150: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p150).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P150 (S1.3; Scope/Acceptance Tests existentes)** — Distinguir estructuras físicas de soporte y referencias nativas Pillar/Middle Pillar; no asumir equivalencia automática. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p150).

