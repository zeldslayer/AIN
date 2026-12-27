# Panel manual Asset Editor (AIN-21B)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-21B  
Parent: AIN-21  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-21A, AIN-19G, AIN-S04

## Objective / Scope
Panel manual con copia de valores y revisión de origen; nunca afirmar importación/validación automática.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P81 P158. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/21-fichas.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.
Contribuye a US-067.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-022
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-22, bloque 01723, UI-14; P81, P158; CP13.
- Propietario propuesto: AIN-21B; grupo AC-14; US candidatas: US-067; AT candidatos: —.
- Obligación: Copia directa de parámetros al Asset Editor.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «copiar un parámetro aplicable», entonces se obtiene valor y unidad para transferencia manual.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-034
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-34, bloque 01856, UI-14; P81, P158; CP13.
- Propietario propuesto: AIN-21B; grupo AC-14; US candidatas: US-067; AT candidatos: —.
- Obligación: Panel de transferencia al Asset Editor.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir transferencia manual», entonces se muestran parámetros y recursos aplicables sin generar CRP.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### CP-13
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: El panel de producción conserva los nombres nativos. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P158, P85, P87; P190.
- Propietario principal propuesto: AIN-21B; colaboradores: AIN-S02.
- Dependencias actuales del principal: AIN-21A, AIN-19G, AIN-S04.
- RC explícitos: RC-001, RC-022, RC-025, RC-034, RC-038, RC-054, RC-061, RC-096; US/AT candidatos por decisión: US-047, US-063, US-067, US-068, US-089, AT-13, AT-23.
- Caso verificable: Consultar panel manual y diccionario; nombres nativos coinciden con fuente aplicable, traducción o ayuda no sustituye identidad.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CP-17
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los cinco editores conservan sus particularidades. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P163, P54; P190.
- Propietario principal propuesto: AIN-21B; colaboradores: AIN-21A, AIN-07B, AIN-07C, AIN-07D, AIN-07E.
- Dependencias actuales del principal: AIN-21A, AIN-19G, AIN-S04.
- RC explícitos: sin enlace explícito; US/AT candidatos por decisión: US-001, US-002, US-015, US-017, US-027, US-031, US-032, US-062, US-067, US-079, AT-02, AT-03, AT-04, AT-20, AT-24.
- Caso verificable: Preparar fichas de cinco familias; mostrar campos aplicables propios y no exigir parámetros viales a auxiliares.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CP-18
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: AIN no depende de la generación automática de archivos CRP. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P134, P138, P145; P190.
- Propietario principal propuesto: AIN-21B; colaboradores: AIN-30C.
- Dependencias actuales del principal: AIN-21A, AIN-19G, AIN-S04.
- RC explícitos: sin enlace explícito; US/AT candidatos por decisión: US-066, US-081, AT-23.
- Caso verificable: Completar preparación manual de recursos y configuración sin requerir generación automática CRP ni editor UV.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Ratificación WF-UX-08-RAT-01
- R4: compartir contratos visual y producción; XZ/XY/YZ y escalas comunes; inventario y condiciones nativas acreditadas; no añadir dependencia entre editores.


## Precisión semántica vigente — bloque C
Fuentes: P81, P158, CP-13, CP-17, CP-18; CONTRATO_MODELO_DOMINIO.md y contratos especializados según aplicabilidad.

Obligación: Transferencia manual por familia y revisión, nombres nativos, sin CRP ni validación automática; particularidades de cinco editores.

Comprobación propuesta: Copiar parámetro con unidad y origen; cambiar familia y comprobar campos aplicables; ausencia de evidencia no se presenta como validación.

No autoriza implementación. Las notas históricas de propuesta no invalidan decisiones ratificadas; la evidencia nativa sigue pendiente cuando corresponda.


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **RC-022 (E)** — P81/P158: copia para acción manual, no automatización. Comprobación propuesta: Copiar valor aplicable, unidad y nombre raw con origen y revisión; faltante no sustituido por cero.
- **RC-034 (E)** — P81/P158: panel manual con recursos aplicables. Comprobación propuesta: Abrir panel por familia/revisión; mostrar campos y archivos acreditados, no importar ni generar CRP.
- **CP-13 (E)** — P85/P87/P158: nomenclatura nativa. Comprobación propuesta: Nombre raw coincide con diccionario contextual; ayuda traducida no reemplaza identificador.
- **CP-17 (E)** — P54/P163: independencia de cinco editores en producción. Comprobación propuesta: Preparar cinco fichas sin exigir W/PW/C Road a auxiliares; Fence desconocido permanece pendiente.
- **CP-18 (E)** — P134/P138/P145: producción manual, sin CRP automático ni editor UV. Comprobación propuesta: Preparar recursos y parámetros manualmente, sin declarar importación o verificación en juego.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P067 | CP-17 | [Condición P067](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p067) |
| P081 | RC-022, RC-034, CP-13 | [Condición P081](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p081) |
| P085 | CP-13 | [Condición P085](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p085) |
| P101 | CP-17 | [Condición P101](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p101) |
| P158 | RC-034, CP-13, RC-022 | [Condición P158](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p158) |
| P163 | CP-17 | [Condición P163](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p163) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-03 (US-015/031/032 → P54, P35–46)** — W/HW/PW/C, W=2HW=C+2PW y proyección vial se aplican solo a Roads donde corresponda. Los auxiliares tienen contratos propios; preservar CA histórico, AIN-03 protegido y referencias sin extender alcance. Localizadores del antecedente S1.5/S1.6: 69.

### Condiciones de aceptación S1.2–S1.4

- **P067 (S1.2; CP-17 (R4_4_INDICE_COMPLETO.md:225).)** — Comparar dos familias con el mismo control/servicio compuesto: reutilizar infraestructura, mantener reglas y resultados de cálculo propios del editor; no aplicar fórmulas W/HW/PW/C de Roads a auxiliares. Verificar el contrato de cinco familias sin imponer motor único. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p067).
- **P081 (S1.2; RC-022 (R4_4_INDICE_COMPLETO.md:222), RC-034 (R4_4_INDICE_COMPLETO.md:223), CP-13 (R4_4_INDICE_COMPLETO.md:224).)** — Desde panel manual de familia y revisión, consultar y copiar parámetros aplicables con nombre nativo, valor/unidad y origen; falta de dato diferenciada de cero; operación no crea/importa assets, CRP ni declara verificación. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p081).
- **P085 (S1.2; CP-13 (R4_4_INDICE_COMPLETO.md:224).)** — Comparar descripción inglesa mostrada con fuente nativa y conservarla literalmente, incluidas grafías; traducción/interpretación separadas. Si no existe tooltip, indicarlo sin reconstruirlo; panel manual conserva nombre nativo. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p085).
- **P101 (S1.2; CP-17 (R4_4_INDICE_COMPLETO.md:225).)** — Reutilizar componentes gráficos comunes entre las cinco familias donde proceda, comprobando que cada una mantiene su motor/reglas geométricas específicos y no se exige un motor común; un cambio de vista de familia no traslada fórmulas viales. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p101).
- **P158 (S1.2; RC-034 (R4_4_INDICE_COMPLETO.md:223), CP-13 (R4_4_INDICE_COMPLETO.md:224), RC-022 (R4_4_INDICE_COMPLETO.md:222).)** — Abrir panel manual para Asset Editor por familia/revisión y consultar valores, nombres nativos y recursos aplicables, con copia conforme P081 y estados de evidencia; sin automatizar importación, creación CRP o verificación real. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p158).
- **P163 (S1.2; CP-17 (R4_4_INDICE_COMPLETO.md:225).)** — Recorrer producción de las cinco familias (Roads, Quays, Flood Walls, Canals, Fences) con contratos, lógica y parámetros propios en cada etapa aplicable; componentes/servicios comunes no imponen reglas incompatibles ni fórmulas Road a auxiliares. Preservar datos desconocidos, gates de familia/AI y producción manual. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p163).

