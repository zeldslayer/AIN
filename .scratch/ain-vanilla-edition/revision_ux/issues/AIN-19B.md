# Segment Definitions (AIN-19B)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-19B  
Parent: AIN-19  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-19A, AIN-S02

## Objective / Scope
Múltiples Segment Definitions con condiciones nativas y referencia de orientación; no generar mesh.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P139 P141–142. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/19-recursos-visuales.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### CP-04
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Segment y Node conservan sus condiciones nativas. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P139, P140, P141, P153; P190.
- Propietario principal propuesto: AIN-19B; colaboradores: AIN-19C.
- Dependencias actuales del principal: AIN-19A, AIN-S02.
- RC explícitos: RC-082; US/AT candidatos por decisión: US-045, US-063.
- Caso verificable: Registrar múltiples definiciones Segment y Node con condiciones distintas; conservar condiciones nativas y asociación por variante.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **CP-04 (P)** — P139–142/P153: condiciones Segment y Node; propietario 19B con 19C colaborador. Comprobación propuesta: Dos Segment Definitions y dos Node Definitions por variante con condiciones raw distintas y orientaciones; no confundir reflexión física, funcional, mesh ni orientación.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P139 | CP-04 | [Condición P139](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p139) |
| P140 | CP-04 | [Condición P140](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p140) |
| P142 | CP-04 | [Condición P142](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p142) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P139 (S1.2; CP-04 (R4_4_INDICE_COMPLETO.md:192).)** — Registrar al menos dos Segment Definitions de una misma Network Variant sin fusionarlas: condiciones nativas y orientación distinguibles; editar una no altera la otra ni Node/LOD por implicación; sin simular conexión. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p139).
- **P140 (S1.2; CP-04 (R4_4_INDICE_COMPLETO.md:192).)** — Registrar al menos dos Node Definitions de una misma Network Variant con identidad y condiciones nativas diferenciadas; edición de una no modifica otra ni Segment/LOD por implicación; no inferir conexión real del dibujo. 19B conserva CP-04 y 19C su colaboración. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p140).
- **P142 (S1.2; CP-04 (R4_4_INDICE_COMPLETO.md:192).)** — Ejercitar por separado reflexión física, inversión funcional, reflexión de mesh y orientación nativa: una no desencadena implícitamente las demás. Registrar valores/condiciones nativas acreditadas, no inferirlas por geometría ni efecto de mesh. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p142).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **CP-04 — AIN-19B; R9 P, Parcial.** P139–142/P153: registrar condiciones nativas por Segment/Node Definition con diccionario Native Flags; multiplicidad permitida no cardinalidad obligatoria; 19B propietario, 19C colaborador; no inferir compatibilidad. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cp-04).

