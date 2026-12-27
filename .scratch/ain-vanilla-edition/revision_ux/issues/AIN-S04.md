# Diagnósticos contextualizados (AIN-S04)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-S04  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S02

## Objective / Scope
Navegar un diagnóstico por regla, gravedad, revisión y ámbito; hipótesis no bloquean. Solo impedir la salida afectada.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P69 P76 P92. Contratos UX sintetizados, pendientes de cotejo literal. Unidad transversal nueva; no altera 01/02.

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.
Contribuye a US-090.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-22.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-014
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-14, bloque 01723, UI-09; P76, P114; CV10.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Diagnósticos navegables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «activar un diagnóstico asociado a entidad», entonces se localiza la entidad y su motivo.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-041
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-41, bloque 02034, UI-09; P69, P92, P97; CP12.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Indicadores Vanilla/DLC/Mod/No verificado.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar recursos con estados distintos», entonces se muestran Vanilla/DLC/Mod/No verificado según evidencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-046
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-46, bloque 02034, UI-09; P74, P76; CV10.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Previsualización de consecuencias antes de aplicar cambios.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «previsualizar cambio», entonces se muestran consecuencias antes de confirmación.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-058
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-58, bloque 02237, UI-09; P92, P97, P164; CP16.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Diferenciar recursos nativos y dependientes de mods.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar recurso nativo y dependiente de mod», entonces se distingue dependencia acreditada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-066
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-66, bloque 02688, UI-09; P92, P164; CP12.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Exclusión mutua de efectos de superficie.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar efectos con exclusión acreditada», entonces se informa incompatibilidad sin inventar exclusiones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-076
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-76, bloque 02748, UI-09; P92, P105, P164; CV10.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Advertencias de superficies coincidentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar superficies coincidentes», entonces se advierte coincidencia según regla acreditada sin corregir automáticamente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-104
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-104, bloque 03170, UI-09; P69, P97, P159; CP12.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Diferenciar dependencias detectadas y dependencias obligatorias.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar dependencia detectada y obligatoria», entonces se distingue detección de obligatoriedad acreditada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### CV-10
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Las advertencias son identificables sin depender del color. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P114; P190.
- Propietario principal propuesto: AIN-S04; colaboradores: AIN-S05.
- Dependencias actuales del principal: AIN-S02.
- RC explícitos: RC-014, RC-024, RC-046, RC-076; US/AT candidatos por decisión: US-090, AT-22.
- Caso verificable: Mostrar advertencia con color desactivado; identificar estado por texto o símbolo sin depender del color.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Ratificación WF-UX-08-RAT-01
- AIN-S04 → AIN-06: integración obligatoria antes de aceptación AIN-32; no bloquea inicio. Verificar interoperabilidad mediante los criterios de ambas unidades y registrar evidencia de revisión exacta.

### RC-046 — Previsualización de consecuencias antes de aplicar cambios: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Preview change before commit, show affected dimensions/diagnostics and unknowns, cancel leaves state intact

### RC-104 — Diferenciar dependencias detectadas y dependencias obligatorias: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Show detected resource and evidence-backed mandatory resource separately; unknown status remains unknown


## WF-UX-08 — R3-A, contraste semántico vigente

E suficiente documentalmente; P precisión; D evidencia nativa; casos candidatos, no ejecutados. RAT-02/03 prevalecen sobre estados históricos P. No ampliar ratificación.

- **RC-014 — P** (P76,114). localizar entidad y motivo omite gravedad, revisión y alcance de bloqueo. Caso propuesto: Navegar advertencia y error desde regla y entidad; identificar nivel/revisión/salida afectada; no bloquear salida independiente.
- **RC-041 — P** (P69,92,97). etiquetas no bastan si se confunde dependencia con verificación. Caso propuesto: Mostrar Vanilla, DLC, Mod y no verificado según evidencia por revisión; no deducir obligación por presencia.
- **RC-046 — P** (P74,76; RAT-03). previsualización genérica omite consecuencias desconocidas y cancelación. Caso propuesto: Mostrar diff de efectos conocidos y diagnósticos y áreas sin evidencia; cancelar sin mutación; confirmar por S03.
- **RC-058 — E** (P69,97). distinción nativo/mod acreditada cubre obligación, independiente de uso obligatorio. Caso propuesto: Consultar dos recursos con fuentes y estado verificado; tercero desconocido no clasificado como vanilla ni mod necesario.
- **RC-066 — D** (P69,92,97). no existe lista universal demostrada de exclusiones superficiales. Caso propuesto: Caso acreditado emite incompatibilidad por regla y contexto; combinación no verificada queda hipótesis, no error vinculante.
- **RC-076 — D** (P69,76,92). coincidencia geométrica no demuestra incompatibilidad funcional. Caso propuesto: Demostrar coincidencia de dos superficies, informar regla acreditada y no corregir automáticamente; sin evidencia, advertencia condicionada.
- **RC-104 — P** (P69,97,159; RAT-03). distinguir indicadores sin registrar procedencia y condición de obligatoriedad. Caso propuesto: Mostrar dependencia detectada, obligatoria acreditada y desconocida por revisión; bloquear exclusivamente salida con obligación incumplida.
- **CV-10 — E** (P114,190). caso sin color prueba posibilidad de identificar estado; no certifica toda accesibilidad. Caso propuesto: Desactivar color y distinguir advertencia/error por texto o símbolo en la navegación diagnóstica.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P069 | RC-041 | [Condición P069](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p069) |
| P076 | RC-014 | [Condición P076](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p076) |
| P092 | RC-014 | [Condición P092](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p092) |
| P097 | RC-041 | [Condición P097](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p097) |
| P114 | CV-10 | [Condición P114](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p114) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P069 (S1.2; RC-041 (R4_4_INDICE_COMPLETO.md:18).)** — Para una propiedad, comprobar separadamente estado del valor (incluido cero explícito/desconocido), aplicabilidad y evidencia; ninguno implica otro. Inspector, vistas y diagnóstico conservan los tres significados sin convertir desconocido o no aplicable en cero, ni presencia en verificación. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p069).
- **P076 (S1.2; RC-014 (R4_4_INDICE_COMPLETO.md:17).)** — Navegar desde diagnóstico hasta entidad/regla/revisión afectada, distinguiendo gravedad y alcance exacto de bloqueo; un error impide únicamente la salida afectada y la advertencia/hipótesis sin evidencia no bloquea por sí sola. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p076).
- **P092 (S1.2; RC-014 (R4_4_INDICE_COMPLETO.md:17).)** — Registrar hipótesis no verificada como tal; consultar diagnóstico e intentar salida: la hipótesis por sí sola no la bloquea. Impedir únicamente salidas con incumplimiento acreditado de regla aplicable, sin inventar umbrales ni validar comportamiento por presencia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p092).
- **P097 (S1.2; RC-041 (R4_4_INDICE_COMPLETO.md:18).)** — Comparar propiedad disponible pero no aplicable, disponible aplicable con efecto desconocido y efecto observado contextualizado; registrar disponibilidad, aplicabilidad y comportamiento efectivo independientemente. No generalizar por AI, familia, elevación ni dependencia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p097).
- **P114 (S1.2; CV-10 (R4_4_INDICE_COMPLETO.md:24).)** — Sin distinguir colores, comprobar que estados, advertencias y diferencias funcionales se reconocen mediante texto, símbolo u otra señal no cromática, tanto en diagnóstico como en vistas aplicables; no certificar accesibilidad integral ni imponer umbrales no aprobados. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p114).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **RC-014 — AIN-S04; R9 P, Total.** Regla, gravedad, revisión y alcance más hipótesis no bloqueantes. R4.5-B: revisión/nivel universal por diagnóstico son detalles candidatos; no imponerlos. P160 rige verificación por revisión. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-014).
- **RC-041 — AIN-S04; R9 P, Parcial.** Clasificar Vanilla/DLC/Mod independientemente de evidencia; registrar desconocido/no verificado, sin deducir dependencia obligatoria por mera presencia. P160 aplica a verificaciones de revisión concreta. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-041).
- **RC-046 — AIN-S04; R9 P, Parcial.** RAT-03: antes de confirmar mostrar consecuencias conocidas (dimensiones, diagnósticos) y las desconocidas; cancelar sin mutación. Diff es candidato, no formato obligatorio. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-046).
- **RC-066 — AIN-S04; R9 D, Técnica.** Par de superficies y combinación concreta, regla/fuente nativa, entorno y resultado compatible/incompatible; caso no probado permanece hipótesis, no lista universal. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-066).
- **RC-076 — AIN-S04; R9 D, Técnica.** Mismas geometrías coincidentes, dos superficies con función y regla identificadas, evidencia del efecto funcional; coincidencia sola no prueba incompatibilidad ni autoriza autocorrección. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-076).
- **RC-104 — AIN-S04; R9 P, Parcial.** RAT-03: indicar procedencia y distinguir detectado, obligatorio acreditado y desconocido; falta solo bloquea salida afectada si requisito acreditado. No deducir DLC/mod. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-104).



## RI11-G1-01 — complemento ratificado (prevalece solo en los cuatro casos G1)

### RI11-G1-01/B — RC-066 — Exclusividad de autoría y preservación de donantes

Propietario: AIN-S04. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

En la autoría de superficies del editor vanilla, Create Pavement, Create Gravel y Create Ruining son mutuamente excluyentes según el propietario. No confundir la regla de edición con una restricción universal de valores raw: el inventario histórico registra 17/761 con dos flags activos (12 Gravel+Ruining y 5 Pavement+Ruining), todos fuera de los AIType exactos RoadAI/RoadBridgeAI/RoadTunnelAI. Preservar los valores del donante importado, informar mediante advertencia contextual, sin autocorrección ni bloqueo por coexistencia raw. La ausencia de los tres flags no implica invisibilidad: distinguir la malla y el shader. Mantener la configuración independiente por elevación e interpretar cada malla por su shader; no establecer por inferencia qué resultado produce cualquier combinación.

**Condición original de aceptación (íntegra):** Par de superficies y combinación concreta, regla/fuente nativa, entorno y resultado compatible/incompatible; caso no probado permanece hipótesis, no lista universal.

**Evidencia funcional residual (íntegra):** Comprobar por AI/level, build y shader la regla y efecto de par concreto; documentar interfaz, mapas y resultado de ambos flags; distinguir importado raw, edición y diagnóstico.

No se declara realizada la prueba ni verificado el efecto del motor.

### RI11-G1-01/C — RC-076 — Exclusividad de máscaras y coincidencias geométricas

Propietario: AIN-S04. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

En autoría, _p (acera) y _r (calzada) deben mantener regiones positivas mutuamente excluyentes: coincidencia positiva es ambigua; advertir contextualizadamente, sin prioridad universal ni inferir resultado fuera del shader y nivel. Distinguir solapamiento de píxeles de coincidencia de geometrías. La coincidencia horizontal a distinta altura es posible; permitir superposición intencional (por ejemplo, rails) si se evita z-fighting. Una coincidencia tridimensional puede dar lugar a z-fighting, no lo demuestra. La representación de sección transversal puede advertir posible coincidencia, no demostrar conflicto efectivo; no autocorregir ni bloquear por mera hipótesis de incompatibilidad.

**Condición original de aceptación (íntegra):** Mismas geometrías coincidentes, dos superficies con función y regla identificadas, evidencia del efecto funcional; coincidencia sola no prueba incompatibilidad ni autoriza autocorrección.

**Evidencia funcional residual (íntegra):** Comparar misma geometría y posición de dos superficies, máscaras y función identificadas, descartar coincidencia nominal, justificar regla por efecto observado.

No se declara realizada la prueba ni verificado el efecto del motor.

[Resolución](../../../../especificacion/ux/RI11_G1_01_RESOLUCION.md). Sin cambios en dependencias, estado de ejecución ni obligaciones ajenas.
