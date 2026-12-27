# Tooltip vial y casos densos (AIN-24)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-24  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-23

## Objective / Scope
Generar tooltip vial frontal y planta corta alineada 492×147, comprobar pareja a tamaño nativo y resolver o diagnosticar legibilidad de secciones densas.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/24-tooltip-road.md)

## User Stories
- US-076: Como autor, quiero generar tooltip frontal y planta corta alineada, para reconocer sección y dirección. **CA:** PNG 492×147; orden/anchos relativos, separadores físicos y marcas sin duplicar ancho; dos composiciones independientes.
- US-078: Como autor, quiero representar secciones densas, para no excluir vías por tamaño gráfico. **CA:** 6+6 y pares difíciles legibles, agrupación solo contiguos homogéneos con conteo/dirección; detectar conflicto en vez de ocultar atributos.

## Acceptance Tests
- AT-18: Render misma revisión con zoom/selección distintos | Misma semántica, tamaño nativo 109×100/492×147, transparencia thumbnail, sin overlays/velocidad/nivel; snapshot válido 1×1. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
- AT-19: Comparar 2+3/3+2, césped/árbol, tram compartido/reservado, 6+6 | Función, orden, dirección y distintivos reconocibles; conflicto reportado si no cabe; no modificar medidas.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-076
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-24.
- Historia original: Como autor, quiero generar tooltip frontal y planta corta alineada, para reconocer sección y dirección.
- CA original: PNG 492×147; orden/anchos relativos, separadores físicos y marcas sin duplicar ancho; dos composiciones independientes.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar dimensiones, alineación y composiciones independientes.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-078
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-24.
- Historia original: Como autor, quiero representar secciones densas, para no excluir vías por tamaño gráfico.
- CA original: 6+6 y pares difíciles legibles, agrupación solo contiguos homogéneos con conteo/dirección; detectar conflicto en vez de ocultar atributos.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar legibilidad y agrupación homogénea.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-18
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Render misma revisión con zoom/selección distintos

- Resultado original: Misma semántica, tamaño nativo 109×100/492×147, transparencia thumbnail, sin overlays/velocidad/nivel; snapshot válido 1×1. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.

- Propietario primario: AIN-24.

- Decisiones de contraste: P106,P116–P119.

- UX relacionadas (no equivalencia total): UX-05, UX-33, UX-59, UX-60, UX-94, UX-95, UX-97.

- US candidatas de matriz: US-073, US-074, US-075, US-077, US-080, US-081.

- Criterio consolidado: Conservar dimensiones y semántica histórica; capas y perfiles no alteran modelo ni introducen geometría ficticia.

- Estado: propuesto; sin ejecución.

### AT-19
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Comparar 2+3/3+2, césped/árbol, tram compartido/reservado, 6+6

- Resultado original: Función, orden, dirección y distintivos reconocibles; conflicto reportado si no cabe; no modificar medidas.

- Propietario primario: AIN-24.

- Decisiones de contraste: P72,P105,P106.

- UX relacionadas (no equivalencia total): UX-36, UX-50, UX-55, UX-90, UX-99, UX-100.

- US candidatas de matriz: US-046, US-047, US-068.

- Criterio consolidado: Distinguir simetría física/funcional y límite entre sentidos; no modificar dimensiones para encajar.

- Estado: propuesto; sin ejecución.

### CV-12
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los tooltips son legibles a resolución nativa. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P116, P117, P118, P132; P190.
- Propietario principal propuesto: AIN-24; colaboradores: AIN-25A, AIN-25B, AIN-25C, AIN-25D, AIN-25E.
- Dependencias actuales del principal: AIN-23.
- RC explícitos: RC-095; US/AT candidatos por decisión: US-075, AT-18, AT-20.
- Caso verificable: Inspeccionar tooltip 492×147 a tamaño nativo; comprobar legibilidad de información requerida mediante prototipo.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-076 (E)** — P53/P116–117: tooltip 492×147, composiciones distintas. Comprobación propuesta: Frontal/planta corta alineadas; orden/anchos relativos, separadores y marcas sin doble ancho.
- **US-078 (E)** — P53: legibilidad de densidad no autoriza ocultar atributos. Comprobación propuesta: 6+6 y pares difíciles; agrupar solo contiguos homogéneos con conteo/dirección, diagnosticar si no cabe.
- **AT-18 (P)** — P106/P116–119: caso integra 23/24/22C, perfiles independientes. Comprobación propuesta: Misma revisión con zoom/selección/DPI distintos: 109×100/492×147, transparencia thumbnail, sin overlay/velocidad/nivel; snapshot 1×1 separado. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
- **AT-19 (P)** — P72/P105/P106: simetría y límites físicos/funcionales deben distinguirse. Comprobación propuesta: 2+3/3+2, césped/árbol, tram compartido/reservado y 6+6 reconocibles; conflicto visible, no cambiar medidas.
- **CV-12 (D)** — P132/P190: legibilidad requiere prototipo a resolución real. Comprobación propuesta: Inspeccionar 492×147 a tamaño nativo; documentar fallos y atributos, sin fijar densidad máxima no ratificada.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P116 | CV-12 | [Condición P116](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p116) |
| P118 | Scope existente (contribución local) | [Condición P118](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p118) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P117: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p117).


## RI-11/S1.4 — delimitación técnica

Complementa únicamente el Scope/criterios propios existentes. Evidencia pendiente; no modifica gates, dependencias, propietarios ni autorización.

- P132: [condición y evidencia](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p132).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P116 (S1.2; CV-12 (R4_4_INDICE_COMPLETO.md:267).)** — Conservar composiciones y tamaños nativos 109×100 thumbnail y 492×147 tooltip; variar zoom/ajustes de vista técnica sin alterar formato/composición propia. La legibilidad a resolución nativa sigue exigiendo prototipo y no se declara probada. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p116).
- **P118 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Comprobar plantillas específicas Roads, Quays, Flood Walls, Canals y Fences, incluidas composiciones pertinentes de thumbnail/tooltip según contratos respectivos; no aplicar W/PW/C Roads a auxiliares ni inventar agua/aspecto Fence. Verificación de representación y evidencia nativa pendientes. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p118).
- **P117 (S1.3; Scope/Acceptance Tests existentes)** — Verificar composiciones independientes de vista técnica, thumbnail y tooltip; preservar formatos y contratos respectivos, sin derivar obligatoriamente una composición de otra. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p117).
- **P132 (S1.4; CV-12, AT-18/19.)** — Evaluar prototipos reales de interfaz y representación según contexto; comprobar pareja gráfica a tamaño nativo 109×100/492×147, semántica y casos densos según AT existentes. No fijar paleta definitiva sin evaluación. **Evidencia pendiente / fallo:** Prototipos identificados por revisión y contexto, resultados de legibilidad y conflictos documentados; no declarar validación visual sin evidencia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p132).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **AT-18 — AIN-24; R9 P, Parcial.** P116–119/P132: misma revisión con zoom/selección distintos, semántica igual; 109×100 transparente y 492×147 sin overlay/velocidad/nivel; snapshot 1×1 válido, composiciones independientes. Prototipo real y legibilidad no ejecutados. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-18). **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
- **AT-19 — AIN-24; R9 P, Total.** Simetría física/funcional, límites y capas distinguibles; conservar test original. Conservar parejas originales y prueba real pendiente. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-19).
- **CV-12 — AIN-24; R9 D, Técnica.** P132: tooltip real 492×147 a tamaño nativo de revisión identificada, casos densos; registrar atributos legibles y fallos, sin densidad máxima inventada. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cv-12).



## Complemento RI-11 — propagación final ratificada

### Propagación RI-11 — CV-12

RI11-G6-01/B con B05.2-R3; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: Prototipo real 492×147 identificado; atributos y conflictos en casos densos. Propietario, dependencias y aceptación funcional sin cambios.

RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
