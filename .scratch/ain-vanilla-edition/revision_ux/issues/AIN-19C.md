# Node Definitions (AIN-19C)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-19C  
Parent: AIN-19  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-19A, AIN-S02

## Objective / Scope
Múltiples Node Definitions con condiciones nativas; no inferir conexión real del dibujo.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P140–142. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/19-recursos-visuales.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **capacidad (E)** — P140–142/P153: no nuevo ID; contribuye a CP-04. Comprobación propuesta: Dos Node Definitions, distinta condición native flags y referencias; editar una no cambia segmento ni certifica conexión.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P140 | Scope existente (contribución local) | [Condición P140](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p140) |
| P142 | Scope existente (contribución local) | [Condición P142](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p142) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P140 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Registrar al menos dos Node Definitions de una misma Network Variant con identidad y condiciones nativas diferenciadas; edición de una no modifica otra ni Segment/LOD por implicación; no inferir conexión real del dibujo. 19B conserva CP-04 y 19C su colaboración. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p140).
- **P142 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Ejercitar por separado reflexión física, inversión funcional, reflexión de mesh y orientación nativa: una no desencadena implícitamente las demás. Registrar valores/condiciones nativas acreditadas, no inferirlas por geometría ni efecto de mesh. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p142).

