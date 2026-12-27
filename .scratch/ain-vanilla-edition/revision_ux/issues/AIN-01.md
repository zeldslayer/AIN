# Primer candidato local y reapertura (AIN-01)

ID: AIN-01  
Parent: SPEC-001  
Status: closed  
Authorization: historical-completed  
Dependencies: ninguna

## Objective / Scope
Abrir AIN en Windows sin servidor, crear un candidato mínimo de una división, asignar AS permanente, editar metadatos, confirmar revisión y reabrir la misma ficha desde SQLite. Sembrar las cuatro divisiones sin simular sus campos específicos.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/01-primer-candidato.md)

## User Stories
- US-003: Como curador, quiero asignar un ID AS global permanente, para mantener identidad a lo largo del tiempo. **CA:** Cambiar nombre, W, región o código no cambia AS; no reutilizar IDs retirados.
- US-084: Como operador, quiero guardar todo el catálogo en SQLite local, para mantener una autoridad única. **CA:** Reapertura conserva AS/revisión, geometría, referencias y estados; Excel no es segundo maestro.
- US-088: Como operador, quiero respaldar antes de migración, para evitar pérdida de datos. **CA:** Copia previa y migración explícita; histórico y referencias publicadas preservados; sin exigir Git/nube.
- US-089: Como autor, quiero distinguir dato conocido, desconocido, no aplicable y pendiente, para no fabricar valores. **CA:** Cero/false/None nativo conocido separado de null con motivo; original y adaptación independientes.

## Acceptance Tests
- AT-14: Transacciones y reinicio SQLite | Datos e historial íntegros; operación fallida no aplica parcialmente; copia previa a migración.

## Evidence / Test Boundaries
Historial y evidencia de código existentes se conservan. Ver codigo/evidencia y contrato original. No repetir pruebas en sesión documental. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.
