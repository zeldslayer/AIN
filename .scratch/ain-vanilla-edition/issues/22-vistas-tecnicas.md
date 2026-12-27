# 22: Vistas técnicas independientes y snapshot mínimo

**ID:** AIN-22 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-08 — Lanes, overlays, props e inspector nativo
**Contrato vinculante:** SPEC-001 §4.7; WF-20/40; WF-11 §4. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Exportar frontal y planta de una revisión como PNG/SVG técnico y snapshot mínimo permitido, sin depender del zoom de editor.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-083** — Como autor, quiero exportar snapshot mínimo y vistas técnicas separadas, para ahorrar espacio sin confundir formatos. **CA:** Snapshot 1×1 admitido, no preview Workshop; frontal/planta PNG/SVG independientes de zoom/DPI.

## Criterios adicionales ratificados / demo verificable

- [ ] Formatos reales y semántica de revisión estable ante zoom/DPI; snapshot 1×1 admitido no equivale a preview Workshop.
- [ ] Render recibe revisión y perfil, no escribe medidas ni usa selección como autoridad.

## Escenarios AT a cargo

Sin AT primario; probar los CA propios y contribuir a escenarios integrados cuando corresponda.

AT a los que contribuye (sin duplicar propiedad): AT-17, AT-18, AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
