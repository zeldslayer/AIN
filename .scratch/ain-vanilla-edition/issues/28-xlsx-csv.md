# 28: Exportación derivada XLSX y CSV

**ID:** AIN-28 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-26 — Revisiones, obsolescencia y regeneración selectiva
**Contrato vinculante:** SPEC-001 §4.8; WF-19 §9; WF-20 P41; WF-11 P108. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Exportar desde revisión consistente tablas por entidad y vistas aplanadas identificadas, con origen y diagnósticos, usando openpyxl para XLSX.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-086** — Como operador, quiero exportar XLSX y CSV derivados, para consultar catálogo fuera de la app. **CA:** Hojas por entidad y vistas aplanadas identificadas; datos derivados no autoridad; revisión de origen incluida.

## Criterios adicionales ratificados / demo verificable

- [ ] Revisión de origen, unidades/estados y carácter derivado explícitos; preservar IDs y referencias; XLSX/CSV no maestro.
- [ ] Preparar plantilla controlada diferenciada de vistas derivadas, con identificación de campos editables y revisión; concretar formato sin ampliar contrato.

## Escenarios AT a cargo

Sin AT primario; probar los CA propios y contribuir a escenarios integrados cuando corresponda.

AT a los que contribuye (sin duplicar propiedad): AT-16, AT-17, AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
