# Markings y recursos visuales (AIN-19F)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-19F  
Parent: AIN-19  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-19A, AIN-19D, AIN-08C

## Objective / Scope
Registrar marcas longitudinales en _d, decals puntuales, árbol dinámico/prop fijo, IMT opcional.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P28 P146 P152. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/19-recursos-visuales.md)

## User Stories
- US-065: Como autor, quiero distinguir árbol dinámico y prop fijo, para mantener núcleo vanilla. **CA:** Solo árboles sustitución dinámica nativa; otros props requieren mod; variante fija si justificada.
- US-066: Como autor, quiero diseñar marcas y recursos visuales coherentes, para separar representación y mecánica. **CA:** Decals puntuales, marcas longitudinales integradas o IMT voluntario; registrar material, shader, máscaras, UV/tiling, mallas y flags por pieza/nivel.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-065
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-19F.
- Historia original: Como autor, quiero distinguir árbol dinámico y prop fijo, para mantener núcleo vanilla.
- CA original: Solo árboles sustitución dinámica nativa; otros props requieren mod; variante fija si justificada.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-30, UX-39.
- Disposición y criterio propuesto: Conservar distinción árbol dinámico y prop fijo; producción de recursos se complementa aparte.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-066
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-19F.
- Historia original: Como autor, quiero diseñar marcas y recursos visuales coherentes, para separar representación y mecánica.
- CA original: Decals puntuales, marcas longitudinales integradas o IMT voluntario; registrar material, shader, máscaras, UV/tiling, mallas y flags por pieza/nivel.
- Decisiones de contraste: P143,P144,P145,P146,P147,P148,P164.
- UX candidatas según matriz: UX-30, UX-39.
- Disposición y criterio propuesto: Registrar perfiles shader/versiones, canales, Main/LOD y Vertex Paint; marcas longitudinales _d; no exigir _c/_i en meshes Networks ni editar UV/texturas; reglas no acreditadas pendientes.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### RC-030
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-30, bloque 01856, UI-15; P28, P77, P146; CP16.
- Propietario propuesto: AIN-19F; grupo AC-16; US candidatas: US-065, US-066; AT candidatos: —.
- Obligación: Presets de Markings.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «aplicar preset de Markings», entonces se conservan sus parámetros y procedencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-039
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-39, bloque 02034, UI-15; P28, P103, P146; CP02.
- Propietario propuesto: AIN-19F; grupo AC-16; US candidatas: US-065, US-066; AT candidatos: —.
- Obligación: Anclajes relativos y absolutos para Markings.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar geometría con anclajes relativos y absolutos», entonces cada anclaje conserva su semántica.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-030 — Presets de Markings: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Apply a preset, retain source and parameters; longitudinal output remains _d

### RC-039 — Anclajes relativos y absolutos para Markings: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Change reference geometry; relative anchor follows reference, absolute retains coordinates in declared frame


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **US-065 (E)** — P53: árbol dinámico nativo distinto de prop fijo. Comprobación propuesta: Clasificar árbol y prop fijo; otra sustitución dinámica requiere mod, variante fija justificada.
- **US-066 (P)** — P143–148/P164: CA no explicita _d, Main/LOD y Vertex Paint por perfil. Comprobación propuesta: Decal puntual y marca longitudinal en _d; IMT opcional; registrar recursos/versiones, máscaras, UV/tiling y flags sin editar UV ni exigir _c/_i Networks.
- **RC-030 (E)** — RAT-03/P28/P146: preset distinto de instancia, IMT no requerido. Comprobación propuesta: Aplicar preset y conservar parámetros/procedencia; salida longitudinal en _d.
- **RC-039 (P)** — RAT-03/P103/P122: referencia y marco explícitos. Comprobación propuesta: Cambiar geometría anfitriona: anclaje relativo sigue referencia; absoluto conserva coordenadas en marco declarado.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P103 | RC-039 | [Condición P103](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p103) |
| P122 | RC-039 | [Condición P122](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P146: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p146).
- P152: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p152).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-05 (P144/P157 → 05490)** — En meshes Networks no exigir _c ni _i ni emitir diagnóstico por su ausencia. No extrapolar a Props/Buildings; conservar inventarios contextuales y reservas P164 por shader/canales y Vertex Paint. Localizadores del antecedente S1.5/S1.6: 50, 85.

### Condiciones de aceptación S1.2–S1.4

- **P103 (S1.2; RC-039 (R4_4_INDICE_COMPLETO.md:214).)** — En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p103).
- **P122 (S1.2; RC-039 (R4_4_INDICE_COMPLETO.md:214).)** — Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122).
- **P146 (S1.3; Scope/Acceptance Tests existentes)** — Registrar marcas longitudinales integradas en _d sin exigir IMT; conservar IMT opcional. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p146).
- **P152 (S1.3; Scope/Acceptance Tests existentes)** — Distinguir Prop Resource, Prop Placement, Prop Condition y Prop Preset, sin confundir recursos, definiciones y colocaciones. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p152).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-066 — AIN-19F; R9 P, Parcial.** P146/P147/P148/P164: longitudinales en _d, IMT no dependencia, Main/LOD y material/UV/tiling/máscaras/flags según perfil; Vertex Paint contextual, registrar UV sin editar; reglas no acreditadas diferidas. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-066).
- **RC-039 — AIN-19F; R9 P, Total.** Marco y origen relativos/absolutos explícitos, sin reinterpretar raw. No inventar API o transformación nativa. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-039).

