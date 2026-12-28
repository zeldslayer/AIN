# AIN-S01.5.1-RAT — contrato de integración ratificado (2026-12-28 Lima)

Base validada d949011a5565d0e43003c0d18667862f00971711, CI 52358313902 (Windows y Ubuntu PASS). Autoridad literal: [respuesta](../../continuidad/fuentes/AIN-S01-5_PLAN_RESPUESTA.md), [preguntas selladas](../../continuidad/fuentes/AIN-S01-5_PLAN_PROPUESTA.md), [cierre C01](../../continuidad/cierres/AIN-S01-5-PLAN.json). El [plan original](AIN-S01_5_PLAN.md) se conserva sin cambios; su carácter prospectivo queda sucedido exclusivamente en las cuatro decisiones siguientes.

| ID | Respuesta | Disposición vigente |
|---|---|---|
| S01.5-DP01 | Sí | Cinco consultas locales SC01–SC05 (identidad/contexto, aplicabilidad, clasificación/evidencia, variante/elevación/N/S/W, disponibilidad/gate/producción manual). No cinco motores, catálogos ni tickets. |
| S01.5-DP02 | A | Una interfaz pública de consulta solo lectura, revisión explícita y contexto separado; consulta de contrato sin AS sin inventar datos; Catalog.get autoridad de la revisión explícita completa, incluida histórica (no sustituir por activa); rechazar AS/revisión inexistente, declaraciones sin AS y revisión ajena o contradictoria aun con mismo AS/número. Nada se persiste ni infiere. |
| S01.5-DP03 | A | Gate informativo temprano: ausencia histórica, desconocido, pendiente/no aplicable, declaración sin corroboración, observación concordante y discrepancia; preservar conflictos simultáneos; None, vacío y FIELD_ABSENT distintos. Concordancia literal con fuente explícita únicamente de la revisión real (familia_reference intacta; no ocultar discrepancias), no certifica compatibilidad ni producción ni asigna familia/AI/shader. Propietarios y destinos originales intactos. |
| S01.5-DP04 | Sí | Frontera TDD pública, Catalog SQLite temporal real, contratos existentes, fixtures sintéticos separados de donantes, expectativas independientes, sin mocks tautológicos, slots privados, DDL, UI nueva o simulación nativa. Regresión 93 pruebas y acumulativa. T04-09 reservado S01.6. |

CA06/CA09 y T05-01–T05-10 del plan son criterios/casos de implementación pendientes, no PASS de producto. Se conserva el aislamiento de las cinco familias y el alcance de cada propietario. S01.5.2 requerirá autorización puntual; S01.5.3, cierre S01.5, S01.6, AIN-04, PR y fusión no iniciados ni autorizados aquí. S01/Issue #4 abiertos; PR #7 borrador sin cambios.
