# Revisiones y dependencias (AIN-26A)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-26A  
Parent: AIN-26  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S03, AIN-S06, AIN-19A

## Objective / Scope
Referencias versionadas y publicación histórica intacta tras edición; transacción consistente.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P73 P79 P135 P155. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/26-revisiones-regeneracion.md)

## User Stories
- US-097: Como curador, quiero revisar un diseño o metadata sin borrar historial, para preservar publicación anterior. **CA:** Obsolescencia selectiva de evidencia e imágenes; nueva revisión no certificada por la antigua; no invalidar por cambio irrelevante.
Contribuye a US-082.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-21.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-097
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-26A.
- Historia original: Como curador, quiero revisar un diseño o metadata sin borrar historial, para preservar publicación anterior.
- CA original: Obsolescencia selectiva de evidencia e imágenes; nueva revisión no certificada por la antigua; no invalidar por cambio irrelevante.
- Decisiones de contraste: P119,P135,P160,P161.
- UX candidatas según matriz: UX-18, UX-98, UX-102.
- Disposición y criterio propuesto: Comparar revisiones y detectar obsolescencia selectiva de verificaciones y recursos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### RC-018
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-18, bloque 01723, UI-12; P119, P135; CV13.
- Propietario propuesto: AIN-26A; grupo AC-12; US candidatas: US-097, US-082; AT candidatos: —.
- Obligación: Comparación visual entre revisiones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar dos revisiones», entonces se distinguen cambios sin modificar ninguna.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-102
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-102, bloque 03170, UI-06; P73, P79, P135; CP01.
- Propietario propuesto: AIN-26A; grupo AC-12; US candidatas: US-097, US-082; AT candidatos: —.
- Obligación: Diferenciar creación de candidato y edición de candidato existente.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear candidato y editar existente», entonces se distingue nueva identidad de revisión de identidad existente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### CV-13
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los recursos visuales identifican su revisión de origen. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P119, P161; P190.
- Propietario principal propuesto: AIN-26A; colaboradores: AIN-22C, AIN-26C.
- Dependencias actuales del principal: AIN-S03, AIN-S06, AIN-19A.
- RC explícitos: RC-018, RC-033; US/AT candidatos por decisión: US-082, US-094, US-097, AT-18, AT-20, AT-21, AT-23.
- Caso verificable: Generar recurso visual de revisión A y editar a B; conservar identificación de A y distinguir recurso desactualizado.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### RC-018 — Comparación visual entre revisiones: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Compare two revisions, identify changed content, neither modified

### RC-095 — Vista previa simultánea de recursos gráficos: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Display thumbnail and tooltip together with revision and template IDs, no regeneration on view alone

Contrato común: mostrar thumbnail y tooltip conjuntamente, identificando fuentes y revisiones; S05 presenta, 25E integra Props/Decals, 23 y auxiliares suministran recursos. No modifica bloqueos.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-097 (P)** — P119/P135/P160–161: 26A registra dependencia/revisión; 26B evalúa obsolescencia y 26C regenera. Comprobación propuesta: Cambiar recurso relacionado y comparar A/B; marcar relación potencial sin invalidar irrelevantes ni copiar certificación.
- **RC-018 (E)** — RAT-02/P119/P135: comparación aprobada; layout abierto. Comprobación propuesta: Comparar visualmente dos revisiones, identificar cambios; ninguna se modifica.
- **RC-095 (P)** — RAT-03/R6: propietario único 26A, 25E integración, S05 soporte de presentación. Comprobación propuesta: Mostrar thumbnail y tooltip simultáneos con revisión, plantilla y origen; abrir vista no regenera ni modifica; discrepancia visible.
- **RC-102 (E)** — P73/P79/P135: creación vs revisión. Comprobación propuesta: Crear AS nuevo; editar existente conserva AS y crea revisión solo al confirmar; cancelación intacta.
- **CV-13 (E)** — P119/P190: revisión de origen rastreable. Comprobación propuesta: Recurso de A al editar B conserva vínculo A; estado desactualizado si depende del cambio.


## R4.2 — R7 y R7.1 ratificadas
Contrato vinculante: `especificacion/ux/RATIFICACION_R7_R7_1.md`. AIN-S06 → AIN-26A conserva la arista, pero su condición de inicio es la satisfacción verificable de R7-C1–C5, no el cierre completo de S06. S03 y 19A conservan bloqueo completo; S06 → AIN-32 conserva exigencia completa. No se añade unidad ni se autoriza ejecución. La evidencia de satisfacción es futura, no ejecutada.
Base R3ABCD recuperada y fusionada en R4.3: 293/293 criterios, 159/159 bloqueos y 5/5 integraciones contrastados. WF-UX-08 abierto; ver evaluación R4.3.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P073 | Scope existente (contribución local) | [Condición P073](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p073) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P135: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p135).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P073 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Editar un borrador, Undo y Redo, confirmar según contrato; historial de edición y revisiones persistidas son independientes; Undo/Redo no reescribe automáticamente una revisión confirmada/publicada ni promueve un borrador. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p073).
- **P135 (S1.3; Scope/Acceptance Tests existentes)** — Distinguir Network Candidate, Candidate Revision, Network Variant y Production Record, preservando relaciones y trazabilidad. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p135).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-097 — AIN-26A; R9 P, Parcial.** P119/P135/P160–161: registrar revisión y dependencias conservando publicación anterior; 26A registra, 26B evalúa obsolescencia selectiva, 26C regenera; nueva revisión no hereda certificación ni invalida recursos ajenos. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-097).
- **RC-095 — AIN-26A; R9 P, Independiente.** R6: dueño único 26A contrato común de preview simultánea, fuentes/revisiones; S05 presentación, 25E integración Props/Decals, 23/auxiliares proveedores; no nuevas aristas ni regeneración automática al abrir. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. R6 dueño 26A; resto candidato. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-095).

