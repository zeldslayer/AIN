# Slope automático y ficha Tunnel (AIN-11)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-11  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-09

## Objective / Scope
Registrar transición Slope/Tunnel con trinchera, perfil longitudinal referenciado, portales condicionados y datos estructurales separados de función de tránsito.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/11-slope-tunnel.md)

## User Stories
- US-039: Como autor, quiero modelar Slope como trinchera de muros laterales, para representar la transición automática de túnel. **CA:** Un único segmento automático sin nodos físicos internos; conservar recursos de nodo de donantes; portal simple/doble/separado condicionado.
- US-040: Como autor, quiero referenciar perfiles longitudinales y ejemplos Slope, para no universalizar un modelo. **CA:** AAH W8, Bézier 64×12 m como referencia, no regla de pendiente/longitud/gálibo ni PW deducido.
- US-044: Como autor, quiero registrar paredes, techo, pasillo técnico y gálibo Tunnel, para no confundir datos estructurales y tránsito. **CA:** Pasillo técnico no equivale a acera funcional; campos crudos separados; dato faltante visible.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-10.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-039
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-11.
- Historia original: Como autor, quiero modelar Slope como trinchera de muros laterales, para representar la transición automática de túnel.
- CA original: Un único segmento automático sin nodos físicos internos; conservar recursos de nodo de donantes; portal simple/doble/separado condicionado.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar Slope automático de segmento único.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-040
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-11.
- Historia original: Como autor, quiero referenciar perfiles longitudinales y ejemplos Slope, para no universalizar un modelo.
- CA original: AAH W8, Bézier 64×12 m como referencia, no regla de pendiente/longitud/gálibo ni PW deducido.
- Decisiones de contraste: P122.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Perfil longitudinal YZ; ejemplo AAH sigue siendo referencia no universal.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-044
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-11.
- Historia original: Como autor, quiero registrar paredes, techo, pasillo técnico y gálibo Tunnel, para no confundir datos estructurales y tránsito.
- CA original: Pasillo técnico no equivale a acera funcional; campos crudos separados; dato faltante visible.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar datos estructurales y tránsito separados.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-039 — E**. segmento automático único sin nodos físicos internos; recursos de Node no equivalen geometría. Caso propuesto: Representar trinchera y portal simple/doble/separado condicionado; conservar recursos donante.
- **US-040 — P**. P122 plano perfil longitudinal YZ y orígenes explícitos; CA ejemplo 64×12 no norma. Caso propuesto: Registrar AAH W8 ejemplo con origen ejes YZ; no inferir pendiente/gálibo/PW universal.
- **US-044 — E**. estructura, pasillo técnico y tránsito distintos. Caso propuesto: Pared/techo/gálibo raw y faltantes; pasillo no se convierte en lane peatonal.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P122 | US-040 | [Condición P122](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-01 (P12/P102 → P122, 05166)** — X transversal, Y longitudinal, Z vertical; XZ sección, XY planta, YZ perfil. En referencias geométricas históricas Y0 significa Z0; conservar magnitudes, no convertir offsets nativos, raw XYZ, ejes OBJ ni código. No acreditar aceptación geométrica. Localizadores del antecedente S1.5/S1.6: 52, 72.

### Condiciones de aceptación S1.2–S1.4

- **P122 (S1.2; US-040 (R4_4_INDICE_COMPLETO.md:100).)** — Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-040 — AIN-11; R9 P, Total.** YZ y orígenes explícitos; ejemplo 64×12 histórico no norma. 64×12 ejemplo, no regla universal de pendiente/longitud/gálibo. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-040).

