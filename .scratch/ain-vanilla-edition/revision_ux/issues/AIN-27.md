# Intercambio y respaldo JSON versionado (AIN-27)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-27  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-26A, AIN-S02

## Objective / Scope
Exportar y reimportar JSON de revisión consistente con referencias, datos y faltantes; rechazar esquema incompatible sin destruir maestro.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/27-json.md)

## User Stories
- US-085: Como operador, quiero exportar JSON versionado, para intercambiar y respaldar datos. **CA:** Versiones de esquema, catálogo y entidades separadas; importación valida referencias y preserva faltantes.

## Acceptance Tests
- AT-15: JSON ida/vuelta y esquema no soportado | Conserva precisión, revisiones, relaciones/faltantes; versión incompatible diagnosticada sin destruir maestro.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-085
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-27.
- Historia original: Como operador, quiero exportar JSON versionado, para intercambiar y respaldar datos.
- CA original: Versiones de esquema, catálogo y entidades separadas; importación valida referencias y preserva faltantes.
- Decisiones de contraste: P135,P154,P155.
- UX candidatas según matriz: UX-44, UX-57.
- Disposición y criterio propuesto: Intercambiar entidades y referencias a versiones concretas sin perder faltantes.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-15
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: JSON ida/vuelta y esquema no soportado

- Resultado original: Conserva precisión, revisiones, relaciones/faltantes; versión incompatible diagnosticada sin destruir maestro.

- Propietario primario: AIN-27.

- Decisiones de contraste: P135,P154–P156.

- UX relacionadas (no equivalencia total): UX-44, UX-57.

- US candidatas de matriz: US-085.

- Criterio consolidado: Ida/vuelta conserva referencias versionadas y desconocidos; esquema incompatible no altera maestro.

- Estado: propuesto; sin ejecución.

### RC-044
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-44, bloque 02034, UI-14; P135, P156; CP10.
- Propietario propuesto: AIN-27; grupo AC-19; US candidatas: US-085; AT candidatos: —.
- Obligación: Exportación de configuraciones reutilizables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «exportar configuración reutilizable», entonces se conserva identidad y versión de origen.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-057
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-57, bloque 02237, UI-14; P135, P155; CP10.
- Propietario propuesto: AIN-27; grupo AC-19; US candidatas: US-085; AT candidatos: —.
- Obligación: Configuraciones serializadas y versionadas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «serializar y recuperar configuración», entonces se conserva versión y valores.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-044 — Exportación de configuraciones reutilizables: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Export configuration with schema, source identity and version; import does not overwrite master silently


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-085 (P)** — P135/P154–156: esquema, catálogo y entidades/versiones separados. Comprobación propuesta: JSON de revisión consistente, conservar raw/exactos, relaciones a versiones concretas y faltantes; no alterar maestro por incompatibilidad.
- **AT-15 (E)** — P135/P154–156: ida/vuelta y rechazo de esquema. Comprobación propuesta: Verificar precisión, revisiones, referencias y desconocidos; esquema no soportado diagnosticado sin mutación.
- **RC-044 (E)** — RAT-03/P135/P156: biblioteca reusable distinta de paquete. Comprobación propuesta: Exportar configuración con esquema/identidad/versión origen; recuperar sin sobrescribir maestro silenciosamente.
- **RC-057 (E)** — P135/P155: serialización versionada. Comprobación propuesta: Recuperar valores y versión exacta; faltantes permanecen explícitos.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-085 — AIN-27; R9 P, Parcial.** P135/P154–156: JSON intercambio/respaldo con versiones esquema/catálogo/entidad separadas y referencias a versiones concretas (P155); preservar faltantes/raw, biblioteca no paquete; no fijar serializador ni restauración automática. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-085).

