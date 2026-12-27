# 20: Comparación D/E/G/F/V y adopción geométrica

**ID:** AIN-20 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-18 — Matriz de familias y curaduría N/S/W; AIN-19 — Recursos nativos, marcas y props fijos; AIN-16 — Donantes, parámetros AI y economía
**Contrato vinculante:** SPEC-001 §§4.2,4.4; WF-04/10/12/19; WF-11 P110. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Comparar dos candidatos y reutilizar GeometryRevision acreditada sin fusionar AS por ancho/código ni modificar otros assets al editar.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-007** — Como curador, quiero comparar D/E/G/F/V y ficha técnica, para evitar duplicados y falsas equivalencias. **CA:** Cada eje indica igual/diferente/no acreditado/no aplica; W igual no implica G igual.
- [ ] **US-008** — Como curador, quiero reutilizar una revisión geométrica sin copiar todo el asset, para evitar redundancia. **CA:** G igual permite referencia; diferencias F/V relevantes se conservan; edición no cambia otro AS sin adopción expresa.

## Criterios adicionales ratificados / demo verificable

- [ ] Cinco ejes con cuatro estados y ficha/dependencias/economía; desconocido nunca igual.
- [ ] Solo equivalencia completa acreditada permite un AS multirregional; G igual admite referencia aun con diferencias F/V; adopción explícita de nueva revisión.

## Escenarios AT a cargo

- [ ] **AT-11** — D/E/G/F/V iguales solo en G, distinto prop fijo. Resultado: Compartir GeometryRevision, evaluar AS distinto; desconocido no igual; cambio no propaga. Contribuyen AIN-17, AIN-19.

AT a los que contribuye (sin duplicar propiedad): AT-21, AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
