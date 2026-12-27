# Preferencias y recuperación (AIN-S06)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-S06  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S03, AIN-S05

## Objective / Scope
Restaurar preferencia por ámbito y recuperar borrador sin sobrescribir una revisión confirmada.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P79–80. Contratos UX sintetizados, pendientes de cotejo literal. Unidad transversal nueva; no altera 01/02.

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-019
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-19, bloque 01723, UI-13; P80; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Atajos de teclado y menús contextuales.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «invocar acción mediante menú y atajo documentado», entonces ambos ejecutan la misma acción permitida.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-020
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-20, bloque 01723, UI-13; P80, P112; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Temas claro y oscuro.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «alternar tema claro y oscuro», entonces se conserva contenido y legibilidad.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-021
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-21, bloque 01723, UI-13; P80; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Persistencia de preferencias de interfaz.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar preferencia y reabrir interfaz», entonces se recupera el valor guardado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-026
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-26, bloque 01723, UI-12; P73, P79; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Indicador de cambios sin confirmar.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar sin confirmar y luego confirmar», entonces el indicador distingue ambos estados.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-027
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-27, bloque 01723, UI-12; P79; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Recuperación de borradores ante cierre inesperado.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «reabrir tras cierre inesperado con borrador disponible», entonces se ofrece recuperación sin sustituir silenciosamente revisión confirmada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-093
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-93, bloque 03123, UI-13; P80; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Preferencias organizadas por ámbito.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar preferencia en un ámbito», entonces no se modifica otro ámbito sin acción explícita.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-019 — Atajos de teclado y menús contextuales: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Documented shortcut and menu invoke same permitted action

### RC-020 — Temas claro y oscuro: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Switch themes without changing candidate; warnings remain distinguishable

### RC-026 — Indicador de cambios sin confirmar: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Edit unconfirmed, indicator changes; confirm or cancel, state reflects result


## WF-UX-08 — R3-A, contraste semántico vigente

E suficiente documentalmente; P precisión; D evidencia nativa; casos candidatos, no ejecutados. RAT-02/03 prevalecen sobre estados históricos P. No ampliar ratificación.

- **RC-019 — E** (P80; RAT-02). menú y atajo para misma acción autorizada, sin bindings nuevos. Caso propuesto: Ejecutar acción permitida por ambas vías; no saltar permisos/validación.
- **RC-020 — P** (P80,112; RAT-02). legibilidad sin verificar advertencias no cromáticas ni contenido. Caso propuesto: Cambiar claro/oscuro; mismo candidato y valores; advertencias distinguibles sin depender de color; paleta exacta pendiente.
- **RC-021 — P** (P80). recuperar una preferencia no comprueba aislamiento respecto al candidato. Caso propuesto: Cambiar preferencia, cerrar y reabrir; restaurar ámbito y comprobar revisión intacta.
- **RC-026 — P** (P73,79; RAT-03). editar y confirmar omite cancelar y diferencia borrador/revisión. Caso propuesto: Editar, confirmar y cancelar en casos independientes; indicador refleja estado sin promover revisión por sí mismo.
- **RC-027 — E** (P79). ofrece recuperación sin sobrescritura silenciosa; no fija periodicidad ni mecanismo. Caso propuesto: Simular borrador tras cierre inesperado y recuperar/rechazar; revisión confirmada permanece intacta hasta confirmación expresa.
- **RC-093 — E** (P80). cambiar ámbito sin afectar otro corresponde a obligación. Caso propuesto: Cambiar preferencia en ámbito A; B permanece intacto y ambos se restauran según ámbito.


## R4.2 — R7 y R7.1 ratificadas
Contrato vinculante: `especificacion/ux/RATIFICACION_R7_R7_1.md`. AIN-S06 → AIN-26A conserva la arista, pero su condición de inicio es la satisfacción verificable de R7-C1–C5, no el cierre completo de S06. S03 y 19A conservan bloqueo completo; S06 → AIN-32 conserva exigencia completa. No se añade unidad ni se autoriza ejecución. La evidencia de satisfacción es futura, no ejecutada.
Base R3ABCD recuperada y fusionada en R4.3: 293/293 criterios, 159/159 bloqueos y 5/5 integraciones contrastados. WF-UX-08 abierto; ver evaluación R4.3.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P079 | RC-026, RC-027 | [Condición P079](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p079) |
| P080 | RC-021, RC-093 | [Condición P080](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p080) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P079 (S1.2; RC-026 (R4_4_INDICE_COMPLETO.md:35), RC-027 (R4_4_INDICE_COMPLETO.md:36).)** — Aplicar los cinco casos completos R7-C1–C5 (R7.1): borrador distinguible, recuperación ofrecida sin sustituir A, identidad y revisión base conservadas, confirmar/cancelar sin alterar historial y ausencia de borrador sin inventarlo. El contrato mínimo S06→26A y el gate completo S06→32 no cambian. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p079).
- **P080 (S1.2; RC-021 (R4_4_INDICE_COMPLETO.md:34), RC-093 (R4_4_INDICE_COMPLETO.md:37).)** — Cambiar preferencia en ámbito A, cerrar/reabrir; A restaura su valor, B conserva el suyo y las revisiones del candidato quedan intactas. Sin propagación automática entre ámbitos. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p080).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **RC-020 — AIN-S06; R9 P, Parcial.** RAT-02: alternar claro/oscuro sin cambiar candidato; comprobar texto y advertencias distinguibles; no fijar HEX ni diseño de paleta. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-020).
- **RC-021 — AIN-S06; R9 P, Total.** Aislamiento por ámbito respecto al candidato/restauración. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-021).
- **RC-026 — AIN-S06; R9 P, Total.** R7-C1–C5 explícitos; ejecución de gate no acreditada. R7.1 vinculante solo C1–C5; gate no ejecutado. No promover otros detalles del caso. **Estado:** Remisión documental; prueba futura del criterio existente. R7.1 vinculante solo C1–C5; resto candidato. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-026).

