# 27: Intercambio y respaldo JSON versionado

**ID:** AIN-27 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-26 — Revisiones, obsolescencia y regeneración selectiva
**Contrato vinculante:** SPEC-001 §§4.2,4.8; WF-19 §9/P21–26; WF-11 P108. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Exportar y reimportar JSON de revisión consistente con referencias, datos y faltantes; rechazar esquema incompatible sin destruir maestro.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-085** — Como operador, quiero exportar JSON versionado, para intercambiar y respaldar datos. **CA:** Versiones de esquema, catálogo y entidades separadas; importación valida referencias y preserva faltantes.

## Criterios adicionales ratificados / demo verificable

- [ ] Conservar decimales exactos, revisiones, relaciones, fuentes, estados y versión separada de esquema/catálogo/entidades/plantilla/publicación.
- [ ] Usar casos de uso y transacción; diagnosticar referencias inválidas, sin pérdida ni aplicación parcial; completar roundtrip con registros de producción de AIN-30.

## Escenarios AT a cargo

- [ ] **AT-15** — JSON ida/vuelta y esquema no soportado. Resultado: Conserva precisión, revisiones, relaciones/faltantes; versión incompatible diagnosticada sin destruir maestro. Contribuyen AIN-30. La parte integrada posterior se verifica al completar AIN-30 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-14, AT-17, AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
