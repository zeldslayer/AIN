# Vistas técnicas viales (AIN-22A)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-22A  
Parent: AIN-22  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S05, AIN-08B, AIN-06

## Objective / Scope
Sección XZ/planta XY/perfil YZ pertinente con cotas y capas; no mesh ficticio.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P100–115. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/22-vistas-tecnicas.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-006
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-06, bloque 01723, UI-04; P103, P107, P108, P137; CV01,CV03.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Vértices, cotas y coordenadas consultables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar un vértice y una cota», entonces se muestran coordenadas X/Y/Z y dimensión correspondiente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-059
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-59, bloque 02567, UI-04; P100, P105, P106; CV04,CV05.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Separar geometría, apariencia y máscaras.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «alternar geometría, apariencia y máscaras», entonces cada representación puede consultarse por separado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-060
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-60, bloque 02567, UI-04; P106, P144; CV07.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Visualización independiente de máscaras.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «activar una máscara disponible», entonces se muestra sin alterar geometría ni textura original.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-073
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-73, bloque 02748, UI-04; P106, P144, P164; CV07.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Interpretación contextual de Alpha.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar Alpha en dos contextos», entonces se distingue interpretación acreditada o desconocida.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-083
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-83, bloque 02905, UI-04; P106, P144, P164; CV07.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Representación contextual de máscaras Alpha.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar máscara Alpha», entonces se representa según contexto acreditado o se marca desconocido.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-099
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-99, bloque 03170, UI-04; P72, P105; CV04.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Diferenciar simetría geométrica y funcional.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar simetría física y funcional», entonces se muestran como propiedades distintas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-100
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-100, bloque 03170, UI-04; P105, P106; CV04.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Mostrar el límite entre sentidos independientemente del eje geométrico.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar sección asimétrica», entonces el límite entre sentidos se distingue del eje geométrico.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### CV-01
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Las cotas coinciden con el modelo de datos. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P107, P108; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-006, RC-012, RC-042, RC-056, RC-092; US/AT candidatos por decisión: AT-01.
- Caso verificable: Comparar cotas mostradas con valores del modelo antes y después de cambiar precisión visual; los datos internos permanecen idénticos.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CV-02
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: La escala proporcional se conserva en vistas técnicas. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P110, P111; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-008; US/AT candidatos por decisión: US-074.
- Caso verificable: Medir dos distancias conocidas en vista técnica a escala normal; su razón coincide con el modelo. Identificar explícitamente cualquier exageración vertical.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CV-03
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Las coordenadas identifican correctamente su referencia. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P103, P122; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B, AIN-08D.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-006, RC-049; US/AT candidatos por decisión: US-028, US-029, US-040, US-063, US-083, AT-08.
- Caso verificable: Consultar un punto conocido en sección XZ, planta XY y perfil YZ; mostrar origen, referencia y unidades sin reinterpretar offsets nativos.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CV-04
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los límites físicos y funcionales son distinguibles. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P105, P106; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B, AIN-08B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-029, RC-036, RC-050, RC-055, RC-059, RC-099, RC-100; US/AT candidatos por decisión: US-046, US-074, AT-08, AT-18, AT-19.
- Caso verificable: Mostrar límites físicos y funcionales no coincidentes; distinguirlos y permitir consultar ambos sin confundir sus coordenadas.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CV-05
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: No aparecen elementos de mesh sin geometría definida. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P105, P138; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-059; US/AT candidatos por decisión: US-046, US-074, US-081, AT-08, AT-19.
- Caso verificable: Abrir candidato sin mesh definido; no dibujar mesh supuesto; conservar geometría de referencia identificada como tal.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CV-07
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Las capas no aplicables no generan geometría ficticia. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P106, P144, P164; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-005, RC-060, RC-073, RC-083; US/AT candidatos por decisión: US-046, US-048, US-066, US-074, AT-09, AT-18, AT-19.
- Caso verificable: Activar capa no aplicable o máscara sin evidencia; no generar geometría ficticia ni atribuir significado no acreditado.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CV-09
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: La exageración vertical no modifica los datos. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P111; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-009; US/AT candidatos por decisión: US-074.
- Caso verificable: Cambiar exageración vertical y volver a escala normal; indicar factor y comprobar que cotas y modelo no cambian.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CP-03
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: La geometría física y funcional permanecen diferenciadas. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P105, P137, P142; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B, AIN-08A.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-010, RC-090; US/AT candidatos por decisión: US-021, US-025, US-046, US-057, US-074, US-083, AT-08, AT-19.
- Caso verificable: Comparar geometría física y funcional no coincidente; mantener registros y representación diferenciados.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Ratificación WF-UX-08-RAT-01
- R4: compartir contratos visual y producción; XZ/XY/YZ y escalas comunes; inventario y condiciones nativas acreditadas; no añadir dependencia entre editores.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **RC-006 (P)** — P103/P107/P108/P137: coordenadas requieren marco y cuatro niveles de detalle. Comprobación propuesta: Seleccionar vértice/cota en XZ, XY, YZ; mostrar origen, unidad, marco y D1 general/D2 componentes/D3 funcional/D4 producción; dato exacto intacto.
- **RC-059 (P)** — P100/P105/P106: separar representación, no solo alternar apariencia. Comprobación propuesta: Alternar físico, funcional, mesh, envolventes y máscaras según aplicabilidad; no crear geometría no definida.
- **RC-060 (E)** — P106/P144: máscara disponible separada de textura/geometría. Comprobación propuesta: Activar máscara acreditada sin alterar ambas; ausencia o desconocido explícitos.
- **RC-073 (D)** — P106/P144/P164: Alpha carece de interpretación universal. Comprobación propuesta: Comparar dos shaders/contextos, mostrar interpretación acreditada o desconocida sin deducir efecto.
- **RC-083 (D)** — P106/P144/P164: representación de Alpha condicionada por perfil. Comprobación propuesta: Mostrar canal acreditado o ausencia de evidencia; no simular efectos no documentados.
- **RC-099 (E)** — P72/P105: simetría física vs funcional. Comprobación propuesta: Dos secciones físicas simétricas con carriles asimétricos; estados distintos y geometría intacta.
- **RC-100 (E)** — P105/P106: X0 no equivale al límite sentidos. Comprobación propuesta: Mostrar ambos ejes en sección asimétrica, consultar valores sin coincidir por defecto.
- **CV-01 (E)** — P107/P108/P190: precisión visual independiente. Comprobación propuesta: Comparar cotas de modelo y vista al cambiar precisión; dato interno idéntico.
- **CV-02 (E)** — P110/P111/P190: proporcionalidad a escala normal. Comprobación propuesta: Medir dos distancias conocidas y razón; exageración identificada y reversible.
- **CV-03 (E)** — P103/P122/P190: convención corregida prevalece. Comprobación propuesta: Punto XZ/XY/YZ con referencia, origen y unidad; no reinterpretar offsets raw.
- **CV-04 (E)** — P105/P190: límites funcional/físico no coincidentes. Comprobación propuesta: Consultar ambos límites de un caso conocido, sin confundir coordenadas.
- **CV-05 (E)** — P105/P190: geometría referencia no equivale a mesh. Comprobación propuesta: Candidato sin mesh: no dibujar supuesto; identificar geometría de referencia.
- **CV-07 (E)** — P106/P164/P190: ausencia y no aplicabilidad no generan contenido. Comprobación propuesta: Activar capa no aplicable/máscara desconocida: no geometría ficcional.
- **CV-09 (E)** — P111/P190: exageración solo presentación. Comprobación propuesta: Cambiar factor, identificarlo, restaurar escala normal; modelo y cotas intactos.
- **CP-03 (E)** — P105/P142/P190: física y funcional separadas. Comprobación propuesta: Comparar geometrías no coincidentes y preservar registros; no inferir reflexión mesh/orientación.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P070 | CV-07 | [Condición P070](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p070) |
| P071 | CV-09 | [Condición P071](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p071) |
| P072 | RC-099 | [Condición P072](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p072) |
| P100 | CV-04, CP-03, RC-059 | [Condición P100](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p100) |
| P103 | CV-03 | [Condición P103](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p103) |
| P104 | Scope existente (contribución local) | [Condición P104](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p104) |
| P105 | CV-04, CV-05, CP-03, RC-059 | [Condición P105](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p105) |
| P106 | CV-07, RC-059 | [Condición P106](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p106) |
| P107 | CV-01, RC-006 | [Condición P107](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p107) |
| P108 | CV-01, RC-006 | [Condición P108](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p108) |
| P110 | CV-02 | [Condición P110](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p110) |
| P111 | CV-09, CV-02 | [Condición P111](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p111) |
| P122 | CV-03 | [Condición P122](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122) |
| P137 | Scope existente (contribución local) | [Condición P137](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p137) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P115: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p115).
- P117: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p117).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-01 (P12/P102 → P122, 05166)** — X transversal, Y longitudinal, Z vertical; XZ sección, XY planta, YZ perfil. En referencias geométricas históricas Y0 significa Z0; conservar magnitudes, no convertir offsets nativos, raw XYZ, ejes OBJ ni código. No acreditar aceptación geométrica. Localizadores del antecedente S1.5/S1.6: 10, 130, 206.

### Condiciones de aceptación S1.2–S1.4

- **P070 (S1.2; CV-07 (R4_4_INDICE_COMPLETO.md:252).)** — En cada familia y contexto aplicable activar, ocultar y combinar capas configurables; las no aplicables no crean gráficos y las desconocidas no simulan datos; ninguna operación modifica datos. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p070).
- **P071 (S1.2; CV-09 (R4_4_INDICE_COMPLETO.md:253).)** — Ejecutar zoom, pan, encuadre y exageración vertical y regresar a escala normal; dimensiones, coordenadas, identidad y geometría almacenadas permanecen idénticas antes/después. Transformaciones exclusivamente visuales. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p071).
- **P072 (S1.2; RC-099 (R4_4_INDICE_COMPLETO.md:245).)** — Reflejar físicamente sin invertir función; en caso independiente invertir función sin reflejar físicamente. Mostrar estados distintos para simetría física y funcional; ninguna operación deduce reflexión mesh u orientación nativa. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p072).
- **P100 (S1.2; CV-04 (R4_4_INDICE_COMPLETO.md:250), CP-03 (R4_4_INDICE_COMPLETO.md:254), RC-059 (R4_4_INDICE_COMPLETO.md:241).)** — Consultar desde el mismo candidato representaciones técnica, funcional, de producción y de presentación como modos distinguibles; compartir datos no implica equivalencia de geometría ni composición gráfica. Ningún modo altera los datos ni fabrica mesh. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p100).
- **P103 (S1.2; CV-03 (R4_4_INDICE_COMPLETO.md:249).)** — En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p103).
- **P104 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Comparar vistas especializadas Roads, Quays, Flood Walls, Canals y Fences según contrato de familia; sólo representar parámetros y capas aplicables. Fence y otros datos sin evidencia permanecen desconocidos, no se extrapolan vistas viales. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p104).
- **P105 (S1.2; CV-04 (R4_4_INDICE_COMPLETO.md:250), CV-05 (R4_4_INDICE_COMPLETO.md:251), CP-03 (R4_4_INDICE_COMPLETO.md:254), RC-059 (R4_4_INDICE_COMPLETO.md:241).)** — En un candidato con límites no coincidentes, distinguir geometría física, funcional, mesh y envolventes de comportamiento, cada una con significado y evidencia propios; ausencia de mesh/envolvente acreditada no produce geometría ficticia ni inferencia de efecto. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p105).
- **P106 (S1.2; CV-07 (R4_4_INDICE_COMPLETO.md:252), RC-059 (R4_4_INDICE_COMPLETO.md:241).)** — Contrastar las 16 capas aprobadas: Physical Geometry, Functional Geometry, Mesh Geometry, Dimensions, Coordinates, Direction, Props & Trees, Markings, Terrain, Water, Collision Envelope, Water Blocking, Structures, Reference, Diagnostics, Selection. Cada una tiene aplicabilidad por familia/contexto; ausencia o desconocido no genera datos, ni activa regla técnica sin evidencia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p106).
- **P107 (S1.2; CV-01 (R4_4_INDICE_COMPLETO.md:247), RC-006 (R4_4_INDICE_COMPLETO.md:240).)** — Cambiar entre D1 general, D2 componentes, D3 funcional y D4 producción; verificar nivel de detalle y cotas conforme al contrato visual, sin alterar valores del modelo ni forzar datos no aplicables. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p107).
- **P108 (S1.2; CV-01 (R4_4_INDICE_COMPLETO.md:247), RC-006 (R4_4_INDICE_COMPLETO.md:240).)** — Cambiar precisión visual de cotas y comparar datos almacenados y resultados internos antes/después: idénticos; redondeo de presentación no cambia incremento ni precisión del cálculo. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p108).
- **P110 (S1.2; CV-02 (R4_4_INDICE_COMPLETO.md:248).)** — Ejecutar zoom, pan, encuadre, mostrar cuadrícula e indicador de escala; a escala normal comprobar proporcionalidad y relación indicada con distancias conocidas, operaciones sin mutación geométrica ni cambio de identidad. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p110).
- **P111 (S1.2; CV-09 (R4_4_INDICE_COMPLETO.md:253), CV-02 (R4_4_INDICE_COMPLETO.md:248).)** — Activar exageración vertical, identificar explícitamente que está activa (factor cuando corresponda), restaurar proporcionalidad; cotas, geometría interna y referencias permanecen sin cambio. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p111).
- **P122 (S1.2; CV-03 (R4_4_INDICE_COMPLETO.md:249).)** — Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122).
- **P137 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Con la revisión de origen, entregar tabla de coordenadas y geometría de referencia para producción, con marco, origen, unidades y ejes P122. Conservar parámetros raw CS1 separados; no equiparar referencia a mesh ni generar mesh automático. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p137).
- **P115 (S1.3; Scope/Acceptance Tests existentes)** — Comparar elevaciones mostrando diferencias mediante estados visuales según aplicabilidad; conservar proyección y datos originales. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p115).
- **P117 (S1.3; Scope/Acceptance Tests existentes)** — Verificar composiciones independientes de vista técnica, thumbnail y tooltip; preservar formatos y contratos respectivos, sin derivar obligatoriamente una composición de otra. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p117).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **RC-006 — AIN-22A; R9 P, Total.** Origen, marco, cuatro niveles y precisión incorporados; referencia de producción P137. D1–D4 y ejes según pertinencia; no imponer exportación universal. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-006).
- **RC-059 — AIN-22A; R9 P, Total.** Tipos y capas según aplicabilidad en lugar de alternar apariencia. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-059).
- **RC-073 — AIN-22A; R9 D, Técnica.** Alpha en dos perfiles concretos, mapa y contexto, interpretación/efecto documentados o desconocidos; no interpretar universalmente por disponibilidad de capa. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-073).
- **RC-083 — AIN-22A; R9 D, Técnica.** Perfil/canal Alpha, recurso y evidencia de significado; representación gráfica comparada con fuente acreditada, sin simular efectos desconocidos. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-083).



## RI11-G3-02 — disposición operativa ratificada

Solo para los siguientes RC; las filas históricas R9/S1.7 se conservan y su estado se actualiza por esta sección. No se certifica aceptación funcional.

- **RC-073:** Reserva levantada para planificación. Caso contextual dos perfiles con mapas de fuente en AIN-22A; no simular desconocido. Obligación original preservada.
- **RC-083:** Reserva levantada para planificación. Comparar representación esquemática con fuente y muestra contextual al aceptar AIN-22A. Obligación original preservada.

Precisión D aplicable cuando proceda: Separar receta de autoría y observación runtime: U ±1 es referencia Wire (V ±H/2); conservar UV nativas distintas de donante documentado (Tram Wire U ±0,01 y V ±1 observados). LOD cuadrado y máximos Main 2048×2048 / LOD 512×512 son política de autoría y advertencia, no prueba de límite del motor; no rechazar donantes nativos por esos supuestos. Conservar perfiles, mallas y materiales Main/LOD por rol; no fusionar Main_native y Main_alias por coincidencia de malla/shader. Desconocidos explícitos, sin diagnóstico bloqueante por hipótesis.

[Vigencia y evidencia](../../../../especificacion/ux/RI11_G3_02_RESOLUCION.md).
