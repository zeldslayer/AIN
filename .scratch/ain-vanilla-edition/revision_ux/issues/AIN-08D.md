# Inspector contextual (AIN-08D)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-08D  
Parent: AIN-08  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-08A, AIN-S05, AIN-S02

## Objective / Scope
Inspector contextual consulta propiedades aplicables y estado de evidencia sin imponer campos desconocidos.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P68–69 P93. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/08-lanes-props.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-007
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-07, bloque 01723, UI-05; P68, P69, P109; CV06.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector contextual por entidad.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar dos tipos de entidad», entonces el inspector cambia a sus propiedades aplicables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-023
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-23, bloque 01723, UI-05; P69, P86, P88; CP12.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Indicadores de procedencia de datos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar un dato derivado y otro introducido», entonces se distingue su procedencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-049
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-49, bloque 02237, UI-04; P87, P103, P105; CV03.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Distinguir Surface Elevation de Lane Vertical Offset.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar superficie y carril», entonces se distinguen Surface Elevation y Lane Vertical Offset.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-051
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-51, bloque 02237, UI-05; P69, P89; CP12.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Distinguir ancho predeterminado y personalizado.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar ancho inicial y editado», entonces se distingue predeterminado de personalizado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-054
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-54, bloque 02237, UI-05; P68, P87; CP13.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Conversión visible km/h ↔ Speed Limit.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «introducir 50 km/h», entonces se muestra Speed Limit 1.0 según convención ratificada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-061
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-61, bloque 02567, UI-05; P87, P93; CP13.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector de propiedades nativas de superficies.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar superficie», entonces se muestran propiedades nativas acreditadas y desconocidas diferenciadas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-065
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-65, bloque 02688, UI-05; P93, P143, P144; CP05.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector dinámico según shader.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar shader», entonces el inspector refleja propiedades acreditadas del perfil seleccionado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-071
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-71, bloque 02748, UI-05; P93, P143, P164; CP05.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector especializado para Wire.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Wire», entonces se muestran únicamente propiedades acreditadas y desconocidas diferenciadas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-078
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-78, bloque 02905, UI-05; P69, P89, P144; CP12.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Visualización de valores predeterminados de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar textura sin valor explícito», entonces se muestra predeterminado solo si acreditado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-079
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-79, bloque 02905, UI-05; P93, P143, P164; CP05.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector RGB especializado para Wire.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Wire con canales RGB», entonces se muestra significado acreditado o desconocido por canal.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-049 — Distinguir Surface Elevation de Lane Vertical Offset: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Show physical surface Z and native VerticalOffset independently; editing one does not silently change other

### RC-051 — Distinguir ancho predeterminado y personalizado: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Show source default and edited value distinctly; unknown default not invented

### RC-054 — Conversión visible km/h ↔ Speed Limit: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Enter 50 km/h, display 1.0 and original unit; reverse conversion preserves value


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **RC-007 — E**. P68–69 inspector contextual cambia campos aplicables por entidad. Caso propuesto: Seleccionar lane y prop, conservar ID y mostrar estado de valor/aplicabilidad.
- **RC-023 — P**. P69/85–89 procedencia no solo introducido/derivado. Caso propuesto: Mostrar donante/raw, introducido, derivado y desconocido con referencia; no convertir falta de origen en cero.
- **RC-049 — P**. case distingue campos pero falta efecto de editar uno; P122/RAT-03. Caso propuesto: Mostrar Z de superficie y VerticalOffset nativo; editar uno no muta el otro.
- **RC-051 — P**. RAT-03 predeterminado no universal; caso carece del desconocido. Caso propuesto: Mostrar default acreditado y personalizado; default no documentado permanece desconocido.
- **RC-054 — P**. conversión visible bidireccional RAT-03; caso actual solo ida. Caso propuesto: 50 km/h→1.0 y reversa, mostrar fuente/unidad; no interpretar velocidad legal.
- **RC-061 — D**. disponibilidad de propiedad de superficie no demuestra comportamiento. Caso propuesto: Campo acreditado y desconocido diferenciados por contexto; sin validación inferida.
- **RC-065 — D**. shader cambia campos solo según perfil acreditado. Caso propuesto: Cambiar shader, conservar familia/AI y raw; desconocidos visibles sin regla inventada.
- **RC-071 — D**. propiedades Wire dependen de evidencia. Caso propuesto: Seleccionar Wire, mostrar campos y desconocidos; no atribuir comportamiento por nombre.
- **RC-078 — D**. default textura solo si evidencia, no regla universal. Caso propuesto: Comparar unset con valor explícito; no convertir unset en valor supuesto.
- **RC-079 — D**. significado RGB Wire por canal no acreditado universalmente. Caso propuesto: Mostrar significado documentado o desconocido por canal, sin inferir efectos de combinación.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P122 | RC-049 | [Condición P122](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-01 (P12/P102 → P122, 05166)** — X transversal, Y longitudinal, Z vertical; XZ sección, XY planta, YZ perfil. En referencias geométricas históricas Y0 significa Z0; conservar magnitudes, no convertir offsets nativos, raw XYZ, ejes OBJ ni código. No acreditar aceptación geométrica. Localizadores del antecedente S1.5/S1.6: 146.

### Condiciones de aceptación S1.2–S1.4

- **P122 (S1.2; RC-049 (R4_4_INDICE_COMPLETO.md:73).)** — Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **RC-023 — AIN-08D; R9 P, Parcial.** Inspector distingue valor introducido, derivado y donante con origen; preservar raw y desconocido por P89; no cerrar taxonomía ni transformar falta en cero. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-023).
- **RC-049 — AIN-08D; R9 P, Total.** Eje vigente, diferencia Surface Elevation/VerticalOffset y edición independiente explícitas. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-049).
- **RC-051 — AIN-08D; R9 P, Parcial.** RAT-03: distinguir default acreditado contextual, personalizado y desconocido; conservar raw y fuente; no asignar predeterminado universal. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-051).
- **RC-054 — AIN-08D; R9 P, Independiente.** RAT-03/R4.5-C y US-068: conversión visible bidireccional, 1.0 nominal = 50 km/h; conservar nombre/unidad; no deducir velocidad legal ni imponer precisión. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-054).
- **RC-061 — AIN-08D; R9 D, Técnica.** Propiedad de superficie, valor raw, AI/elevación, captura o fuente y efecto observado; acreditar campo separadamente del comportamiento; desconocido explícito. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-061).
- **RC-065 — AIN-08D; R9 D, Técnica.** Comparar dos perfiles de shader versionados manteniendo familia/AI y raw, registrar campos efectivamente disponibles y cambios observados; no inferir efecto de nombre. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-065).
- **RC-071 — AIN-08D; R9 D, Técnica.** Donante Wire, shader/versión, campos y valores raw, captura y observación contextual; campos no confirmados se muestran desconocidos. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-071).
- **RC-078 — AIN-08D; R9 D, Técnica.** Mapa de textura ausente frente a explícito, shader/perfil y evidencia de valor efectivo/default; no convertir unset en supuesto ni universalizar default. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-078).
- **RC-079 — AIN-08D; R9 D, Técnica.** Wire: mapa/canal R,G,B, shader y variación controlada por canal, evidencia de interpretación y efecto; no extrapolar a otro perfil ni combinación. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-079).



## RI11-G3-02 — disposición operativa ratificada

Solo para los siguientes RC; las filas históricas R9/S1.7 se conservan y su estado se actualiza por esta sección. No se certifica aceptación funcional.

- **RC-065:** Reserva levantada para planificación. Comparar perfiles y efectos en AIN-08D; mantener IDs por rol; no inferir efectos de nombre. Obligación original preservada.
- **RC-071:** Reserva levantada para planificación. Captura y contexto visual en AIN-08D; no tratar U ±1 como invariancia universal. Obligación original preservada.
- **RC-078:** Reserva D vigente. Resolver únicamente si se requiere origen explícito/default nativo; almacenar desconocido; no inferir a partir del slot. Obligación original preservada.
- **RC-079:** Reserva levantada para planificación. Variación controlada por canal y observación al aceptar AIN-08D; conservar texto histórico y realizar corrección trazable posterior. Obligación original preservada. Wire: canales RGBA de Vertex Paint (no mapa de textura), shader/perfil y rol Main/LOD; R fase, G=0, B magnitud de oscilación, A ignorado y 255 de autoría según G3-07/13. Registrar variación controlada por canal, interpretación y efecto contextual como aceptación futura; no extrapolar a otro perfil ni combinación. El texto histórico relativo a mapa/canal queda sustituido.

Precisión D aplicable cuando proceda: Separar receta de autoría y observación runtime: U ±1 es referencia Wire (V ±H/2); conservar UV nativas distintas de donante documentado (Tram Wire U ±0,01 y V ±1 observados). LOD cuadrado y máximos Main 2048×2048 / LOD 512×512 son política de autoría y advertencia, no prueba de límite del motor; no rechazar donantes nativos por esos supuestos. Conservar perfiles, mallas y materiales Main/LOD por rol; no fusionar Main_native y Main_alias por coincidencia de malla/shader. Desconocidos explícitos, sin diagnóstico bloqueante por hipótesis.

[Vigencia y evidencia](../../../../especificacion/ux/RI11_G3_02_RESOLUCION.md).


## RI11-G3-03 — complemento ratificado

RC-078: Procedencia: explícito, ausente, automático (proceso conocido), predeterminado (acreditado), desconocido. AIN conoce la procedencia de recursos que administra; origen nativo desconocido permitido. No inferir por nombre, contenido, apariencia o slot.
Reserva levantada solo para planificación; condición original y aceptación funcional preservadas.


## RI11-G1-01 — complemento ratificado (prevalece solo en los cuatro casos G1)

### RI11-G1-01/D — RC-061 — Propiedades del terreno y advertencias contextuales

Propietario: AIN-08D. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

Preservar los valores raw editables y tratarlos independientemente por elevación; representación esquemática, no simulación del terreno ni deducción automática de la apariencia. Las definiciones aportadas por el propietario se usan como contrato documental, no como medición del motor:
- Surface Level: altura de referencia para desplazamiento de vehículos y ciudadanos; el propietario aclara que en la práctica suele usarse el Vertical Offset de carril. Mantener ambos campos; no imponer una precedencia de runtime no probada.
- Flatten Terrain: aplanar terreno alrededor de la Network; área afectada determinada por Half Width.
- Follow Terrain: ubicar nodos según terreno al construir; recomendable desactivar en Elevated/Bridge para evitar que sigan ondulaciones cuando se busca rasante independiente.
- Flat Junctions: forzar plana el área alrededor de nodos; el centro de intersección ya es plano por defecto según el conocimiento aportado.
- Lower Terrain: llevar terreno a la altura de la base de la malla, principalmente en Elevated para evitar que el terreno la atraviese.
- Clip Terrain: crear un agujero debajo de la red, útil especialmente a nivel de suelo o ligeramente hundida. Efectividad ligada a Half Width, potencialmente poco fiable en redes estrechas.
El editor permite marcar Flatten Terrain, Lower Terrain y Clip Terrain simultáneamente; advertir riesgo contextual por efectos contrapuestos o solapados. Combinaciones a advertir: Flatten+Lower, Flatten+Follow, Lower+Clip, Follow+Flat Junctions y la triple Flatten+Lower+Clip. No convertir estas cinco advertencias en prohibiciones universales ni considerar probada la compatibilidad de combinaciones no mencionadas. Conservar propiedades seleccionadas sin autocorrección ni bloqueo por hipótesis; mantener desconocidos explícitos y separar disponibilidad, aplicabilidad y comportamiento observado.

**Condición original de aceptación (íntegra):** Propiedad de superficie, valor raw, AI/elevación, captura o fuente y efecto observado; acreditar campo separadamente del comportamiento; desconocido explícito.

**Evidencia funcional residual (íntegra):** Para propiedad concreta obtener captura/tooltip, build, contexto AI, level y shader, valor raw y variación de resultado; separar evidencia de disponibilidad, aplicabilidad y efecto.

No se declara realizada la prueba ni verificado el efecto del motor.

[Resolución](../../../../especificacion/ux/RI11_G1_01_RESOLUCION.md). Sin cambios en dependencias, estado de ejecución ni obligaciones ajenas.
