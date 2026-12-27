# 11: Slope automático y ficha Tunnel

**ID:** AIN-11 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-09 — Proyección Ground y PW local por nivel
**Contrato vinculante:** SPEC-001 §§4.5–4.6; WF-39; WF-03; ANEXO_SLOPE_MODELO v1.71. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Registrar transición Slope/Tunnel con trinchera, perfil longitudinal referenciado, portales condicionados y datos estructurales separados de función de tránsito.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-039** — Como autor, quiero modelar Slope como trinchera de muros laterales, para representar la transición automática de túnel. **CA:** Un único segmento automático sin nodos físicos internos; conservar recursos de nodo de donantes; portal simple/doble/separado condicionado.
- [ ] **US-040** — Como autor, quiero referenciar perfiles longitudinales y ejemplos Slope, para no universalizar un modelo. **CA:** AAH W8, Bézier 64×12 m como referencia, no regla de pendiente/longitud/gálibo ni PW deducido.
- [ ] **US-044** — Como autor, quiero registrar paredes, techo, pasillo técnico y gálibo Tunnel, para no confundir datos estructurales y tránsito. **CA:** Pasillo técnico no equivale a acera funcional; campos crudos separados; dato faltante visible.

## Criterios adicionales ratificados / demo verificable

- [ ] Un solo segmento automático, sin nodos físicos internos; conservar recursos de nodo del donante.
- [ ] AAH W8 Bézier 64×12 solo referencia; no deducir PW/C ni generalizar gálibo/pendiente; pasillo técnico no equivale a acera.

## Escenarios AT a cargo

Sin AT primario; probar los CA propios y contribuir a escenarios integrados cuando corresponda.

AT a los que contribuye (sin duplicar propiedad): AT-10, AT-24.

## Dependencia documental / límites
Slope.zip original solo si se necesita calibrar o inspeccionar malla; el anexo permite verificar el contrato lógico.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
