# Ground zonable, gravel y W8 (AIN-04)

ID: AIN-04  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-03, AIN-S01, AIN-S04

## Objective / Scope
Configurar calles zonables y ver cabida, parking/arcén en C y excepción gravel; conservar los diagnósticos al guardar.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/04-zonable.md)

## User Stories
- US-017: Como autor, quiero diseñar Ground zonable bilateral modular, para ajustar a cuadrícula CS1. **CA:** W8–64 múltiplo de 8; W8 condicionado, W16–40 principales, W48–64 justificados; gravel 10/12 es excepción acreditada.
- US-018: Como autor, quiero separar W físico de ancho efectivo de zoning gravel, para representar su caso particular. **CA:** W10/HW5/zoning12; otros módulos gravel no se extrapolan sin evidencia.
- US-022: Como autor, quiero ubicar arcenes y parking paralelo en C, para respetar estándar AIN. **CA:** Lane y franja de parking íntegros en C; arcén pertenece a C; TWLTL no añade lane de circulación.
- US-026: Como autor, quiero configurar W8 excepcional, para aprovechar calles estrechas útiles. **CA:** Bici o sentido único con parking unilateral evaluables; sin relajar PW ni cabida; si no cabe, diagnosticar y sugerir W16.

## Acceptance Tests
- AT-02: Ground W16 zonable, PW1.5, C13, asimetría | HW8, límites C±6.5; partición exacta, parking íntegro C. W15 zonable ordinario error.
- AT-03: Gravel W10/zoning12 y otra pareja no acreditada | Caso 10/12 admitido, otro sin evidencia no definitivo; auxiliar W0.8 ilustrativo no error vial.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-017
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-04.
- Historia original: Como autor, quiero diseñar Ground zonable bilateral modular, para ajustar a cuadrícula CS1.
- CA original: W8–64 múltiplo de 8; W8 condicionado, W16–40 principales, W48–64 justificados; gravel 10/12 es excepción acreditada.
- Decisiones de contraste: P54.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar modularidad de Roads Ground zonable; no extrapolar a auxiliares.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-018
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-04.
- Historia original: Como autor, quiero separar W físico de ancho efectivo de zoning gravel, para representar su caso particular.
- CA original: W10/HW5/zoning12; otros módulos gravel no se extrapolan sin evidencia.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar excepción gravel acreditada.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-022
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-04.
- Historia original: Como autor, quiero ubicar arcenes y parking paralelo en C, para respetar estándar AIN.
- CA original: Lane y franja de parking íntegros en C; arcén pertenece a C; TWLTL no añade lane de circulación.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar regla C de parking y arcenes viales.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-026
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-04.
- Historia original: Como autor, quiero configurar W8 excepcional, para aprovechar calles estrechas útiles.
- CA original: Bici o sentido único con parking unilateral evaluables; sin relajar PW ni cabida; si no cabe, diagnosticar y sugerir W16.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar cabida y diagnóstico W8.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-02
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Ground W16 zonable, PW1.5, C13, asimetría

- Resultado original: HW8, límites C±6.5; partición exacta, parking íntegro C. W15 zonable ordinario error.

- Propietario primario: AIN-04.

- Decisiones de contraste: P44,P54,P74.

- UX relacionadas (no equivalencia total): UX-12, UX-42.

- US candidatas de matriz: US-019, US-020, US-024, US-025.

- Criterio consolidado: Aplicar exclusivamente a Roads zonables; no extrapolar W/HW/PW/C a otras familias.

- Estado: propuesto; sin ejecución.

### AT-03
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Gravel W10/zoning12 y otra pareja no acreditada

- Resultado original: Caso 10/12 admitido, otro sin evidencia no definitivo; auxiliar W0.8 ilustrativo no error vial.

- Propietario primario: AIN-04.

- Decisiones de contraste: P44–P52,P54.

- UX relacionadas (no equivalencia total): UX-69.

- US candidatas de matriz: US-062.

- Criterio consolidado: Conservar 10/12; probar un auxiliar con su contrato dimensional propio, sin exigir zonificación vial.

- Estado: propuesto; sin ejecución.


## Ratificación WF-UX-08-RAT-01
- AIN-S03 → AIN-04: integración obligatoria antes de aceptación AIN-32; no bloquea inicio. Verificar interoperabilidad mediante los criterios de ambas unidades y registrar evidencia de revisión exacta.


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-017 — E**. P54 preserva modularidad exclusiva Roads Ground zonable; CA conserva módulos y excepción. Caso propuesto: W16/40 ordinarios, W8 condicionado, W48/64 justificados; W15 ordinario no admisible; no extrapolar a auxiliar.
- **US-018 — E**. P53 conserva W físico 10/HW5 y zoning12, sin extrapolar. Caso propuesto: Registrar W10 y zoning12 separados; una pareja distinta queda sin acreditar.
- **US-022 — E**. P53 parking/arcén íntegros C y TWLTL sin circulación adicional. Caso propuesto: Comparar límites C y posición/franja parking; no sumar TWLTL como carril vehicular.
- **US-026 — E**. P53 W8 excepcional no relaja cabida. Caso propuesto: Evaluar bici y sentido único con parking unilateral; si no cabe, diagnosticar y sugerir W16 sin ajuste automático.
- **AT-02 — E**. P44/54/74 caso exacto W16, PW1.5, C13 y C±6.5. Caso propuesto: Verificar asimetría de reparto con parking en C y error W15 ordinario.
- **AT-03 — E**. P44–54 cubren excepción gravel y ámbito auxiliar. Caso propuesto: Verificar 10/12, otro caso desconocido y W0.8 auxiliar sin falso error vial.
