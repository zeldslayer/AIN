# Comparación D/E/G/F/V y adopción geométrica (AIN-20)

ID: AIN-20  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-18, AIN-19F, AIN-16

## Objective / Scope
Comparar dos candidatos y reutilizar GeometryRevision acreditada sin fusionar AS por ancho/código ni modificar otros assets al editar.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/20-equivalencia.md)

## User Stories
- US-007: Como curador, quiero comparar D/E/G/F/V y ficha técnica, para evitar duplicados y falsas equivalencias. **CA:** Cada eje indica igual/diferente/no acreditado/no aplica; W igual no implica G igual.
- US-008: Como curador, quiero reutilizar una revisión geométrica sin copiar todo el asset, para evitar redundancia. **CA:** G igual permite referencia; diferencias F/V relevantes se conservan; edición no cambia otro AS sin adopción expresa.

## Acceptance Tests
- AT-11: D/E/G/F/V iguales solo en G, distinto prop fijo | Compartir GeometryRevision, evaluar AS distinto; desconocido no igual; cambio no propaga.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-007
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-20.
- Historia original: Como curador, quiero comparar D/E/G/F/V y ficha técnica, para evitar duplicados y falsas equivalencias.
- CA original: Cada eje indica igual/diferente/no acreditado/no aplica; W igual no implica G igual.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar comparación D/E/G/F/V; no inferir equivalencia por perfil visual.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-008
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-20.
- Historia original: Como curador, quiero reutilizar una revisión geométrica sin copiar todo el asset, para evitar redundancia.
- CA original: G igual permite referencia; diferencias F/V relevantes se conservan; edición no cambia otro AS sin adopción expresa.
- Decisiones de contraste: P135,P155.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Referenciar revisiones concretas sin modificar otros AS ni recursos compartidos implícitamente.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-11
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: D/E/G/F/V iguales solo en G, distinto prop fijo

- Resultado original: Compartir GeometryRevision, evaluar AS distinto; desconocido no igual; cambio no propaga.

- Propietario primario: AIN-20.

- Decisiones de contraste: P135,P154–P156.

- UX relacionadas (no equivalencia total): UX-57, UX-103.

- US candidatas de matriz: US-085.

- Criterio consolidado: Compartir solo revisión geométrica acreditada; recursos compartidos referencian versión específica, sin propagación implícita.

- Estado: propuesto; sin ejecución.


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **US-007 (E)** — P53: D/E/G/F/V independiente. Comprobación propuesta: Dos W iguales con G diferente; mostrar igual/diferente/no acreditado/no aplica por eje.
- **US-008 (E)** — P135/P155: adopción expresa de GeometryRevision exacta. Comprobación propuesta: G igual permite referencia; F/V diferentes se conservan; editar otro AS no propaga.
- **AT-11 (E)** — P135/P154–156: equivalencia parcial no fusión. Comprobación propuesta: Misma G, distinto prop fijo: dos AS; desconocido no igual; revisión concreta estable.
