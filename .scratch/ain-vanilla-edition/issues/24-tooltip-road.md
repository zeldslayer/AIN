# 24: Tooltip vial y casos densos

**ID:** AIN-24 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-23 — Thumbnail vial nativo
**Contrato vinculante:** SPEC-001 §4.7; WF-40 P27–38; WF-20 §19. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Generar tooltip vial frontal y planta corta alineada 492×147, comprobar pareja a tamaño nativo y resolver o diagnosticar legibilidad de secciones densas.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-076** — Como autor, quiero generar tooltip frontal y planta corta alineada, para reconocer sección y dirección. **CA:** PNG 492×147; orden/anchos relativos, separadores físicos y marcas sin duplicar ancho; dos composiciones independientes.
- [ ] **US-078** — Como autor, quiero representar secciones densas, para no excluir vías por tamaño gráfico. **CA:** 6+6 y pares difíciles legibles, agrupación solo contiguos homogéneos con conteo/dirección; detectar conflicto en vez de ocultar atributos.

## Criterios adicionales ratificados / demo verificable

- [ ] Composiciones independientes con semántica común; preservar orden, dirección, ancho relativo y distintivos; separadores/marcas sin doble conteo.
- [ ] Probar 2+3/3+2, césped/árbol, tram reservado/compartido y 6+6; agrupar solo contiguos homogéneos con conteo/dirección; conflicto bloquea definitivo sin modificar dimensiones.
- [ ] Verificar AT-18 completo con AIN-22/23, incluyendo snapshot.

## Escenarios AT a cargo

- [ ] **AT-18** — Render misma revisión con zoom/selección distintos. Resultado: Misma semántica, tamaño nativo 109×100/492×147, transparencia thumbnail, sin overlays/velocidad/nivel; snapshot válido 1×1. Contribuyen AIN-22, AIN-23.
- [ ] **AT-19** — Comparar 2+3/3+2, césped/árbol, tram compartido/reservado, 6+6. Resultado: Función, orden, dirección y distintivos reconocibles; conflicto reportado si no cabe; no modificar medidas. Contribuyen AIN-23.

AT a los que contribuye (sin duplicar propiedad): AT-17, AT-24.

## Dependencia documental / límites
Thumbnails_Vanilla.zip y Referenciasmovilidad si necesarios para calibración visual; conservar incertidumbre de estética hasta inspección real.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
