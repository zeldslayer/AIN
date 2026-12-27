# Evidencia y medidas exactas (AIN-02)

ID: AIN-02  
Parent: SPEC-001  
Status: closed  
Authorization: historical-completed  
Dependencies: AIN-01

## Objective / Scope
En una ficha candidata registrar una fuente, su dimensión original, conversión exacta y adaptación AIN; consultar origen y diagnóstico sin destruir el dato crudo.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/02-evidencia-medidas.md)

## User Stories
- US-016: Como autor, quiero conservar precisión original y adaptar nominales, para no perder evidencia. **CA:** 3.75→3.7 m, 2×1.25→2×1.2=2.4 si se elige truncamiento; no redondear X, HW, PW calculado ni sumas; no afirmar conformidad IT.
- US-091: Como autor, quiero consultar evidencia y adaptaciones, para entender alcance de conformidad. **CA:** Fuente, edición, página/tabla, ámbito/fecha/unidad, valor original/exacto/AIN y motivo; submínimos declarados no conformidad exacta.

## Acceptance Tests
- AT-01: Dominio: nominal 3.75, dos 1.25, posición resultante | 3.7 y 2×1.2=2.4 si se trunca; original intacto; X exacta, adaptación no conformidad.

## Evidence / Test Boundaries
Historial y evidencia de código existentes se conservan. Ver codigo/evidencia y contrato original. No repetir pruebas en sesión documental. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.
