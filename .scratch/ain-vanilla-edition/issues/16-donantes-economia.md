# 16: Donantes, parámetros AI y economía

**ID:** AIN-16 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-08 — Lanes, overlays, props e inspector nativo
**Contrato vinculante:** SPEC-001 §4.6; WF-16/18 y COTEJO_AI §7; WF-10 donantes. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Seleccionar donante por nivel/magnitud y consultar datos crudos, evidencia y objetivo económico con estimación justificada o faltante.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-010** — Como curador, quiero seleccionar donantes por función, AI, nivel y magnitud, para usar referencias adecuadas. **CA:** Nombre exacto, nivel, alcance, diferencia y evidencia visibles; None del dump no acredita base game.
- [ ] **US-069** — Como autor, quiero consultar coste construcción, mantenimiento, Noise Accumulation y Radius, para preparar ficha económica. **CA:** Raw AI por nivel/magnitud y donante, método y objetivo separados; no confundir radio con dB.
- [ ] **US-070** — Como autor, quiero estimar mediante donante equivalente o interpolación justificada, para evitar fórmulas arbitrarias. **CA:** Diferencias observadas y dominio explícitos; si evidencia insuficiente dejar pendiente; no sumar recargos de niveles ni inferir cero.
- [ ] **US-071** — Como autor, quiero distinguir valor AI bruto de UI, para no introducir valores erróneos. **CA:** Hipótesis raw/100 y raw×0.0016 no aplicadas como regla; correspondencia exacta controles editor pendiente.

## Criterios adicionales ratificados / demo verificable

- [ ] Guardar NativeObservation por nombre exacto, nivel/LaneIndex si aplica; distinguir getter cero, ausente y None conocido; no inferir DLC ni aplicar escalas UI hipotéticas.
- [ ] Mostrar coste, mantenimiento, Noise Accumulation y Radius, método y dominio de interpolación; no coeficiente universal ni sumas de recargos.
- [ ] Registrar procedencia y versión del dump; ningún dato imprescindible desconocido se exporta como valor definitivo.

## Escenarios AT a cargo

- [ ] **AT-13** — Donante con None nativo y campo ausente, AI cero. Resultado: Estados distintos; DLC no inferido; escala UI hipotética no aplicada. Contribuyen AIN-02, AIN-15. La parte integrada posterior se verifica al completar AIN-15 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-24.

## Dependencia documental / límites
addons.zip original disponible en esta sesión (hash coincide); no reextraído. TSV AI original si ingestión completa o valores ausentes de cotejos. No bloquear lógica con datos sintéticos; bloquear acreditación de valor real sin fuente.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
