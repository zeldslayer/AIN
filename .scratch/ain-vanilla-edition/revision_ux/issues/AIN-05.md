# Secciones no zonables, rampas y uniformidad (AIN-05)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-05  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-03, AIN-S01, AIN-S04

## Objective / Scope
Crear una carretera no zonable, asimétrica o rampa; ver propuestas de ajuste sin modificar carriles automáticamente y detectar anchos vehiculares incompatibles.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/05-no-zonable.md)

## User Stories
- US-019: Como autor, quiero diseñar carreteras no zonables por función, para usar anchos libres coherentes. **CA:** W8–64 no exige múltiplo de 8; no crear duplicado urbano solo por quitar zoning; unilateral opcional/mod.
- US-020: Como autor, quiero ver W objetivo y propuestas de ajuste, para resolver sobrantes deliberadamente. **CA:** Aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último; nunca ajustar carril automáticamente; aplicar explícitamente.
- US-024: Como autor, quiero aplicar ancho vehicular nominal uniforme, para mantener configuración coherente. **CA:** Todos los carriles vehiculares incluidos auxiliares y bus/trolley/tram integrados iguales o candidato incompatible; fuentes mixtas intactas.
- US-025: Como autor, quiero crear asimetrías, calzadas independientes y rampas, para cubrir redes útiles. **CA:** Hasta 4 carriles por sentido habitual, 6 especial, superiores justificados; sin cambiar ancho por número de lanes; barrera en rampas asimétricas evaluable.

## Acceptance Tests
- AT-05: Ancho mixto car 3.0 y bus/tram 3.5 integrados | Error uniformidad, sin corrección automática; donante crudo conservado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-019
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-05.
- Historia original: Como autor, quiero diseñar carreteras no zonables por función, para usar anchos libres coherentes.
- CA original: W8–64 no exige múltiplo de 8; no crear duplicado urbano solo por quitar zoning; unilateral opcional/mod.
- Decisiones de contraste: P74.
- UX candidatas según matriz: UX-12, UX-42, UX-92.
- Disposición y criterio propuesto: Distinguir Free Width y Fixed Width sin alterar restricciones de cabida.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-020
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-05.
- Historia original: Como autor, quiero ver W objetivo y propuestas de ajuste, para resolver sobrantes deliberadamente.
- CA original: Aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último; nunca ajustar carril automáticamente; aplicar explícitamente.
- Decisiones de contraste: P74.
- UX candidatas según matriz: UX-12, UX-42, UX-92.
- Disposición y criterio propuesto: Mostrar modo y ancho objetivo; ajustes explícitos sin modificar carriles automáticamente.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-024
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-05.
- Historia original: Como autor, quiero aplicar ancho vehicular nominal uniforme, para mantener configuración coherente.
- CA original: Todos los carriles vehiculares incluidos auxiliares y bus/trolley/tram integrados iguales o candidato incompatible; fuentes mixtas intactas.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-12, UX-42, UX-92.
- Disposición y criterio propuesto: Conservar uniformidad vehicular en ámbito vial.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-025
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-05.
- Historia original: Como autor, quiero crear asimetrías, calzadas independientes y rampas, para cubrir redes útiles.
- CA original: Hasta 4 carriles por sentido habitual, 6 especial, superiores justificados; sin cambiar ancho por número de lanes; barrera en rampas asimétricas evaluable.
- Decisiones de contraste: P142.
- UX candidatas según matriz: UX-12, UX-42, UX-92.
- Disposición y criterio propuesto: Distinguir reflexión física de inversión funcional al derivar rampas y asimetrías.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-05
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Ancho mixto car 3.0 y bus/tram 3.5 integrados

- Resultado original: Error uniformidad, sin corrección automática; donante crudo conservado.

- Propietario primario: AIN-05.

- Decisiones de contraste: P74.

- UX relacionadas (no equivalencia total): UX-12, UX-42.

- US candidatas de matriz: US-019, US-020, US-024, US-025.

- Criterio consolidado: Conservar error de uniformidad en su ámbito vial; Free Width no lo elimina.

- Estado: propuesto; sin ejecución.

### RC-012
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-12, bloque 01723, UI-07; P74; CV01.
- Propietario propuesto: AIN-05; grupo AC-07; US candidatas: US-019, US-020, US-024, US-025; AT candidatos: —.
- Obligación: Modos Free Width y Fixed Width.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar ancho en ambos modos», entonces Free Width permite cambio total y Fixed Width conserva el ancho fijado o rechaza operación incompatible.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-042
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-42, bloque 02034, UI-07; P74; CV01.
- Propietario propuesto: AIN-05; grupo AC-07; US candidatas: US-019, US-020, US-024, US-025; AT candidatos: —.
- Obligación: Distribución controlada del espacio disponible.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «redistribuir espacio disponible», entonces se respetan restricciones o se informa incompatibilidad.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-092
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-92, bloque 03123, UI-07; P74, P108; CV01.
- Propietario propuesto: AIN-05; grupo AC-07; US candidatas: US-019, US-020, US-024, US-025; AT candidatos: —.
- Obligación: Incrementos dimensionales configurables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar incremento dimensional», entonces se conserva precisión del dato original.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.


## Ratificación WF-UX-08-RAT-01
- AIN-S03 → AIN-05: integración obligatoria antes de aceptación AIN-32; no bloquea inicio. Verificar interoperabilidad mediante los criterios de ambas unidades y registrar evidencia de revisión exacta.

### RC-092 — Incrementos dimensionales configurables: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Change step, stored dimension unchanged until explicit edit; no automatic lane resizing


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-019 — P**. P74 requiere distinguir modos ancho; CA solo dice ancho libre. Caso propuesto: Evaluar no zonable W no múltiplo; guardar Free/Fixed explícitos; no duplicar por desactivar zoning; unilateral condicionado.
- **US-020 — E**. P74 ajustes explícitos; CA prioriza franjas y nunca lane automático. Caso propuesto: Proponer reparto de sobrante en orden ratificado; cancelar deja estado intacto, confirmar ajuste elegido.
- **US-024 — E**. P53 uniformidad vehicular del candidato, no cambio de fuente. Caso propuesto: Comparar carril general 3.0 y bus 3.5, diagnosticar incompatibilidad, raw íntegro.
- **US-025 — P**. P142 diferencia reflexión geométrica, función, mesh y orientación nativa; CA no distingue. Caso propuesto: Asimetría por reparto de circulación, rampas con barrera evaluable, invertir función independientemente; 4 habitual/6 especial/>6 justificado, sin ancho automático.
- **AT-05 — E**. P74 caso mixto, error sin autocorrección. Caso propuesto: Preservar dimensiones donante antes/después; no sumar ancho por overlay compartido.
- **RC-012 — E**. modos Free/Fixed explícitos conforme P74; fijo no obliga ajuste automático. Caso propuesto: Editar en ambos modos, cambio total solo Free; Fixed propuesta autorizada o rechazo.
- **RC-042 — P**. caso genérico de redistribución omite orden de preferencia y consentimiento. Caso propuesto: Mostrar diferencia y propuesta priorizada; no redistribuir carriles sin acción; cancelar intacto.
- **RC-092 — P**. RAT-03 alcance comunicado; cambiar incremento no es redondear precisión. Caso propuesto: Cambiar incremento sin alterar dato; una edición posterior explícita usa incremento configurado, no altera otros carriles.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P074 | RC-012, RC-042, US-019, US-020 | [Condición P074](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p074) |
| P142 | US-025 | [Condición P142](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p142) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P074 (S1.2; RC-012 (R4_4_INDICE_COMPLETO.md:49), RC-042 (R4_4_INDICE_COMPLETO.md:50), US-019 (R4_4_INDICE_COMPLETO.md:44), US-020 (R4_4_INDICE_COMPLETO.md:45).)** — Editar dimensiones en Free Width y Fixed Width distinguiendo variación de ancho total y restricción fija; ante incompatibilidad en Fixed mostrar propuesta de ajustes con prioridad vigente US-020 (aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último, sin ordenar estrictamente los preferidos) o rechazar, y aplicar solo tras autorización expresa; cancelar conserva dimensiones. Sin redistribución automática. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p074).
- **P142 (S1.2; US-025 (R4_4_INDICE_COMPLETO.md:47).)** — Ejercitar por separado reflexión física, inversión funcional, reflexión de mesh y orientación nativa: una no desencadena implícitamente las demás. Registrar valores/condiciones nativas acreditadas, no inferirlas por geometría ni efecto de mesh. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p142).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-019 — AIN-05; R9 P, Total.** Conservar Free/Fixed diferenciados y ajustes autorizados; no cambia reglas históricas de zoning. Conservar restricciones históricas zoning y alcance Road. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-019).
- **US-025 — AIN-05; R9 P, Total.** Las cuatro operaciones quedan diferenciadas; las condiciones históricas de asimetría siguen. No garantizar espejo nativo, barrera universal ni ancho automático. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-025).
- **RC-042 — AIN-05; R9 P, Total.** Consentimiento y orden de preferencia US-020 quedan explícitos, sin imponer orden entre preferidos. No imponer orden estricto entre elementos preferidos ni ajuste automático de carril. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-042).
- **RC-092 — AIN-05; R9 P, Parcial.** RAT-03: cambiar incremento de edición configurable sin alterar dimensiones hasta edición efectiva; separar redondeo de visualización; no fijar incremento ni fórmula. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-092).

