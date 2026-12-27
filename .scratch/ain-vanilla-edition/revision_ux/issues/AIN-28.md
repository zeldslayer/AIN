# Exportación derivada XLSX y CSV (AIN-28)

ID: AIN-28  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-26A, AIN-21A

## Objective / Scope
Exportar desde revisión consistente tablas por entidad y vistas aplanadas identificadas, con origen y diagnósticos, usando openpyxl para XLSX.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/28-xlsx-csv.md)

## User Stories
- US-086: Como operador, quiero exportar XLSX y CSV derivados, para consultar catálogo fuera de la app. **CA:** Hojas por entidad y vistas aplanadas identificadas; datos derivados no autoridad; revisión de origen incluida.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-086
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-28.
- Historia original: Como operador, quiero exportar XLSX y CSV derivados, para consultar catálogo fuera de la app.
- CA original: Hojas por entidad y vistas aplanadas identificadas; datos derivados no autoridad; revisión de origen incluida.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar exportaciones derivadas no autoritativas.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-086 (E)** — P53: exportación derivada no autoridad. Comprobación propuesta: XLSX/CSV por entidad y vistas aplanadas identificadas, revisión/origen y diagnóstico; no segundo maestro.
