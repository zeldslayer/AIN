# Vistas técnicas auxiliares (AIN-22B)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-22B  
Parent: AIN-22  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S05, AIN-07B, AIN-07C, AIN-07D, AIN-07E

## Objective / Scope
Vistas propias por auxiliar; no representar lanes/PW inexistentes; datos no aplicables explícitos.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P104 P118. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/22-vistas-tecnicas.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### CV-14
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Las cinco familias conservan sus particularidades geométricas. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P104, P118, P54; P190.
- Propietario principal propuesto: AIN-22B; colaboradores: AIN-22A, AIN-07B, AIN-07C, AIN-07D, AIN-07E.
- Dependencias actuales del principal: AIN-S05, AIN-07B, AIN-07C, AIN-07D, AIN-07E.
- RC explícitos: RC-013, RC-032, RC-043, RC-069, RC-084; US/AT candidatos por decisión: US-001, US-002, US-015, US-017, US-027, US-031, US-032, US-062, US-079, AT-02, AT-03, AT-04, AT-20, AT-24.
- Caso verificable: Comparar vistas de las cinco familias; cada una conserva sus parámetros y geometría propios sin imponer fórmulas viales.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Ratificación WF-UX-08-RAT-01
- R4: compartir contratos visual y producción; XZ/XY/YZ y escalas comunes; inventario y condiciones nativas acreditadas; no añadir dependencia entre editores.


## Precisión semántica vigente — bloque C
Fuentes: P44, P46, P52, P54, CV-14; CONTRATO_MODELO_DOMINIO.md y contratos especializados según aplicabilidad.

Obligación: Vistas auxiliares respetan dimensiones propias y valores nativos conservados; PW no calculado no equivale a dato eliminado; Ferry Lane aplicable a Canal.

Comprobación propuesta: Mostrar PW raw cuando exista, sin cota vial; representar Ferry Lane cuando corresponda; distinguir dato desconocido de no aplicable.

No autoriza implementación. Las notas históricas de propuesta no invalidan decisiones ratificadas; la evidencia nativa sigue pendiente cuando corresponda.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **CV-14 (P)** — P54/P104/P163: especificidad de cinco familias requiere casos concretos. Comprobación propuesta: Comparar Road, Quay (HW Corner Radius), Flood Wall y Canal (HW semiancho), Fence condicionado; sin W/PW/C vial fuera de Road, PW raw no calculado en tres familias, no simular agua.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P067 | CV-14 | [Condición P067](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p067) |
| P101 | CV-14 | [Condición P101](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p101) |
| P103 | Scope existente (contribución local) | [Condición P103](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p103) |
| P104 | CV-14 | [Condición P104](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p104) |
| P118 | CV-14 | [Condición P118](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p118) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-02 (P30 → 03599 y P34–39)** — Flood Walls y Canals son familias independientes de Quays, no Quays terrestres. HW conserva semántica P45 donde aplique; no inferir PW ni evidencia AI. Fences sigue quinto editor por P54. Localizadores del antecedente S1.5/S1.6: 10.
- **S16-03 (US-015/031/032 → P54, P35–46)** — W/HW/PW/C, W=2HW=C+2PW y proyección vial se aplican solo a Roads donde corresponda. Los auxiliares tienen contratos propios; preservar CA histórico, AIN-03 protegido y referencias sin extender alcance. Localizadores del antecedente S1.5/S1.6: 10, 37.

### Condiciones de aceptación S1.2–S1.4

- **P067 (S1.2; CV-14 (R4_4_INDICE_COMPLETO.md:255).)** — Comparar dos familias con el mismo control/servicio compuesto: reutilizar infraestructura, mantener reglas y resultados de cálculo propios del editor; no aplicar fórmulas W/HW/PW/C de Roads a auxiliares. Verificar el contrato de cinco familias sin imponer motor único. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p067).
- **P101 (S1.2; CV-14 (R4_4_INDICE_COMPLETO.md:255).)** — Reutilizar componentes gráficos comunes entre las cinco familias donde proceda, comprobando que cada una mantiene su motor/reglas geométricas específicos y no se exige un motor común; un cambio de vista de familia no traslada fórmulas viales. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p101).
- **P103 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p103).
- **P104 (S1.2; CV-14 (R4_4_INDICE_COMPLETO.md:255).)** — Comparar vistas especializadas Roads, Quays, Flood Walls, Canals y Fences según contrato de familia; sólo representar parámetros y capas aplicables. Fence y otros datos sin evidencia permanecen desconocidos, no se extrapolan vistas viales. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p104).
- **P118 (S1.2; CV-14 (R4_4_INDICE_COMPLETO.md:255).)** — Comprobar plantillas específicas Roads, Quays, Flood Walls, Canals y Fences, incluidas composiciones pertinentes de thumbnail/tooltip según contratos respectivos; no aplicar W/PW/C Roads a auxiliares ni inventar agua/aspecto Fence. Verificación de representación y evidencia nativa pendientes. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p118).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **CV-14 — AIN-22B; R9 P, Total.** Cinco familias identificadas con casos y contratantes; evidencia nativa sigue exigida. No extrapolar fórmulas Roads; evidencia nativa sigue pendiente. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cv-14).

