# Lanes y geometría funcional (AIN-08A)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-08A  
Parent: AIN-08  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-05, AIN-06, AIN-07A, AIN-S02, AIN-S03

## Objective / Scope
Lane funcional, posición, ancho, dirección y speed nominal exactos; no confundir ancho físico/funcional ni atribuir permisos.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P67 P105. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/08-lanes-props.md)

## User Stories
- US-047: Como autor, quiero editar parámetros de lane y categorías, para generar ficha manual exacta. **CA:** Tipo, vehículos, dirección, X, width, VerticalOffset, speed, selectores y Allow Connect cuando documentados; Mixed no inferido.
- US-068: Como autor, quiero registrar speed por lane y velocidad real por separado, para no confundir unidades. **CA:** 50 km/h→1.0 nominal; guardar unidad original y conversión exacta; no inferir límite legal de diseño.
Contribuye a US-046.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-08.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-047
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-08A.
- Historia original: Como autor, quiero editar parámetros de lane y categorías, para generar ficha manual exacta.
- CA original: Tipo, vehículos, dirección, X, width, VerticalOffset, speed, selectores y Allow Connect cuando documentados; Mixed no inferido.
- Decisiones de contraste: P85,P86,P88.
- UX candidatas según matriz: UX-29, UX-36, UX-50, UX-55.
- Disposición y criterio propuesto: Consultar propiedades de lane por contexto y procedencia; no inventar selectores.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-068
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-08A.
- Historia original: Como autor, quiero registrar speed por lane y velocidad real por separado, para no confundir unidades.
- CA original: 50 km/h→1.0 nominal; guardar unidad original y conversión exacta; no inferir límite legal de diseño.
- Decisiones de contraste: P85,P86.
- UX candidatas según matriz: UX-29, UX-36, UX-50, UX-55.
- Disposición y criterio propuesto: Diccionario con unidad original, conversión y procedencia; conservar speed nominal separado.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### RC-029
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-29, bloque 01856, UI-10; P70, P77, P105; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Compositor visual.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «componer dos componentes compatibles», entonces se representa su disposición sin alterar otros elementos.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-036
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-36, bloque 02034, UI-02; P58, P105; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Identificación explícita de usuarios de Shared Lanes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar Shared Lane», entonces se identifican explícitamente usuarios permitidos.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-050
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-50, bloque 02237, UI-04; P105, P106; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Representar entidades funcionales superpuestas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «mostrar entidades coincidentes», entonces ambas son identificables sin fusionarlas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-055
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-55, bloque 02237, UI-02; P72, P105; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Dirección principal y excepciones funcionales.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «configurar dirección principal y excepción», entonces se distinguen sin perder la excepción.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-029 — Compositor visual: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Compose compatible elements, show physical and functional disposition without altering unrelated elements

### RC-036 — Identificación explícita de usuarios de Shared Lanes: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Show documented users for shared lane; unknown compatibility stays unknown

### RC-055 — Dirección principal y excepciones funcionales: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Set principal direction and documented exception; preserve both, unknown native combinations flagged


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-047 — P**. P85–88 exigen literal, interpretación, procedencia y contexto; CA enumera campos sin ese estado. Caso propuesto: Mostrar tipo/vehículos/dirección/X/width/VerticalOffset/speed y selectores acreditados; distinguir desconocido de no aplicable; no inferir Mixed.
- **US-068 — E**. 50 km/h→1.0 nominal exacto; no límite legal. Caso propuesto: Conservar unidad original, conversión y fuente; no deducir velocidad real por valor nativo.
- **RC-029 — P**. RAT-03 compositor no implica drag/drop obligatorio; caso no separa geometrías. Caso propuesto: Componer dos elementos compatibles en modelo; disposición física y funcional distinguibles, otros intactos; S05/22A renderizan.
- **RC-036 — P**. RAT-03 caso dice usuarios permitidos pero requiere respaldo nativo. Caso propuesto: Identificar modos documentados, dejar otros como desconocidos; no inferir compatibilidad del dibujo.
- **RC-050 — E**. P105 entidades coincidentes identificables sin fusionar. Caso propuesto: Mantener IDs distintos y ancho físico único; seleccionar cada rol por separado.
- **RC-055 — D**. principal/excepción distingue función, pero soporte nativo por combinación no demostrado. Caso propuesto: Registrar dirección principal y excepción documentada sin invertir mesh ni inferir permiso.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-047 — AIN-08A; R9 P, Parcial.** En inspector lane conservar campos y selectores documentados con literal, interpretación, traducción, evidencia contextual y desconocidos diferenciados; P088 cubre ausencia de tooltip. No inferir Mixed ni campos no acreditados. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-047).
- **RC-029 — AIN-08A; R9 P, Parcial.** RAT-03: compositor admite composición compatible preservando elementos ajenos; distinguir geometrías física/funcional; no imponer drag/drop ni equiparar geometría y render. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-029).
- **RC-036 — AIN-08A; R9 P, Independiente.** RAT-03/R4.5-C: etiquetar usuarios acreditados y distinguir permitido, prohibido y desconocido; evidencia contextual por combinación, no deducir acceso de geometría. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-036).
- **RC-055 — AIN-08A; R9 D, Técnica.** Combinación de lane, sentido principal/excepción y usuarios, prefab/AI y observación de soporte nativo; distinguir permiso documentado de representación, no invertir mesh. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-055).



## Complemento RI-11 — propagación final ratificada

### Propagación RI-11 — RC-055

RI11-G2-01/A; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: Verificar permisos y circulación LHT/RHT, categorías, sentido y malla.. Propietario, dependencias y aceptación funcional sin cambios.
