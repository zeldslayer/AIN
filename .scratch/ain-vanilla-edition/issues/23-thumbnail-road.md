# 23: Thumbnail vial nativo

**ID:** AIN-23 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-18 — Matriz de familias y curaduría N/S/W; AIN-19 — Recursos nativos, marcas y props fijos; AIN-22 — Vistas técnicas independientes y snapshot mínimo
**Contrato vinculante:** SPEC-001 §4.7; WF-40 P27–38; WF-20 §19; WF-03. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Generar y previsualizar un thumbnail axonométrico vial 109×100 con semántica común y transparencia; conservar función e identidad gráfica.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-075** — Como autor, quiero generar thumbnail axonométrico vanilla-compatible, para identificar asset en juego. **CA:** PNG 109×100 transparente, sin deformación; semántica común con tooltip.
- [ ] **US-077** — Como autor, quiero reconocer ancho, región, N/S/W y función en ambas imágenes, para distinguir configuraciones. **CA:** W físico, región/edición y N/S/W ratificada si aplica; sin velocidad o nivel; preservar cantidad/dirección/asimetría y rasgos distintivos.

## Criterios adicionales ratificados / demo verificable

- [ ] No deformar; mostrar W físico, región/edición y N/S/W si aplica; no velocidad/nivel.
- [ ] Excluir props ordinarios y overlays editor; conservar rasgos distintivos, dirección, cantidad y asimetría.
- [ ] AT-18 y US-077 se completan con AIN-24; no fijar paleta/cámara definitiva sin calibración.

## Escenarios AT a cargo

Sin AT primario; probar los CA propios y contribuir a escenarios integrados cuando corresponda.

AT a los que contribuye (sin duplicar propiedad): AT-18, AT-19, AT-24.

## Dependencia documental / límites
Para calibración final solicitar Thumbnails_Vanilla.zip o referencias originales pertinentes; ejemplos históricos no son golden final.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
