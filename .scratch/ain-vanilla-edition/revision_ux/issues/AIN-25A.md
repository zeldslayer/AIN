# Imágenes Quays (AIN-25A)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-25A  
Parent: AIN-25  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-23, AIN-07B

## Objective / Scope
Pareja nativa Quays desde composición pertinente y referencia fiable; perfil propio.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P118. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/25-imagenes-no-viales.md)

## User Stories
- US-079: Como autor, quiero generar imágenes de auxiliares con plantilla propia, para mostrar silueta funcional. **CA:** Axonometría + lateral/longitudinal y perfil si pertinente; no carriles o PW ficticios.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-20.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-079
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-25A.
- Historia original: Como autor, quiero generar imágenes de auxiliares con plantilla propia, para mostrar silueta funcional.
- CA original: Axonometría + lateral/longitudinal y perfil si pertinente; no carriles o PW ficticios.
- Decisiones de contraste: P39,P54,P163.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Usar representación específica por familia sin carriles/PW ficticios.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-079 (P)** — P39/P54/P163: contrato específico y fuente fiable; no extrapolar Road. Comprobación propuesta: Quay axonometría y lateral/longitudinal, perfil pertinente; equipamiento acreditado, no PW o lanes ficticios.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P118 | Scope existente (contribución local) | [Condición P118](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p118) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-02 (P30 → 03599 y P34–39)** — Flood Walls y Canals son familias independientes de Quays, no Quays terrestres. HW conserva semántica P45 donde aplique; no inferir PW ni evidencia AI. Fences sigue quinto editor por P54. Localizadores del antecedente S1.5/S1.6: 10.

### Condiciones de aceptación S1.2–S1.4

- **P118 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Comprobar plantillas específicas Roads, Quays, Flood Walls, Canals y Fences, incluidas composiciones pertinentes de thumbnail/tooltip según contratos respectivos; no aplicar W/PW/C Roads a auxiliares ni inventar agua/aspecto Fence. Verificación de representación y evidencia nativa pendientes. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p118).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-079 — AIN-25A; R9 P, Parcial.** P39/P45/46/P54/P118/P163: plantilla Quay independiente (axonometría, lateral/longitudinal y perfil pertinente), equipamiento acreditado; HW Corner Radius, PW raw sin cálculo; sin carriles ni cotas ficticias; agua/terreno no acreditados por aspecto. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-079).

