# Preparación y estados de producción (AIN-30A)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-30A  
Parent: AIN-30  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S04, AIN-21B, AIN-26B

## Objective / Scope
Mantener seis estados, preparación por dimensión y borrador inválido guardable; no promoción automática.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P133 P159. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/30-produccion.md)

## User Stories
- US-090: Como autor, quiero guardar borrador inválido con diagnóstico, para seguir trabajando sin maquillar errores. **CA:** Error vinculante o faltante imprescindible bloquea solo salida/promoción afectada; borrador exportable identificado.
- US-093: Como curador, quiero promover manualmente entre seis estados, para registrar producción real. **CA:** Requisitos por tipo y revisión; editar/exportar/importar no asciende automáticamente; evidencia de archivo real para Asset creado.

## Acceptance Tests
- AT-22: Borrador con geometría errónea, economía pendiente o dato no aplicable | Guardable/export diagnóstico; promoción afectada bloqueada; no aplica no error; geometría válida no certificar CS1.
Contribuye a AT-23.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-090
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-30A.
- Historia original: Como autor, quiero guardar borrador inválido con diagnóstico, para seguir trabajando sin maquillar errores.
- CA original: Error vinculante o faltante imprescindible bloquea solo salida/promoción afectada; borrador exportable identificado.
- Decisiones de contraste: P76,P114,P159.
- UX candidatas según matriz: UX-14, UX-41, UX-46, UX-58, UX-66, UX-76, UX-104.
- Disposición y criterio propuesto: Diagnósticos navegables y estados de preparación separados; no bloquear por hipótesis nativa.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-093
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-30A.
- Historia original: Como curador, quiero promover manualmente entre seis estados, para registrar producción real.
- CA original: Requisitos por tipo y revisión; editar/exportar/importar no asciende automáticamente; evidencia de archivo real para Asset creado.
- Decisiones de contraste: P159.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar seis estados históricos sin equipararlos a disponibilidad de recursos o preparación.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-22
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Borrador con geometría errónea, economía pendiente o dato no aplicable

- Resultado original: Guardable/export diagnóstico; promoción afectada bloqueada; no aplica no error; geometría válida no certificar CS1.

- Propietario primario: AIN-30A.

- Decisiones de contraste: P69,P76,P92,P114,P159.

- UX relacionadas (no equivalencia total): UX-14, UX-41, UX-46, UX-58, UX-76, UX-104.

- US candidatas de matriz: US-090.

- Criterio consolidado: Separar preparación, disponibilidad y verificación; diagnóstico navegable, no depender solo de color; desconocido no es fallo nativo probado.

- Estado: propuesto; sin ejecución.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-090 (P)** — P76/P114/P159: diagnóstico bloquea solo salida afectada, hipótesis no error probado. Comprobación propuesta: Borrador inválido guardable/export diagnóstico, mostrar gravedad/regla/alcance sin color exclusivo; no promover automáticamente.
- **US-093 (P)** — P159: seis estados históricos distintos de preparación/disponibilidad/verificación. Comprobación propuesta: Conservar Propuesto, Diseño transversal definido, Parámetros editor definidos, Asset creado, Validado en juego y Publicado según SPEC §4.8; edición/importación/exportación no asciende; Asset creado requiere archivo real de revisión.
- **AT-22 (E)** — P69/P76/P92/P114/P159: errores, economía pendiente, no aplica. Comprobación propuesta: Guardar/exportar diagnóstico; bloquear promoción pertinente, no aplica no error; geometría válida no acredita CS1.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P159 | US-090, US-093 | [Condición P159](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p159) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P159 (S1.2; US-090 (R4_4_INDICE_COMPLETO.md:288), US-093 (R4_4_INDICE_COMPLETO.md:289).)** — Registrar preparación del diseño/documental, disponibilidad de recursos y verificación efectiva como dimensiones independientes; comparar diseño preparado con archivo faltante y archivo disponible sin prueba real. Conservar seis estados SPEC §4.8, revisión de evidencia y bloqueo solo de salida afectada; no promover a verificado por preparar/exportar. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p159).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-090 — AIN-30A; R9 P, Total.** Bloqueo concreto, no hipótesis, señales no cromáticas y dimensiones independientes. No bloquear guardado/exportación de borrador identificado por hipótesis. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-090).
- **US-093 — AIN-30A; R9 P, Total.** Seis estados preservados y tres dimensiones separadas. Seis estados originales; no crear nuevos ni promover automáticamente. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-093).

