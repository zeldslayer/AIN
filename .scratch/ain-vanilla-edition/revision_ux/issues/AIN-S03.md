# Edición, transacciones y Undo/Redo (AIN-S03)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-S03  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-03

## Objective / Scope
Aplicar/revertir una edición válida y rechazar una inválida sin mutación; distinguir reflexión física de inversión funcional. No alterar revisiones publicadas.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P72–74. Contratos UX sintetizados, pendientes de cotejo literal. Unidad transversal nueva; no altera 01/02.

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-010
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-10, bloque 01723, UI-06; P72, P73, P142; CP03.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Duplicación, reflexión y edición múltiple.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar varios componentes y duplicar o reflejar», entonces se conservan originales y se distingue inversión funcional.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-011
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-11, bloque 01723, UI-06; P73; -.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Deshacer y rehacer.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar un valor, deshacer y rehacer», entonces se recuperan exactamente los estados anterior y posterior.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-045
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-45, bloque 02034, UI-06; P73, P74, P76; -.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Reordenamiento visual con validación previa.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «intentar reordenamiento incompatible», entonces se informa antes de confirmar y no se altera estado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-090
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-90, bloque 03123, UI-06; P72, P142; CP03.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Separar inversión física y funcional.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «reflejar geometría sin invertir función», entonces la dirección funcional permanece salvo acción explícita.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.


## Ratificación WF-UX-08-RAT-01
- AIN-S03 → AIN-04: integración obligatoria antes de aceptación AIN-32; no bloquea inicio. Verificar interoperabilidad mediante los criterios de ambas unidades y registrar evidencia de revisión exacta.
- AIN-S03 → AIN-05: integración obligatoria antes de aceptación AIN-32; no bloquea inicio. Verificar interoperabilidad mediante los criterios de ambas unidades y registrar evidencia de revisión exacta.

### RC-010 — Duplicación, reflexión y edición múltiple: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Reflect without reversing circulation; duplicate preserves originals; batch edit affects selected items only

### RC-045 — Reordenamiento visual con validación previa: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Attempt incompatible reorder; report reason before commit, original state unchanged


## WF-UX-08 — R3-A, contraste semántico vigente

E suficiente documentalmente; P precisión; D evidencia nativa; casos candidatos, no ejecutados. RAT-02/03 prevalecen sobre estados históricos P. No ampliar ratificación.

- **RC-010 — P** (P72,73,142; RAT-02). duplicar/reflejar seleccionados no comprueba edición múltiple y original intacto en la duplicación. Caso propuesto: Duplicar, reflejar y editar por lote como acciones separadas; comprobar selección exclusiva, originales conservados al duplicar, dirección funcional no invertida por reflejo.
- **RC-011 — P** (P73). deshacer/rehacer valor no distingue historial persistido de edición. Caso propuesto: Editar, deshacer, rehacer y confirmar; historial confirmado permanece independiente; undo no reescribe revisión publicada.
- **RC-045 — P** (P73,74,76; RAT-03). rechazo de reordenamiento incompatible cubre negativo pero no entrega de ajuste explícito. Caso propuesto: Comparar reordenamiento válido e incompatible; prevalidar y presentar consecuencias; cancelar sin mutar; confirmar solo ajuste autorizado.
- **RC-090 — P** (P72,142). preservar dirección tras reflexión física no prueba operación inversa ni diferencia de orientación nativa/mesh. Caso propuesto: Reflejar geometría y después invertir función separadamente; no inferir mesh u orientación nativa a partir de ambas.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P072 | RC-090 | [Condición P072](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p072) |
| P073 | RC-011 | [Condición P073](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p073) |
| P142 | RC-090 | [Condición P142](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p142) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P072 (S1.2; RC-090 (R4_4_INDICE_COMPLETO.md:16).)** — Reflejar físicamente sin invertir función; en caso independiente invertir función sin reflejar físicamente. Mostrar estados distintos para simetría física y funcional; ninguna operación deduce reflexión mesh u orientación nativa. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p072).
- **P073 (S1.2; RC-011 (R4_4_INDICE_COMPLETO.md:14).)** — Editar un borrador, Undo y Redo, confirmar según contrato; historial de edición y revisiones persistidas son independientes; Undo/Redo no reescribe automáticamente una revisión confirmada/publicada ni promueve un borrador. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p073).
- **P142 (S1.2; RC-090 (R4_4_INDICE_COMPLETO.md:16).)** — Ejercitar por separado reflexión física, inversión funcional, reflexión de mesh y orientación nativa: una no desencadena implícitamente las demás. Registrar valores/condiciones nativas acreditadas, no inferirlas por geometría ni efecto de mesh. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p142).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **RC-010 — AIN-S03; R9 P, Parcial.** RAT-02: duplicación conserva original; edición múltiple afecta solo selección; reflexión e inversión son operaciones distintas. Comprobar original y elementos no seleccionados intactos; no imponer gesto o transacción interna. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-010).
- **RC-011 — AIN-S03; R9 P, Total.** Separación de historial confirmado y edición. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-011).
- **RC-045 — AIN-S03; R9 P, Parcial.** RAT-03: prevalidar incompatibilidad de reordenamiento, informar efecto y ajuste antes de confirmar; sin autorización o al cancelar, conservar original. No imponer algoritmo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-045).
- **RC-090 — AIN-S03; R9 P, Total.** Ambas operaciones y distinción mesh/orientación cubiertas conjuntamente. No exigir todas las operaciones en todas las familias. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-090).

