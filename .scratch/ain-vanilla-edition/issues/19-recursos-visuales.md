# 19: Recursos nativos, marcas y props fijos

**ID:** AIN-19 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-11 — Slope automático y ficha Tunnel
**Contrato vinculante:** SPEC-001 §4.6; WF-03 §6/adendas; WF-05/08; WF-39. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Editar referencias visuales por pieza y nivel y distinguir árbol dinámico, prop fijo y decal, sin atribuir mecánica ni exigir producción de malla.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-065** — Como autor, quiero distinguir árbol dinámico y prop fijo, para mantener núcleo vanilla. **CA:** Solo árboles sustitución dinámica nativa; otros props requieren mod; variante fija si justificada.
- [ ] **US-066** — Como autor, quiero diseñar marcas y recursos visuales coherentes, para separar representación y mecánica. **CA:** Decals puntuales, marcas longitudinales integradas o IMT voluntario; registrar material, shader, máscaras, UV/tiling, mallas y flags por pieza/nivel.

## Criterios adicionales ratificados / demo verificable

- [ ] Mallas segmento/nodo, shader/material/máscaras/UV/tiling y flags por dominio con original y faltante; Map Theme cuando aplica.
- [ ] Solo árbol con sustitución dinámica nativa; marcas puntuales decal, longitudinales integradas o IMT opcional; no automatizar recursos desconocidos.

## Escenarios AT a cargo

Sin AT primario; probar los CA propios y contribuir a escenarios integrados cuando corresponda.

AT a los que contribuye (sin duplicar propiedad): AT-11, AT-20, AT-24.

## Dependencia documental / límites
Fuentes visuales o recursos originales puntuales si se precisa identidad/calibración; no reconstruir binarios ausentes.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
