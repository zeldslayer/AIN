# 31: Entrega de asset, selección o colección

**ID:** AIN-31 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-27 — Intercambio y respaldo JSON versionado; AIN-29 — Importación Excel controlada y atómica; AIN-30 — Diagnóstico, compatibilidad y producción manual
**Contrato vinculante:** SPEC-001 §4.8; WF-11 §§2–4/P105–108; WF-19 §9. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Exportar diseño, borrador diagnóstico o paquete publicable de una revisión, selección o colección, con manifiesto reproducible y formatos pertinentes.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-096** — Como curador, quiero exportar asset, selección o colección, para producir entregas reproducibles. **CA:** Manifiesto con ID/revisión, fecha, versión de plantilla, salida, estado, advertencias y archivos relativos; no CRP.

## Criterios adicionales ratificados / demo verificable

- [ ] Manifiesto por revisión con fecha, versión de plantilla, tipo de salida, estado/advertencias y rutas relativas; formatos reales de ficha/vistas PNG/SVG, JSON, XLSX/CSV y pareja nativa aplicable.
- [ ] Probar lote de dos revisiones, sin deduplicar erróneamente por colección/código; borrador identificado permitido sin CRP ni pareja final; paquete publicable exige criterios e imágenes vigentes.
- [ ] Sin CRP ni automatización de publicación; faltante bloquea solo salida afectada.

## Escenarios AT a cargo

- [ ] **AT-17** — Salidas de lote de dos revisiones. Resultado: Manifiesto coherente, archivos relativos, formato real y diagnóstico; PNG/SVG técnico, XLSX/CSV/JSON; sin CRP. Contribuyen AIN-22, AIN-24, AIN-25, AIN-27, AIN-28, AIN-30.

AT a los que contribuye (sin duplicar propiedad): AT-22, AT-23, AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
