# Importación Excel controlada y atómica (AIN-29)

ID: AIN-29  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-28, AIN-S03

## Objective / Scope
Editar una plantilla autorizada, previsualizar diff de altas/cambios/conflictos y confirmar lote válido; rechazar lote obsoleto o prohibido sin modificación parcial.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/29-excel-import.md)

## User Stories
- US-087: Como operador, quiero importar Excel de plantilla controlada, para editar por lote con seguridad. **CA:** ID/revisión y campos autorizados; diff altas/cambios/conflictos; rechazo de obsoletos/errores y transacción atómica; no fórmulas derivadas como autoridad.

## Acceptance Tests
- AT-16: XLSX autorizado y lote con revisión antigua o campo prohibido | Diff previo, lote válido atómico; conflicto obsoleto/derivado no autoridad, no modificación parcial.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-087
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-29.
- Historia original: Como operador, quiero importar Excel de plantilla controlada, para editar por lote con seguridad.
- CA original: ID/revisión y campos autorizados; diff altas/cambios/conflictos; rechazo de obsoletos/errores y transacción atómica; no fórmulas derivadas como autoridad.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar importación controlada y atómica; no confundir con Undo/Redo.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-16
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: XLSX autorizado y lote con revisión antigua o campo prohibido

- Resultado original: Diff previo, lote válido atómico; conflicto obsoleto/derivado no autoridad, no modificación parcial.

- Propietario primario: AIN-29.

- Decisiones de contraste: P73,P187.

- UX relacionadas (no equivalencia total): UX-45, UX-46.

- US candidatas de matriz: US-090.

- Criterio consolidado: Conservar diff, atomicidad y autoridad de campos; no confundir importación con Undo/Redo.

- Estado: propuesto; sin ejecución.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-087 (E)** — P53/P73: plantilla autorizada, diff y atomicidad. Comprobación propuesta: Previsualizar altas/cambios/conflictos por ID/revisión y campo autorizado; rechazo de lote fallido, derivados no autoridad.
- **AT-16 (E)** — P73/P187: lote válido vs obsoleto/prohibido. Comprobación propuesta: Confirmar válido atómico; conflicto deja maestro íntegro, no modificación parcial.
