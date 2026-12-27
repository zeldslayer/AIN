# Compatibilidad y autorización de entrega (AIN-30C)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-30C  
Parent: AIN-30  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-30B, AIN-26C

## Objective / Scope
Autorizar salida/publicación solo con evidencia pertinente de esa revisión; sin subida automática.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P159–162. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/30-produccion.md)

## User Stories
- US-092: Como curador, quiero registrar compatibilidad por revisión y nivel, para no propagar observaciones sin prueba. **CA:** Criterio, fuente, entorno, resultado, límites, DLC/mod/edificio; diseño válido no equivale a juego validado.
- US-095: Como curador, quiero registrar publicación por colecciones, para conservar historial y alcance. **CA:** Publicado requiere validación real de esa revisión, referencia real, fecha, versión y dependencias; sin subir desde app.

## Acceptance Tests
- AT-23: Promoción a Asset creado/Validado/Publicado sin evidencia | Rechazada según requisitos; evidencia real de revisión exacta permite registro manual, sin subida automática.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-092
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-30C.
- Historia original: Como curador, quiero registrar compatibilidad por revisión y nivel, para no propagar observaciones sin prueba.
- CA original: Criterio, fuente, entorno, resultado, límites, DLC/mod/edificio; diseño válido no equivale a juego validado.
- Decisiones de contraste: P159,P160.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Separar preparación, recursos y verificación; vincular evidencia a revisión concreta.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-095
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-30C.
- Historia original: Como curador, quiero registrar publicación por colecciones, para conservar historial y alcance.
- CA original: Publicado requiere validación real de esa revisión, referencia real, fecha, versión y dependencias; sin subir desde app.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar publicación manual y validación real de revisión.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-23
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Promoción a Asset creado/Validado/Publicado sin evidencia

- Resultado original: Rechazada según requisitos; evidencia real de revisión exacta permite registro manual, sin subida automática.

- Propietario primario: AIN-30C.

- Decisiones de contraste: P134,P158–P161.

- UX relacionadas (no equivalencia total): UX-22, UX-34, UX-103.

- US candidatas de matriz: US-067.

- Criterio consolidado: Evidencia vinculada a revisión exacta; cambio relevante detecta obsolescencia; transferencia y publicación manuales.

- Estado: propuesto; sin ejecución.

### CP-16
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: La producción permanece compatible con Vanilla Edition. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P134, P146, P164; P190.
- Propietario principal propuesto: AIN-30C; colaboradores: AIN-S04.
- Dependencias actuales del principal: AIN-30B, AIN-26C.
- RC explícitos: RC-030, RC-058; US/AT candidatos por decisión: US-048, US-066, US-081, AT-09, AT-23.
- Caso verificable: Preparar flujo Vanilla; distinguir DLC y mods opcionales y no exigir IMT ni mod obligatorio.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-092 (P)** — P159/P160: preparación, disponibilidad y verificación separadas. Comprobación propuesta: Criterio, fuente, entorno, revisión, resultado y límites; DLC/mod/edificio acreditado o desconocido, diseño válido no validación juego.
- **US-095 (E)** — P53: publicación manual y referencia real. Comprobación propuesta: Publicado requiere validación real exacta, referencia, fecha, versión y dependencias; no subir automáticamente.
- **AT-23 (E)** — P134/P158–161: gates reales por estado. Comprobación propuesta: Rechazar promover Asset creado/Validado/Publicado sin evidencia pertinente; registrar manualmente cuando acreditada.
- **CP-16 (E)** — P28/P134/P146/P190: Vanilla Edition sin dependencia obligatoria IMT/mod. Comprobación propuesta: Distinguir DLC específico y mod opcional, no anunciar función dependiente como nativa; sin CRP automático.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P159 | US-092 | [Condición P159](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p159) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P159 (S1.2; US-092 (R4_4_INDICE_COMPLETO.md:293).)** — Registrar preparación del diseño/documental, disponibilidad de recursos y verificación efectiva como dimensiones independientes; comparar diseño preparado con archivo faltante y archivo disponible sin prueba real. Conservar seis estados SPEC §4.8, revisión de evidencia y bloqueo solo de salida afectada; no promover a verificado por preparar/exportar. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p159).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-092 — AIN-30C; R9 P, Total.** Preparación, recurso y verificación independientes; P160 conserva revisión concreta. P160 conserva revisión concreta; no transferir verificación. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-092).

