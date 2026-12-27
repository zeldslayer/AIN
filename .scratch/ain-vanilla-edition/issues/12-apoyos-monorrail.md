# 12: Apoyos E/B y monorraíl integrado

**ID:** AIN-12 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-09 — Proyección Ground y PW local por nivel
**Contrato vinculante:** SPEC-001 §§4.5–4.6; WF-38 y COTEJO_PIERS; WF-39/ANEXO_SLOPE; P101.30. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Seleccionar apoyo según contexto, representar monorraíl X0 y registrar Doubledecker como soporte opcional sin generar una segunda red.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-041** — Como autor, quiero seleccionar soporte E/B por espacio y contexto, para diseñar puentes y viaductos. **CA:** Central, pareado, pórtico, cabezal y estribo; bounds no prueban huella, colisión ni gálibo; cables/arcos según contexto sin umbral inventado.
- [ ] **US-042** — Como autor, quiero colocar monorraíl integrado centrado, para resolver soportes sin invadir otros modos. **CA:** Eje X0, central si cabe o pórtico lateral; conflicto si falta espacio; Ground/E/B, sin S/T.
- [ ] **US-043** — Como autor, quiero considerar pilar Doubledecker básico opcional, para facilitar redes superpuestas con mods. **CA:** No generar segunda red automática; distinguir Double Length de Doubledecker; dimensiones pendientes.

## Criterios adicionales ratificados / demo verificable

- [ ] Central, pareado, pórtico, cabezal/estribo según espacio y evidencia; no umbral universal.
- [ ] Monorraíl G/E/B, sin S/T; diagnóstico si falta cabida; Double Length no es Doubledecker; superposición con mods.
- [ ] AT-10 combina este ticket con AIN-11; ninguna prueba de juego ni dimensión de soporte inventada.

## Escenarios AT a cargo

- [ ] **AT-10** — Slope AAH y soporte Doubledecker como referencia. Resultado: Sin imponer 64×12 universal, sin nodos físicos internos; Double Length no dos tableros; no prueba juego. Contribuyen AIN-11. La parte integrada posterior se verifica al completar AIN-11 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-09, AT-24.

## Filas vinculantes P101 a cargo

| ID | Estado | Regla / límite |
|---|---|---|
| P101.30 | Sí | Monorraíl integrado E/B con continuidad Ground; sin S/T según regla previa. |

## Dependencia documental / límites
TSV original de pilares o referencia concreta solo si falta valor/registro para donante; cotejos preservados permiten ejemplos y reglas.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
