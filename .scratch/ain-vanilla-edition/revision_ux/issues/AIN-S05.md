# Workspace y componentes visuales (AIN-S05)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-S05  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S01, AIN-S03, AIN-S04

## Objective / Scope
Navegar por familia, redimensionar paneles, selección sincronizada y capas; zoom y exageración no alteran cotas. Prototipos visuales pendientes.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P65–71 P100–115. Contratos UX sintetizados, pendientes de cotejo literal. Unidad transversal nueva; no altera 01/02.

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.
Contribuye a US-073, US-074.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-004
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-04, bloque 01723, UI-03; P65, P66; -.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Espacio de trabajo con paneles redimensionables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «redimensionar un panel», entonces los demás siguen accesibles sin alterar el candidato.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-005
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-05, bloque 01723, UI-04; P70, P106; CV07.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Capas gráficas independientes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «alternar una capa», entonces las otras conservan su visibilidad y datos.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-008
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-08, bloque 01723, UI-04; P71, P110; CV02.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Zoom, desplazamiento y ajuste a selección.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «hacer zoom y ajustar a selección», entonces la selección queda visible sin modificar geometría.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-009
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-09, bloque 01723, UI-04; P71, P111; CV09.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Escala vertical configurable.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar escala vertical», entonces la representación cambia y las cotas reales permanecen.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-024
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-24, bloque 01723, UI-03; P66, P114; CV10.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Accesibilidad y escalado DPI.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar escala DPI», entonces controles y textos siguen utilizables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### CV-06
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: La selección se sincroniza entre vistas. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P109; P190.
- Propietario principal propuesto: AIN-S05; colaboradores: AIN-08D, AIN-22A, AIN-22B.
- Dependencias actuales del principal: AIN-S01, AIN-S03, AIN-S04.
- RC explícitos: RC-007; US/AT candidatos por decisión: US-072.
- Caso verificable: Seleccionar una entidad en vista, tabla e inspector sucesivamente; conservar la misma identidad en las representaciones aplicables.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CV-08
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los valores desconocidos no se representan como cero. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P108, P164; P190.
- Propietario principal propuesto: AIN-S05; colaboradores: AIN-08D, AIN-22A, AIN-22B.
- Dependencias actuales del principal: AIN-S01, AIN-S03, AIN-S04.
- RC explícitos: sin enlace explícito; US/AT candidatos por decisión: US-048, US-066, AT-01, AT-09.
- Caso verificable: Comparar valor desconocido con cero explícito; mostrar estados distintos en vistas e inspector.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### RC-024 — Accesibilidad y escalado DPI: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Change OS DPI; controls remain usable and warning text/icon distinguishable

R6: soporte de presentación compartida para RC-095, cuyo propietario principal es AIN-26A.


## WF-UX-08 — R3-A, contraste semántico vigente

E suficiente documentalmente; P precisión; D evidencia nativa; casos candidatos, no ejecutados. RAT-02/03 prevalecen sobre estados históricos P. No ampliar ratificación.

- **RC-004 — P** (P65–67). redimensionamiento no verifica ocultar/restaurar ni contexto permanente. Caso propuesto: Ocultar, restaurar y redimensionar panel; contexto de candidato y familia permanece visible; modelo no cambia.
- **RC-005 — P** (P70,106). alternar una capa no demuestra aplicabilidad a cada familia. Caso propuesto: Alternar capas aplicables en Roads y auxiliar; mostrar no aplicabilidad sin generar contenido; ninguna capa modifica datos.
- **RC-008 — P** (P71,110). zoom+ajuste no cubre desplazamiento, indicador de escala y cuadrícula del contrato visual. Caso propuesto: Zoom, pan, encuadre de selección, cuadrícula y escala: geometría y selección lógica intactas.
- **RC-009 — P** (P71,111). escala visual sin etiqueta de exageración deja ambigua medida. Caso propuesto: Cambiar exageración vertical, identificar modo explícitamente; volver a proporcional; cotas internas constantes.
- **RC-024 — P** (P66,114; RAT-03). DPI usable no equivale a accesibilidad completa; sin umbrales numéricos aprobados. Caso propuesto: Cambiar DPI, inspeccionar controles/textos y señales no cromáticas; registrar condiciones reales de prueba, sin inventar matriz obligatoria.
- **CV-06 — E** (P109,190). selección sucesiva por identidad en vista, tabla e inspector corresponde al criterio. Caso propuesto: Selección bidireccional y misma identidad; no deducir ID por posición de píxel.
- **CV-08 — E** (P108,164,190). distinguir desconocido/cero en vistas e inspector cubre criterio. Caso propuesto: Mostrar cero explícito, desconocido y no aplicable sin convertirlos a cero gráfico.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P065 | RC-004 | [Condición P065](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p065) |
| P066 | RC-004 | [Condición P066](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p066) |
| P067 | Scope existente (contribución local) | [Condición P067](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p067) |
| P069 | CV-08 | [Condición P069](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p069) |
| P070 | RC-005 | [Condición P070](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p070) |
| P071 | RC-008, RC-009 | [Condición P071](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p071) |
| P101 | Scope existente (contribución local) | [Condición P101](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p101) |
| P106 | RC-005 | [Condición P106](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p106) |
| P109 | CV-06 | [Condición P109](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p109) |
| P110 | RC-008 | [Condición P110](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p110) |
| P111 | RC-009 | [Condición P111](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p111) |
| P113 | Scope existente (contribución local) | [Condición P113](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p113) |
| P114 | RC-024 | [Condición P114](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p114) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P123: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p123).
- P124: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p124).
- P125: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p125).
- P126: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p126).
- P127: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p127).
- P128: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p128).
- P129: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p129).
- P130: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p130).


## RI-11/S1.4 — delimitación técnica

Complementa únicamente el Scope/criterios propios existentes. Evidencia pendiente; no modifica gates, dependencias, propietarios ni autorización.

- P132: [condición y evidencia](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p132).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-04 (P38 → P183 y RAT-01)** — Contrato temprano de familia/AI en S01; curaduría posterior en AIN-18. S02/S05 dependen de S01; 07B/C/D/E de S02/S05. No reasignar CA, no agregar aristas ni ejecutar. Localizadores del antecedente S1.5/S1.6: 7.

### Condiciones de aceptación S1.2–S1.4

- **P065 (S1.2; RC-004 (R4_4_INDICE_COMPLETO.md:25).)** — Desde una única ventana principal navegar Roads, Quays, Flood Walls, Canals y Fences y acceder al editor especializado correspondiente; cambiar familia no uniformiza cálculos ni obliga a abrir otra ventana principal. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p065).
- **P066 (S1.2; RC-004 (R4_4_INDICE_COMPLETO.md:25).)** — Redimensionar, ocultar y restaurar paneles dentro del workspace; en cada transición mantener visible contexto del candidato activo y familia, sin mutar candidato ni revisión. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p066).
- **P067 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Comparar dos familias con el mismo control/servicio compuesto: reutilizar infraestructura, mantener reglas y resultados de cálculo propios del editor; no aplicar fórmulas W/HW/PW/C de Roads a auxiliares. Verificar el contrato de cinco familias sin imponer motor único. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p067).
- **P069 (S1.2; CV-08 (R4_4_INDICE_COMPLETO.md:31).)** — Para una propiedad, comprobar separadamente estado del valor (incluido cero explícito/desconocido), aplicabilidad y evidencia; ninguno implica otro. Inspector, vistas y diagnóstico conservan los tres significados sin convertir desconocido o no aplicable en cero, ni presencia en verificación. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p069).
- **P070 (S1.2; RC-005 (R4_4_INDICE_COMPLETO.md:26).)** — En cada familia y contexto aplicable activar, ocultar y combinar capas configurables; las no aplicables no crean gráficos y las desconocidas no simulan datos; ninguna operación modifica datos. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p070).
- **P071 (S1.2; RC-008 (R4_4_INDICE_COMPLETO.md:27), RC-009 (R4_4_INDICE_COMPLETO.md:28).)** — Ejecutar zoom, pan, encuadre y exageración vertical y regresar a escala normal; dimensiones, coordenadas, identidad y geometría almacenadas permanecen idénticas antes/después. Transformaciones exclusivamente visuales. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p071).
- **P101 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Reutilizar componentes gráficos comunes entre las cinco familias donde proceda, comprobando que cada una mantiene su motor/reglas geométricas específicos y no se exige un motor común; un cambio de vista de familia no traslada fórmulas viales. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p101).
- **P106 (S1.2; RC-005 (R4_4_INDICE_COMPLETO.md:26).)** — Contrastar las 16 capas aprobadas: Physical Geometry, Functional Geometry, Mesh Geometry, Dimensions, Coordinates, Direction, Props & Trees, Markings, Terrain, Water, Collision Envelope, Water Blocking, Structures, Reference, Diagnostics, Selection. Cada una tiene aplicabilidad por familia/contexto; ausencia o desconocido no genera datos, ni activa regla técnica sin evidencia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p106).
- **P109 (S1.2; CV-06 (R4_4_INDICE_COMPLETO.md:30).)** — Seleccionar recíprocamente elemento en cada vista gráfica, tabla e inspector aplicables: misma identidad activa en todas; cambio de selección no modifica datos y no se deduce identidad de píxeles. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p109).
- **P110 (S1.2; RC-008 (R4_4_INDICE_COMPLETO.md:27).)** — Ejecutar zoom, pan, encuadre, mostrar cuadrícula e indicador de escala; a escala normal comprobar proporcionalidad y relación indicada con distancias conocidas, operaciones sin mutación geométrica ni cambio de identidad. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p110).
- **P111 (S1.2; RC-009 (R4_4_INDICE_COMPLETO.md:28).)** — Activar exageración vertical, identificar explícitamente que está activa (factor cuando corresponda), restaurar proporcionalidad; cotas, geometría interna y referencias permanecen sin cambio. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p111).
- **P113 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — En representaciones físicas y funcionales aplicables usar símbolos vectoriales reconocibles en vez de cajas genéricas; selección por símbolo y nombre remite a misma definición. No presentar una silueta desconocida como acreditada ni fijar paleta o biblioteca nueva. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p113).
- **P114 (S1.2; RC-024 (R4_4_INDICE_COMPLETO.md:29).)** — Sin distinguir colores, comprobar que estados, advertencias y diferencias funcionales se reconocen mediante texto, símbolo u otra señal no cromática, tanto en diagnóstico como en vistas aplicables; no certificar accesibilidad integral ni imponer umbrales no aprobados. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p114).
- **P123 (S1.3; Scope/Acceptance Tests existentes)** — Distinguir paletas de materiales, funciones, representación técnica e interfaz; cambiar tema sin alterar significado de material o función. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p123).
- **P124 (S1.3; Scope/Acceptance Tests existentes)** — Usar referencias de materiales reales y superficies Vanilla para colores representativos; no exigir equivalencia fotométrica ni HEX definitivos. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p124).
- **P125 (S1.3; Scope/Acceptance Tests existentes)** — Aplicar variación cromática regional sin modificar geometría ni propiedades funcionales. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p125).
- **P126 (S1.3; Scope/Acceptance Tests existentes)** — Usar Material Symbols como preferencia para iconos generales, no como exclusividad. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p126).
- **P127 (S1.3; Scope/Acceptance Tests existentes)** — Admitir bibliotecas complementarias si aportan símbolos adecuados y cumplen licencia y procedencia P131. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p127).
- **P128 (S1.3; Scope/Acceptance Tests existentes)** — Cuando no exista símbolo adecuado para elemento especializado, utilizar símbolo propio de AIN. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p128).
- **P129 (S1.3; Scope/Acceptance Tests existentes)** — Distinguir iconos UI, símbolos técnicos, siluetas físicas y símbolos de presentación. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p129).
- **P130 (S1.3; Scope/Acceptance Tests existentes)** — Preferir SVG para recursos vectoriales y distribuirlos localmente; preservar PNG nativo de thumbnail y tooltip. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p130).
- **P132 (S1.4; Scope)** — Evaluar prototipos reales de interfaz y representación según contexto; comprobar pareja gráfica a tamaño nativo 109×100/492×147, semántica y casos densos según AT existentes. No fijar paleta definitiva sin evaluación. **Evidencia pendiente / fallo:** Prototipos identificados por revisión y contexto, resultados de legibilidad y conflictos documentados; no declarar validación visual sin evidencia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p132).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **RC-004 — AIN-S05; R9 P, Total.** Ventana y paneles con contexto, ocultar/restaurar. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-004).
- **RC-005 — AIN-S05; R9 P, Total.** Aplicabilidad de capas y ausencia de contenido ficticio. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-005).
- **RC-008 — AIN-S05; R9 P, Total.** Desplazamiento, cuadrícula, escala y ausencia de mutación. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-008).
- **RC-009 — AIN-S05; R9 P, Total.** Exageración explícita y no modifica dimensiones. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-009).
- **RC-024 — AIN-S05; R9 P, Parcial.** RAT-03: comprobar cambio DPI con controles/textos utilizables y señales no solo cromáticas; no fijar matriz DPI, umbral ni certificar accesibilidad integral. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-024).

