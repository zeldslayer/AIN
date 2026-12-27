# Diccionario nativo y flags (AIN-S02)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-S02  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S01

## Objective / Scope
Conservar literal, entidad, valores raw, aplicabilidad y procedencia; duplicados y flags ambiguos no se colapsan. Gate: cotejar PropertiesC y donantes.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P68 P85–99. Contratos UX sintetizados, pendientes de cotejo literal. Unidad transversal nueva; no altera 01/02.

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.
Contribuye a US-063, US-089.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### RC-001
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-01, bloque 01723, UI-01; P68, P85, P87; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Diccionario central de nomenclatura.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar dos propiedades equivalentes», entonces ambas remiten a la misma entrada canónica.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-025
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-25, bloque 01723, UI-09; P68, P85, P86; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Ayuda contextual y glosario.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar ayuda de una propiedad», entonces se muestra definición vinculada al glosario.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-038
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-38, bloque 02034, UI-01; P68, P85, P87; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Diccionario de parámetros nativos y derivados.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar parámetro nativo y derivado», entonces se distinguen definición, unidad y procedencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-062
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-62, bloque 02567, UI-01; P69, P93; CP12.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Identificación de superficies dependientes del Map Theme.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar superficie con dependencia Map Theme acreditada», entonces se identifica dependencia y no se presume en otras.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

### RC-096
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-96, bloque 03123, UI-01; P25, P68, P87; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Unidades métricas y unidades del juego.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar valor métrico y nativo», entonces se muestran unidades y conversión acreditada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### CP-12
Fuente: `../../../../especificacion/ux/COTEJO_CV_CP_RI_047.md` (P101: anexo histórico).

- Original: Los valores desconocidos no se sustituyen por valores inventados. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P149, P164, P92; P190.
- Propietario principal propuesto: AIN-S02; colaboradores: AIN-S04, AIN-19D, AIN-19E.
- Dependencias actuales del principal: AIN-S01.
- RC explícitos: RC-023, RC-037, RC-041, RC-051, RC-062, RC-066, RC-075, RC-078, RC-087, RC-104; US/AT candidatos por decisión: US-048, US-066, AT-09, AT-22.
- Caso verificable: Consultar propiedad sin evidencia y otra con cero explícito; distinguir desconocido y no imponer límite técnico inventado.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

### RC-096 — Unidades métricas y unidades del juego: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Show metric and native values with units and conversion source; unknown conversion not fabricated


## WF-UX-08 — R3-A, contraste semántico vigente

E suficiente documentalmente; P precisión; D evidencia nativa; casos candidatos, no ejecutados. RAT-02/03 prevalecen sobre estados históricos P. No ampliar ratificación.

- **RC-001 — P** (P68,85,87). equivalencia de dos propiedades no demuestra identidad por entidad+nombre ni uso por todos los consumidores. Caso propuesto: Consultar misma entrada en inspector, ayuda, diagnóstico y ficha; dos nombres iguales de entidades diferentes no se fusionan.
- **RC-025 — P** (P68,85–86). enlace a definición no demuestra separación literal/traducción/interpretación. Caso propuesto: Abrir ayuda de propiedad con tooltip inglés y traducción; distinguir ambos de observación; indicar falta de tooltip sin inventarlo.
- **RC-038 — P** (P85–97). distinguir unidad y procedencia no exige conservar raw, flags ni opciones ambiguas. Caso propuesto: Comparar propiedad nativa y derivada; mostrar raw y origen intactos; conservar WaitingPath duplicado como entradas no resueltas hasta evidencia; no fusionar tags de catálogo con nativos.
- **RC-062 — D** (P69,93,97). caso presupone dependencia de Map Theme que debe acreditarse. Caso propuesto: Comparar superficie acreditada y una sin evidencia; mostrar dependencia solo en la primera, sin atribuir efecto ni equivalencia a la segunda.
- **RC-096 — P** (P25,68,87; RAT-03). conversión acreditada sin caso de falta de factor ni conservación raw; resolución aprobada dentro de alcance comunicado. Caso propuesto: Visualizar valor nativo/métrico con unidad, factor y fuente donde exista; mantener raw y desconocido si falta conversión.
- **CP-12 — E** (P149,164,92,190). comparación desconocido/cero y ausencia de límite inventado cubre obligación; no valida parámetros reales. Caso propuesto: Registrar vacío/desconocido, cero explícito y no aplicable como estados distintos sin sustitución automática.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P068 | RC-001, RC-025 | [Condición P068](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p068) |
| P069 | CP-12 | [Condición P069](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p069) |
| P085 | RC-025 | [Condición P085](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p085) |
| P086 | RC-025 | [Condición P086](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p086) |
| P087 | RC-001 | [Condición P087](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p087) |
| P092 | CP-12 | [Condición P092](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p092) |
| P097 | CP-12 | [Condición P097](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p097) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P088: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p088).
- P089: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p089).
- P090: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p090).
- P091: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p091).
- P093: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p093).
- P094: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p094).
- P095: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p095).
- P096: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p096).
- P153: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p153).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-04 (P38 → P183 y RAT-01)** — Contrato temprano de familia/AI en S01; curaduría posterior en AIN-18. S02/S05 dependen de S01; 07B/C/D/E de S02/S05. No reasignar CA, no agregar aristas ni ejecutar. Localizadores del antecedente S1.5/S1.6: 7.

### Condiciones de aceptación S1.2–S1.4

- **P068 (S1.2; RC-001 (R4_4_INDICE_COMPLETO.md:7), RC-025 (R4_4_INDICE_COMPLETO.md:8).)** — Consultar la misma propiedad contextual desde inspector, diagnóstico, ayuda y ficha; las cuatro superficies consumen el diccionario central con la misma definición y procedencia, sin duplicar o contradecir registros. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p068).
- **P069 (S1.2; CP-12 (R4_4_INDICE_COMPLETO.md:12).)** — Para una propiedad, comprobar separadamente estado del valor (incluido cero explícito/desconocido), aplicabilidad y evidencia; ninguno implica otro. Inspector, vistas y diagnóstico conservan los tres significados sin convertir desconocido o no aplicable en cero, ni presencia en verificación. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p069).
- **P085 (S1.2; RC-025 (R4_4_INDICE_COMPLETO.md:8).)** — Comparar descripción inglesa mostrada con fuente nativa y conservarla literalmente, incluidas grafías; traducción/interpretación separadas. Si no existe tooltip, indicarlo sin reconstruirlo; panel manual conserva nombre nativo. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p085).
- **P086 (S1.2; RC-025 (R4_4_INDICE_COMPLETO.md:8).)** — Consultar propiedad con descripción nativa, traducción, interpretación técnica y comportamiento observado como cuatro campos distinguibles y con evidencia correspondiente; una hipótesis o descripción no se presenta como observación; ausencia no se rellena. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p086).
- **P087 (S1.2; RC-001 (R4_4_INDICE_COMPLETO.md:7).)** — Consultar propiedades homónimas de dos entidades; identificarlas por entidad y nombre nativo, conservar registros independientes, y resolver la misma entrada contextual en los consumidores. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p087).
- **P092 (S1.2; CP-12 (R4_4_INDICE_COMPLETO.md:12).)** — Registrar hipótesis no verificada como tal; consultar diagnóstico e intentar salida: la hipótesis por sí sola no la bloquea. Impedir únicamente salidas con incumplimiento acreditado de regla aplicable, sin inventar umbrales ni validar comportamiento por presencia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p092).
- **P097 (S1.2; CP-12 (R4_4_INDICE_COMPLETO.md:12).)** — Comparar propiedad disponible pero no aplicable, disponible aplicable con efecto desconocido y efecto observado contextualizado; registrar disponibilidad, aplicabilidad y comportamiento efectivo independientemente. No generalizar por AI, familia, elevación ni dependencia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p097).
- **P088 (S1.3; Scope/Acceptance Tests existentes)** — Consultar tres casos: tooltip ausente, comportamiento desconocido y ausencia de efecto observado; distinguirlos sin inferir falta de función. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p088).
- **P089 (S1.3; Scope/Acceptance Tests existentes)** — Ante propiedad insuficientemente verificada, conservar valor original del donante y su procedencia; no sustituirlo por valor arbitrario. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p089).
- **P090 (S1.3; Scope/Acceptance Tests existentes)** — Agrupar visualmente opciones sin alterar enumeración nativa, valores ni significado. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p090).
- **P091 (S1.3; Scope/Acceptance Tests existentes)** — Consultar Native Network Tags y Catalog Tags como clasificaciones independientes, sin fusionarlas. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p091).
- **P093 (S1.3; Scope/Acceptance Tests existentes)** — Consultar una propiedad desde diccionario común y ficha contextual; distinguir interpretación según AI, familia y elevación sin atribuir efectos no acreditados. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p093).
- **P094 (S1.3; Scope/Acceptance Tests existentes)** — Corregir una entrada conservando fuente original e historial de correcciones, sin sobrescribir evidencia histórica. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p094).
- **P095 (S1.3; Scope/Acceptance Tests existentes)** — Consultar registro independiente Native Flags con descripción y evidencia disponible; no inventar valores binarios. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p095).
- **P096 (S1.3; Scope/Acceptance Tests existentes)** — Conservar opciones duplicadas o ambiguas como entradas diferenciadas hasta verificar identidad interna; no fusionar por nombre. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p096).
- **P153 (S1.3; Scope/Acceptance Tests existentes)** — Consultar condiciones de producción mediante el diccionario central Native Flags; no mantener definiciones paralelas contradictorias. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p153).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **RC-001 — AIN-S02; R9 P, Total.** Consumidores y clave entidad+nombre son justamente las dos carencias; ambas condiciones incorporadas. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-001).
- **RC-025 — AIN-S02; R9 P, Total.** Literal inglés y separación de cuatro clases cubren la carencia. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-025).
- **RC-038 — AIN-S02; R9 P, Parcial.** P85–96: conservar raw del donante, literal y procedencia; consultar flags y opciones duplicadas conservando ambas hasta acreditar identidad. No inferir distintos valores internos por duplicación del nombre. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-038).
- **RC-062 — AIN-S02; R9 D, Técnica.** Donante/prefab, Map Theme identificado y superficie, configuración comparable con/sin tema, resultado observado; dependencia solo si acreditada, no equiparar disponibilidad con efecto. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-062).
- **RC-096 — AIN-S02; R9 P, Parcial.** RAT-03: mostrar valor y unidades duales con factor y fuente acreditados; sin factor, conversión desconocida y raw intacto. No confundir incremento/precisión ni imponer redondeo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-096).



## RI11-G1-01 — complemento ratificado (prevalece solo en los cuatro casos G1)

### RI11-G1-01/A — RC-062 — Map Themes y representación neutral

Propietario: AIN-S02. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

El Map Theme modifica la apariencia de las texturas de las superficies dependientes del tema (Asphalt, Pavement, Gravel, Ruining y Grass) sin modificar el asset original. Distinguir estas regiones de las texturas personalizadas: el mapa _d personalizado no se sustituye directamente por un cambio de tema. Pueden coexistir en una Network regiones dependientes y personalizadas mediante máscaras. Vista técnica de AIN con paleta neutral; no prometer reproducción visual del Map Theme ni inferir dependencia específica por disponibilidad de flags. El tiling no es ajustable nativamente desde Asset Editor; el propietario confirma que puede hacerse con scripts junto a ModTools, fuera del alcance Vanilla Edition.

**Condición original de aceptación (íntegra):** Donante/prefab, Map Theme identificado y superficie, configuración comparable con/sin tema, resultado observado; dependencia solo si acreditada, no equiparar disponibilidad con efecto.

**Evidencia funcional residual (íntegra):** Dos configuraciones comparables del mismo prefab y shader, con Map Theme identificado, mapa _r/_p, estado de dependencia y resultado observado; incluir caso sin evidencia.

No se declara realizada la prueba ni verificado el efecto del motor.

[Resolución](../../../../especificacion/ux/RI11_G1_01_RESOLUCION.md). Sin cambios en dependencias, estado de ejecución ni obligaciones ajenas.
