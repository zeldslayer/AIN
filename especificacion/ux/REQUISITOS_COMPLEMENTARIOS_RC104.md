# Requisitos complementarios RC-001–104 y aceptación individual

Propuesta documental: un identificador estable por obligación UX, no una nueva US ni ticket. AC conserva agrupación por propietario. Referencias US/AT heredadas son candidatas, no equivalencia certificada. Los detalles de casos son propuestas analíticas; no amplían ratificación. Para D, usar evidencia nativa versionada; sin ella registrar desconocido, no bloquear por hipótesis. Para P, ratificar detalles materiales antes de ejecutar.

## RC-001 — Diccionario central de nomenclatura
- Origen: UX-01, bloque 01723, UI-01; P68, P85, P87; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Diccionario central de nomenclatura.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar dos propiedades equivalentes», entonces ambas remiten a la misma entrada canónica.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-002 — Generador asistido de nombres
- Origen: UX-02, bloque 01723, UI-02; P58; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Generador asistido de nombres.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear un candidato con datos completos», entonces se propone un nombre derivado sin cambiar su ID.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-003 — Nombres semánticos de componentes
- Origen: UX-03, bloque 01723, UI-02; P58, P68; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Nombres semánticos de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar dos componentes de funciones distintas», entonces los nombres distinguen sus funciones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-004 — Espacio de trabajo con paneles redimensionables
- Origen: UX-04, bloque 01723, UI-03; P65, P66; -.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Espacio de trabajo con paneles redimensionables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «redimensionar un panel», entonces los demás siguen accesibles sin alterar el candidato.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-005 — Capas gráficas independientes
- Origen: UX-05, bloque 01723, UI-04; P70, P106; CV07.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Capas gráficas independientes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «alternar una capa», entonces las otras conservan su visibilidad y datos.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-006 — Vértices, cotas y coordenadas consultables
- Origen: UX-06, bloque 01723, UI-04; P103, P107, P108, P137; CV01,CV03.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Vértices, cotas y coordenadas consultables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar un vértice y una cota», entonces se muestran coordenadas X/Y/Z y dimensión correspondiente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-007 — Inspector contextual por entidad
- Origen: UX-07, bloque 01723, UI-05; P68, P69, P109; CV06.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector contextual por entidad.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar dos tipos de entidad», entonces el inspector cambia a sus propiedades aplicables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-008 — Zoom, desplazamiento y ajuste a selección
- Origen: UX-08, bloque 01723, UI-04; P71, P110; CV02.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Zoom, desplazamiento y ajuste a selección.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «hacer zoom y ajustar a selección», entonces la selección queda visible sin modificar geometría.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-009 — Escala vertical configurable
- Origen: UX-09, bloque 01723, UI-04; P71, P111; CV09.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Escala vertical configurable.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar escala vertical», entonces la representación cambia y las cotas reales permanecen.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-010 — Duplicación, reflexión y edición múltiple
- Origen: UX-10, bloque 01723, UI-06; P72, P73, P142; CP03.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Duplicación, reflexión y edición múltiple.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar varios componentes y duplicar o reflejar», entonces se conservan originales y se distingue inversión funcional.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-011 — Deshacer y rehacer
- Origen: UX-11, bloque 01723, UI-06; P73; -.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Deshacer y rehacer.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar un valor, deshacer y rehacer», entonces se recuperan exactamente los estados anterior y posterior.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-012 — Modos Free Width y Fixed Width
- Origen: UX-12, bloque 01723, UI-07; P74; CV01.
- Propietario propuesto: AIN-05; grupo AC-07; US candidatas: US-019, US-020, US-024, US-025; AT candidatos: —.
- Obligación: Modos Free Width y Fixed Width.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar ancho en ambos modos», entonces Free Width permite cambio total y Fixed Width conserva el ancho fijado o rechaza operación incompatible.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-013 — Comparación visual entre elevaciones
- Origen: UX-13, bloque 01723, UI-08; P75, P115; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Comparación visual entre elevaciones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar dos elevaciones», entonces se muestran diferencias sin sobrescribir excepciones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-014 — Diagnósticos navegables
- Origen: UX-14, bloque 01723, UI-09; P76, P114; CV10.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Diagnósticos navegables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «activar un diagnóstico asociado a entidad», entonces se localiza la entidad y su motivo.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-015 — Biblioteca de componentes con miniaturas
- Origen: UX-15, bloque 01723, UI-10; P77, P113; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Biblioteca de componentes con miniaturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir biblioteca», entonces cada componente con miniatura disponible muestra su referencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-016 — Favoritos y componentes utilizados recientemente
- Origen: UX-16, bloque 01723, UI-10; P77, P80; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Favoritos y componentes utilizados recientemente.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «marcar favorito y usar un componente», entonces se recupera en favoritos y recientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-017 — Búsqueda y filtros de propiedades
- Origen: UX-17, bloque 01723, UI-11; P78; -.
- Propietario propuesto: AIN-18; grupo AC-11; US candidatas: US-002, US-009, US-012, US-013; AT candidatos: —.
- Obligación: Búsqueda y filtros de propiedades.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «buscar una propiedad y aplicar filtro», entonces solo aparecen coincidencias aplicables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-018 — Comparación visual entre revisiones
- Origen: UX-18, bloque 01723, UI-12; P119, P135; CV13.
- Propietario propuesto: AIN-26A; grupo AC-12; US candidatas: US-097, US-082; AT candidatos: —.
- Obligación: Comparación visual entre revisiones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar dos revisiones», entonces se distinguen cambios sin modificar ninguna.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-019 — Atajos de teclado y menús contextuales
- Origen: UX-19, bloque 01723, UI-13; P80; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Atajos de teclado y menús contextuales.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «invocar acción mediante menú y atajo documentado», entonces ambos ejecutan la misma acción permitida.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-020 — Temas claro y oscuro
- Origen: UX-20, bloque 01723, UI-13; P80, P112; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Temas claro y oscuro.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «alternar tema claro y oscuro», entonces se conserva contenido y legibilidad.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-021 — Persistencia de preferencias de interfaz
- Origen: UX-21, bloque 01723, UI-13; P80; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Persistencia de preferencias de interfaz.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar preferencia y reabrir interfaz», entonces se recupera el valor guardado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-022 — Copia directa de parámetros al Asset Editor
- Origen: UX-22, bloque 01723, UI-14; P81, P158; CP13.
- Propietario propuesto: AIN-21B; grupo AC-14; US candidatas: US-067; AT candidatos: —.
- Obligación: Copia directa de parámetros al Asset Editor.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «copiar un parámetro aplicable», entonces se obtiene valor y unidad para transferencia manual.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-023 — Indicadores de procedencia de datos
- Origen: UX-23, bloque 01723, UI-05; P69, P86, P88; CP12.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Indicadores de procedencia de datos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar un dato derivado y otro introducido», entonces se distingue su procedencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-024 — Accesibilidad y escalado DPI
- Origen: UX-24, bloque 01723, UI-03; P66, P114; CV10.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Accesibilidad y escalado DPI.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar escala DPI», entonces controles y textos siguen utilizables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-025 — Ayuda contextual y glosario
- Origen: UX-25, bloque 01723, UI-09; P68, P85, P86; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Ayuda contextual y glosario.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar ayuda de una propiedad», entonces se muestra definición vinculada al glosario.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-026 — Indicador de cambios sin confirmar
- Origen: UX-26, bloque 01723, UI-12; P73, P79; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Indicador de cambios sin confirmar.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar sin confirmar y luego confirmar», entonces el indicador distingue ambos estados.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-027 — Recuperación de borradores ante cierre inesperado
- Origen: UX-27, bloque 01723, UI-12; P79; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Recuperación de borradores ante cierre inesperado.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «reabrir tras cierre inesperado con borrador disponible», entonces se ofrece recuperación sin sustituir silenciosamente revisión confirmada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-028 — Paleta de componentes
- Origen: UX-28, bloque 01856, UI-10; P77, P113; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Paleta de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir paleta y seleccionar componente», entonces se identifica el componente antes de insertarlo.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-029 — Compositor visual
- Origen: UX-29, bloque 01856, UI-10; P70, P77, P105; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Compositor visual.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «componer dos componentes compatibles», entonces se representa su disposición sin alterar otros elementos.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-030 — Presets de Markings
- Origen: UX-30, bloque 01856, UI-15; P28, P77, P146; CP16.
- Propietario propuesto: AIN-19F; grupo AC-16; US candidatas: US-065, US-066; AT candidatos: —.
- Obligación: Presets de Markings.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «aplicar preset de Markings», entonces se conservan sus parámetros y procedencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-031 — Presets de Props
- Origen: UX-31, bloque 01856, UI-15; P77, P152; -.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Presets de Props.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «aplicar preset de Props», entonces se distinguen recurso y colocación.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-032 — Configuración global y excepciones
- Origen: UX-32, bloque 01856, UI-08; P75, P93; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Configuración global y excepciones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar configuración global con excepción local», entonces la excepción se conserva.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-033 — Thumbnails derivados del modelo
- Origen: UX-33, bloque 01856, UI-16; P116, P117, P119; CV11,CV13.
- Propietario propuesto: AIN-23; grupo AC-18; US candidatas: US-075, US-077; AT candidatos: —.
- Obligación: Thumbnails derivados del modelo.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «solicitar thumbnail de revisión», entonces la representación corresponde al modelo de esa revisión.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-034 — Panel de transferencia al Asset Editor
- Origen: UX-34, bloque 01856, UI-14; P81, P158; CP13.
- Propietario propuesto: AIN-21B; grupo AC-14; US candidatas: US-067; AT candidatos: —.
- Obligación: Panel de transferencia al Asset Editor.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir transferencia manual», entonces se muestran parámetros y recursos aplicables sin generar CRP.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-035 — Clasificación semántica de componentes
- Origen: UX-35, bloque 02034, UI-10; P26, P77; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Clasificación semántica de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «clasificar dos componentes distintos», entonces se distinguen función y tipo aplicable.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-036 — Identificación explícita de usuarios de Shared Lanes
- Origen: UX-36, bloque 02034, UI-02; P58, P105; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Identificación explícita de usuarios de Shared Lanes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar Shared Lane», entonces se identifican explícitamente usuarios permitidos.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-037 — Configuraciones iniciales con procedencia
- Origen: UX-37, bloque 02034, UI-10; P69, P77, P89; CP12.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Configuraciones iniciales con procedencia.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear desde configuración inicial», entonces se registra origen sin confundirlo con dato verificado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-038 — Diccionario de parámetros nativos y derivados
- Origen: UX-38, bloque 02034, UI-01; P68, P85, P87; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Diccionario de parámetros nativos y derivados.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar parámetro nativo y derivado», entonces se distinguen definición, unidad y procedencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-039 — Anclajes relativos y absolutos para Markings
- Origen: UX-39, bloque 02034, UI-15; P28, P103, P146; CP02.
- Propietario propuesto: AIN-19F; grupo AC-16; US candidatas: US-065, US-066; AT candidatos: —.
- Obligación: Anclajes relativos y absolutos para Markings.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar geometría con anclajes relativos y absolutos», entonces cada anclaje conserva su semántica.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-040 — Coordenadas locales y globales de Props
- Origen: UX-40, bloque 02034, UI-15; P103, P122, P152; CP02.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Coordenadas locales y globales de Props.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar posición de Prop», entonces se distinguen coordenadas locales y globales.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-041 — Indicadores Vanilla/DLC/Mod/No verificado
- Origen: UX-41, bloque 02034, UI-09; P69, P92, P97; CP12.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Indicadores Vanilla/DLC/Mod/No verificado.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar recursos con estados distintos», entonces se muestran Vanilla/DLC/Mod/No verificado según evidencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-042 — Distribución controlada del espacio disponible
- Origen: UX-42, bloque 02034, UI-07; P74; CV01.
- Propietario propuesto: AIN-05; grupo AC-07; US candidatas: US-019, US-020, US-024, US-025; AT candidatos: —.
- Obligación: Distribución controlada del espacio disponible.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «redistribuir espacio disponible», entonces se respetan restricciones o se informa incompatibilidad.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-043 — Selección de elevaciones aplicables
- Origen: UX-43, bloque 02034, UI-08; P75, P97; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Selección de elevaciones aplicables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar elevaciones aplicables», entonces no se crean configuraciones en niveles no aplicables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-044 — Exportación de configuraciones reutilizables
- Origen: UX-44, bloque 02034, UI-14; P135, P156; CP10.
- Propietario propuesto: AIN-27; grupo AC-19; US candidatas: US-085; AT candidatos: —.
- Obligación: Exportación de configuraciones reutilizables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «exportar configuración reutilizable», entonces se conserva identidad y versión de origen.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-045 — Reordenamiento visual con validación previa
- Origen: UX-45, bloque 02034, UI-06; P73, P74, P76; -.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Reordenamiento visual con validación previa.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «intentar reordenamiento incompatible», entonces se informa antes de confirmar y no se altera estado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-046 — Previsualización de consecuencias antes de aplicar cambios
- Origen: UX-46, bloque 02034, UI-09; P74, P76; CV10.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Previsualización de consecuencias antes de aplicar cambios.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «previsualizar cambio», entonces se muestran consecuencias antes de confirmación.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-047 — Etiquetas automáticas derivadas del candidato
- Origen: UX-47, bloque 02237, UI-11; P58, P78; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Etiquetas automáticas derivadas del candidato.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «modificar dato del candidato», entonces las etiquetas derivadas reflejan el dato vigente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-048 — Separar nombre, dirección y posición de componentes
- Origen: UX-48, bloque 02237, UI-02; P58, P72; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Separar nombre, dirección y posición de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar posición sin cambiar nombre», entonces nombre, dirección y posición permanecen independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-049 — Distinguir Surface Elevation de Lane Vertical Offset
- Origen: UX-49, bloque 02237, UI-04; P87, P103, P105; CV03.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Distinguir Surface Elevation de Lane Vertical Offset.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar superficie y carril», entonces se distinguen Surface Elevation y Lane Vertical Offset.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-050 — Representar entidades funcionales superpuestas
- Origen: UX-50, bloque 02237, UI-04; P105, P106; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Representar entidades funcionales superpuestas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «mostrar entidades coincidentes», entonces ambas son identificables sin fusionarlas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-051 — Distinguir ancho predeterminado y personalizado
- Origen: UX-51, bloque 02237, UI-05; P69, P89; CP12.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Distinguir ancho predeterminado y personalizado.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar ancho inicial y editado», entonces se distingue predeterminado de personalizado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-052 — Identidad independiente de anclajes coincidentes
- Origen: UX-52, bloque 02237, UI-15; P103, P152, P154; CP02.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Identidad independiente de anclajes coincidentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear dos anclajes coincidentes», entonces mantienen identidades independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-053 — Inspector especializado por categoría de Prop
- Origen: UX-53, bloque 02237, UI-15; P87, P152; -.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Inspector especializado por categoría de Prop.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Props de categorías distintas», entonces se muestran propiedades aplicables a cada categoría.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-054 — Conversión visible km/h ↔ Speed Limit
- Origen: UX-54, bloque 02237, UI-05; P68, P87; CP13.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Conversión visible km/h ↔ Speed Limit.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «introducir 50 km/h», entonces se muestra Speed Limit 1.0 según convención ratificada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-055 — Dirección principal y excepciones funcionales
- Origen: UX-55, bloque 02237, UI-02; P72, P105; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Dirección principal y excepciones funcionales.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «configurar dirección principal y excepción», entonces se distinguen sin perder la excepción.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-056 — Comparación de dimensiones entre elevaciones
- Origen: UX-56, bloque 02237, UI-08; P75, P115; CV01.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Comparación de dimensiones entre elevaciones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar cotas de dos elevaciones», entonces se muestran diferencias con unidades comunes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-057 — Configuraciones serializadas y versionadas
- Origen: UX-57, bloque 02237, UI-14; P135, P155; CP10.
- Propietario propuesto: AIN-27; grupo AC-19; US candidatas: US-085; AT candidatos: —.
- Obligación: Configuraciones serializadas y versionadas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «serializar y recuperar configuración», entonces se conserva versión y valores.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-058 — Diferenciar recursos nativos y dependientes de mods
- Origen: UX-58, bloque 02237, UI-09; P92, P97, P164; CP16.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Diferenciar recursos nativos y dependientes de mods.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar recurso nativo y dependiente de mod», entonces se distingue dependencia acreditada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-059 — Separar geometría, apariencia y máscaras
- Origen: UX-59, bloque 02567, UI-04; P100, P105, P106; CV04,CV05.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Separar geometría, apariencia y máscaras.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «alternar geometría, apariencia y máscaras», entonces cada representación puede consultarse por separado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-060 — Visualización independiente de máscaras
- Origen: UX-60, bloque 02567, UI-04; P106, P144; CV07.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Visualización independiente de máscaras.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «activar una máscara disponible», entonces se muestra sin alterar geometría ni textura original.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-061 — Inspector de propiedades nativas de superficies
- Origen: UX-61, bloque 02567, UI-05; P87, P93; CP13.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector de propiedades nativas de superficies.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar superficie», entonces se muestran propiedades nativas acreditadas y desconocidas diferenciadas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-062 — Identificación de superficies dependientes del Map Theme
- Origen: UX-62, bloque 02567, UI-01; P69, P93; CP12.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Identificación de superficies dependientes del Map Theme.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar superficie con dependencia Map Theme acreditada», entonces se identifica dependencia y no se presume en otras.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-063 — Matriz de compatibilidad de texturas por nivel y modelo
- Origen: UX-63, bloque 02567, UI-09; P143, P144, P164; CP05,CP06.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Matriz de compatibilidad de texturas por nivel y modelo.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar combinación nivel/modelo/textura», entonces se muestra compatibilidad acreditada o desconocida.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-064 — Selector de shader por Mesh
- Origen: UX-64, bloque 02688, UI-05; P136, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Selector de shader por Mesh.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Mesh y shader», entonces la asociación pertenece al Mesh y no fuerza elevación.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-065 — Inspector dinámico según shader
- Origen: UX-65, bloque 02688, UI-05; P93, P143, P144; CP05.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector dinámico según shader.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar shader», entonces el inspector refleja propiedades acreditadas del perfil seleccionado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-066 — Exclusión mutua de efectos de superficie
- Origen: UX-66, bloque 02688, UI-09; P92, P164; CP12.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Exclusión mutua de efectos de superficie.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar efectos con exclusión acreditada», entonces se informa incompatibilidad sin inventar exclusiones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-067 — Jerarquía de Meshes con diferentes shaders
- Origen: UX-67, bloque 02688, UI-04; P136, P139, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Jerarquía de Meshes con diferentes shaders.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar dos Meshes con shaders distintos», entonces se conserva jerarquía y asociación individual.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-068 — Validación de compatibilidad de texturas
- Origen: UX-68, bloque 02688, UI-09; P144, P157, P164; CP06,CP11.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Validación de compatibilidad de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «validar textura frente a perfil», entonces se distingue compatible, incompatible acreditado y desconocido.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-069 — Diferenciar barreras integradas y Fence Networks
- Origen: UX-69, bloque 02688, UI-10; P55, P56, P105; CV14.
- Propietario propuesto: AIN-07E; grupo AC-21; US candidatas: US-062; AT candidatos: —.
- Obligación: Diferenciar barreras integradas y Fence Networks.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar barrera integrada y Fence Network», entonces se distinguen recurso integrado y familia independiente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-070 — Separar Shader de Elevation
- Origen: UX-70, bloque 02748, UI-05; P136, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Separar Shader de Elevation.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar elevación», entonces el shader no cambia por inferencia automática.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-071 — Inspector especializado para Wire
- Origen: UX-71, bloque 02748, UI-05; P93, P143, P164; CP05.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector especializado para Wire.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Wire», entonces se muestran únicamente propiedades acreditadas y desconocidas diferenciadas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-072 — Especificación de Vertex Paint
- Origen: UX-72, bloque 02748, UI-14; P147, P164; CP07.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Especificación de Vertex Paint.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar Vertex Paint de Mesh», entonces se identifica perfil y canales acreditados.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-073 — Interpretación contextual de Alpha
- Origen: UX-73, bloque 02748, UI-04; P106, P144, P164; CV07.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Interpretación contextual de Alpha.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar Alpha en dos contextos», entonces se distingue interpretación acreditada o desconocida.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-074 — Diferenciar texturas obligatorias y opcionales
- Origen: UX-74, bloque 02748, UI-09; P144, P157; CP06,CP11.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Diferenciar texturas obligatorias y opcionales.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar texturas de perfil», entonces se distinguen obligatorias y opcionales acreditadas, sin exigir _c ni _i en Networks.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-075 — Distinguir texturas ausentes y valores explícitos
- Origen: UX-75, bloque 02748, UI-09; P69, P144, P157; CP06,CP12.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Distinguir texturas ausentes y valores explícitos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar textura ausente con valor explícito», entonces se distinguen ambos estados sin inventar valores.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-076 — Advertencias de superficies coincidentes
- Origen: UX-76, bloque 02748, UI-09; P92, P105, P164; CV10.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Advertencias de superficies coincidentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar superficies coincidentes», entonces se advierte coincidencia según regla acreditada sin corregir automáticamente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-077 — Composición multishader independiente del nivel
- Origen: UX-77, bloque 02748, UI-04; P136, P139, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Composición multishader independiente del nivel.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «componer Meshes con shaders distintos», entonces la composición no depende exclusivamente del nivel.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-078 — Visualización de valores predeterminados de texturas
- Origen: UX-78, bloque 02905, UI-05; P69, P89, P144; CP12.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Visualización de valores predeterminados de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar textura sin valor explícito», entonces se muestra predeterminado solo si acreditado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-079 — Inspector RGB especializado para Wire
- Origen: UX-79, bloque 02905, UI-05; P93, P143, P164; CP05.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector RGB especializado para Wire.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Wire con canales RGB», entonces se muestra significado acreditado o desconocido por canal.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-080 — Clasificación Mesh, Prop y Embedded Building
- Origen: UX-80, bloque 02905, UI-10; P26, P27, P148, P152; CP01.
- Propietario propuesto: AIN-19A; grupo AC-23; US candidatas: —; AT candidatos: —.
- Obligación: Clasificación Mesh, Prop y Embedded Building.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «clasificar tres recursos», entonces se distinguen Mesh, Prop y Embedded Building.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-081 — Validación de canales de Vertex Paint
- Origen: UX-81, bloque 02905, UI-09; P147, P164; CP07.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Validación de canales de Vertex Paint.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «validar canal Vertex Paint», entonces se aplica solo regla acreditada del perfil.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-082 — Configuración independiente de Segment, Node y LOD
- Origen: UX-82, bloque 02905, UI-14; P139, P140, P148; CP04,CP08.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Configuración independiente de Segment, Node y LOD.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar Segment, Node y LOD», entonces cada definición conserva identidad y configuración independiente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-083 — Representación contextual de máscaras Alpha
- Origen: UX-83, bloque 02905, UI-04; P106, P144, P164; CV07.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Representación contextual de máscaras Alpha.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar máscara Alpha», entonces se representa según contexto acreditado o se marca desconocido.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-084 — Configuración de superficies por elevación
- Origen: UX-84, bloque 03020, UI-08; P75, P93, P136; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Configuración de superficies por elevación.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «configurar superficie en una elevación», entonces se conserva configuración de otras elevaciones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-085 — Inspector de Vertex Paint RGBA
- Origen: UX-85, bloque 03020, UI-05; P147, P164; CP07.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Inspector de Vertex Paint RGBA.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar RGBA de Vertex Paint», entonces se distinguen canales y significado acreditado por perfil.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-086 — Validación de resolución de texturas
- Origen: UX-86, bloque 03020, UI-09; P144, P149, P164; CP06.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Validación de resolución de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar resolución de textura», entonces se muestra dimensión y solo se valida límite acreditado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-087 — Estimación de presupuesto de texturas
- Origen: UX-87, bloque 03020, UI-14; P149; CP12.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Estimación de presupuesto de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar conjunto de texturas», entonces se informa estimación sin imponer presupuesto universal.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-088 — Diferenciar recursos obligatorios, opcionales y autogenerados
- Origen: UX-88, bloque 03020, UI-09; P144, P157, P159; CP11.
- Propietario propuesto: AIN-19G; grupo AC-24; US candidatas: —; AT candidatos: —.
- Obligación: Diferenciar recursos obligatorios, opcionales y autogenerados.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar inventario», entonces se distinguen recursos obligatorios, opcionales y autogenerados acreditados.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-089 — Separar región normativa y estilo visual
- Origen: UX-89, bloque 03123, UI-02; P25, P58; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Separar región normativa y estilo visual.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar Design Region», entonces Signage Style y Marking Style permanecen independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-090 — Separar inversión física y funcional
- Origen: UX-90, bloque 03123, UI-06; P72, P142; CP03.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Separar inversión física y funcional.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «reflejar geometría sin invertir función», entonces la dirección funcional permanece salvo acción explícita.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-091 — Paleta de componentes con iconos y nombres
- Origen: UX-91, bloque 03123, UI-10; P77, P113, P126, P128; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Paleta de componentes con iconos y nombres.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir paleta», entonces icono y nombre identifican el mismo componente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-092 — Incrementos dimensionales configurables
- Origen: UX-92, bloque 03123, UI-07; P74, P108; CV01.
- Propietario propuesto: AIN-05; grupo AC-07; US candidatas: US-019, US-020, US-024, US-025; AT candidatos: —.
- Obligación: Incrementos dimensionales configurables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar incremento dimensional», entonces se conserva precisión del dato original.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-093 — Preferencias organizadas por ámbito
- Origen: UX-93, bloque 03123, UI-13; P80; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Preferencias organizadas por ámbito.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar preferencia en un ámbito», entonces no se modifica otro ámbito sin acción explícita.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-094 — Perfiles de representación de miniaturas
- Origen: UX-94, bloque 03123, UI-16; P116, P117, P118; CV11.
- Propietario propuesto: AIN-23; grupo AC-18; US candidatas: US-075, US-077; AT candidatos: —.
- Obligación: Perfiles de representación de miniaturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar perfil de thumbnail», entonces se distingue perfil de modelo y revisión.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-095 — Vista previa simultánea de recursos gráficos
- Origen: UX-95, bloque 03123, UI-16; P117, P119; CV11,CV12.
- Propietario propuesto: AIN-25E; grupo AC-25; US candidatas: US-080, US-081; AT candidatos: —.
- Obligación: Vista previa simultánea de recursos gráficos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir vistas previas de recursos», entonces se identifican simultáneamente sus referencias.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-096 — Unidades métricas y unidades del juego
- Origen: UX-96, bloque 03123, UI-01; P25, P68, P87; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Unidades métricas y unidades del juego.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar valor métrico y nativo», entonces se muestran unidades y conversión acreditada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-097 — Identidad gráfica configurable por proyecto
- Origen: UX-97, bloque 03123, UI-16; P123, P125, P129; CV11.
- Propietario propuesto: AIN-23; grupo AC-18; US candidatas: US-075, US-077; AT candidatos: —.
- Obligación: Identidad gráfica configurable por proyecto.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar identidad gráfica del proyecto», entonces no se modifica geometría ni semántica del candidato.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-098 — Regeneración selectiva de recursos
- Origen: UX-98, bloque 03123, UI-12; P119, P161; CP15.
- Propietario propuesto: AIN-26C; grupo AC-26; US candidatas: US-082, US-097; AT candidatos: —.
- Obligación: Regeneración selectiva de recursos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «modificar recurso dependiente», entonces se identifica qué regenerar sin invalidar recursos independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-099 — Diferenciar simetría geométrica y funcional
- Origen: UX-99, bloque 03170, UI-04; P72, P105; CV04.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Diferenciar simetría geométrica y funcional.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar simetría física y funcional», entonces se muestran como propiedades distintas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-100 — Mostrar el límite entre sentidos independientemente del eje geométrico
- Origen: UX-100, bloque 03170, UI-04; P105, P106; CV04.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Mostrar el límite entre sentidos independientemente del eje geométrico.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar sección asimétrica», entonces el límite entre sentidos se distingue del eje geométrico.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-101 — Generar indicadores de distribución 1B1F, 1B2F, etc.
- Origen: UX-101, bloque 03170, UI-02; P23, P24, P58; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Generar indicadores de distribución 1B1F, 1B2F, etc..
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar distribución 1B2F», entonces el indicador refleja carriles por sentido sin confundir otros componentes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-102 — Diferenciar creación de candidato y edición de candidato existente
- Origen: UX-102, bloque 03170, UI-06; P73, P79, P135; CP01.
- Propietario propuesto: AIN-26A; grupo AC-12; US candidatas: US-097, US-082; AT candidatos: —.
- Obligación: Diferenciar creación de candidato y edición de candidato existente.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear candidato y editar existente», entonces se distingue nueva identidad de revisión de identidad existente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-103 — Inventario de recursos esperados por elevación
- Origen: UX-103, bloque 03170, UI-14; P135, P148, P157; CP01,CP11.
- Propietario propuesto: AIN-19A; grupo AC-23; US candidatas: —; AT candidatos: —.
- Obligación: Inventario de recursos esperados por elevación.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar inventario por elevación», entonces se muestran recursos esperados y estado de disponibilidad.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-104 — Diferenciar dependencias detectadas y dependencias obligatorias
- Origen: UX-104, bloque 03170, UI-09; P69, P97, P159; CP12.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Diferenciar dependencias detectadas y dependencias obligatorias.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar dependencia detectada y obligatoria», entonces se distingue detección de obligatoriedad acreditada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## Actualización vigente — RAT-03
WF-UX-08-RAT-03: «Apruebo las 26 resoluciones restantes y R6. Continúa con el bloque C». Ratifica las disposiciones comunicadas, no detalles adicionales no presentados ni ejecución. R6: AIN-26A propietario principal RC-095; S05 soporte UI; 25E integración Props/Decals; 23 y auxiliares proveedores. Sin aristas nuevas.
Las indicaciones anteriores de ratificación pendiente son históricas. Los 34 RC P tienen resolución aprobada en el alcance comunicado; evidencia nativa sigue condicionada.
