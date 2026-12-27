# Thumbnail vial nativo (AIN-23)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-23  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-22A, AIN-19F, AIN-17

## Objective / Scope
Generar y previsualizar un thumbnail axonométrico vial 109×100 con semántica común y transparencia; conservar función e identidad gráfica.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/23-thumbnail-road.md)

## User Stories
- US-075: Como autor, quiero generar thumbnail axonométrico vanilla-compatible, para identificar asset en juego. **CA:** PNG 109×100 transparente, sin deformación; semántica común con tooltip.
- US-077: Como autor, quiero reconocer ancho, región, N/S/W y función en ambas imágenes, para distinguir configuraciones. **CA:** W físico, región/edición y N/S/W ratificada si aplica; sin velocidad o nivel; preservar cantidad/dirección/asimetría y rasgos distintivos. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-18.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-075
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-23.
- Historia original: Como autor, quiero generar thumbnail axonométrico vanilla-compatible, para identificar asset en juego.
- CA original: PNG 109×100 transparente, sin deformación; semántica común con tooltip.
- Decisiones de contraste: P112,P116.
- UX candidatas según matriz: UX-33, UX-94, UX-97.
- Disposición y criterio propuesto: Conservar dimensiones y transparencia; perfil visual no altera semántica.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-077
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-23.
- Historia original: Como autor, quiero reconocer ancho, región, N/S/W y función en ambas imágenes, para distinguir configuraciones.
- CA original: W físico, región/edición y N/S/W ratificada si aplica; sin velocidad o nivel; preservar cantidad/dirección/asimetría y rasgos distintivos. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
- Decisiones de contraste: P25,P58,P112.
- UX candidatas según matriz: UX-33, UX-94, UX-97.
- Disposición y criterio propuesto: Distinguir región y estilo; conservar atributos históricos y gramática WF-04.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### RC-033
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-33, bloque 01856, UI-16; P116, P117, P119; CV11,CV13.
- Propietario propuesto: AIN-23; grupo AC-18; US candidatas: US-075, US-077; AT candidatos: —.
- Obligación: Thumbnails derivados del modelo.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «solicitar thumbnail de revisión», entonces la representación corresponde al modelo de esa revisión.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-094
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-94, bloque 03123, UI-16; P116, P117, P118; CV11.
- Propietario propuesto: AIN-23; grupo AC-18; US candidatas: US-075, US-077; AT candidatos: —.
- Obligación: Perfiles de representación de miniaturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar perfil de thumbnail», entonces se distingue perfil de modelo y revisión.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-097
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-97, bloque 03123, UI-16; P123, P125, P129; CV11.
- Propietario propuesto: AIN-23; grupo AC-18; US candidatas: US-075, US-077; AT candidatos: —.
- Obligación: Identidad gráfica configurable por proyecto.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar identidad gráfica del proyecto», entonces no se modifica geometría ni semántica del candidato.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### CV-11
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los thumbnails son legibles a resolución nativa. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P116, P117, P118, P132; P190.
- Propietario principal propuesto: AIN-23; colaboradores: AIN-25A, AIN-25B, AIN-25C, AIN-25D, AIN-25E.
- Dependencias actuales del principal: AIN-22A, AIN-19F, AIN-17.
- RC explícitos: RC-033, RC-094, RC-095, RC-097; US/AT candidatos por decisión: US-075, AT-18, AT-20.
- Caso verificable: Inspeccionar thumbnail 109×100 a tamaño nativo; comprobar reconocimiento de elementos semánticos mediante prototipo, sin fijar umbral no ratificado.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Ratificación WF-UX-08-RAT-01
- Hito interno 1: infraestructura común, identidad, transparencia, semántica y resolución nativa; hito 2: thumbnail vial. Mantener bloqueos existentes hasta ratificar criterio independiente del hito 1.

### RC-094 — Perfiles de representación de miniaturas: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Select profile; retain source revision and geometry, output native size and semantics

### RC-097 — Identidad gráfica configurable por proyecto: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Change project presentation identity, geometry and required semantics unchanged


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-075 (E)** — P112/P116–119: 109×100 transparente y composición independiente. Comprobación propuesta: Inspeccionar axonometría nativa sin deformación y semántica compartida con tooltip; no copiar vista técnica.
- **US-077 (P)** — P25/P58/P112: región y estilo independientes. Comprobación propuesta: W físico, región/edición y N/S/W ratificada si aplica; preservar sentido, conteo, asimetría y distintivos; sin velocidad/nivel. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
- **RC-033 (E)** — P116/P117/P119: derivar de revisión concreta. Comprobación propuesta: Solicitar thumbnail de A tras editar B; identifica modelo/versiones de A, no resultado de revisión activa equivocada.
- **RC-094 (E)** — RAT-03/P116–118: plantilla/perfil distintos de modelo. Comprobación propuesta: Cambiar perfil conservando fuente/revisión, geometría y tamaño nativo; plantilla por familia.
- **RC-097 (P)** — RAT-03/P123–132: paletas separadas, regionalidad, procedencia; HEX no aprobados. Comprobación propuesta: Cambiar identidad gráfica sin cambiar función, geometría ni título; registrar recursos gráficos y licencia/versión.
- **CV-11 (D)** — P132/P190: reconocimiento exige prototipo real a resolución nativa. Comprobación propuesta: Inspeccionar 109×100 a tamaño nativo; documentar elementos reconocibles y conflictos, sin umbral inventado.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P116 | CV-11 | [Condición P116](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p116) |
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

- **P116 (S1.2; CV-11 (R4_4_INDICE_COMPLETO.md:262).)** — Conservar composiciones y tamaños nativos 109×100 thumbnail y 492×147 tooltip; variar zoom/ajustes de vista técnica sin alterar formato/composición propia. La legibilidad a resolución nativa sigue exigiendo prototipo y no se declara probada. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p116).
- **P118 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Comprobar plantillas específicas Roads, Quays, Flood Walls, Canals y Fences, incluidas composiciones pertinentes de thumbnail/tooltip según contratos respectivos; no aplicar W/PW/C Roads a auxiliares ni inventar agua/aspecto Fence. Verificación de representación y evidencia nativa pendientes. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p118).
- **P117 (S1.3; Scope/Acceptance Tests existentes)** — Verificar composiciones independientes de vista técnica, thumbnail y tooltip; preservar formatos y contratos respectivos, sin derivar obligatoriamente una composición de otra. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p117).
- **P132 (S1.4; CV-11)** — Evaluar prototipos reales de interfaz y representación según contexto; comprobar pareja gráfica a tamaño nativo 109×100/492×147, semántica y casos densos según AT existentes. No fijar paleta definitiva sin evaluación. **Evidencia pendiente / fallo:** Prototipos identificados por revisión y contexto, resultados de legibilidad y conflictos documentados; no declarar validación visual sin evidencia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p132).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-077 — AIN-23; R9 P, Parcial.** P25/P58/P112/P125: imágenes con W físico aplicable, región/edición, N/S/W solo ratificada y aplicable, función/cantidad/dirección/asimetría/distintivos; sin velocidad/nivel; variar región y estilo cromático independientemente. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-077). **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
- **RC-097 — AIN-23; R9 P, Parcial.** P123–132/RAT-03: paletas material/función/técnica/interfaz, variación regional y referencia de materiales con licencia/procedencia/versión; no cambiar geometría, función o título al variar color; HEX definitivos y prototipo pendientes. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-097).
- **CV-11 — AIN-23; R9 D, Técnica.** P132: thumbnail real 109×100 a tamaño nativo de revisión identificada; inspeccionar reconocimiento de elementos/distintivos y registrar conflictos, sin umbral nuevo. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cv-11).



## Complemento RI-11 — propagación final ratificada

### Propagación RI-11 — CV-11

RI11-G6-01/A; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: Prototipo real 109×100 identificado; reconocimiento y conflictos. Propietario, dependencias y aceptación funcional sin cambios.

RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
