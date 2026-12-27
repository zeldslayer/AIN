# 09: Proyección Ground y PW local por nivel

**ID:** AIN-09 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-08 — Lanes, overlays, props e inspector nativo
**Contrato vinculante:** SPEC-001 §§4.3,4.5; WF-09 P79–86; WF-20 adenda v1.63; WF-19 §9; P101.35. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Editar C en Ground y comprobar proyección a niveles existentes, con PW local, diff y confirmación de adaptación, roles explícitos y huérfanos conservados.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-031** — Como autor, quiero editar C exclusivamente en Ground, para mantener coherencia por elevación. **CA:** Cambio de C se proyecta automáticamente a niveles existentes del mismo asset; C bloqueada allí; no crear niveles nuevos.
- [ ] **US-032** — Como autor, quiero ajustar PW local simétrico y previsualizar adaptación, para preservar diferencias por nivel. **CA:** PW>0 en todos; G/S≥1.5, autopista G/S=1.5; E/B/T sin mínimo numérico adicional; W=C+2PW recalculado.
- [ ] **US-033** — Como autor, quiero conservar parámetros compartidos por rol explícito, para evitar copias erróneas. **CA:** No emparejar por índice; campos consultados WF-05 compartidos; offsets, AI, speed, flags y props no se heredan por esa sola regla.
- [ ] **US-064** — Como autor, quiero resolver huérfanos tras cambios Ground, para no perder configuraciones locales. **CA:** Conservar pendiente de reasignación/eliminación explícita; impedir ficha final afectada hasta resolver.

## Criterios adicionales ratificados / demo verificable

- [ ] C derivada bloqueada; PW>0 todos niveles, G/S≥1.5 y autopista G/S=1.5; E/B/T sin mínimo extra.
- [ ] No crear niveles ni tocar otros AS; conservar offsets/flags/AI/speed/props locales salvo reglas expresas.
- [ ] Demostrar huérfano pendiente de reasignar/eliminar y bloqueo de ficha afectada; no emparejar por índice.

## Escenarios AT a cargo

- [ ] **AT-04** — PW E/B/T=0 y PW E/B/T positivo inferior a 1.5. Resultado: Cero error; positivo no error por mínimo de G/S, sin afirmar conexión. Contribuyen AIN-03.
- [ ] **AT-06** — Cambio C Ground con E/B existentes, PW local diferente. Resultado: C y X coherentes; W local recalculado; no crear S/T ni tocar otro AS; diff PW explícito. Contribuyen AIN-03, AIN-08.

AT a los que contribuye (sin duplicar propiedad): AT-07, AT-08, AT-09, AT-24.

## Filas vinculantes P101 a cargo

| ID | Estado | Regla / límite |
|---|---|---|
| P101.35 | No | PW=0 no admitido E/B/T. Respuesta a pregunta compuesta: no acredita transición con W/PW diferentes; mantener variación local aprobada P79–86 y compatibilidad de nodos por candidato, sin afirmar que toda transición funciona. |

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
