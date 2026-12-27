# Biblioteca de componentes y barreras (AIN-07A)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-07A  
Parent: AIN-07  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S01

## Objective / Scope
Reutilizar una barrera versionada y colocarla en lateral/centro/peatonal; no ancho universal ni física por malla.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P54 P77. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/07-biblioteca-auxiliar.md)

## User Stories
- US-059: Como autor, quiero clasificar función de barreras/muros, para no atribuir física autónoma. **CA:** Ruido parametrizado en network; muro independiente no excava; no certificar efecto de malla.
- US-060: Como autor, quiero reutilizar definiciones de componentes y sus colocaciones, para editar sin duplicar biblioteca. **CA:** Separar tipo, subtipo, definición/revisión, instancia, fuente y anfitrión.
- US-061: Como autor, quiero colocar barreras centrales, laterales o peatonales desde editor, para usar perfiles documentados. **CA:** Ancho/alto/longitud/huella/resguardo por perfil; si desconocidos, pendiente; no ancho universal.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.

## Filas históricas P101
P101.36. Aplicar condiciones exactas de ../../../../catalogo/RESOLUCION_P101.md; no son decisiones UX.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-059
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-07A.
- Historia original: Como autor, quiero clasificar función de barreras/muros, para no atribuir física autónoma.
- CA original: Ruido parametrizado en network; muro independiente no excava; no certificar efecto de malla.
- Decisiones de contraste: P31.
- UX candidatas según matriz: UX-15, UX-16, UX-28, UX-35, UX-37, UX-91.
- Disposición y criterio propuesto: Conservar función de barreras y ausencia de física autónoma; no confundir con Quays/Flood Walls.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-060
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-07A.
- Historia original: Como autor, quiero reutilizar definiciones de componentes y sus colocaciones, para editar sin duplicar biblioteca.
- CA original: Separar tipo, subtipo, definición/revisión, instancia, fuente y anfitrión.
- Decisiones de contraste: P152,P154,P155,P156.
- UX candidatas según matriz: UX-15, UX-16, UX-28, UX-35, UX-37, UX-91.
- Disposición y criterio propuesto: Separar recurso, colocación, condición y preset; identidad y versión independientes de archivo.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-061
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-07A.
- Historia original: Como autor, quiero colocar barreras centrales, laterales o peatonales desde editor, para usar perfiles documentados.
- CA original: Ancho/alto/longitud/huella/resguardo por perfil; si desconocidos, pendiente; no ancho universal.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-15, UX-16, UX-28, UX-35, UX-37, UX-91.
- Disposición y criterio propuesto: Conservar dimensiones por perfil y faltantes explícitos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### RC-015
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-15, bloque 01723, UI-10; P77, P113; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Biblioteca de componentes con miniaturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir biblioteca», entonces cada componente con miniatura disponible muestra su referencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-016
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-16, bloque 01723, UI-10; P77, P80; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Favoritos y componentes utilizados recientemente.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «marcar favorito y usar un componente», entonces se recupera en favoritos y recientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-028
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-28, bloque 01856, UI-10; P77, P113; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Paleta de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir paleta y seleccionar componente», entonces se identifica el componente antes de insertarlo.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-035
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-35, bloque 02034, UI-10; P26, P77; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Clasificación semántica de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «clasificar dos componentes distintos», entonces se distinguen función y tipo aplicable.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-037
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-37, bloque 02034, UI-10; P69, P77, P89; CP12.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Configuraciones iniciales con procedencia.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear desde configuración inicial», entonces se registra origen sin confundirlo con dato verificado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-091
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-91, bloque 03123, UI-10; P77, P113, P126, P128; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Paleta de componentes con iconos y nombres.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir paleta», entonces icono y nombre identifican el mismo componente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### P101.36
Fuente: `../../../../especificacion/ux/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.36 del anexo; conservar condición, exclusión y evidencia.

### RC-015 — Biblioteca de componentes con miniaturas: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Show correct thumbnail where available; missing image explicitly unavailable

### RC-016 — Favoritos y componentes utilizados recientemente: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Use a nonfavorite; it appears in recent but not favorites


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **US-059 (E)** — P31/P101.36: función distinta de física autónoma. Comprobación propuesta: Barrera integrada: ruido de network; muro independiente no excava ni cuantifica reducción por mesh.
- **US-060 (P)** — P77/P152–156: el CA no enumera condición y preset independientes. Comprobación propuesta: Dos instancias de una definición versionada; cambiar colocación o condición de una no cambia recurso, preset ni la otra.
- **US-061 (E)** — P53: dimensiones por perfil, sin ancho universal. Comprobación propuesta: Colocar perfiles central, lateral y peatonal; huella y resguardo por perfil, faltante explícito.
- **RC-015 (E)** — RAT-02: miniatura disponible, generación no obligatoria. Comprobación propuesta: Mostrar miniatura asociada a versión correcta o indisponible.
- **RC-016 (E)** — RAT-02: favoritos y recientes distintos; retención abierta. Comprobación propuesta: Usar componente no favorito; aparece en recientes sin alterar favoritos.
- **RC-028 (E)** — P77/P113: paleta identifica antes de insertar. Comprobación propuesta: Seleccionar definición y versión; cancelar sin crear instancia.
- **RC-035 (P)** — P26 exige función y tipo nativo, incluidos Props/Trees. Comprobación propuesta: Clasificar dos funciones y dos tipos nativos sin inferir uno del otro.
- **RC-037 (E)** — P69/P77/P89: configuración inicial no es dato verificado. Comprobación propuesta: Crear desde preset con origen, versión y estado de evidencia separados.
- **RC-091 (E)** — P77/P113: icono y nombre remiten al mismo componente. Comprobación propuesta: Seleccionar por nombre/icono; comprobar misma definición, sin imagen fabricada.
- **P101.36 (E)** — Resolución P101: No a física autónoma. Comprobación propuesta: No inferir excavación ni acústica de malla; editar parámetros de network.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P077 | RC-015, RC-037 | [Condición P077](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p077) |
| P113 | RC-091 | [Condición P113](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p113) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-02 (P30 → 03599 y P34–39)** — Flood Walls y Canals son familias independientes de Quays, no Quays terrestres. HW conserva semántica P45 donde aplique; no inferir PW ni evidencia AI. Fences sigue quinto editor por P54. Localizadores del antecedente S1.5/S1.6: 43.

### Condiciones de aceptación S1.2–S1.4

- **P077 (S1.2; RC-015 (R4_4_INDICE_COMPLETO.md:157), RC-037 (R4_4_INDICE_COMPLETO.md:161).)** — Consultar definición versionada y procedencia; crear dos instancias desde un preset y editar una colocación: definición, preset, instancia y procedencia permanecen distinguibles y la otra instancia intacta. No convertir preset en dato verificado ni inventar miniatura. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p077).
- **P113 (S1.2; RC-091 (R4_4_INDICE_COMPLETO.md:162).)** — En representaciones físicas y funcionales aplicables usar símbolos vectoriales reconocibles en vez de cajas genéricas; selección por símbolo y nombre remite a misma definición. No presentar una silueta desconocida como acreditada ni fijar paleta o biblioteca nueva. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p113).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-060 — AIN-07A; R9 P, Parcial.** P152/154/156: distinguir recurso/colocación/condición/preset, identidad y revisión, definición/instancia y anfitrión; no confundir disponibilidad de biblioteca con inclusión en paquete. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-060).
- **RC-035 — AIN-07A; R9 P, Independiente.** P26: función y tipo nativo en clasificación dual, incluidos Props/Trees; comprobar ambos ejes y no forzar taxonomía exhaustiva ni deducir tipo del símbolo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-035).

