# Obsolescencia selectiva (AIN-26B)

ID: AIN-26B  
Parent: AIN-26  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-26A, AIN-S04

## Objective / Scope
Cambio de título, geometría, recurso o plantilla invalida solo dependientes; no copiar validación a revisión nueva.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P160–161. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/26-revisiones-regeneracion.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.
Contribuye a US-082, US-097.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-21.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### CP-15
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Las modificaciones posteriores permiten detectar verificaciones desactualizadas. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P161; P190.
- Propietario principal propuesto: AIN-26B; colaboradores: AIN-26C.
- Dependencias actuales del principal: AIN-26A, AIN-S04.
- RC explícitos: RC-098; US/AT candidatos por decisión: US-082, US-094, US-097, AT-21, AT-23.
- Caso verificable: Modificar recurso relacionado con verificación previa; identificar potencial obsolescencia sin invalidar indiscriminadamente recursos independientes.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **CP-15 (E)** — P160/P161/P190: obsolescencia potencial selectiva. Comprobación propuesta: Modificar recurso vinculado; marcar verificación afectada y conservar independientes.
