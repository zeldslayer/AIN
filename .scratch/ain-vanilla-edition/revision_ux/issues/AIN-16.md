# Donantes, parámetros AI y economía (AIN-16)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-16  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S02, AIN-08A

## Objective / Scope
Seleccionar donante por nivel/magnitud y consultar datos crudos, evidencia y objetivo económico con estimación justificada o faltante.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/16-donantes-economia.md)

## User Stories
- US-010: Como curador, quiero seleccionar donantes por función, AI, nivel y magnitud, para usar referencias adecuadas. **CA:** Nombre exacto, nivel, alcance, diferencia y evidencia visibles; None del dump no acredita base game.
- US-069: Como autor, quiero consultar coste construcción, mantenimiento, Noise Accumulation y Radius, para preparar ficha económica. **CA:** Raw AI por nivel/magnitud y donante, método y objetivo separados; no confundir radio con dB.
- US-070: Como autor, quiero estimar mediante donante equivalente o interpolación justificada, para evitar fórmulas arbitrarias. **CA:** Diferencias observadas y dominio explícitos; si evidencia insuficiente dejar pendiente; no sumar recargos de niveles ni inferir cero.
- US-071: Como autor, quiero distinguir valor AI bruto de UI, para no introducir valores erróneos. **CA:** Hipótesis raw/100 y raw×0.0016 no aplicadas como regla; correspondencia exacta controles editor pendiente.

## Acceptance Tests
- AT-13: Donante con None nativo y campo ausente, AI cero | Estados distintos; DLC no inferido; escala UI hipotética no aplicada.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-010
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-16.
- Historia original: Como curador, quiero seleccionar donantes por función, AI, nivel y magnitud, para usar referencias adecuadas.
- CA original: Nombre exacto, nivel, alcance, diferencia y evidencia visibles; None del dump no acredita base game.
- Decisiones de contraste: P43,P136.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Distinguir familia, AI y shader al seleccionar donante; no inferir uno del otro.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-069
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-16.
- Historia original: Como autor, quiero consultar coste construcción, mantenimiento, Noise Accumulation y Radius, para preparar ficha económica.
- CA original: Raw AI por nivel/magnitud y donante, método y objetivo separados; no confundir radio con dB.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar valores AI crudos y magnitudes económicas/ruido separadas.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-070
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-16.
- Historia original: Como autor, quiero estimar mediante donante equivalente o interpolación justificada, para evitar fórmulas arbitrarias.
- CA original: Diferencias observadas y dominio explícitos; si evidencia insuficiente dejar pendiente; no sumar recargos de niveles ni inferir cero.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar dominio y evidencia de estimación.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-071
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-16.
- Historia original: Como autor, quiero distinguir valor AI bruto de UI, para no introducir valores erróneos.
- CA original: Hipótesis raw/100 y raw×0.0016 no aplicadas como regla; correspondencia exacta controles editor pendiente.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar hipótesis de conversión sin elevarlas a regla.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-13
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Donante con None nativo y campo ausente, AI cero

- Resultado original: Estados distintos; DLC no inferido; escala UI hipotética no aplicada.

- Propietario primario: AIN-16.

- Decisiones de contraste: P68,P85–P99.

- UX relacionadas (no equivalencia total): UX-01, UX-23, UX-38, UX-41, UX-51, UX-54, UX-61, UX-62, UX-96.

- US candidatas de matriz: US-063, US-089, US-090.

- Criterio consolidado: Distinguir ausente, None, cero y desconocido; mostrar procedencia y disponibilidad contextual sin inventar conversiones.

- Estado: propuesto; sin ejecución.


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **US-010 (P)** — P43/P136: CA no distingue shader de AI/familia. Comprobación propuesta: Seleccionar donante exacto por función, AI, nivel y magnitud; shader independiente; None no acredita DLC base.
- **US-069 (E)** — P53/SPEC: coste, mantenimiento, Noise Accumulation y Radius raw separados. Comprobación propuesta: Comparar valores de dos niveles con origen y objetivo; no convertir radius en dB.
- **US-070 (E)** — P53: interpolación justificada dentro de dominio, no extrapolación arbitraria. Comprobación propuesta: Comparar donante equivalente y caso sin evidencia; este último queda pendiente, sin sumar recargos de niveles.
- **US-071 (D)** — P53: correspondencia raw/UI no verificada. Comprobación propuesta: Conservar raw/100 y raw×0.0016 como hipótesis, no aplicar ni presentar equivalencia hasta evidencia.
- **AT-13 (E)** — P68/P85–99: ausencia, None y cero distintos. Comprobación propuesta: Guardar los tres estados; mostrar origen/DLC desconocido y no aplicar escala hipotética.

## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P089: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p089).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P089 (S1.3; Scope/Acceptance Tests existentes)** — Ante propiedad insuficientemente verificada, conservar valor original del donante y su procedencia; no sustituirlo por valor arbitrario. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p089).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-010 — AIN-16; R9 P, Parcial.** P43/P136: elegir donante por función, AI, nivel y magnitud con nombre exacto y evidencia; shader/familia independientes; None no acredita juego base ni shader determina donante. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-010).
- **US-071 — AIN-16; R9 D, Técnica.** Propiedad exacta, prefab, raw, captura UI y unidades en pares de datos comparables; raw/100 y raw×0.0016 hipótesis hasta cotejo; no aplicar conversiones no probadas. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-071).



## Actualización ratificada RI11-G7-01

US-071: reserva D levantada para planificación por RI11-G7-01; obligación y aceptación funcional pendientes de implementación se conservan. Valores nativos editables, cálculo delegado al motor, sin extrapolación entre familias; pruebas cuantitativas omitidas no condicionan cierre de planificación. No afirmar unidades acústicas ni fórmula presupuestaria no verificadas.
