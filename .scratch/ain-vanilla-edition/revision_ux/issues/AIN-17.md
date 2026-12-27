# Identidad descriptiva, regiones y colecciones (AIN-17)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-17  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S01

## Objective / Scope
Localizar assets por filtros y membresías, editar códigos/alias y título/description Workshop sin cambiar identidad ni publicación histórica.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P25 P58 P184; WF-04 autoridad. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/17-catalogo-identidad.md)

## User Stories
- US-001: Como curador, quiero consultar y filtrar el catálogo único por división, familia, región, variante, estado, DLC y colección, para localizar diseños sin replicarlos. **CA:** Un asset con dos membresías conserva un solo AS; los filtros devuelven la misma revisión.
- US-004: Como curador, quiero generar y editar código descriptivo y alias, para reconocer configuraciones sin usar nombres como clave. **CA:** Colisiones se detectan, alias conservados; no deduplicar por código.
- US-005: Como curador, quiero nombrar en inglés títulos y descripciones Workshop, para publicar contenido reconocible. **CA:** AIN y regiones ordenadas con +; W físico condicional en título, siempre en código/ficha/imágenes de roads; no renombrar publicación automáticamente.
- US-006: Como curador, quiero asociar regiones acreditadas y colecciones N:M, para reutilizar contenido compatible. **CA:** PE+US explícito, EU solo documentado; SHARED ambiguo no permitido; colección no crea otro asset.

## Acceptance Tests
- AT-12: Identidad/código y regiones | AS inmutable, alias/colisión, PE+US explícito, no publicación renombrada automáticamente.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-001
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-17.
- Historia original: Como curador, quiero consultar y filtrar el catálogo único por división, familia, región, variante, estado, DLC y colección, para localizar diseños sin replicarlos.
- CA original: Un asset con dos membresías conserva un solo AS; los filtros devuelven la misma revisión.
- Decisiones de contraste: P55,P54.
- UX candidatas según matriz: UX-02, UX-03, UX-47, UX-48, UX-89, UX-101.
- Disposición y criterio propuesto: Filtrar las cuatro divisiones y distinguir las cinco familias de editor sin duplicar AS.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-004
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-17.
- Historia original: Como curador, quiero generar y editar código descriptivo y alias, para reconocer configuraciones sin usar nombres como clave.
- CA original: Colisiones se detectan, alias conservados; no deduplicar por código.
- Decisiones de contraste: P23,P24,P58.
- UX candidatas según matriz: UX-02, UX-03, UX-47, UX-48, UX-89, UX-101.
- Disposición y criterio propuesto: Distinguir asimetría por carriles y descriptores de otros componentes; conservar gramática WF-04.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-005
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-17.
- Historia original: Como curador, quiero nombrar en inglés títulos y descripciones Workshop, para publicar contenido reconocible.
- CA original: AIN y regiones ordenadas con +; W físico condicional en título, siempre en código/ficha/imágenes de roads; no renombrar publicación automáticamente.
- Decisiones de contraste: P58,P44.
- UX candidatas según matriz: UX-02, UX-03, UX-47, UX-48, UX-89, UX-101.
- Disposición y criterio propuesto: Aplicar W físico en roads según WF-04; no inventar códigos dimensionales no viales.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-006
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-17.
- Historia original: Como curador, quiero asociar regiones acreditadas y colecciones N:M, para reutilizar contenido compatible.
- CA original: PE+US explícito, EU solo documentado; SHARED ambiguo no permitido; colección no crea otro asset.
- Decisiones de contraste: P25.
- UX candidatas según matriz: UX-02, UX-03, UX-47, UX-48, UX-89, UX-101.
- Disposición y criterio propuesto: Registrar Design Region, Signage Style, Marking Style, Driving Side y Measurement System independientemente.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-12
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Identidad/código y regiones

- Resultado original: AS inmutable, alias/colisión, PE+US explícito, no publicación renombrada automáticamente.

- Propietario primario: AIN-17.

- Decisiones de contraste: P23–P25,P58.

- UX relacionadas (no equivalencia total): UX-02, UX-03, UX-47, UX-48, UX-89, UX-101.

- US candidatas de matriz: US-001, US-004, US-005, US-006.

- Criterio consolidado: Distinguir asimetría de carriles de otros componentes; cinco perfiles independientes, AS inmutable.

- Estado: propuesto; sin ejecución.

### RC-002
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-02, bloque 01723, UI-02; P58; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Generador asistido de nombres.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear un candidato con datos completos», entonces se propone un nombre derivado sin cambiar su ID.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-003
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-03, bloque 01723, UI-02; P58, P68; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Nombres semánticos de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar dos componentes de funciones distintas», entonces los nombres distinguen sus funciones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-047
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-47, bloque 02237, UI-11; P58, P78; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Etiquetas automáticas derivadas del candidato.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «modificar dato del candidato», entonces las etiquetas derivadas reflejan el dato vigente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-048
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-48, bloque 02237, UI-02; P58, P72; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Separar nombre, dirección y posición de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar posición sin cambiar nombre», entonces nombre, dirección y posición permanecen independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-089
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-89, bloque 03123, UI-02; P25, P58; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Separar región normativa y estilo visual.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar Design Region», entonces Signage Style y Marking Style permanecen independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-101
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-101, bloque 03170, UI-02; P23, P24, P58; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Generar indicadores de distribución 1B1F, 1B2F, etc..
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar distribución 1B2F», entonces el indicador refleja carriles por sentido sin confundir otros componentes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-003 — Nombres semánticos de componentes: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Different functions have distinguishable names

### RC-047 — Etiquetas automáticas derivadas del candidato: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Change relevant field; derived tag updates, stable ID and publication unchanged

### RC-048 — Separar nombre, dirección y posición de componentes: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Move component without changing semantic name or direction unless explicitly requested

### RC-101 — Generar indicadores de distribución 1B1F, 1B2F, etc.: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): One backward and two forward circulation lanes yield 1B2F; noncirculation components do not alter count


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **US-001 (P)** — P54–55: filtros de catálogo único y cinco editores distintos. Comprobación propuesta: Filtrar cuatro divisiones y cinco familias de editor; dos membresías remiten al mismo AS/revisión.
- **US-004 (P)** — P23–24/P58: gramática WF-04, asimetría de circulación independiente. Comprobación propuesta: Editar código/alias; colisión visible sin fusionar AS; estacionamiento asimétrico no convierte Road en Asymmetric.
- **US-005 (P)** — P58/P44: W físico condicional título Road; no extrapolar auxiliar. Comprobación propuesta: Generar título/description inglés, regiones ordenadas +, W en código/ficha/imágenes Road; publicación histórica intacta.
- **US-006 (P)** — P25: CA de regiones no comprende cinco dimensiones independientes. Comprobación propuesta: Cambiar Design Region y conservar Signage Style, Marking Style, Driving Side y Measurement System; PE+US explícito, EU documentado.
- **AT-12 (P)** — P23–25/P58: caso original cubre AS pero falta independencia semántica. Comprobación propuesta: Comprobar alias y colisión, asimetría por sentido, cinco dimensiones y título sin renombrar publicación.
- **RC-002 (E)** — P58: asistente conserva gramática WF-04. Comprobación propuesta: Proponer nombre derivado de candidato completo, sin cambiar AS ni publicar.
- **RC-003 (E)** — RAT-02: funciones distinguibles, sin nueva gramática. Comprobación propuesta: Nombres de dos funciones distintos, diccionario S02 como fuente.
- **RC-047 (P)** — RAT-03: derivación expresa sin identidad/publicación mutable. Comprobación propuesta: Cambiar dato pertinente y etiqueta derivada; ID, revisión publicada y etiquetas ajenas intactas.
- **RC-048 (P)** — RAT-03/P72: posición, dirección y nombre independientes. Comprobación propuesta: Mover componente sin cambiar dirección ni nombre semántico; modificación explícita separada.
- **RC-089 (E)** — P25: región normativa y estilos separados. Comprobación propuesta: Cambiar Design Region sin mutar Signage/Marking Style.
- **RC-101 (E)** — RAT-03/P23–24: contar circulación por sentido. Comprobación propuesta: 1 backward y 2 forward producen 1B2F; acera, parking o mediana no alteran conteo.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P058 | RC-002, RC-003 | [Condición P058](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p058) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P078: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p078).
- P184: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p184).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P058 (S1.2; RC-002 (R4_4_INDICE_COMPLETO.md:176), RC-003 (R4_4_INDICE_COMPLETO.md:177).)** — Asistir nombre y título a partir del candidato conforme a la gramática vigente WF-04; comprobar un nombre conforme y una propuesta incompatible, que no puede modificar gramática, identidad AS, alias histórico ni publicación. Distinguir funciones según WF-04, no imponer gramática propia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p058).
- **P078 (S1.3; Scope/Acceptance Tests existentes)** — Consultar catálogo común de las cinco familias con filtros específicos de propiedades aplicables; no imponer parámetros Roads a auxiliares. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p078).
- **P184 (S1.3; Scope/Acceptance Tests existentes)** — Mantener catálogo común accesible para los cinco editores, conservando filtros y aplicabilidad por familia conforme a P078. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p184).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-001 — AIN-17; R9 P, Parcial.** P078/P184/P54–55: filtro específico por familia en catálogo único mantiene AS y revisión con dos membresías según CA; cuatro divisiones, cinco editores, no duplicar catálogo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-001).
- **US-004 — AIN-17; R9 P, Parcial.** P23–24/P58: gramática WF-04; Asymmetric Road solo circulación desigual, otras asimetrías con descriptores; alias/colisión no fusionan AS. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-004).
- **US-005 — AIN-17; R9 P, Parcial.** P44/P58/WF-04: título en inglés y regiones ordenadas +; W físico condicional en título Road, obligatorio código/ficha/imágenes pertinentes; evitar renombre automático de publicación o extrapolación a auxiliares. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-005).
- **US-006 — AIN-17; R9 P, Independiente.** P25: Design Region, Signage Style, Marking Style, Driving Side y Measurement System independientes; cambiar uno no implica los demás; PE+US y EU según CA, SHARED ambiguo no permitido. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-006).
- **AT-12 — AIN-17; R9 P, Parcial.** Conservar AT original AS inmutable, alias/colisión, PE+US y publicación; P23–25: contrastar circulación desigual frente a otras asimetrías y cinco dimensiones independientes sin sustituir AT. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-12).
- **RC-047 — AIN-17; R9 P, Parcial.** RAT-03: derivación explícita de etiqueta conforme WF-04 sin mutar AS ni publicación; conservar alias; no fijar algoritmo o momento de actualización. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-047).
- **RC-048 — AIN-17; R9 P, Parcial.** RAT-03/P72: mover elemento sin modificar nombre ni dirección semántica; reflexión e inversión no son movimiento; permitir edición explícita independiente. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-048).

