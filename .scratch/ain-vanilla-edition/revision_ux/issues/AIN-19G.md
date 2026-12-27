# Integridad y dependencias de recursos (AIN-19G)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-19G  
Parent: AIN-19  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-19B, AIN-19C, AIN-19D, AIN-19E, AIN-19F

## Objective / Scope
Detectar recurso faltante, hash incompatible o versión obsoleta; biblioteca no es paquete; bloquear solo salida pertinente.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P154–157. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/19-recursos-visuales.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-088
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-88, bloque 03020, UI-09; P144, P157, P159; CP11.
- Propietario propuesto: AIN-19G; grupo AC-24; US candidatas: —; AT candidatos: —.
- Obligación: Diferenciar recursos obligatorios, opcionales y autogenerados.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar inventario», entonces se distinguen recursos obligatorios, opcionales y autogenerados acreditados.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### CP-11
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los archivos faltantes se detectan antes de preparar un paquete completo. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P144, P157, P159; P190.
- Propietario principal propuesto: AIN-19G; colaboradores: —.
- Dependencias actuales del principal: AIN-19B, AIN-19C, AIN-19D, AIN-19E, AIN-19F.
- RC explícitos: RC-068, RC-074, RC-088, RC-103; US/AT candidatos por decisión: US-066, US-090, US-092, US-093, US-096, AT-17, AT-22.
- Caso verificable: Retirar archivo obligatorio acreditado; detectar faltante antes de paquete completo. Ausencia _c/_i en Networks no genera diagnóstico.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **RC-088 (D)** — P144/P157/P159: obligatorio, opcional y autogenerado solo acreditados. Comprobación propuesta: Consultar inventario con estado desconocido; no asumir autogeneración o exigencia universal.
- **CP-11 (P)** — P157/159 y 05490: faltantes obligatorios antes del paquete, sin falsos diagnósticos. Comprobación propuesta: Quitar archivo obligatorio o alterar hash; detectar revisión afectada, _c/_i Networks ausentes no son error; borrador consultable.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P159 | CP-11 | [Condición P159](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p159) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P154: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p154).
- P156: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p156).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-05 (P144/P157 → 05490)** — En meshes Networks no exigir _c ni _i ni emitir diagnóstico por su ausencia. No extrapolar a Props/Buildings; conservar inventarios contextuales y reservas P164 por shader/canales y Vertex Paint. Localizadores del antecedente S1.5/S1.6: 48, 57.

### Condiciones de aceptación S1.2–S1.4

- **P159 (S1.2; CP-11 (R4_4_INDICE_COMPLETO.md:216).)** — Registrar preparación del diseño/documental, disponibilidad de recursos y verificación efectiva como dimensiones independientes; comparar diseño preparado con archivo faltante y archivo disponible sin prueba real. Conservar seis estados SPEC §4.8, revisión de evidencia y bloqueo solo de salida afectada; no promover a verificado por preparar/exportar. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p159).
- **P154 (S1.3; Scope/Acceptance Tests existentes)** — Cambiar nombre de archivo sin implicar necesariamente cambio de identidad del recurso; conservar ID y referencias según versión. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p154).
- **P156 (S1.3; Scope/Acceptance Tests existentes)** — Distinguir biblioteca reutilizable y conjunto seleccionado para producción concreta; no confundir disponibilidad en biblioteca con inclusión en paquete. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p156).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **RC-088 — AIN-19G; R9 D, Técnica.** Inventario por variante y salida/revisión, fuente que acredita obligatorio/opcional/autogenerado, presencia real y resultado; desconocido no prueba obligación ni autogeneración. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-088).
- **CP-11 — AIN-19G; R9 P, Parcial.** P157/P159/05490: comprobar integridad y disponibilidad de archivos obligatorios acreditados antes de paquete completo; distinguir borrador, ausencia y desconocido; no diagnosticar _c/_i Networks ni imponer hash como algoritmo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cp-11).



## RI11-G3-02 — disposición operativa ratificada

Solo para los siguientes RC; las filas históricas R9/S1.7 se conservan y su estado se actualiza por esta sección. No se certifica aceptación funcional.

- **RC-088:** Reserva levantada para planificación. Manifiesto y comprobación de presencia/origen/importación en AIN-19G. Obligación original preservada.

Precisión D aplicable cuando proceda: Separar receta de autoría y observación runtime: U ±1 es referencia Wire (V ±H/2); conservar UV nativas distintas de donante documentado (Tram Wire U ±0,01 y V ±1 observados). LOD cuadrado y máximos Main 2048×2048 / LOD 512×512 son política de autoría y advertencia, no prueba de límite del motor; no rechazar donantes nativos por esos supuestos. Conservar perfiles, mallas y materiales Main/LOD por rol; no fusionar Main_native y Main_alias por coincidencia de malla/shader. Desconocidos explícitos, sin diagnóstico bloqueante por hipótesis.

[Vigencia y evidencia](../../../../especificacion/ux/RI11_G3_02_RESOLUCION.md).
