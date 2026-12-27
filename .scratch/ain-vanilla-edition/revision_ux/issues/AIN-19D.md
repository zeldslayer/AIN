# Shader y Texture Profiles (AIN-19D)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-19D  
Parent: AIN-19  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-19A, AIN-S02

## Objective / Scope
Shader por recurso, mapas/canales acreditados; _c/_i nunca requeridos en Networks. Gate: evidencia por shader; no editor UV.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P143–145. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/19-recursos-visuales.md)

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-063
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-63, bloque 02567, UI-09; P143, P144, P164; CP05,CP06.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Matriz de compatibilidad de texturas por nivel y modelo.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar combinación nivel/modelo/textura», entonces se muestra compatibilidad acreditada o desconocida.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-064
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-64, bloque 02688, UI-05; P136, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Selector de shader por Mesh.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Mesh y shader», entonces la asociación pertenece al Mesh y no fuerza elevación.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-067
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-67, bloque 02688, UI-04; P136, P139, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Jerarquía de Meshes con diferentes shaders.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar dos Meshes con shaders distintos», entonces se conserva jerarquía y asociación individual.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-068
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-68, bloque 02688, UI-09; P144, P157, P164; CP06,CP11.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Validación de compatibilidad de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «validar textura frente a perfil», entonces se distingue compatible, incompatible acreditado y desconocido.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-070
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-70, bloque 02748, UI-05; P136, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Separar Shader de Elevation.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar elevación», entonces el shader no cambia por inferencia automática.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-074
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-74, bloque 02748, UI-09; P144, P157; CP06,CP11.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Diferenciar texturas obligatorias y opcionales.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar texturas de perfil», entonces se distinguen obligatorias y opcionales acreditadas, sin exigir _c ni _i en Networks.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-075
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-75, bloque 02748, UI-09; P69, P144, P157; CP06,CP12.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Distinguir texturas ausentes y valores explícitos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar textura ausente con valor explícito», entonces se distinguen ambos estados sin inventar valores.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-077
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-77, bloque 02748, UI-04; P136, P139, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Composición multishader independiente del nivel.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «componer Meshes con shaders distintos», entonces la composición no depende exclusivamente del nivel.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-086
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-86, bloque 03020, UI-09; P144, P149, P164; CP06.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Validación de resolución de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar resolución de textura», entonces se muestra dimensión y solo se valida límite acreditado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### CP-05
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los shaders se registran por recurso aplicable. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P136, P143, P164; P190.
- Propietario principal propuesto: AIN-19D; colaboradores: —.
- Dependencias actuales del principal: AIN-19A, AIN-S02.
- RC explícitos: RC-063, RC-064, RC-065, RC-067, RC-070, RC-071, RC-077, RC-079; US/AT candidatos por decisión: US-010, US-048, US-066, AT-09.
- Caso verificable: Asignar perfiles shader distintos a recursos de una variante; conservar asociación por recurso sin inferir AI o elevación.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### CP-06
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los mapas de textura identifican su tipo y procedencia. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P144, P157, P164; P190.
- Propietario principal propuesto: AIN-19D; colaboradores: —.
- Dependencias actuales del principal: AIN-19A, AIN-S02.
- RC explícitos: RC-063, RC-068, RC-074, RC-075, RC-086; US/AT candidatos por decisión: US-048, US-066, US-096, AT-09, AT-17.
- Caso verificable: Consultar mapas con tipo y procedencia; distinguir ausencia y valor explícito. No exigir _c ni _i para meshes Networks; compatibilidad solo acreditada.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **RC-063 (D)** — P143–144/P164: compatibilidad por combinación depende de prueba. Comprobación propuesta: Mostrar nivel/modelo/textura acreditados o desconocidos; ninguna inferencia automática.
- **RC-064 (E)** — P136/P143: shader por Mesh, no por elevación. Comprobación propuesta: Asignar shader al Mesh conservando AI y elevación.
- **RC-067 (E)** — P136/P139/P143: jerarquía y asociación por recurso. Comprobación propuesta: Dos Meshes de variante con shaders distintos permanecen independientes.
- **RC-068 (D)** — P144/P157/P164: validación solo acreditada. Comprobación propuesta: Distinguir compatible, incompatible acreditado y desconocido; no diagnosticar por hipótesis.
- **RC-070 (E)** — P136/P143: shader y elevación independientes. Comprobación propuesta: Cambiar elevación de variante sin alterar shader por inferencia.
- **RC-074 (D)** — P144/P157 y 05490: reglas condicionales; _c/_i no exigibles Networks. Comprobación propuesta: Diferenciar obligatorio, opcional y desconocido; ausentes _c/_i Networks sin diagnóstico; no extrapolar a Props/Buildings.
- **RC-075 (D)** — P69/P144/P157: ausencia no es valor explícito ni default probado. Comprobación propuesta: Comparar mapa ausente y valor explícito; conservar ambos estados, default solo acreditado.
- **RC-077 (E)** — P136/P139/P143: composición multishader por recursos. Comprobación propuesta: Combinar dos Meshes de una variante sin imponer un shader único por elevación.
- **RC-086 (D)** — P144/P149/P164: resolución medida no acredita límite técnico. Comprobación propuesta: Mostrar dimensiones; aplicar máximo solo si acreditado para perfil.
- **CP-05 (E)** — P136/P143/P164: shader versionado por recurso. Comprobación propuesta: Dos perfiles en misma variante; cambio de uno no altera otro ni AI.
- **CP-06 (P)** — P144/157 y 05490: tipo/procedencia, canales y estados; no exigir _c/_i Networks. Comprobación propuesta: Inventario con tipo, versión, origen, canales acreditados y ausencia/valor; no aplicar editor UV ni extrapolación.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P143 | CP-05, RC-064 | [Condición P143](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p143) |
| P148 | CP-06 | [Condición P148](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p148) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P136: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p136).


## RI-11/S1.4 — delimitación técnica

Complementa únicamente el Scope/criterios propios existentes. Evidencia pendiente; no modifica gates, dependencias, propietarios ni autorización.

- P147: [condición y evidencia](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p147).
- P164: [condición y evidencia](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p164).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-05 (P144/P157 → 05490)** — En meshes Networks no exigir _c ni _i ni emitir diagnóstico por su ausencia. No extrapolar a Props/Buildings; conservar inventarios contextuales y reservas P164 por shader/canales y Vertex Paint. Localizadores del antecedente S1.5/S1.6: 10, 86, 139, 152, 157.

### Condiciones de aceptación S1.2–S1.4

- **P143 (S1.2; CP-05 (R4_4_INDICE_COMPLETO.md:202), RC-064 (R4_4_INDICE_COMPLETO.md:194).)** — Asociar Shader Profiles versionados a recursos; consultar dos perfiles/revisiones distintas, conservar referencia a versión concreta y separar propiedades verificadas de pendientes. Cambiar un perfil no modifica otro ni AI/familia/elevación automáticamente. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p143).
- **P148 (S1.2; CP-06 (R4_4_INDICE_COMPLETO.md:203).)** — Registrar y consultar Main Mesh, LOD Mesh y sus texturas relacionadas con identidad y versión individuales; modificar relación de uno sin fusionar IDs ni atribuir a otro. Registrar origen y disponibilidad, mapas/canales sólo acreditados; ausencia _c/_i en Networks no es diagnóstico. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p148).
- **P136 (S1.3; Scope/Acceptance Tests existentes)** — Registrar Family, AI y Shader independientemente; no deducir automáticamente una propiedad de otra. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p136).
- **P147 (S1.4; Scope proveedor.)** — Asociar perfil al shader aplicable; separar comportamiento acreditado de desconocido. No extrapolar canales o valores entre shaders. **Evidencia pendiente / fallo:** Donante o ensayo contextual identificado, shader, Main/LOD cuando aplique, valores observados y resultado; sin evidencia mantener desconocido y no certificar perfil técnico. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p147).
- **P164 (S1.4; Scope existente)** — Registrar reglas por shader/canal/Vertex Paint solo con evidencia contextual; conservar desconocidos y diferir reglas no acreditadas. Corrección 05490: no exigir _c/_i ni diagnosticar su ausencia en meshes Networks; no extrapolar a Props/Buildings. **Evidencia pendiente / fallo:** Matriz contextual con fuente, aplicabilidad, resultado y desconocidos; verificar que reglas no acreditadas no se convierten en validaciones bloqueantes. Evidencia compartible con P147 sin fusionar obligaciones. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_4_RESERVAS_TECNICAS.md#p164).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **RC-063 — AIN-19D; R9 D, Técnica.** Combinación nivel/modelo/textura, shader/perfil concreto y evidencia reproducible de compatibilidad; identificar casos sin evidencia y no extrapolar. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-063).
- **RC-068 — AIN-19D; R9 D, Técnica.** Regla de validación por shader/canal y recurso, fuente y prueba contextual positiva/negativa; distinguir compatible, incompatible acreditado y desconocido, no bloquear hipótesis. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-068).
- **RC-074 — AIN-19D; R9 D, Técnica.** Tipo Networks frente a Props/Buildings, shader y mapa/canal con obligación acreditada; ausencia _c/_i Networks sin diagnóstico; no inferir obligatoriedad en otros tipos. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-074).
- **RC-075 — AIN-19D; R9 D, Técnica.** Mapa ausente, valor explícito y supuesto default por shader, raw y efecto observado; mantener estados distintos y default únicamente acreditado. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-075).
- **RC-086 — AIN-19D; R9 D, Técnica.** Textura identificada, resolución medida y shader/perfil; fuente o ensayo de límite aplicable antes de aplicar máximo; medir no demuestra umbral. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-086).
- **CP-06 — AIN-19D; R9 P, Parcial.** P144/P157/05490: mapas por tipo y procedencia, estado y canales por shader acreditado; _c/_i ausentes en Networks sin diagnóstico, no extrapolar Props/Buildings ni exigir editor UV. Inventario técnico pendiente de evidencia. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cp-06).



## RI11-G3-02 — disposición operativa ratificada

Solo para los siguientes RC; las filas históricas R9/S1.7 se conservan y su estado se actualiza por esta sección. No se certifica aceptación funcional.

- **RC-063:** Reserva levantada para planificación. Pruebas de compatibilidad contextual por nivel/recurso en AIN-19D; no generalizar inventario a importación. Obligación original preservada.
- **RC-068:** Reserva D vigente. Precisar ámbito autoría vs runtime y tratar desconocidos como advertencias, no bloquear. Una única ratificación conjunta de precisiones. Obligación original preservada.
- **RC-074:** Reserva levantada para planificación. Verificar que AIN-19D no diagnostica ausencia; no extrapolar Props/Buildings. Obligación original preservada.
- **RC-075:** Reserva D vigente. Preservar tres estados; demostrar origen/efecto solo donde sea necesario, no rellenar con defaults. Obligación original preservada.
- **RC-086:** Reserva D vigente. Confirmar que máximos y LOD cuadrado son política de autoría/advertencia y no restricciones universales; pruebas límite en AIN-19D si fueran necesarias. Obligación original preservada.

Precisión D aplicable cuando proceda: Separar receta de autoría y observación runtime: U ±1 es referencia Wire (V ±H/2); conservar UV nativas distintas de donante documentado (Tram Wire U ±0,01 y V ±1 observados). LOD cuadrado y máximos Main 2048×2048 / LOD 512×512 son política de autoría y advertencia, no prueba de límite del motor; no rechazar donantes nativos por esos supuestos. Conservar perfiles, mallas y materiales Main/LOD por rol; no fusionar Main_native y Main_alias por coincidencia de malla/shader. Desconocidos explícitos, sin diagnóstico bloqueante por hipótesis.

[Vigencia y evidencia](../../../../especificacion/ux/RI11_G3_02_RESOLUCION.md).


## RI11-G3-03 — complemento ratificado

RC-075: Preservar ausencia de mapas opcionales; no generar sustitutos automáticamente. _d sin sustituto, advertencia si falta excepto Wire; _a blanco, _n RGB 128/128/255, _s/_p/_r negro como referencias de autoría/visualización, no defaults nativos; _c no utilizado. Conservar recursos explícitos y desconocidos sin inferencia.
Reserva levantada solo para planificación; condición original y aceptación funcional preservadas.

RC-068: Matriz literal G3-17 (orden _d,_a,_n,_s,_p,_r,_c): Basic S S P N S S N; Bridge, Rail y Fence S S S S S S N; Wire N N N N N N N. S compatible, P parcial, N no utilizado. Advertencias contextuales, no bloqueos por desconocidos; Main/LOD independientes; donantes nativos no rechazados por divergencia de receta. Pruebas positivas y negativas preservadas.
Reserva levantada solo para planificación; condición original y aceptación funcional preservadas.

RC-086: Main máximo 2048×2048; LOD 512×512; potencia de dos; Main rectangular permitido, LOD rectangular advertencia y cuadrado recomendado. Orientativas Main 512/1024/2048, LOD 64/128/256. Excesos generan advertencias, no bloqueos por supuestos límites del motor. Conservar dimensiones originales de donantes nativos.
Reserva levantada solo para planificación; condición original y aceptación funcional preservadas.
