# Biblioteca de recursos versionados (AIN-19A)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-19A  
Parent: AIN-19  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S01, AIN-S02

## Objective / Scope
Recurso con ID, revisión, fuente/licencia, hash y verificación; fijar versión, no actualizar revisiones silenciosamente.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P154–157. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/19-recursos-visuales.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-080
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-80, bloque 02905, UI-10; P26, P27, P148, P152; CP01.
- Propietario propuesto: AIN-19A; grupo AC-23; US candidatas: —; AT candidatos: —.
- Obligación: Clasificación Mesh, Prop y Embedded Building.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «clasificar tres recursos», entonces se distinguen Mesh, Prop y Embedded Building.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-103
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-103, bloque 03170, UI-14; P135, P148, P157; CP01,CP11.
- Propietario propuesto: AIN-19A; grupo AC-23; US candidatas: —; AT candidatos: —.
- Obligación: Inventario de recursos esperados por elevación.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar inventario por elevación», entonces se muestran recursos esperados y estado de disponibilidad.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### CP-01
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Cada revisión identifica sus recursos de producción. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P135, P148, P154; P190.
- Propietario principal propuesto: AIN-19A; colaboradores: AIN-26A.
- Dependencias actuales del principal: AIN-S01, AIN-S02.
- RC explícitos: RC-080, RC-102, RC-103; US/AT candidatos por decisión: US-003, US-008, US-060, US-066, US-084, US-085, US-096, US-097, AT-11, AT-15, AT-17, AT-21.
- Caso verificable: Consultar dos revisiones con inventarios diferentes; cada una identifica recursos y versiones propios.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CP-10
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los recursos compartidos conservan versiones identificables. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P154, P155, P156; P190.
- Propietario principal propuesto: AIN-19A; colaboradores: AIN-26A.
- Dependencias actuales del principal: AIN-S01, AIN-S02.
- RC explícitos: RC-044, RC-057; US/AT candidatos por decisión: US-003, US-008, US-060, US-085, US-096, AT-11, AT-15.
- Caso verificable: Compartir versión A entre revisiones; publicar versión B sin cambiar referencias existentes silenciosamente.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **RC-080 (P)** — P26–27/P148/P152: tipo y función más independencia Embedded Building. Comprobación propuesta: Clasificar Mesh, Prop y Embedded Building; diseñar edificio independientemente de asignación a Network.
- **RC-103 (P)** — P135/P148/P157: inventario esperado por elevación existente y evidencia. Comprobación propuesta: Consultar cada variante con recursos Main/LOD y disponibilidad acreditada o desconocida, sin crear elevaciones.
- **CP-01 (E)** — P135/P148/P154: identidad de recurso independiente de archivo. Comprobación propuesta: Dos revisiones muestran inventario y versiones propios; renombrar archivo no cambia ID.
- **CP-10 (E)** — P154–156: versión compartida fija. Comprobación propuesta: Publicar B de recurso compartido A; ninguna referencia cambia sin adopción.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P077 | Scope existente (contribución local) | [Condición P077](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p077) |
| P148 | RC-103 | [Condición P148](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p148) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P154: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p154).
- P156: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p156).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P077 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Consultar definición versionada y procedencia; crear dos instancias desde un preset y editar una colocación: definición, preset, instancia y procedencia permanecen distinguibles y la otra instancia intacta. No convertir preset en dato verificado ni inventar miniatura. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p077).
- **P148 (S1.2; RC-103 (R4_4_INDICE_COMPLETO.md:189).)** — Registrar y consultar Main Mesh, LOD Mesh y sus texturas relacionadas con identidad y versión individuales; modificar relación de uno sin fusionar IDs ni atribuir a otro. Registrar origen y disponibilidad, mapas/canales sólo acreditados; ausencia _c/_i en Networks no es diagnóstico. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p148).
- **P154 (S1.3; Scope/Acceptance Tests existentes)** — Cambiar nombre de archivo sin implicar necesariamente cambio de identidad del recurso; conservar ID y referencias según versión. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p154).
- **P156 (S1.3; Scope/Acceptance Tests existentes)** — Distinguir biblioteca reutilizable y conjunto seleccionado para producción concreta; no confundir disponibilidad en biblioteca con inclusión en paquete. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p156).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **RC-080 — AIN-19A; R9 P, Parcial.** P26–27: clasificación de recurso por tipo nativo y función, incluidos Props/Trees; Embedded Building se diseña/produce independientemente de asignación a Network; no inferir formato. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-080).
- **RC-103 — AIN-19A; R9 P, Parcial.** P135/P148/P157: inventario esperado por elevación/variante existente con Main/LOD relacionados, fuente y disponibilidad; desconocido no equivale a faltante obligatorio; no crear elevaciones ni exigir LOD universal. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-103).

