# Editor Fences (AIN-07E)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-07E  
Parent: AIN-07  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S02, AIN-S05, AIN-07A

## Objective / Scope
Representar Fence solo con dimensiones y condiciones acreditadas; gate específico de evidencia nativa.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P54 P56 P104 P163. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/07-biblioteca-auxiliar.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.
Contribuye a US-062.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-03.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-069
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-69, bloque 02688, UI-10; P55, P56, P105; CV14.
- Propietario propuesto: AIN-07E; grupo AC-21; US candidatas: US-062; AT candidatos: —.
- Obligación: Diferenciar barreras integradas y Fence Networks.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar barrera integrada y Fence Network», entonces se distinguen recurso integrado y familia independiente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.


## Precisión semántica vigente — bloque C
Fuentes: P54–56, RC-069; CONTRATO_MODELO_DOMINIO.md y contratos especializados según aplicabilidad.

Obligación: Fence con editor propio; dimensiones y condiciones solo acreditadas; no trasladar semántica de otras AI.

Comprobación propuesta: Registrar propiedad desconocida sin asignar cero ni fórmula vial; impedir solo salida que requiera evidencia faltante.

No autoriza implementación. Las notas históricas de propuesta no invalidan decisiones ratificadas; la evidencia nativa sigue pendiente cuando corresponda.


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **RC-069 (E)** — P55/P56/P105: distinguir barrera integrada de Fence Network. Comprobación propuesta: Comparar componente colocado y network independiente, conservar contrato propio; no aplicar fórmula Road.
- **capacidad (D)** — P54–56: dimensiones y AI Fence dependen de evidencia. Comprobación propuesta: Campo desconocido no es cero; no extrapolar Quay/Flood Wall; bloquear únicamente salida dependiente de dato obligatorio acreditado.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P163 | Scope existente (contribución local) | [Condición P163](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p163) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-03 (US-015/031/032 → P54, P35–46)** — W/HW/PW/C, W=2HW=C+2PW y proyección vial se aplican solo a Roads donde corresponda. Los auxiliares tienen contratos propios; preservar CA histórico, AIN-03 protegido y referencias sin extender alcance. Localizadores del antecedente S1.5/S1.6: 10.
- **S16-04 (P38 → P183 y RAT-01)** — Contrato temprano de familia/AI en S01; curaduría posterior en AIN-18. S02/S05 dependen de S01; 07B/C/D/E de S02/S05. No reasignar CA, no agregar aristas ni ejecutar. Localizadores del antecedente S1.5/S1.6: 7, 10.

### Condiciones de aceptación S1.2–S1.4

- **P163 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Recorrer producción de las cinco familias (Roads, Quays, Flood Walls, Canals, Fences) con contratos, lógica y parámetros propios en cada etapa aplicable; componentes/servicios comunes no imponen reglas incompatibles ni fórmulas Road a auxiliares. Preservar datos desconocidos, gates de familia/AI y producción manual. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p163).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **Capacidad sin ID 07E — AIN-07E; R9 D, Técnica.** Donante Fence identificado, AI y clase, dimensiones y unidades de fuente, propiedades/efectos observados; sin extrapolar Road/Quay/Flood Wall, desconocido no cero. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#capacidad-sin-id-07e).



## Complemento RI-11 — propagación final ratificada

### Propagación RI-11 — Capacidad sin ID 07E

RI11-G5-01/A-R2; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: Export versionado con definición y unidad específica por propiedad Fence, geometría real y recursos/transformaciones; medición de altura, espesor, postes y extremos, contexto de terreno y colisión; contraste de los dos perfiles de shader.. Propietario, dependencias y aceptación funcional sin cambios.
