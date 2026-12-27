# Fichas por familia (AIN-21A)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-21A  
Parent: AIN-21  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S01, AIN-S02, AIN-16, AIN-08D

## Objective / Scope
Ficha por familia con evidencia y parámetros aplicables; borrador consultable sin exigir diseño completo.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P54 P93 P104. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/21-fichas.md)

## User Stories
- US-067: Como autor, quiero consultar ficha transversal y ficha manual separadas, para preparar trabajo del editor. **CA:** Ficha incluye medidas por nivel, AI/donante, lanes, props, estructuras, valores y evidencia según tipo; sin fabricar parámetros desconocidos.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-067
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-21A.
- Historia original: Como autor, quiero consultar ficha transversal y ficha manual separadas, para preparar trabajo del editor.
- CA original: Ficha incluye medidas por nivel, AI/donante, lanes, props, estructuras, valores y evidencia según tipo; sin fabricar parámetros desconocidos.
- Decisiones de contraste: P158,P163.
- UX candidatas según matriz: UX-22, UX-34.
- Disposición y criterio propuesto: Panel de preparación manual por editor especializado; ficha no equivale a configuración automática ni CRP.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### CP-02
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Las coordenadas indican su sistema de referencia. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P103, P122, P137; P190.
- Propietario principal propuesto: AIN-21A; colaboradores: AIN-22A, AIN-22B, AIN-08C.
- Dependencias actuales del principal: AIN-S01, AIN-S02, AIN-16, AIN-08D.
- RC explícitos: RC-039, RC-040, RC-052; US/AT candidatos por decisión: US-028, US-029, US-040, US-063, US-083, AT-08.
- Caso verificable: Exportar tabla de coordenadas de referencia; identificar ejes, origen, unidades y referencia nativa cuando aplique.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **US-067 (P)** — P158/P163: separar ficha transversal y panel manual de 21B. Comprobación propuesta: Consultar borrador por familia con medidas/niveles, AI/donante, recursos/lanes/props/estructuras y estado; sin fabricar campos desconocidos.
- **CP-02 (E)** — P103/P122/P137: origen y sistema de coordenadas explícitos. Comprobación propuesta: Exportar X transversal/Y longitudinal/Z vertical, unidad y marco; raw nativo íntegro.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P103 | CP-02 | [Condición P103](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p103) |
| P122 | CP-02 | [Condición P122](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122) |
| P137 | CP-02 | [Condición P137](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p137) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P093: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p093).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-01 (P12/P102 → P122, 05166)** — X transversal, Y longitudinal, Z vertical; XZ sección, XY planta, YZ perfil. En referencias geométricas históricas Y0 significa Z0; conservar magnitudes, no convertir offsets nativos, raw XYZ, ejes OBJ ni código. No acreditar aceptación geométrica. Localizadores del antecedente S1.5/S1.6: 58.

### Condiciones de aceptación S1.2–S1.4

- **P103 (S1.2; CP-02 (R4_4_INDICE_COMPLETO.md:221).)** — En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p103).
- **P122 (S1.2; CP-02 (R4_4_INDICE_COMPLETO.md:221).)** — Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122).
- **P137 (S1.2; CP-02 (R4_4_INDICE_COMPLETO.md:221).)** — Con la revisión de origen, entregar tabla de coordenadas y geometría de referencia para producción, con marco, origen, unidades y ejes P122. Conservar parámetros raw CS1 separados; no equiparar referencia a mesh ni generar mesh automático. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p137).
- **P093 (S1.3; Scope/Acceptance Tests existentes)** — Consultar una propiedad desde diccionario común y ficha contextual; distinguir interpretación según AI, familia y elevación sin atribuir efectos no acreditados. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p093).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-067 — AIN-21A; R9 P, Parcial.** Ficha 21A por tipo/revisión con medidas, AI/donante, lanes, props, estructuras y evidencia aplicables; distinguir panel manual 21B P158; desconocidos explícitos, no importación automática ni certificación. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-067).

