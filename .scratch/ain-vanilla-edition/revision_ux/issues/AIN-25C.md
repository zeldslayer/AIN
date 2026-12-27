# Imágenes Canals (AIN-25C)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-25C  
Parent: AIN-25  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-23, AIN-07D

## Objective / Scope
Pareja nativa Canals con perfil y extensión longitudinal pertinentes; sin agua inventada.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P118. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/25-imagenes-no-viales.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.
Contribuye a US-079.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-20.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **capacidad (D)** — P39–52/P118: Canal perfil propio sin agua inventada. Comprobación propuesta: Pareja nativa de perfil y extensión longitudinal, referencia Medium Canal si pertinente; Ferry sin permiso inferido.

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

- **Capacidad sin ID 25C — AIN-25C; R9 D, Técnica.** P39–52/P118: donante Canal (Medium Canal si pertinente), perfil y extensión longitudinal, pareja nativa; fuente de agua/depresión/bloqueo y Ferry, sin inventar envolventes o permisos. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#capacidad-sin-id-25c).



## Complemento RI-11 — propagación final ratificada

### Propagación RI-11 — Capacidad sin ID 25C

RI11-G5-01/C-R2; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: Export de Water Block Offset por donante, perfil y sección/longitud física con orientación y escala, fuente de terreno/agua y transición efectiva, evidencia de operación Ferry contextual y pareja gráfica nativa.. Propietario, dependencias y aceptación funcional sin cambios.
