# Verificación manual CS1 (AIN-30B)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-30B  
Parent: AIN-30  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-30A

## Objective / Scope
Registrar verificación real por revisión, versión CS1, condiciones, DLC y límites; no simular prueba de juego.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P134 P160. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/30-produccion.md)

## User Stories
- US-094: Como curador, quiero registrar comprobación real en CS1, para identificar revisión verificada. **CA:** Versión, condiciones, DLC/mods, resultado y evidencia; no validar por cálculo, donante o render.
Contribuye a US-092.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-23.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-094
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-30B.
- Historia original: Como curador, quiero registrar comprobación real en CS1, para identificar revisión verificada.
- CA original: Versión, condiciones, DLC/mods, resultado y evidencia; no validar por cálculo, donante o render.
- Decisiones de contraste: P160,P161.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Verificar revisión exacta y señalar evidencia potencialmente obsoleta tras cambio.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### CP-14
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los resultados de verificación identifican la revisión comprobada. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P160; P190.
- Propietario principal propuesto: AIN-30B; colaboradores: AIN-26A.
- Dependencias actuales del principal: AIN-30A.
- RC explícitos: sin enlace explícito; US/AT candidatos por decisión: US-092, US-094, US-097, AT-21.
- Caso verificable: Registrar verificación de revisión A; resultado identifica revisión comprobada, no se atribuye a B.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-094 (E)** — P160/P161: verificación real contextual. Comprobación propuesta: Registrar revisión exacta, versión CS1, condiciones, DLC/mods, resultado, evidencia y límites; cálculo/donante/render no sustituyen prueba.
- **CP-14 (E)** — P160/P190: revisión verificada explícita. Comprobación propuesta: Verificación A no atribuida a B; modificación relevante señala potencial obsolescencia.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P159 | CP-14 | [Condición P159](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p159) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P159 (S1.2; CP-14 (R4_4_INDICE_COMPLETO.md:292).)** — Registrar preparación del diseño/documental, disponibilidad de recursos y verificación efectiva como dimensiones independientes; comparar diseño preparado con archivo faltante y archivo disponible sin prueba real. Conservar seis estados SPEC §4.8, revisión de evidencia y bloqueo solo de salida afectada; no promover a verificado por preparar/exportar. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p159).

