# 13: Compatibilidad de extremos y niveles

**ID:** AIN-13 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-10 — Adaptación de paradas, vegetación y rodadura; AIN-11 — Slope automático y ficha Tunnel; AIN-12 — Apoyos E/B y monorraíl integrado
**Contrato vinculante:** SPEC-001 §4.5; WF-09/38/39; P101.35. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Consultar una matriz de extremos por familia y nivel existente, comparar W/PW, continuidad, barreras y apoyos, y registrar evidencia o límite de conexión.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-045** — Como autor, quiero documentar extremos y compatibilidad de nivel, para evitar prometer nodos funcionales. **CA:** Matriz por familia/nivel existente, W/PW/continuidad/barreras/apoyos; C igual no prueba conexión.

## Criterios adicionales ratificados / demo verificable

- [ ] No inferir conexión por C igual, por W/PW diferente o por nombre de prefab; ausencia de evidencia no equivale a conexión validada.
- [ ] No exigir cinco niveles; registrar relación y alcance local, con diagnóstico si incompatible.

## Escenarios AT a cargo

Sin AT primario; probar los CA propios y contribuir a escenarios integrados cuando corresponda.

AT a los que contribuye (sin duplicar propiedad): AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
