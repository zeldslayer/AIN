# 05: Secciones no zonables, rampas y uniformidad

**ID:** AIN-05 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-03 — Editar una sección Ground y sus cotas
**Contrato vinculante:** SPEC-001 §§4.3–4.4; WF-07 P72–78; WF-12 P87–94. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Crear una carretera no zonable, asimétrica o rampa; ver propuestas de ajuste sin modificar carriles automáticamente y detectar anchos vehiculares incompatibles.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-019** — Como autor, quiero diseñar carreteras no zonables por función, para usar anchos libres coherentes. **CA:** W8–64 no exige múltiplo de 8; no crear duplicado urbano solo por quitar zoning; unilateral opcional/mod.
- [ ] **US-020** — Como autor, quiero ver W objetivo y propuestas de ajuste, para resolver sobrantes deliberadamente. **CA:** Aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último; nunca ajustar carril automáticamente; aplicar explícitamente.
- [ ] **US-024** — Como autor, quiero aplicar ancho vehicular nominal uniforme, para mantener configuración coherente. **CA:** Todos los carriles vehiculares incluidos auxiliares y bus/trolley/tram integrados iguales o candidato incompatible; fuentes mixtas intactas.
- [ ] **US-025** — Como autor, quiero crear asimetrías, calzadas independientes y rampas, para cubrir redes útiles. **CA:** Hasta 4 carriles por sentido habitual, 6 especial, superiores justificados; sin cambiar ancho por número de lanes; barrera en rampas asimétricas evaluable.

## Criterios adicionales ratificados / demo verificable

- [ ] Validar W libre dentro de 8–64 y cabida, sin inventar duplicado urbano por zoning.
- [ ] Comprobar uniformidad incluso bus/tram/trolley integrados y auxiliares; excluir configuración incompatible sin borrar fuente mixta.
- [ ] La regla evalúa 4 habitual, 6 especial y >6 justificado sin derivar anchura del conteo; ajustar solo mediante confirmación y conservar motivo.

## Escenarios AT a cargo

- [ ] **AT-05** — Ancho mixto car 3.0 y bus/tram 3.5 integrados. Resultado: Error uniformidad, sin corrección automática; donante crudo conservado. Contribuyen AIN-08. La parte integrada posterior se verifica al completar AIN-08 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
