# 18: Matriz de familias y curaduría N/S/W

**ID:** AIN-18 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-13 — Compatibilidad de extremos y niveles; AIN-17 — Identidad descriptiva, regiones y colecciones
**Contrato vinculante:** SPEC-001 §4.4; WF-06/07/09/10 matriz 36 filas; WF-12 §6/P87–94; WF-17; refinamientos regionales. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Crear candidatos en cuatro divisiones, evaluar las 36 filas WF-10 y clasificar familias y variantes útiles, con motivo de descarte/diferimiento.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-002** — Como curador, quiero crear candidatos en las cuatro divisiones Roads, Auxiliary Networks, Props, Decals, para cubrir el alcance ratificado. **CA:** Las 36 filas de la matriz WF-10 son evaluables; piezas BuildingInfo no se fuerzan a PropInfo.
- [ ] **US-009** — Como curador, quiero priorizar Standard y variantes N/W útiles, para evitar producto cartesiano. **CA:** N/S/W contextual con evidencia, no por W total o número de carriles; no tripleta obligatoria.
- [ ] **US-012** — Como curador, quiero registrar candidatos, descartes y diferimientos, para conservar decisiones sin inflar catálogo. **CA:** Motivo visible; catálogo histórico 112 no se importa como aprobado; réplicas exactas JP y nuevas corsie IT diferidas.
- [ ] **US-013** — Como curador, quiero distinguir jerarquía real, clase constructiva y categoría UI, para clasificar sin confundir función y apariencia. **CA:** Avenue no equivale automáticamente a arterial; gravel no es tipo de lane.

## Criterios adicionales ratificados / demo verificable

- [ ] BuildingInfo no forzado a PropInfo; prioridad A/B/C flexible; jerarquía real, clase constructiva y categoría UI separadas.
- [ ] N/S/W contextual con S primero y evidencia; no tripleta, producto cartesiano ni aprobación masiva; JP/IT diferidos según resolución; COSAC genérico.
- [ ] Probar 36 filas de matriz WF-10 (distintas de las 36 decisiones P101); ejecutar AT-09 parametrizado con las 36 filas P101 completas, conservando estado/condición exactos; catálogo histórico 112 no aprobado ni requerido.

## Escenarios AT a cargo

- [ ] **AT-09** — Tabla P101 parametrizada (36 filas). Resultado: Estado/condición exactos, exclusiones y mod no nativo; caso ciclovía curva sin serpentear permitido y Bicycle Both excluido. Contribuyen AIN-07, AIN-09, AIN-10, AIN-12, AIN-14, AIN-15.

AT a los que contribuye (sin duplicar propiedad): AT-12, AT-24.

## Dependencia documental / límites
Perfiles y síntesis conservados; original regional solo si indispensable para candidato; catálogo histórico 112 ausente no bloquea.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
