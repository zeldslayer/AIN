# Exportación gráfica y snapshot (AIN-22C)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-22C  
Parent: AIN-22  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-22A, AIN-22B

## Objective / Scope
PNG/SVG técnico y snapshot 1×1 separado de preview; revisión/escala independientes de zoom/DPI.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P116–119. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/22-vistas-tecnicas.md)

## User Stories
- US-083: Como autor, quiero exportar snapshot mínimo y vistas técnicas separadas, para ahorrar espacio sin confundir formatos. **CA:** Snapshot 1×1 admitido, no preview Workshop; frontal/planta PNG/SVG independientes de zoom/DPI.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-18.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-083
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-22C.
- Historia original: Como autor, quiero exportar snapshot mínimo y vistas técnicas separadas, para ahorrar espacio sin confundir formatos.
- CA original: Snapshot 1×1 admitido, no preview Workshop; frontal/planta PNG/SVG independientes de zoom/DPI.
- Decisiones de contraste: P122,P137.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Frontal XZ, planta XY, perfil YZ cuando corresponda; preservar snapshot y exportación independiente de DPI.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-083 (P)** — P122/P137: orientación histórica corregida; composiciones independientes. Comprobación propuesta: PNG/SVG técnico frontal XZ, planta XY y perfil YZ pertinente; origen/revisión/escala, zoom/DPI no afectan semántica; snapshot 1×1 distinto de preview Workshop.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P122 | US-083 | [Condición P122](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P117: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p117).
- P130: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p130).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-01 (P12/P102 → P122, 05166)** — X transversal, Y longitudinal, Z vertical; XZ sección, XY planta, YZ perfil. En referencias geométricas históricas Y0 significa Z0; conservar magnitudes, no convertir offsets nativos, raw XYZ, ejes OBJ ni código. No acreditar aceptación geométrica. Localizadores del antecedente S1.5/S1.6: 39, 47.

### Condiciones de aceptación S1.2–S1.4

- **P122 (S1.2; US-083 (R4_4_INDICE_COMPLETO.md:256).)** — Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122).
- **P117 (S1.3; Scope/Acceptance Tests existentes)** — Verificar composiciones independientes de vista técnica, thumbnail y tooltip; preservar formatos y contratos respectivos, sin derivar obligatoriamente una composición de otra. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p117).
- **P130 (S1.3; Scope/Acceptance Tests existentes)** — Preferir SVG para recursos vectoriales y distribuirlos localmente; preservar PNG nativo de thumbnail y tooltip. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p130).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-083 — AIN-22C; R9 P, Parcial.** P117/P122/P137: frontal XZ y planta XY PNG/SVG independientes del zoom/DPI, composición técnica independiente de thumbnail/tooltip; snapshot mínimo 1×1 distinto de preview Workshop; perfil YZ solo pertinente. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-083).

