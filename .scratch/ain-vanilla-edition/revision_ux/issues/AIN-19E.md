# Vertex Paint y LOD (AIN-19E)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-19E  
Parent: AIN-19  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-19D

## Objective / Scope
Asociar Main/LOD y Vertex Paint Profile por shader, complejidad informativa; sin límite universal no acreditado.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P147–149. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/19-recursos-visuales.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-072
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-72, bloque 02748, UI-14; P147, P164; CP07.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Especificación de Vertex Paint.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar Vertex Paint de Mesh», entonces se identifica perfil y canales acreditados.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-081
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-81, bloque 02905, UI-09; P147, P164; CP07.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Validación de canales de Vertex Paint.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «validar canal Vertex Paint», entonces se aplica solo regla acreditada del perfil.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-082
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-82, bloque 02905, UI-14; P139, P140, P148; CP04,CP08.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Configuración independiente de Segment, Node y LOD.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar Segment, Node y LOD», entonces cada definición conserva identidad y configuración independiente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-085
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-85, bloque 03020, UI-05; P147, P164; CP07.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Inspector de Vertex Paint RGBA.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar RGBA de Vertex Paint», entonces se distinguen canales y significado acreditado por perfil.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-087
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-87, bloque 03020, UI-14; P149; CP12.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Estimación de presupuesto de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar conjunto de texturas», entonces se informa estimación sin imponer presupuesto universal.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### CP-07
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Vertex Paint conserva su interpretación específica por shader. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P147, P164; P190.
- Propietario principal propuesto: AIN-19E; colaboradores: —.
- Dependencias actuales del principal: AIN-19D.
- RC explícitos: RC-072, RC-081, RC-085; US/AT candidatos por decisión: US-048, US-066, AT-09.
- Caso verificable: Comparar perfiles Vertex Paint de shaders distintos; conservar interpretación por perfil y marcar canales sin evidencia como desconocidos.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CP-08
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los recursos LOD se relacionan con su recurso principal. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P148, P154; P190.
- Propietario principal propuesto: AIN-19E; colaboradores: AIN-19A.
- Dependencias actuales del principal: AIN-19D.
- RC explícitos: RC-082; US/AT candidatos por decisión: US-003, US-060, US-066, US-085, US-096, AT-11, AT-15, AT-17.
- Caso verificable: Registrar Main Mesh y LOD Mesh relacionados; consultar vínculo y versiones sin confundir identidades.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **RC-072 (E)** — P147/P164: perfil Vertex Paint específico. Comprobación propuesta: Mostrar perfil y canales acreditados, no atribuir significado universal.
- **RC-081 (D)** — P147/P164: reglas por shader requieren evidencia. Comprobación propuesta: Canal acreditado se valida; desconocido no genera falso error.
- **RC-082 (E)** — P139–140/P148: configuración independiente. Comprobación propuesta: Editar LOD sin modificar Segment/Node; conservar vínculos explícitos.
- **RC-085 (D)** — P147/P164: interpretación RGBA contextual. Comprobación propuesta: Mostrar cuatro canales y significados solo acreditados por perfil.
- **RC-087 (P)** — P149: complejidad informativa, sin presupuesto universal. Comprobación propuesta: Mostrar dimensiones y estimación con método, unidad y origen; no declarar presupuesto obligatorio.
- **CP-07 (E)** — P147/P164: interpretación por perfil. Comprobación propuesta: Comparar dos shaders, marcar canal sin evidencia como desconocido.
- **CP-08 (E)** — P148/P154: Main/LOD meshes y texturas relacionados. Comprobación propuesta: Consultar vínculo y versiones Main y LOD sin fusionar IDs.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P139 | RC-082 | [Condición P139](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p139) |
| P140 | RC-082 | [Condición P140](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p140) |
| P148 | CP-08 | [Condición P148](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p148) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P149: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p149).


## RI-11/S1.4 — delimitación técnica

Complementa únicamente el Scope/criterios propios existentes. Evidencia pendiente; no modifica gates, dependencias, propietarios ni autorización.

- P147: [condición y evidencia](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p147).
- P164: [condición y evidencia](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p164).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P139 (S1.2; RC-082 (R4_4_INDICE_COMPLETO.md:206).)** — Registrar al menos dos Segment Definitions de una misma Network Variant sin fusionarlas: condiciones nativas y orientación distinguibles; editar una no altera la otra ni Node/LOD por implicación; sin simular conexión. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p139).
- **P140 (S1.2; RC-082 (R4_4_INDICE_COMPLETO.md:206).)** — Registrar al menos dos Node Definitions de una misma Network Variant con identidad y condiciones nativas diferenciadas; edición de una no modifica otra ni Segment/LOD por implicación; no inferir conexión real del dibujo. 19B conserva CP-04 y 19C su colaboración. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p140).
- **P148 (S1.2; CP-08 (R4_4_INDICE_COMPLETO.md:210).)** — Registrar y consultar Main Mesh, LOD Mesh y sus texturas relacionadas con identidad y versión individuales; modificar relación de uno sin fusionar IDs ni atribuir a otro. Registrar origen y disponibilidad, mapas/canales sólo acreditados; ausencia _c/_i en Networks no es diagnóstico. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p148).
- **P149 (S1.3; Scope/Acceptance Tests existentes)** — Mostrar indicadores de complejidad sin imponer límites universales bloqueantes carentes de evidencia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p149).
- **P147 (S1.4; CP-07, RC-072, RC-081)** — Asociar perfil al shader aplicable; separar comportamiento acreditado de desconocido. No extrapolar canales o valores entre shaders. **Evidencia pendiente / fallo:** Donante o ensayo contextual identificado, shader, Main/LOD cuando aplique, valores observados y resultado; sin evidencia mantener desconocido y no certificar perfil técnico. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p147).
- **P164 (S1.4; Scope existente)** — Registrar reglas por shader/canal/Vertex Paint solo con evidencia contextual; conservar desconocidos y diferir reglas no acreditadas. Corrección 05490: no exigir _c/_i ni diagnosticar su ausencia en meshes Networks; no extrapolar a Props/Buildings. **Evidencia pendiente / fallo:** Matriz contextual con fuente, aplicabilidad, resultado y desconocidos; verificar que reglas no acreditadas no se convierten en validaciones bloqueantes. Evidencia compartible con P147 sin fusionar obligaciones. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p164).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **RC-081 — AIN-19E; R9 D, Técnica.** P147: shader/version, Main/LOD aplicable, datos Vertex Paint y prueba/contexto de canal; validar reglas acreditadas, no convertir desconocidos en error. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-081).
- **RC-085 — AIN-19E; R9 D, Técnica.** P147: interpretación por canal RGBA y perfil, variaciones documentadas y efecto; no inferir semántica universal ni intercambiar canales. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-085).
- **RC-087 — AIN-19E; R9 P, Parcial.** P149 incorporada: informar complejidad como estimación; origen/método/unidad cuando existan, no hacer obligatoria fórmula, presupuesto o límite universal. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-087).



## RI11-G3-02 — disposición operativa ratificada

Solo para los siguientes RC; las filas históricas R9/S1.7 se conservan y su estado se actualiza por esta sección. No se certifica aceptación funcional.

- **RC-081:** Reserva levantada para planificación. Prueba contextual por perfil y rol en AIN-19E; conservar desconocido, G3-42 por cara sin inferencia GPU. Obligación original preservada.
- **RC-085:** Reserva levantada para planificación. Variación individual RGBA por canal/perfil/rol en AIN-19E. Obligación original preservada.

Precisión D aplicable cuando proceda: Separar receta de autoría y observación runtime: U ±1 es referencia Wire (V ±H/2); conservar UV nativas distintas de donante documentado (Tram Wire U ±0,01 y V ±1 observados). LOD cuadrado y máximos Main 2048×2048 / LOD 512×512 son política de autoría y advertencia, no prueba de límite del motor; no rechazar donantes nativos por esos supuestos. Conservar perfiles, mallas y materiales Main/LOD por rol; no fusionar Main_native y Main_alias por coincidencia de malla/shader. Desconocidos explícitos, sin diagnóstico bloqueante por hipótesis.

[Vigencia y evidencia](../../../../especificacion/ux/RI11_G3_02_RESOLUCION.md).
