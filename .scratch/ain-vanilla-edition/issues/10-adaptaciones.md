# 10: Adaptación de paradas, vegetación y rodadura

**ID:** AIN-10 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-09 — Proyección Ground y PW local por nivel; AIN-04 — Ground zonable, gravel y W8
**Contrato vinculante:** SPEC-001 §4.5; WF-05 §§10–11; WF-09; WF-20 P54–58; P101.33–34. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Editar una parada Ground y proyectar derivados con huellas preservadas, transformación dura y pérdida de función stop, manteniendo circulación compatible y superficies por nivel.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-034** — Como autor, quiero adaptar vegetación al pasar a derivados, para evitar componentes incompatibles. **CA:** Sin césped/árboles dentro de sección E/B/S/T; reemplazo duro compatible conserva huella; terreno exterior no afectado; diagnóstico si falta solución.
- [ ] **US-035** — Como autor, quiero eliminar función de parada en derivados, para mantener regla Ground-only. **CA:** Conservar huella de andén/isla/bahía, retirar stop y props exclusivos; no borrar transporte ni convertir bahía automáticamente en lane.
- [ ] **US-036** — Como autor, quiero conservar funciones de circulación compatibles E/B/S/T, para diseñar continuidad útil. **CA:** Parking C, peatón y bici admisibles según candidato; si falta espacio/protección, diagnóstico o no habilitar nivel.
- [ ] **US-037** — Como autor, quiero elegir superficies laterales por nivel, para usar estética Map Theme. **CA:** Autopista Ground grava, E/B/S pavement predeterminado; T según diseño; no material de hormigón fijo por defecto.
- [ ] **US-038** — Como autor, quiero adaptar gravel en niveles permitidos, para no copiar superficie de Ground. **CA:** Madera E/B candidata, hormigón/asfalto justificados; S/T excepcionales con evidencia; estructura no equivale a rodadura.
- [ ] **US-048** — Como autor, quiero registrar stop type, offset y plataforma central, para conservar evidencia nativa de andenes. **CA:** Medium Road Tram peatones 2/3: 0/true; lane 10: 0/false; no inferir por otros assets ni heredar stops a derivados.

## Criterios adicionales ratificados / demo verificable

- [ ] Conservar observaciones Medium Road Tram exactas; Ground-only, sin heredar stops/props exclusivos ni convertir bahía en lane.
- [ ] Sin árboles/césped dentro de sección derivada; conservar huella y diagnóstico cuando no hay alternativa; terreno exterior intacto.
- [ ] Autopista G grava, E/B/S pavement, T por diseño; gravel E/B madera candidata y alternativas justificadas, S/T excepcional con evidencia.

## Escenarios AT a cargo

- [ ] **AT-07** — Ground con árboles, césped, andén y bahía a E/B/S/T. Resultado: Huellas conservadas, adaptación dura, stop retirado, no crear lane; conflicto si sin transformación. Contribuyen AIN-09.

AT a los que contribuye (sin duplicar propiedad): AT-09, AT-24.

## Filas vinculantes P101 a cargo

| ID | Estado | Regla / límite |
|---|---|---|
| P101.33 | Sí | Parking paralelo funcional E/B/S/T; no cambia prohibición de paradas de transporte fuera de Ground. |
| P101.34 | Sí | Peatones y bicicletas funcionales E/B/S/T según compatibilidad del diseño. |

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
