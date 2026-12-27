# 17: Identidad descriptiva, regiones y colecciones

**ID:** AIN-17 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-15 — Alcance P101: transporte, DLC y control
**Contrato vinculante:** SPEC-001 §4.4; WF-04 P61–65; WF-17; WF-19 §9. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Localizar assets por filtros y membresías, editar códigos/alias y título/description Workshop sin cambiar identidad ni publicación histórica.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-001** — Como curador, quiero consultar y filtrar el catálogo único por división, familia, región, variante, estado, DLC y colección, para localizar diseños sin replicarlos. **CA:** Un asset con dos membresías conserva un solo AS; los filtros devuelven la misma revisión.
- [ ] **US-004** — Como curador, quiero generar y editar código descriptivo y alias, para reconocer configuraciones sin usar nombres como clave. **CA:** Colisiones se detectan, alias conservados; no deduplicar por código.
- [ ] **US-005** — Como curador, quiero nombrar en inglés títulos y descripciones Workshop, para publicar contenido reconocible. **CA:** AIN y regiones ordenadas con +; W físico condicional en título, siempre en código/ficha/imágenes de roads; no renombrar publicación automáticamente.
- [ ] **US-006** — Como curador, quiero asociar regiones acreditadas y colecciones N:M, para reutilizar contenido compatible. **CA:** PE+US explícito, EU solo documentado; SHARED ambiguo no permitido; colección no crea otro asset.

## Criterios adicionales ratificados / demo verificable

- [ ] Una revisión por AS aunque tenga múltiples colecciones; filtros por división/familia/región/variante/estado/DLC/colección (campos iniciales se refinan en AIN-18/30).
- [ ] Colisión visible, AS inmutable, PE+US ordenado y EU solo documentado; W físico condicional en título vial y siempre en código/ficha/imágenes.

## Escenarios AT a cargo

- [ ] **AT-12** — Identidad/código y regiones. Resultado: AS inmutable, alias/colisión, PE+US explícito, no publicación renombrada automáticamente. Contribuyen AIN-01, AIN-18. La parte integrada posterior se verifica al completar AIN-18 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-11, AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
