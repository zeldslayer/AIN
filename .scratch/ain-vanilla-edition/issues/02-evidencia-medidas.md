# 02: Evidencia y medidas exactas

**ID:** AIN-02 · **Parent:** SPEC-001
**Status:** closed · aceptación 2026-12-15
**Ejecución:** autorizado expresamente e iniciado en v1.80; núcleo verificado en Linux; aceptación manual 6/6 registrada en v1.81. Suite Windows 10/10 acreditada y cierre aceptado el 2026-12-15 (v1.82).
**Blocked by:** AIN-01 — Primer candidato local y reapertura
**Contrato vinculante:** SPEC-001 §4.2,4.4; WF-19 §9; WF-02/21/22/24–37; síntesis regional §22. CONTEXTO y resoluciones tardías prevalecen.

## What to build
En una ficha candidata registrar una fuente, su dimensión original, conversión exacta y adaptación AIN; consultar origen y diagnóstico sin destruir el dato crudo.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [x] **US-016** — Como autor, quiero conservar precisión original y adaptar nominales, para no perder evidencia. **CA:** 3.75→3.7 m, 2×1.25→2×1.2=2.4 si se elige truncamiento; no redondear X, HW, PW calculado ni sumas; no afirmar conformidad IT.
- [x] **US-091** — Como autor, quiero consultar evidencia y adaptaciones, para entender alcance de conformidad. **CA:** Fuente, edición, página/tabla, ámbito/fecha/unidad, valor original/exacto/AIN y motivo; submínimos declarados no conformidad exacta.

## Criterios adicionales ratificados / demo verificable

- [x] Registrar unidad, significado, contexto, edición/página/tabla, fecha y motivo; separar exacto, nominal y derivados.
- [x] Comprobar truncamiento positivo a décima cuando corresponde, sin truncar derivados ni aprobar conformidad regional; mostrar precisión necesaria.

## Escenarios AT a cargo

- [ ] **AT-01** — Dominio: nominal 3.75, dos 1.25, posición resultante. Resultado: 3.7 y 2×1.2=2.4 si se trunca; original intacto; X exacta, adaptación no conformidad. Contribuyen AIN-03. La parte integrada posterior se verifica al completar AIN-03 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-13, AT-24.

## Dependencia documental / límites
Las referencias y refinamientos del paquete bastan para lógica; para acreditar una dimensión concreta pedir únicamente el documento original pertinente.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.

## Evidencia v1.80 — 2026-12-09
US-016 y US-091 comprobados en dominio/caso de uso sintético; criterios adicionales de cálculo y persistencia probados. Se conservan casillas de aceptación global pendientes hasta ejecutar GUI y demo Windows. AT-01 contribución de dominio satisfecha, integración AIN-03/32 pendiente. 8 OK, 2 omitidos (Qt ausente), 0 fallos. Ver `codigo/evidencia/v1.80-revision.md` y `codigo/README.md`. AIN-01 cerrado; AIN-03 y demás no autorizados ni iniciados.

## Evidencia v1.81 — 2026-12-14
Aceptación manual explícita del usuario: 6/6 satisfactorias. Se registra la aceptación de la demo como satisfecha, sin inferir de ella el resultado de la suite automatizada. US-016/091 y criterios adicionales verificados en dominio/caso de uso y aceptados en demo manual según reporte del usuario; las casillas globales se mantienen pendientes del gate Windows 10/10. AT-01 local de dominio satisfecho, integrado pendiente AIN-03/32. Reejecución Linux: 8 OK, 2 omitidas (ambos flujos Qt), 0 errores/fallos. No hay salida Windows v1.80 disponible; no utilizar el 6/6 Windows de AIN-01 como evidencia de la nueva suite. Ver `codigo/evidencia/v1.81-aceptacion-manual.md` y `v1.81-linux.txt`.

- [x] Demo manual AIN-02 (6/6, confirmación explícita del usuario).
- [x] Suite acumulada Windows (10/10, sin omisiones ni errores; evidencia por verificar).
- [x] Cierre formal tras verificar gate Windows.

AIN-03 sigue bloqueado y no autorizado.

## Cierre v1.82
AIN-02 cerrado el 2026-12-15 por aceptación expresa: demo 6/6 y suite Windows 10/10 en 0.321 s, sin skips, fallos ni ResourceWarning. AT-01 local satisfecho; integrado pendiente AIN-03/32. AT-14 integrado pendiente AIN-27/29/32; AT-13/24 no completos. AIN-01 y AIN-02 cerrados; 30 sin iniciar. AIN-03 es la frontera siguiente; el usuario ha pedido continuar tras el cierre, pero todavía no se ha iniciado su implementación. No iniciar AIN-04 ni posteriores. Código y pruebas intactos. Evidencia Windows aportada por el usuario, no ejecución independiente.
