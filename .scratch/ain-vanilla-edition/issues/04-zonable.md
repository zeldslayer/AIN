# 04: Ground zonable, gravel y W8

**ID:** AIN-04 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-03 — Editar una sección Ground y sus cotas
**Contrato vinculante:** SPEC-001 §4.3–4.4; WF-06 P66–71; WF-01/13/14/15/23. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Configurar calles zonables y ver cabida, parking/arcén en C y excepción gravel; conservar los diagnósticos al guardar.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-017** — Como autor, quiero diseñar Ground zonable bilateral modular, para ajustar a cuadrícula CS1. **CA:** W8–64 múltiplo de 8; W8 condicionado, W16–40 principales, W48–64 justificados; gravel 10/12 es excepción acreditada.
- [ ] **US-018** — Como autor, quiero separar W físico de ancho efectivo de zoning gravel, para representar su caso particular. **CA:** W10/HW5/zoning12; otros módulos gravel no se extrapolan sin evidencia.
- [ ] **US-022** — Como autor, quiero ubicar arcenes y parking paralelo en C, para respetar estándar AIN. **CA:** Lane y franja de parking íntegros en C; arcén pertenece a C; TWLTL no añade lane de circulación.
- [ ] **US-026** — Como autor, quiero configurar W8 excepcional, para aprovechar calles estrechas útiles. **CA:** Bici o sentido único con parking unilateral evaluables; sin relajar PW ni cabida; si no cabe, diagnosticar y sugerir W16.

## Criterios adicionales ratificados / demo verificable

- [ ] Verificar W8–64 modular para Ground zonable bilateral y W8 condicionado sin relajar PW; proponer W16 si no cabe.
- [ ] Separar zoning efectivo y W físico; 10/12 es excepción acreditada, no generalizable. La prueba AT-03 incluye auxiliar no vial al completar AIN-07.

## Escenarios AT a cargo

- [ ] **AT-02** — Ground W16 zonable, PW1.5, C13, asimetría. Resultado: HW8, límites C±6.5; partición exacta, parking íntegro C. W15 zonable ordinario error. Contribuyen AIN-03.
- [ ] **AT-03** — Gravel W10/zoning12 y otra pareja no acreditada. Resultado: Caso 10/12 admitido, otro sin evidencia no definitivo; auxiliar W0.8 ilustrativo no error vial. Contribuyen AIN-07. La parte integrada posterior se verifica al completar AIN-07 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
