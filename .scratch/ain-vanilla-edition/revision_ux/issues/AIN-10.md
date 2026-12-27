# Adaptación de paradas, vegetación y rodadura (AIN-10)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-10  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-09, AIN-04

## Objective / Scope
Editar una parada Ground y proyectar derivados con huellas preservadas, transformación dura y pérdida de función stop, manteniendo circulación compatible y superficies por nivel.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/10-adaptaciones.md)

## User Stories
- US-034: Como autor, quiero adaptar vegetación al pasar a derivados, para evitar componentes incompatibles. **CA:** Sin césped/árboles dentro de sección E/B/S/T; reemplazo duro compatible conserva huella; terreno exterior no afectado; diagnóstico si falta solución.
- US-035: Como autor, quiero eliminar función de parada en derivados, para mantener regla Ground-only. **CA:** Conservar huella de andén/isla/bahía, retirar stop y props exclusivos; no borrar transporte ni convertir bahía automáticamente en lane.
- US-036: Como autor, quiero conservar funciones de circulación compatibles E/B/S/T, para diseñar continuidad útil. **CA:** Parking C, peatón y bici admisibles según candidato; si falta espacio/protección, diagnóstico o no habilitar nivel.
- US-037: Como autor, quiero elegir superficies laterales por nivel, para usar estética Map Theme. **CA:** Autopista Ground grava, E/B/S pavement predeterminado; T según diseño; no material de hormigón fijo por defecto.
- US-038: Como autor, quiero adaptar gravel en niveles permitidos, para no copiar superficie de Ground. **CA:** Madera E/B candidata, hormigón/asfalto justificados; S/T excepcionales con evidencia; estructura no equivale a rodadura.
- US-048: Como autor, quiero registrar stop type, offset y plataforma central, para conservar evidencia nativa de andenes. **CA:** Registrar Stop Offset/Center Platform solo con evidencia contextual por prefab/lane; Medium Road Tram 2/3: 0/true (CS08 confirmación textual), lane 10: 0/false (CS07 captura); export WF05 sin campo no equivale a false; no inferir soporte universal ni heredar stops a derivados.

## Acceptance Tests
- AT-07: Ground con árboles, césped, andén y bahía a E/B/S/T | Huellas conservadas, adaptación dura, stop retirado, no crear lane; conflicto si sin transformación.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.

## Filas históricas P101
P101.33, P101.34. Aplicar condiciones exactas de RESOLUCION_P101.md; no son decisiones UX.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-034
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero adaptar vegetación al pasar a derivados, para evitar componentes incompatibles.
- CA original: Sin césped/árboles dentro de sección E/B/S/T; reemplazo duro compatible conserva huella; terreno exterior no afectado; diagnóstico si falta solución.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar adaptación de vegetación vial por nivel.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-035
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero eliminar función de parada en derivados, para mantener regla Ground-only.
- CA original: Conservar huella de andén/isla/bahía, retirar stop y props exclusivos; no borrar transporte ni convertir bahía automáticamente en lane.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar stops Ground-only y huella en derivados.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-036
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero conservar funciones de circulación compatibles E/B/S/T, para diseñar continuidad útil.
- CA original: Parking C, peatón y bici admisibles según candidato; si falta espacio/protección, diagnóstico o no habilitar nivel.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar compatibilidad condicionada de circulación.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-037
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero elegir superficies laterales por nivel, para usar estética Map Theme.
- CA original: Autopista Ground grava, E/B/S pavement predeterminado; T según diseño; no material de hormigón fijo por defecto.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar superficies por nivel y Map Theme.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-038
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero adaptar gravel en niveles permitidos, para no copiar superficie de Ground.
- CA original: Madera E/B candidata, hormigón/asfalto justificados; S/T excepcionales con evidencia; estructura no equivale a rodadura.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar gravel condicionado por evidencia.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-048
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero registrar stop type, offset y plataforma central, para conservar evidencia nativa de andenes.
- CA original: Medium Road Tram peatones 2/3: 0/true; lane 10: 0/false; no inferir por otros assets ni heredar stops a derivados.
- Decisiones de contraste: P92,P164.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar ejemplos Medium Road Tram; disponibilidad universal de Center Platform no acreditada; no inferir por AI o lane.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-07
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Ground con árboles, césped, andén y bahía a E/B/S/T

- Resultado original: Huellas conservadas, adaptación dura, stop retirado, no crear lane; conflicto si sin transformación.

- Propietario primario: AIN-10.

- Decisiones de contraste: P75,P97.

- UX relacionadas (no equivalencia total): UX-43, UX-84.

- US candidatas de matriz: US-031, US-032, US-033, US-064.

- Criterio consolidado: Conservar transformación vial y retirada de stops; no inferir equivalencia de superficies no acreditadas.

- Estado: propuesto; sin ejecución.

### P101.33
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.33 del anexo; conservar condición, exclusión y evidencia.

### P101.34
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.34 del anexo; conservar condición, exclusión y evidencia.


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-034 — E**. P53 árboles/césped fuera de sección derivados, huella y terreno externo preservados. Caso propuesto: Transformación dura compatible; si no hay, diagnóstico; no modificar terreno externo.
- **US-035 — E**. Ground-only stops; huella preservada, sin crear lane en bahía. Caso propuesto: Retirar stop y props exclusivos en derivados; conservar transporte compatible.
- **US-036 — E**. P53 y P101.33/34 admisibilidad según cabida/protección. Caso propuesto: Parking C y bici/peatón en derivados; diagnóstico sin afirmar compatibilidad universal.
- **US-037 — E**. P53 grava Ground; E/B/S pavement predeterminado, T diseño; no hormigón fijo. Caso propuesto: Comparar superficies por nivel, marcar dependencia Map Theme solo acreditada.
- **US-038 — D**. P53 madera E/B candidata, S/T evidencia excepcional. Caso propuesto: Registrar alternativas como candidatas y separar estructura/rodadura; no aprobar por extrapolación.
- **US-048 — D**. ejemplares Medium Road Tram por lane aún no contrastados; P164. Caso propuesto: Preservar 2/3 0/true y 10 0/false como dato contextual pendiente de cotejo captura/prefab; no universalizar Center Platform ni heredar stops.
- **AT-07 — E**. P75/97 preservación huella, adaptación dura, retirada stop, conflicto si falta. Caso propuesto: Proyectar Ground a E/B/S/T existentes; no crear lane ni borrar circulación compatible.
- **P101.33 — E**. parking paralelo funcional E/B/S/T; no altera stops Ground-only. Caso propuesto: Parking C derivado, no parada de transporte.
- **P101.34 — E**. peatones y bicis funcionales E/B/S/T según diseño. Caso propuesto: Mostrar cabida/protección y límite del candidato, no prohibición universal ni aceptación automática.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-08 (US-048 → P164 y cotejo contextual)** — Center Platform: lanes 2/3 0/true (confirmación textual CS08) y lane 10 0/false (captura CS07) son observaciones contextuales; no nueva captura ni prueba. Export WF05 sin campo; ausencia ≠ false. Sin universalizar soporte, sin heredar paradas; Ground activo según regla previa y cotejo por prefab/lane pendiente. Localizadores del antecedente S1.5/S1.6: 24, 101, 143.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-038 — AIN-10; R9 D, Técnica.** Donante por elevación E/B o excepcional S/T, material, estructura y superficie de rodadura, fuente y resultado; madera candidata sin extrapolar autorización por aspecto. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-038).
- **US-048 — AIN-10; R9 D, Técnica.** Medium Road Tram: identificar prefab y lane, captura de Stop Offset/Center Platform y raw si disponible; cotejar 2/3 0/true y 10 0/false como antecedentes candidatos, no generalizar ni heredar paradas. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-048).



## Complemento RI-11 — propagación final ratificada

### Propagación RI-11 — US-048

RI11-G2-01/B; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: Verificar evidencia por prefab/lane y revisión; no heredar paradas.. Propietario, dependencias y aceptación funcional sin cambios.

### Propagación RI-11 — US-038

RI11-G4-01/A-R2; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: AIN-10: documentar por nivel donante, estructura, tablero y rodadura; verificar evidencia individual para madera, distinguir apariencia _d de composición física, compatibilidad visual de pilares y donante explícito S/T.. Propietario, dependencias y aceptación funcional sin cambios.
