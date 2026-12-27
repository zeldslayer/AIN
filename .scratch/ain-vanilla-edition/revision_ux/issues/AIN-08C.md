# Lane props y condiciones (AIN-08C)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-08C  
Parent: AIN-08  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-08A, AIN-S02, AIN-07A

## Objective / Scope
Lane de props sin ancho agregado; flags por dominio, posición con referencia nativa, anfitrión y huella; huérfano conservado.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P152–153. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/08-lanes-props.md)

## User Stories
- US-063: Como autor, quiero añadir lane auxiliar de props bajo demanda, para representar mobiliario real. **CA:** No sumar ancho; múltiples props, X/Y/Z, giro, repetición, flags, lane anfitrión; huella preserva paso útil.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-08.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-063
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-08C.
- Historia original: Como autor, quiero añadir lane auxiliar de props bajo demanda, para representar mobiliario real.
- CA original: No sumar ancho; múltiples props, X/Y/Z, giro, repetición, flags, lane anfitrión; huella preserva paso útil.
- Decisiones de contraste: P85,P122,P152,P153.
- UX candidatas según matriz: UX-01, UX-25, UX-31, UX-38, UX-40, UX-52, UX-53, UX-62, UX-96.
- Disposición y criterio propuesto: Usar ejes X transversal Y longitudinal Z vertical; distinguir recurso, colocación, condición y preset y flags nativos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### RC-031
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-31, bloque 01856, UI-15; P77, P152; -.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Presets de Props.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «aplicar preset de Props», entonces se distinguen recurso y colocación.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-040
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-40, bloque 02034, UI-15; P103, P122, P152; CP02.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Coordenadas locales y globales de Props.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar posición de Prop», entonces se distinguen coordenadas locales y globales.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-052
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-52, bloque 02237, UI-15; P103, P152, P154; CP02.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Identidad independiente de anclajes coincidentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear dos anclajes coincidentes», entonces mantienen identidades independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-053
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-53, bloque 02237, UI-15; P87, P152; -.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Inspector especializado por categoría de Prop.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Props de categorías distintas», entonces se muestran propiedades aplicables a cada categoría.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-052 — Identidad independiente de anclajes coincidentes: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Create two coincident anchors; edit one without changing other

### RC-053 — Inspector especializado por categoría de Prop: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Select different categories; show applicable fields and explicit unknowns


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-063 — P**. P122/P152–153 separan recurso, colocación, preset, condición y referencias; CA X/Y/Z sin marco explícito. Caso propuesto: Varios props, anclaje/rotación/repetición, flags por dominio, X transversal/Y longitudinal/Z vertical, huella y paso útil; raw intacto.
- **RC-031 — P**. P77/152 recurso y colocación no agotan preset/instancia definida. Caso propuesto: Aplicar preset a dos instancias; cambiar una colocación sin mutar recurso, preset ni otra instancia.
- **RC-040 — P**. P103/122 coordenadas locales/globales necesitan origen/unidades; no reinterpretar offsets. Caso propuesto: Consultar ambas referencias y origen; conservar offset nativo literal si no hay transformación acreditada.
- **RC-052 — E**. RAT-03 anclajes coincidentes independientes. Caso propuesto: Crear dos en misma posición, editar uno y preservar otro; no fusionar por coordenada.
- **RC-053 — P**. RAT-03 presentación por categoría no acredita propiedades nativas. Caso propuesto: Seleccionar categorías distintas, mostrar aplicables y desconocidas; 08C semántica, 08D inspector.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P077 | RC-031 | [Condición P077](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p077) |
| P103 | RC-040 | [Condición P103](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p103) |
| P122 | RC-040 | [Condición P122](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P152: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p152).
- P153: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p153).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-01 (P12/P102 → P122, 05166)** — X transversal, Y longitudinal, Z vertical; XZ sección, XY planta, YZ perfil. En referencias geométricas históricas Y0 significa Z0; conservar magnitudes, no convertir offsets nativos, raw XYZ, ejes OBJ ni código. No acreditar aceptación geométrica. Localizadores del antecedente S1.5/S1.6: 39, 93.

### Condiciones de aceptación S1.2–S1.4

- **P077 (S1.2; RC-031 (R4_4_INDICE_COMPLETO.md:67).)** — Consultar definición versionada y procedencia; crear dos instancias desde un preset y editar una colocación: definición, preset, instancia y procedencia permanecen distinguibles y la otra instancia intacta. No convertir preset en dato verificado ni inventar miniatura. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p077).
- **P103 (S1.2; RC-040 (R4_4_INDICE_COMPLETO.md:68).)** — En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p103).
- **P122 (S1.2; RC-040 (R4_4_INDICE_COMPLETO.md:68).)** — Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122).
- **P152 (S1.3; Scope/Acceptance Tests existentes)** — Distinguir Prop Resource, Prop Placement, Prop Condition y Prop Preset, sin confundir recursos, definiciones y colocaciones. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p152).
- **P153 (S1.3; Scope/Acceptance Tests existentes)** — Consultar condiciones de producción mediante el diccionario central Native Flags; no mantener definiciones paralelas contradictorias. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p153).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-063 — AIN-08C; R9 P, Parcial.** P152/153 y P122: diferenciar recurso, colocación, condición, preset, marco y referencia. Conservar lane auxiliar sin sumar ancho y reglas históricas de giro/repetición/flags/paso útil; no inferir huella ni compatibilidad. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-063).
- **RC-031 — AIN-08C; R9 P, Parcial.** P77/P152: consultar definición de preset, recurso, colocación, condición e instancia por separado, conservando procedencia; edición no fusiona entidades. No imponer cardinalidad ni almacenamiento. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-031).
- **RC-040 — AIN-08C; R9 P, Total.** Marco local/global, origen, unidades y offset literal. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-040).
- **RC-053 — AIN-08C; R9 P, Parcial.** RAT-03/P87/P152: mostrar campos aplicables por categoría y contexto; correspondencia nativa exige fuente, desconocido explícito. No certificar propiedad por categoría. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-053).

