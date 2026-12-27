# 26: Revisiones, obsolescencia y regeneración selectiva

**ID:** AIN-26 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-20 — Comparación D/E/G/F/V y adopción geométrica; AIN-21 — Ficha transversal y ficha manual por tipo; AIN-24 — Tooltip vial y casos densos; AIN-25 — Imágenes de auxiliares, props y decals
**Contrato vinculante:** SPEC-001 §§4.2,4.7–4.8; WF-19 §9; WF-40; WF-11 §5/P110. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Editar metadata, geometría o plantilla, observar qué salidas y criterios quedan obsoletos, regenerar individual/lote y conservar histórico y overrides.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-082** — Como autor, quiero previsualizar y regenerar imágenes individuales o por lotes, para mantener salidas vigentes. **CA:** Preview a tamaño nativo, revisión de plantilla/fuente/asset, aviso de obsolescencia y override excepcional trazable.
- [ ] **US-097** — Como curador, quiero revisar un diseño o metadata sin borrar historial, para preservar publicación anterior. **CA:** Obsolescencia selectiva de evidencia e imágenes; nueva revisión no certificada por la antigua; no invalidar por cambio irrelevante.

## Criterios adicionales ratificados / demo verificable

- [ ] Asociar revisión asset/plantilla/fuente y override excepcional trazable; preview nativa y advertencia de obsolescencia.
- [ ] No modificar otros AS por adopción no solicitada; título sin efecto geométrico no invalida criterios irrelevantes; conservar revisión publicada previa independiente.
- [ ] No propagar validación histórica a nueva revisión; integración con estados/publicación reales en AIN-30.

## Escenarios AT a cargo

- [ ] **AT-21** — Editar título sin efecto geométrico y cambiar geometría/plantilla. Resultado: Invalidar solo salidas/criterios afectados, conservar revisión publicada y overrides trazables. Contribuyen AIN-20, AIN-30. La parte integrada posterior se verifica al completar AIN-30 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-23, AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
