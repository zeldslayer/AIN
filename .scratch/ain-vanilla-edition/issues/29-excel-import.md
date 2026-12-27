# 29: Importación Excel controlada y atómica

**ID:** AIN-29 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-28 — Exportación derivada XLSX y CSV
**Contrato vinculante:** SPEC-001 §4.8; WF-19 §9; WF-20 P41; WF-11 P108. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Editar una plantilla autorizada, previsualizar diff de altas/cambios/conflictos y confirmar lote válido; rechazar lote obsoleto o prohibido sin modificación parcial.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-087** — Como operador, quiero importar Excel de plantilla controlada, para editar por lote con seguridad. **CA:** ID/revisión y campos autorizados; diff altas/cambios/conflictos; rechazo de obsoletos/errores y transacción atómica; no fórmulas derivadas como autoridad.

## Criterios adicionales ratificados / demo verificable

- [ ] Validar ID/revisión y campos autorizados; detectar fórmulas/derivados no autoritativos y referencias inválidas; no importación arbitraria.
- [ ] Confirmación explícita y transacción atómica; ningún ascenso de estado por importar; conservar historial y obsolescencia aplicable.

## Escenarios AT a cargo

- [ ] **AT-16** — XLSX autorizado y lote con revisión antigua o campo prohibido. Resultado: Diff previo, lote válido atómico; conflicto obsoleto/derivado no autoridad, no modificación parcial. Contribuyen AIN-28, AIN-30. La parte integrada posterior se verifica al completar AIN-30 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-14, AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
