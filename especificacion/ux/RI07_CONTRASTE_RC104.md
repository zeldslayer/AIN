# RI-07 — contraste RC con propietario y disposiciones previas

Población: RC-001–104. Se reutiliza R3 y R4.5; no se convierte un caso candidato en obligación. E = equivalencia documental según R3; P = parcial; D = condicionado a evidencia. La coincidencia textual no acredita equivalencia funcional.

## RC-001 — AIN-S02
- Obligación original: Diccionario central de nomenclatura.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S02.md`:100 — - **RC-001 — P** (P68,85,87). equivalencia de dos propiedades no demuestra identidad por entidad+nombre ni uso por todos los consumidores. Caso propuesto: Consultar misma entrada en inspector, ayuda, diagnóstico y ficha; dos nombres iguales de entidades diferentes no se fusionan.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:12): P: equivalencia de dos propiedades no demuestra identidad por entidad+nombre ni uso por todos los consumidores.
- Caso de contraste: Consultar misma entrada en inspector, ayuda, diagnóstico y ficha; dos nombres iguales de entidades diferentes no se fusionan.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P68 (04683/04715): diccionario centralizado utilizado por inspector, diagnósticos, ayudas y fichas; P87 (04997/05003): entidad y nombre. — Restituir ambos núcleos; consulta cruzada y colisión de nombres son casos observables congruentes, no requisitos de arquitectura.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-025 — AIN-S02
- Obligación original: Ayuda contextual y glosario.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S02.md`:101 — - **RC-025 — P** (P68,85–86). enlace a definición no demuestra separación literal/traducción/interpretación. Caso propuesto: Abrir ayuda de propiedad con tooltip inglés y traducción; distinguir ambos de observación; indicar falta de tooltip sin inventarlo.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:13): P: enlace a definición no demuestra separación literal/traducción/interpretación.
- Caso de contraste: Abrir ayuda de propiedad con tooltip inglés y traducción; distinguir ambos de observación; indicar falta de tooltip sin inventarlo.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P85–88 (04997/05003): literal inglés, separación descripción/traducción/interpretación/observación y distinción de ausencia de tooltip. — Caso congruente en esos aspectos; no exige traducir una descripción inexistente ni fija diseño de ayuda.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-038 — AIN-S02
- Obligación original: Diccionario de parámetros nativos y derivados.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S02.md`:102 — - **RC-038 — P** (P85–97). distinguir unidad y procedencia no exige conservar raw, flags ni opciones ambiguas. Caso propuesto: Comparar propiedad nativa y derivada; mostrar raw y origen intactos; conservar WaitingPath duplicado como entradas no resueltas hasta evidencia; no fusionar tags de catálogo con nativos.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:14): P: distinguir unidad y procedencia no exige conservar raw, flags ni opciones ambiguas.
- Caso de contraste: Comparar propiedad nativa y derivada; mostrar raw y origen intactos; conservar WaitingPath duplicado como entradas no resueltas hasta evidencia; no fusionar tags de catálogo con nativos.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04997/05003 P85–97: conservar descripciones, identidad, donantes no verificados, flags, opciones ambiguas y separación de tags. PropertiesC.txt líneas 97–103 repite WaitingPath. — Conservar literal y ambigüedad; no afirmar que las dos opciones tienen identidades internas distintas. Comparación nativo/derivado es escenario, no formato obligatorio.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-062 — AIN-S02
- Obligación original: Identificación de superficies dependientes del Map Theme.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S02.md`:103 — - **RC-062 — D** (P69,93,97). caso presupone dependencia de Map Theme que debe acreditarse. Caso propuesto: Comparar superficie acreditada y una sin evidencia; mostrar dependencia solo en la primera, sin atribuir efecto ni equivalencia a la segunda.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:15): D: caso presupone dependencia de Map Theme que debe acreditarse.
- Caso de contraste: Comparar superficie acreditada y una sin evidencia; mostrar dependencia solo en la primera, sin atribuir efecto ni equivalencia a la segunda.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-096 — AIN-S02
- Obligación original: Unidades métricas y unidades del juego.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S02.md`:104 — - **RC-096 — P** (P25,68,87; RAT-03). conversión acreditada sin caso de falta de factor ni conservación raw; resolución aprobada dentro de alcance comunicado. Caso propuesto: Visualizar valor nativo/métrico con unidad, factor y fuente donde exista; mantener raw y desconocido si falta conversión.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:16): P: conversión acreditada sin caso de falta de factor ni conservación raw; resolución aprobada dentro de alcance comunicado.
- Caso de contraste: Visualizar valor nativo/métrico con unidad, factor y fuente donde exista; mantener raw y desconocido si falta conversión.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 03967 ratifica P25 (Measurement System independiente); P68/87 ratificados; CP13 conserva nombres nativos. B RC-096 y RAT-03: unidades duales, conversión documentada. — Mostrar unidades y fuente cuando exista; desconocido si falta factor. No imponer conversión universal ni redondeo; CP13 por sí solo no exige conservar raw numérico.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-010 — AIN-S03
- Obligación original: Duplicación, reflexión y edición múltiple.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S03.md`:86 — - **RC-010 — P** (P72,73,142; RAT-02). duplicar/reflejar seleccionados no comprueba edición múltiple y original intacto en la duplicación. Caso propuesto: Duplicar, reflejar y editar por lote como acciones separadas; comprobar selección exclusiva, originales conservados al duplicar, dirección funcional no invertida por reflejo.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:18): P: duplicar/reflejar seleccionados no comprueba edición múltiple y original intacto en la duplicación.
- Caso de contraste: Duplicar, reflejar y editar por lote como acciones separadas; comprobar selección exclusiva, originales conservados al duplicar, dirección funcional no invertida por reflejo.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P72/73 y 05490 P142: reflexión independiente de inversión funcional e historial separado. B RC-010/RAT-02 aprueba duplicación y edición múltiple. — Casos separados, originales conservados y lote limitado a selección según B; no fijar gestos, mecanismo de selección o transacción interna.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-011 — AIN-S03
- Obligación original: Deshacer y rehacer.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S03.md`:87 — - **RC-011 — P** (P73). deshacer/rehacer valor no distingue historial persistido de edición. Caso propuesto: Editar, deshacer, rehacer y confirmar; historial confirmado permanece independiente; undo no reescribe revisión publicada.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:19): P: deshacer/rehacer valor no distingue historial persistido de edición.
- Caso de contraste: Editar, deshacer, rehacer y confirmar; historial confirmado permanece independiente; undo no reescribe revisión publicada.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P73 (04683/04715): diferenciar Undo/Redo de historial de revisiones persistidas. — Caso de edición y confirmación congruente; no define política de historial publicado ni mecanismo de almacenamiento.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-045 — AIN-S03
- Obligación original: Reordenamiento visual con validación previa.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S03.md`:88 — - **RC-045 — P** (P73,74,76; RAT-03). rechazo de reordenamiento incompatible cubre negativo pero no entrega de ajuste explícito. Caso propuesto: Comparar reordenamiento válido e incompatible; prevalidar y presentar consecuencias; cancelar sin mutar; confirmar solo ajuste autorizado.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:20): P: rechazo de reordenamiento incompatible cubre negativo pero no entrega de ajuste explícito.
- Caso de contraste: Comparar reordenamiento válido e incompatible; prevalidar y presentar consecuencias; cancelar sin mutar; confirmar solo ajuste autorizado.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P74/76: ajustes autorizados y diagnóstico con gravedad/alcance. B RC-045/RAT-03: prevalidar reordenamiento incompatible e informar antes de confirmar, original intacto. — Caso válido complementario, no exigir algoritmo de reordenamiento ni diálogo específico; ajuste solo con autorización.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-090 — AIN-S03
- Obligación original: Separar inversión física y funcional.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S03.md`:89 — - **RC-090 — P** (P72,142). preservar dirección tras reflexión física no prueba operación inversa ni diferencia de orientación nativa/mesh. Caso propuesto: Reflejar geometría y después invertir función separadamente; no inferir mesh u orientación nativa a partir de ambas.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:21): P: preservar dirección tras reflexión física no prueba operación inversa ni diferencia de orientación nativa/mesh.
- Caso de contraste: Reflejar geometría y después invertir función separadamente; no inferir mesh u orientación nativa a partir de ambas.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P72 y 05490 P142: cuatro operaciones conceptualmente distintas. — Reflexión sin inversión y acción funcional explícita congruentes; no inferir orientación nativa ni mesh. No exigir que todas las familias soporten las cuatro operaciones.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-014 — AIN-S04
- Obligación original: Diagnósticos navegables.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S04.md`:128 — - **RC-014 — P** (P76,114). localizar entidad y motivo omite gravedad, revisión y alcance de bloqueo. Caso propuesto: Navegar advertencia y error desde regla y entidad; identificar nivel/revisión/salida afectada; no bloquear salida independiente.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:22): P: localizar entidad y motivo omite gravedad, revisión y alcance de bloqueo.
- Caso de contraste: Navegar advertencia y error desde regla y entidad; identificar nivel/revisión/salida afectada; no bloquear salida independiente.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P76 y 05166 P114: navegación, gravedad, alcance de bloqueo y señales no exclusivamente cromáticas; CV10. — Entidad y motivo, gravedad y alcance respaldados. Identificador de revisión y nivel en cada diagnóstico son detalles candidatos; no imponerlos universalmente.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-041 — AIN-S04
- Obligación original: Indicadores Vanilla/DLC/Mod/No verificado.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S04.md`:129 — - **RC-041 — P** (P69,92,97). etiquetas no bastan si se confunde dependencia con verificación. Caso propuesto: Mostrar Vanilla, DLC, Mod y no verificado según evidencia por revisión; no deducir obligación por presencia.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:23): P: etiquetas no bastan si se confunde dependencia con verificación.
- Caso de contraste: Mostrar Vanilla, DLC, Mod y no verificado según evidencia por revisión; no deducir obligación por presencia.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P69 y 05003 P92/97: estado, aplicabilidad, evidencia y prohibición de bloquear por hipótesis. RC-041 obligación histórica: indicadores Vanilla/DLC/Mod/No verificado. — Separar categorías de dependencia y evidencia; no deducir obligatoriedad de presencia. Granularidad por revisión no se deduce de P69/92/97 solos; P160 aplica a verificaciones.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-046 — AIN-S04
- Obligación original: Previsualización de consecuencias antes de aplicar cambios.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S04.md`:130 — - **RC-046 — P** (P74,76; RAT-03). previsualización genérica omite consecuencias desconocidas y cancelación. Caso propuesto: Mostrar diff de efectos conocidos y diagnósticos y áreas sin evidencia; cancelar sin mutación; confirmar por S03.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:24): P: previsualización genérica omite consecuencias desconocidas y cancelación.
- Caso de contraste: Mostrar diff de efectos conocidos y diagnósticos y áreas sin evidencia; cancelar sin mutación; confirmar por S03.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P74/76; B RC-046/RAT-03: mostrar consecuencias conocidas, dimensiones/diagnósticos y desconocidos antes de confirmar; cancelar intacto. — Previsualización respaldada en alcance comunicado; diff es forma candidata, no formato obligatorio ni predicción de efectos desconocidos.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-058 — AIN-S04
- Obligación original: Diferenciar recursos nativos y dependientes de mods.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S04.md`:131 — - **RC-058 — E** (P69,97). distinción nativo/mod acreditada cubre obligación, independiente de uso obligatorio. Caso propuesto: Consultar dos recursos con fuentes y estado verificado; tercero desconocido no clasificado como vanilla ni mod necesario.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:25): E: distinción nativo/mod acreditada cubre obligación, independiente de uso obligatorio.
- Caso de contraste: Consultar dos recursos con fuentes y estado verificado; tercero desconocido no clasificado como vanilla ni mod necesario.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-066 — AIN-S04
- Obligación original: Exclusión mutua de efectos de superficie.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S04.md`:132 — - **RC-066 — D** (P69,92,97). no existe lista universal demostrada de exclusiones superficiales. Caso propuesto: Caso acreditado emite incompatibilidad por regla y contexto; combinación no verificada queda hipótesis, no error vinculante.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:26): D: no existe lista universal demostrada de exclusiones superficiales.
- Caso de contraste: Caso acreditado emite incompatibilidad por regla y contexto; combinación no verificada queda hipótesis, no error vinculante.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-076 — AIN-S04
- Obligación original: Advertencias de superficies coincidentes.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S04.md`:133 — - **RC-076 — D** (P69,76,92). coincidencia geométrica no demuestra incompatibilidad funcional. Caso propuesto: Demostrar coincidencia de dos superficies, informar regla acreditada y no corregir automáticamente; sin evidencia, advertencia condicionada.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:27): D: coincidencia geométrica no demuestra incompatibilidad funcional.
- Caso de contraste: Demostrar coincidencia de dos superficies, informar regla acreditada y no corregir automáticamente; sin evidencia, advertencia condicionada.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-104 — AIN-S04
- Obligación original: Diferenciar dependencias detectadas y dependencias obligatorias.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S04.md`:134 — - **RC-104 — P** (P69,97,159; RAT-03). distinguir indicadores sin registrar procedencia y condición de obligatoriedad. Caso propuesto: Mostrar dependencia detectada, obligatoria acreditada y desconocida por revisión; bloquear exclusivamente salida con obligación incumplida.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:28): P: distinguir indicadores sin registrar procedencia y condición de obligatoriedad.
- Caso de contraste: Mostrar dependencia detectada, obligatoria acreditada y desconocida por revisión; bloquear exclusivamente salida con obligación incumplida.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P69, 05003 P97 y 05490 P159; B RC-104/RAT-03: separar detección y obligatoriedad acreditada, desconocido permanece desconocido. CP12 prohíbe inventar valores. — Bloqueo limitado a obligación incumplida acreditada, no a mera detección. No fijar representación ni exigir inferencia de DLC/mod.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-004 — AIN-S05
- Obligación original: Espacio de trabajo con paneles redimensionables.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S05.md`:113 — - **RC-004 — P** (P65–67). redimensionamiento no verifica ocultar/restaurar ni contexto permanente. Caso propuesto: Ocultar, restaurar y redimensionar panel; contexto de candidato y familia permanece visible; modelo no cambia.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:30): P: redimensionamiento no verifica ocultar/restaurar ni contexto permanente.
- Caso de contraste: Ocultar, restaurar y redimensionar panel; contexto de candidato y familia permanece visible; modelo no cambia.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P66 (04683/04715): paneles redimensionables y ocultables, contexto permanente del candidato. — Ocultar/restaurar/redimensionar comprueba núcleo; familia siempre visible no se desprende literalmente de P66, conservar como detalle candidato.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-005 — AIN-S05
- Obligación original: Capas gráficas independientes.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S05.md`:114 — - **RC-005 — P** (P70,106). alternar una capa no demuestra aplicabilidad a cada familia. Caso propuesto: Alternar capas aplicables en Roads y auxiliar; mostrar no aplicabilidad sin generar contenido; ninguna capa modifica datos.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:31): P: alternar una capa no demuestra aplicabilidad a cada familia.
- Caso de contraste: Alternar capas aplicables en Roads y auxiliar; mostrar no aplicabilidad sin generar contenido; ninguna capa modifica datos.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P70 (04683/04715): capas configurables según familia y contexto; P106 (05157/05166): 16 capas según aplicabilidad. — Alternar en Roads y auxiliar es muestra, no cobertura de todas las familias. No exigir una presentación concreta de no aplicabilidad.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-008 — AIN-S05
- Obligación original: Zoom, desplazamiento y ajuste a selección.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S05.md`:115 — - **RC-008 — P** (P71,110). zoom+ajuste no cubre desplazamiento, indicador de escala y cuadrícula del contrato visual. Caso propuesto: Zoom, pan, encuadre de selección, cuadrícula y escala: geometría y selección lógica intactas.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:32): P: zoom+ajuste no cubre desplazamiento, indicador de escala y cuadrícula del contrato visual.
- Caso de contraste: Zoom, pan, encuadre de selección, cuadrícula y escala: geometría y selección lógica intactas.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P71 (04683/04715): zoom, desplazamiento, encuadre y exageración sin alterar datos; P110 (05157/05166): zoom, pan, encuadre, cuadrícula y escala. — Núcleo congruente; encuadre específicamente de selección y persistencia de selección lógica son detalles del caso, no texto literal P110.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-009 — AIN-S05
- Obligación original: Escala vertical configurable.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S05.md`:116 — - **RC-009 — P** (P71,111). escala visual sin etiqueta de exageración deja ambigua medida. Caso propuesto: Cambiar exageración vertical, identificar modo explícitamente; volver a proporcional; cotas internas constantes.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:33): P: escala visual sin etiqueta de exageración deja ambigua medida.
- Caso de contraste: Cambiar exageración vertical, identificar modo explícitamente; volver a proporcional; cotas internas constantes.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P71 (04683/04715) y P111 (05157/05166): exageración vertical sin alterar datos, identificada explícitamente. — Cotas constantes e identificación respaldadas; retorno a proporcional es escenario de prueba, no obligación autónoma de control específico.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-024 — AIN-S05
- Obligación original: Accesibilidad y escalado DPI.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S05.md`:117 — - **RC-024 — P** (P66,114; RAT-03). DPI usable no equivale a accesibilidad completa; sin umbrales numéricos aprobados. Caso propuesto: Cambiar DPI, inspeccionar controles/textos y señales no cromáticas; registrar condiciones reales de prueba, sin inventar matriz obligatoria.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:34): P: DPI usable no equivale a accesibilidad completa; sin umbrales numéricos aprobados.
- Caso de contraste: Cambiar DPI, inspeccionar controles/textos y señales no cromáticas; registrar condiciones reales de prueba, sin inventar matriz obligatoria.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P66 y 05166 P114; CV10; B RC-024/RAT-03: DPI usable y señales no cromáticas. — Cambio DPI y controles/textos utilizables respaldados; no imponer matriz de DPI ni certificación de accesibilidad numérica.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-019 — AIN-S06
- Obligación original: Atajos de teclado y menús contextuales.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S06.md`:104 — - **RC-019 — E** (P80; RAT-02). menú y atajo para misma acción autorizada, sin bindings nuevos. Caso propuesto: Ejecutar acción permitida por ambas vías; no saltar permisos/validación.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:37): E: menú y atajo para misma acción autorizada, sin bindings nuevos.
- Caso de contraste: Ejecutar acción permitida por ambas vías; no saltar permisos/validación.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-020 — AIN-S06
- Obligación original: Temas claro y oscuro.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S06.md`:105 — - **RC-020 — P** (P80,112; RAT-02). legibilidad sin verificar advertencias no cromáticas ni contenido. Caso propuesto: Cambiar claro/oscuro; mismo candidato y valores; advertencias distinguibles sin depender de color; paleta exacta pendiente.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:38): P: legibilidad sin verificar advertencias no cromáticas ni contenido.
- Caso de contraste: Cambiar claro/oscuro; mismo candidato y valores; advertencias distinguibles sin depender de color; paleta exacta pendiente.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P80 y 05166 P112 (paleta adaptable, corrección colores de calzadas), P114; B RC-020/RAT-02: claro/oscuro sin cambiar candidato, advertencias distinguibles. — Caso congruente; colores exactos no ratificados. No imponer diseño de paleta.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-021 — AIN-S06
- Obligación original: Persistencia de preferencias de interfaz.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S06.md`:106 — - **RC-021 — P** (P80). recuperar una preferencia no comprueba aislamiento respecto al candidato. Caso propuesto: Cambiar preferencia, cerrar y reabrir; restaurar ámbito y comprobar revisión intacta.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:39): P: recuperar una preferencia no comprueba aislamiento respecto al candidato.
- Caso de contraste: Cambiar preferencia, cerrar y reabrir; restaurar ámbito y comprobar revisión intacta.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P80 (04683/04715): preferencias diferenciadas por ámbito. — Restauración tras reapertura es caso candidato; P80 por sí solo no establece persistencia de cada preferencia. Mantener separación de revisión y preferencia, sin ampliar alcance.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-026 — AIN-S06
- Obligación original: Indicador de cambios sin confirmar.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S06.md`:107 — - **RC-026 — P** (P73,79; RAT-03). editar y confirmar omite cancelar y diferencia borrador/revisión. Caso propuesto: Editar, confirmar y cancelar en casos independientes; indicador refleja estado sin promover revisión por sí mismo.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:40): P: editar y confirmar omite cancelar y diferencia borrador/revisión.
- Caso de contraste: Editar, confirmar y cancelar en casos independientes; indicador refleja estado sin promover revisión por sí mismo.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P73/79; B RC-026/RAT-03; R7.1 C1/C4: indicador distingue borrador y revisión, confirmación/cancelación coherentes. — Vinculante en alcance R7.1; no promover revisión por indicador ni exigir almacenamiento nuevo; historial confirmado preservado.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-027 — AIN-S06
- Obligación original: Recuperación de borradores ante cierre inesperado.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S06.md`:108 — - **RC-027 — E** (P79). ofrece recuperación sin sobrescritura silenciosa; no fija periodicidad ni mecanismo. Caso propuesto: Simular borrador tras cierre inesperado y recuperar/rechazar; revisión confirmada permanece intacta hasta confirmación expresa.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:41): E: ofrece recuperación sin sobrescritura silenciosa; no fija periodicidad ni mecanismo.
- Caso de contraste: Simular borrador tras cierre inesperado y recuperar/rechazar; revisión confirmada permanece intacta hasta confirmación expresa.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-093 — AIN-S06
- Obligación original: Preferencias organizadas por ámbito.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S06.md`:109 — - **RC-093 — E** (P80). cambiar ámbito sin afectar otro corresponde a obligación. Caso propuesto: Cambiar preferencia en ámbito A; B permanece intacto y ambos se restauran según ámbito.
- Dictamen R3 (AIN_WF-UX-08_R3A_Contraste_Transversal.md:42): E: cambiar ámbito sin afectar otro corresponde a obligación.
- Caso de contraste: Cambiar preferencia en ámbito A; B permanece intacto y ambos se restauran según ámbito.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-012 — AIN-05
- Obligación original: Modos Free Width y Fixed Width.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-05.md`:143 — - **RC-012 — E**. modos Free/Fixed explícitos conforme P74; fijo no obliga ajuste automático. Caso propuesto: Editar en ambos modos, cambio total solo Free; Fixed propuesta autorizada o rechazo.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:20): E: modos Free/Fixed explícitos conforme P74; fijo no obliga ajuste automático.
- Caso de contraste: Editar en ambos modos, cambio total solo Free; Fixed propuesta autorizada o rechazo.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-042 — AIN-05
- Obligación original: Distribución controlada del espacio disponible.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-05.md`:144 — - **RC-042 — P**. caso genérico de redistribución omite orden de preferencia y consentimiento. Caso propuesto: Mostrar diferencia y propuesta priorizada; no redistribuir carriles sin acción; cancelar intacto.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:21): P: caso genérico de redistribución omite orden de preferencia y consentimiento.
- Caso de contraste: Mostrar diferencia y propuesta priorizada; no redistribuir carriles sin acción; cancelar intacto.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): RC distribución controlada; US-020 CA prioriza aceras/mobiliario/arbolado/parking/mediana, arcén último; P74. — Propuesta autorizada, nunca ajuste automático de carril; no inventar orden estricto entre elementos preferidos.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-092 — AIN-05
- Obligación original: Incrementos dimensionales configurables.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-05.md`:145 — - **RC-092 — P**. RAT-03 alcance comunicado; cambiar incremento no es redondear precisión. Caso propuesto: Cambiar incremento sin alterar dato; una edición posterior explícita usa incremento configurado, no altera otros carriles.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:22): P: RAT-03 alcance comunicado; cambiar incremento no es redondear precisión.
- Caso de contraste: Cambiar incremento sin alterar dato; una edición posterior explícita usa incremento configurado, no altera otros carriles.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 incremento configurable, P74/P108 precisión visual independiente. — Cambio de incremento no cambia dimensión hasta edición; no fijar incremento, redondeo o algoritmo.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-029 — AIN-08A
- Obligación original: Compositor visual.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08A.md`:111 — - **RC-029 — P**. RAT-03 compositor no implica drag/drop obligatorio; caso no separa geometrías. Caso propuesto: Componer dos elementos compatibles en modelo; disposición física y funcional distinguibles, otros intactos; S05/22A renderizan.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:29): P: RAT-03 compositor no implica drag/drop obligatorio; caso no separa geometrías.
- Caso de contraste: Componer dos elementos compatibles en modelo; disposición física y funcional distinguibles, otros intactos; S05/22A renderizan.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 composición compatible, geometrías física/funcional distintas; P105. — Composición sin alterar ajenos; drag/drop no obligatorio; no confundir dominio con renderizado.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-036 — AIN-08A
- Obligación original: Identificación explícita de usuarios de Shared Lanes.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08A.md`:112 — - **RC-036 — P**. RAT-03 caso dice usuarios permitidos pero requiere respaldo nativo. Caso propuesto: Identificar modos documentados, dejar otros como desconocidos; no inferir compatibilidad del dibujo.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:30): P: RAT-03 caso dice usuarios permitidos pero requiere respaldo nativo.
- Caso de contraste: Identificar modos documentados, dejar otros como desconocidos; no inferir compatibilidad del dibujo.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 usuarios documentados; P105/CV04. — Etiquetar usuarios acreditados; desconocido no equivale a prohibido ni permitido.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-050 — AIN-08A
- Obligación original: Representar entidades funcionales superpuestas.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08A.md`:113 — - **RC-050 — E**. P105 entidades coincidentes identificables sin fusionar. Caso propuesto: Mantener IDs distintos y ancho físico único; seleccionar cada rol por separado.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:31): E: P105 entidades coincidentes identificables sin fusionar.
- Caso de contraste: Mantener IDs distintos y ancho físico único; seleccionar cada rol por separado.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-055 — AIN-08A
- Obligación original: Dirección principal y excepciones funcionales.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08A.md`:114 — - **RC-055 — D**. principal/excepción distingue función, pero soporte nativo por combinación no demostrado. Caso propuesto: Registrar dirección principal y excepción documentada sin invertir mesh ni inferir permiso.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:32): D: principal/excepción distingue función, pero soporte nativo por combinación no demostrado.
- Caso de contraste: Registrar dirección principal y excepción documentada sin invertir mesh ni inferir permiso.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-031 — AIN-08C
- Obligación original: Presets de Props.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08C.md`:94 — - **RC-031 — P**. P77/152 recurso y colocación no agotan preset/instancia definida. Caso propuesto: Aplicar preset a dos instancias; cambiar una colocación sin mutar recurso, preset ni otra instancia.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:38): P: P77/152 recurso y colocación no agotan preset/instancia definida.
- Caso de contraste: Aplicar preset a dos instancias; cambiar una colocación sin mutar recurso, preset ni otra instancia.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): RC presets; P77 definiciones/presets/instancias/procedencia y P152. — Distinguir recurso y colocación; dos instancias son escenario analítico, no cardinalidad obligatoria ni esquema de almacenamiento.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-040 — AIN-08C
- Obligación original: Coordenadas locales y globales de Props.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08C.md`:95 — - **RC-040 — P**. P103/122 coordenadas locales/globales necesitan origen/unidades; no reinterpretar offsets. Caso propuesto: Consultar ambas referencias y origen; conservar offset nativo literal si no hay transformación acreditada.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:39): P: P103/122 coordenadas locales/globales necesitan origen/unidades; no reinterpretar offsets.
- Caso de contraste: Consultar ambas referencias y origen; conservar offset nativo literal si no hay transformación acreditada.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): RC coordenadas locales/globales; P103/P122. — Identificar origen y referencia; no transformar offsets sin evidencia; unidades según contrato, no fórmula universal.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-052 — AIN-08C
- Obligación original: Identidad independiente de anclajes coincidentes.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08C.md`:96 — - **RC-052 — E**. RAT-03 anclajes coincidentes independientes. Caso propuesto: Crear dos en misma posición, editar uno y preservar otro; no fusionar por coordenada.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:40): E: RAT-03 anclajes coincidentes independientes.
- Caso de contraste: Crear dos en misma posición, editar uno y preservar otro; no fusionar por coordenada.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-053 — AIN-08C
- Obligación original: Inspector especializado por categoría de Prop.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08C.md`:97 — - **RC-053 — P**. RAT-03 presentación por categoría no acredita propiedades nativas. Caso propuesto: Seleccionar categorías distintas, mostrar aplicables y desconocidas; 08C semántica, 08D inspector.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:41): P: RAT-03 presentación por categoría no acredita propiedades nativas.
- Caso de contraste: Seleccionar categorías distintas, mostrar aplicables y desconocidas; 08C semántica, 08D inspector.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 inspector por categoría; P87/P152. — Campos aplicables y desconocidos; no certificar propiedades nativas por categoría sin evidencia.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-007 — AIN-08D
- Obligación original: Inspector contextual por entidad.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md`:144 — - **RC-007 — E**. P68–69 inspector contextual cambia campos aplicables por entidad. Caso propuesto: Seleccionar lane y prop, conservar ID y mostrar estado de valor/aplicabilidad.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:42): E: P68–69 inspector contextual cambia campos aplicables por entidad.
- Caso de contraste: Seleccionar lane y prop, conservar ID y mostrar estado de valor/aplicabilidad.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-023 — AIN-08D
- Obligación original: Indicadores de procedencia de datos.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md`:145 — - **RC-023 — P**. P69/85–89 procedencia no solo introducido/derivado. Caso propuesto: Mostrar donante/raw, introducido, derivado y desconocido con referencia; no convertir falta de origen en cero.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:43): P: P69/85–89 procedencia no solo introducido/derivado.
- Caso de contraste: Mostrar donante/raw, introducido, derivado y desconocido con referencia; no convertir falta de origen en cero.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): RC indicadores de procedencia; P69/P86/P88/P89. — Distinguir introducido, derivado y donante, conservar desconocido; no exigir taxonomía cerrada ni sustituir desconocido por cero.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-049 — AIN-08D
- Obligación original: Distinguir Surface Elevation de Lane Vertical Offset.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md`:146 — - **RC-049 — P**. case distingue campos pero falta efecto de editar uno; P122/RAT-03. Caso propuesto: Mostrar Z de superficie y VerticalOffset nativo; editar uno no muta el otro.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:44): P: case distingue campos pero falta efecto de editar uno; P122/RAT-03.
- Caso de contraste: Mostrar Z de superficie y VerticalOffset nativo; editar uno no muta el otro.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 superficie física y VerticalOffset independientes; P122. — Edición no altera silenciosamente el otro campo; no excluir relaciones explícitas acreditadas.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-051 — AIN-08D
- Obligación original: Distinguir ancho predeterminado y personalizado.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md`:147 — - **RC-051 — P**. RAT-03 predeterminado no universal; caso carece del desconocido. Caso propuesto: Mostrar default acreditado y personalizado; default no documentado permanece desconocido.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:45): P: RAT-03 predeterminado no universal; caso carece del desconocido.
- Caso de contraste: Mostrar default acreditado y personalizado; default no documentado permanece desconocido.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 default y personalizado; P69/P89. — Default acreditado o desconocido; no inventar valor universal.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-054 — AIN-08D
- Obligación original: Conversión visible km/h ↔ Speed Limit.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md`:148 — - **RC-054 — P**. conversión visible bidireccional RAT-03; caso actual solo ida. Caso propuesto: 50 km/h→1.0 y reversa, mostrar fuente/unidad; no interpretar velocidad legal.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:46): P: conversión visible bidireccional RAT-03; caso actual solo ida.
- Caso de contraste: 50 km/h→1.0 y reversa, mostrar fuente/unidad; no interpretar velocidad legal.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 conversión visible bidireccional, 50 km/h = 1.0 nominal; US-068. — Conservar nombre/unidad; no inferir velocidad legal ni precisión de redondeo.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-061 — AIN-08D
- Obligación original: Inspector de propiedades nativas de superficies.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md`:149 — - **RC-061 — D**. disponibilidad de propiedad de superficie no demuestra comportamiento. Caso propuesto: Campo acreditado y desconocido diferenciados por contexto; sin validación inferida.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:47): D: disponibilidad de propiedad de superficie no demuestra comportamiento.
- Caso de contraste: Campo acreditado y desconocido diferenciados por contexto; sin validación inferida.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-065 — AIN-08D
- Obligación original: Inspector dinámico según shader.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md`:150 — - **RC-065 — D**. shader cambia campos solo según perfil acreditado. Caso propuesto: Cambiar shader, conservar familia/AI y raw; desconocidos visibles sin regla inventada.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:48): D: shader cambia campos solo según perfil acreditado.
- Caso de contraste: Cambiar shader, conservar familia/AI y raw; desconocidos visibles sin regla inventada.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-071 — AIN-08D
- Obligación original: Inspector especializado para Wire.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md`:151 — - **RC-071 — D**. propiedades Wire dependen de evidencia. Caso propuesto: Seleccionar Wire, mostrar campos y desconocidos; no atribuir comportamiento por nombre.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:49): D: propiedades Wire dependen de evidencia.
- Caso de contraste: Seleccionar Wire, mostrar campos y desconocidos; no atribuir comportamiento por nombre.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-078 — AIN-08D
- Obligación original: Visualización de valores predeterminados de texturas.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md`:152 — - **RC-078 — D**. default textura solo si evidencia, no regla universal. Caso propuesto: Comparar unset con valor explícito; no convertir unset en valor supuesto.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:50): D: default textura solo si evidencia, no regla universal.
- Caso de contraste: Comparar unset con valor explícito; no convertir unset en valor supuesto.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-079 — AIN-08D
- Obligación original: Inspector RGB especializado para Wire.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md`:153 — - **RC-079 — D**. significado RGB Wire por canal no acreditado universalmente. Caso propuesto: Mostrar significado documentado o desconocido por canal, sin inferir efectos de combinación.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:51): D: significado RGB Wire por canal no acreditado universalmente.
- Caso de contraste: Mostrar significado documentado o desconocido por canal, sin inferir efectos de combinación.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-013 — AIN-09
- Obligación original: Comparación visual entre elevaciones.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-09.md`:192 — - **RC-013 — E**. comparación entre elevaciones conserva excepciones P75. Caso propuesto: Vista de diferencias local/global, sin sobrescribir.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:58): E: comparación entre elevaciones conserva excepciones P75.
- Caso de contraste: Vista de diferencias local/global, sin sobrescribir.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-032 — AIN-09
- Obligación original: Configuración global y excepciones.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-09.md`:193 — - **RC-032 — P**. RAT-03 excepción local no concede override global entre familias. Caso propuesto: Cambiar configuración compartida aplicable, conservar excepción válida y diff; no aplicar a auxiliar.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:59): P: RAT-03 excepción local no concede override global entre familias.
- Caso de contraste: Cambiar configuración compartida aplicable, conservar excepción válida y diff; no aplicar a auxiliar.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 proyección y excepciones locales; P75/P93/CV14. — Conservar excepción aplicable y mostrar diferencia; no override universal entre familias.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-043 — AIN-09
- Obligación original: Selección de elevaciones aplicables.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-09.md`:194 — - **RC-043 — E**. niveles aplicables no creados automáticamente. Caso propuesto: Seleccionar conjunto existente, comprobar que nivel no aplicable sigue ausente.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:60): E: niveles aplicables no creados automáticamente.
- Caso de contraste: Seleccionar conjunto existente, comprobar que nivel no aplicable sigue ausente.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-056 — AIN-09
- Obligación original: Comparación de dimensiones entre elevaciones.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-09.md`:195 — - **RC-056 — P**. comparar unidades comunes no explicita referencia y cotas locales. Caso propuesto: Comparar C/PW/W por nivel y referencia, distinguir cambio proyectado de excepción local.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:61): P: comparar unidades comunes no explicita referencia y cotas locales.
- Caso de contraste: Comparar C/PW/W por nivel y referencia, distinguir cambio proyectado de excepción local.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): RC comparación de cotas en unidades comunes; P75/P115 y P103 referencias. — Comparar cotas aplicables con referencia explícita; C/PW/W no se extrapolan fuera dominio vial P54.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-084 — AIN-09
- Obligación original: Configuración de superficies por elevación.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-09.md`:196 — - **RC-084 — P**. RAT-03 superficie local no equivale independencia universal. Caso propuesto: Ajustar superficie aplicable y conservar demás salvo proyección explícita; mostrar evidencia/limitación.
- Dictamen R3 (AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:62): P: RAT-03 superficie local no equivale independencia universal.
- Caso de contraste: Ajustar superficie aplicable y conservar demás salvo proyección explícita; mostrar evidencia/limitación.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 superficie local aplicable; P75/P93/P136/CV14. — Conservar otros niveles salvo proyección exigida; no independencia universal.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-015 — AIN-07A
- Obligación original: Biblioteca de componentes con miniaturas.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-07A.md`:147 — - **RC-015 (E)** — RAT-02: miniatura disponible, generación no obligatoria. Comprobación propuesta: Mostrar miniatura asociada a versión correcta o indisponible.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:12): E: RAT-02: miniatura disponible, generación no obligatoria.
- Caso de contraste: Mostrar miniatura asociada a versión correcta o indisponible.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-016 — AIN-07A
- Obligación original: Favoritos y componentes utilizados recientemente.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-07A.md`:148 — - **RC-016 (E)** — RAT-02: favoritos y recientes distintos; retención abierta. Comprobación propuesta: Usar componente no favorito; aparece en recientes sin alterar favoritos.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:13): E: RAT-02: favoritos y recientes distintos; retención abierta.
- Caso de contraste: Usar componente no favorito; aparece en recientes sin alterar favoritos.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-028 — AIN-07A
- Obligación original: Paleta de componentes.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-07A.md`:149 — - **RC-028 (E)** — P77/P113: paleta identifica antes de insertar. Comprobación propuesta: Seleccionar definición y versión; cancelar sin crear instancia.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:14): E: P77/P113: paleta identifica antes de insertar.
- Caso de contraste: Seleccionar definición y versión; cancelar sin crear instancia.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-035 — AIN-07A
- Obligación original: Clasificación semántica de componentes.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-07A.md`:150 — - **RC-035 (P)** — P26 exige función y tipo nativo, incluidos Props/Trees. Comprobación propuesta: Clasificar dos funciones y dos tipos nativos sin inferir uno del otro.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:15): P: P26 exige función y tipo nativo, incluidos Props/Trees.
- Caso de contraste: Clasificar dos funciones y dos tipos nativos sin inferir uno del otro.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): RC clasificación semántica; P26 función y tipo nativo, incluidos Props y Trees. — Conservar ambos ejes; dos funciones y dos tipos son ejemplo, no taxonomía exhaustiva.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-037 — AIN-07A
- Obligación original: Configuraciones iniciales con procedencia.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-07A.md`:151 — - **RC-037 (E)** — P69/P77/P89: configuración inicial no es dato verificado. Comprobación propuesta: Crear desde preset con origen, versión y estado de evidencia separados.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:16): E: P69/P77/P89: configuración inicial no es dato verificado.
- Caso de contraste: Crear desde preset con origen, versión y estado de evidencia separados.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-091 — AIN-07A
- Obligación original: Paleta de componentes con iconos y nombres.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-07A.md`:152 — - **RC-091 (E)** — P77/P113: icono y nombre remiten al mismo componente. Comprobación propuesta: Seleccionar por nombre/icono; comprobar misma definición, sin imagen fabricada.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:17): E: P77/P113: icono y nombre remiten al mismo componente.
- Caso de contraste: Seleccionar por nombre/icono; comprobar misma definición, sin imagen fabricada.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-069 — AIN-07E
- Obligación original: Diferenciar barreras integradas y Fence Networks.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-07E.md`:57 — - **RC-069 (E)** — P55/P56/P105: distinguir barrera integrada de Fence Network. Comprobación propuesta: Comparar componente colocado y network independiente, conservar contrato propio; no aplicar fórmula Road.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:22): E: P55/P56/P105: distinguir barrera integrada de Fence Network.
- Caso de contraste: Comparar componente colocado y network independiente, conservar contrato propio; no aplicar fórmula Road.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-002 — AIN-17
- Obligación original: Generador asistido de nombres.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md`:178 — - **RC-002 (E)** — P58: asistente conserva gramática WF-04. Comprobación propuesta: Proponer nombre derivado de candidato completo, sin cambiar AS ni publicar.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:34): E: P58: asistente conserva gramática WF-04.
- Caso de contraste: Proponer nombre derivado de candidato completo, sin cambiar AS ni publicar.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-003 — AIN-17
- Obligación original: Nombres semánticos de componentes.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md`:179 — - **RC-003 (E)** — RAT-02: funciones distinguibles, sin nueva gramática. Comprobación propuesta: Nombres de dos funciones distintos, diccionario S02 como fuente.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:35): E: RAT-02: funciones distinguibles, sin nueva gramática.
- Caso de contraste: Nombres de dos funciones distintos, diccionario S02 como fuente.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-047 — AIN-17
- Obligación original: Etiquetas automáticas derivadas del candidato.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md`:180 — - **RC-047 (P)** — RAT-03: derivación expresa sin identidad/publicación mutable. Comprobación propuesta: Cambiar dato pertinente y etiqueta derivada; ID, revisión publicada y etiquetas ajenas intactas.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:36): P: RAT-03: derivación expresa sin identidad/publicación mutable.
- Caso de contraste: Cambiar dato pertinente y etiqueta derivada; ID, revisión publicada y etiquetas ajenas intactas.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): B y RAT-03 derivación de etiquetas; P58 autoridad WF-04. — Actualizar etiqueta pertinente sin renombrar publicación ni cambiar AS; algoritmo y momento de actualización no fijados.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-048 — AIN-17
- Obligación original: Separar nombre, dirección y posición de componentes.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md`:181 — - **RC-048 (P)** — RAT-03/P72: posición, dirección y nombre independientes. Comprobación propuesta: Mover componente sin cambiar dirección ni nombre semántico; modificación explícita separada.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:37): P: RAT-03/P72: posición, dirección y nombre independientes.
- Caso de contraste: Mover componente sin cambiar dirección ni nombre semántico; modificación explícita separada.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): B y RAT-03 independencia de nombre/dirección/posición; P72 distingue reflexión e inversión. — Mover sin mutar nombre o dirección semántica; no imponer esquema de campos ni prohibir edición explícita.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-089 — AIN-17
- Obligación original: Separar región normativa y estilo visual.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md`:182 — - **RC-089 (E)** — P25: región normativa y estilos separados. Comprobación propuesta: Cambiar Design Region sin mutar Signage/Marking Style.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:38): E: P25: región normativa y estilos separados.
- Caso de contraste: Cambiar Design Region sin mutar Signage/Marking Style.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-101 — AIN-17
- Obligación original: Generar indicadores de distribución 1B1F, 1B2F, etc..
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md`:183 — - **RC-101 (E)** — RAT-03/P23–24: contar circulación por sentido. Comprobación propuesta: 1 backward y 2 forward producen 1B2F; acera, parking o mediana no alteran conteo.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:39): E: RAT-03/P23–24: contar circulación por sentido.
- Caso de contraste: 1 backward y 2 forward producen 1B2F; acera, parking o mediana no alteran conteo.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-017 — AIN-18
- Obligación original: Búsqueda y filtros de propiedades.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-18.md`:124 — - **RC-017 (E)** — RAT-02/P78: búsqueda y filtros aplicables, algoritmo abierto. Comprobación propuesta: Buscar propiedad por familia; coincidencias no aplicables no se presentan como aplicables.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:45): E: RAT-02/P78: búsqueda y filtros aplicables, algoritmo abierto.
- Caso de contraste: Buscar propiedad por familia; coincidencias no aplicables no se presentan como aplicables.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-080 — AIN-19A
- Obligación original: Clasificación Mesh, Prop y Embedded Building.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19A.md`:77 — - **RC-080 (P)** — P26–27/P148/P152: tipo y función más independencia Embedded Building. Comprobación propuesta: Clasificar Mesh, Prop y Embedded Building; diseñar edificio independientemente de asignación a Network.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:46): P: P26–27/P148/P152: tipo y función más independencia Embedded Building.
- Caso de contraste: Clasificar Mesh, Prop y Embedded Building; diseñar edificio independientemente de asignación a Network.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): RC Mesh/Prop/Embedded Building; P26/27/148/152. — Clasificación dual y diseño/producción de Embedded Building independiente de asignación; no inferir formato nativo.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-103 — AIN-19A
- Obligación original: Inventario de recursos esperados por elevación.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19A.md`:78 — - **RC-103 (P)** — P135/P148/P157: inventario esperado por elevación existente y evidencia. Comprobación propuesta: Consultar cada variante con recursos Main/LOD y disponibilidad acreditada o desconocida, sin crear elevaciones.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:47): P: P135/P148/P157: inventario esperado por elevación existente y evidencia.
- Caso de contraste: Consultar cada variante con recursos Main/LOD y disponibilidad acreditada o desconocida, sin crear elevaciones.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): RC inventario esperado por elevación; P135/148/157 y CP11. — Mostrar disponibilidad por variante existente; desconocido no es faltante acreditado; no crear elevaciones ni exigir LOD universal.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-063 — AIN-19D
- Obligación original: Matriz de compatibilidad de texturas por nivel y modelo.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19D.md`:147 — - **RC-063 (D)** — P143–144/P164: compatibilidad por combinación depende de prueba. Comprobación propuesta: Mostrar nivel/modelo/textura acreditados o desconocidos; ninguna inferencia automática.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:52): D: P143–144/P164: compatibilidad por combinación depende de prueba.
- Caso de contraste: Mostrar nivel/modelo/textura acreditados o desconocidos; ninguna inferencia automática.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-064 — AIN-19D
- Obligación original: Selector de shader por Mesh.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19D.md`:148 — - **RC-064 (E)** — P136/P143: shader por Mesh, no por elevación. Comprobación propuesta: Asignar shader al Mesh conservando AI y elevación.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:53): E: P136/P143: shader por Mesh, no por elevación.
- Caso de contraste: Asignar shader al Mesh conservando AI y elevación.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-067 — AIN-19D
- Obligación original: Jerarquía de Meshes con diferentes shaders.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19D.md`:149 — - **RC-067 (E)** — P136/P139/P143: jerarquía y asociación por recurso. Comprobación propuesta: Dos Meshes de variante con shaders distintos permanecen independientes.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:54): E: P136/P139/P143: jerarquía y asociación por recurso.
- Caso de contraste: Dos Meshes de variante con shaders distintos permanecen independientes.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-068 — AIN-19D
- Obligación original: Validación de compatibilidad de texturas.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19D.md`:150 — - **RC-068 (D)** — P144/P157/P164: validación solo acreditada. Comprobación propuesta: Distinguir compatible, incompatible acreditado y desconocido; no diagnosticar por hipótesis.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:55): D: P144/P157/P164: validación solo acreditada.
- Caso de contraste: Distinguir compatible, incompatible acreditado y desconocido; no diagnosticar por hipótesis.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-070 — AIN-19D
- Obligación original: Separar Shader de Elevation.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19D.md`:151 — - **RC-070 (E)** — P136/P143: shader y elevación independientes. Comprobación propuesta: Cambiar elevación de variante sin alterar shader por inferencia.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:56): E: P136/P143: shader y elevación independientes.
- Caso de contraste: Cambiar elevación de variante sin alterar shader por inferencia.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-074 — AIN-19D
- Obligación original: Diferenciar texturas obligatorias y opcionales.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19D.md`:152 — - **RC-074 (D)** — P144/P157 y 05490: reglas condicionales; _c/_i no exigibles Networks. Comprobación propuesta: Diferenciar obligatorio, opcional y desconocido; ausentes _c/_i Networks sin diagnóstico; no extrapolar a Props/Buildings.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:57): D: P144/P157 y 05490: reglas condicionales; _c/_i no exigibles Networks.
- Caso de contraste: Diferenciar obligatorio, opcional y desconocido; ausentes _c/_i Networks sin diagnóstico; no extrapolar a Props/Buildings.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-075 — AIN-19D
- Obligación original: Distinguir texturas ausentes y valores explícitos.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19D.md`:153 — - **RC-075 (D)** — P69/P144/P157: ausencia no es valor explícito ni default probado. Comprobación propuesta: Comparar mapa ausente y valor explícito; conservar ambos estados, default solo acreditado.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:58): D: P69/P144/P157: ausencia no es valor explícito ni default probado.
- Caso de contraste: Comparar mapa ausente y valor explícito; conservar ambos estados, default solo acreditado.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-077 — AIN-19D
- Obligación original: Composición multishader independiente del nivel.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19D.md`:154 — - **RC-077 (E)** — P136/P139/P143: composición multishader por recursos. Comprobación propuesta: Combinar dos Meshes de una variante sin imponer un shader único por elevación.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:59): E: P136/P139/P143: composición multishader por recursos.
- Caso de contraste: Combinar dos Meshes de una variante sin imponer un shader único por elevación.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-086 — AIN-19D
- Obligación original: Validación de resolución de texturas.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19D.md`:155 — - **RC-086 (D)** — P144/P149/P164: resolución medida no acredita límite técnico. Comprobación propuesta: Mostrar dimensiones; aplicar máximo solo si acreditado para perfil.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:60): D: P144/P149/P164: resolución medida no acredita límite técnico.
- Caso de contraste: Mostrar dimensiones; aplicar máximo solo si acreditado para perfil.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-072 — AIN-19E
- Obligación original: Especificación de Vertex Paint.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19E.md`:107 — - **RC-072 (E)** — P147/P164: perfil Vertex Paint específico. Comprobación propuesta: Mostrar perfil y canales acreditados, no atribuir significado universal.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:63): E: P147/P164: perfil Vertex Paint específico.
- Caso de contraste: Mostrar perfil y canales acreditados, no atribuir significado universal.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-081 — AIN-19E
- Obligación original: Validación de canales de Vertex Paint.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19E.md`:108 — - **RC-081 (D)** — P147/P164: reglas por shader requieren evidencia. Comprobación propuesta: Canal acreditado se valida; desconocido no genera falso error.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:64): D: P147/P164: reglas por shader requieren evidencia.
- Caso de contraste: Canal acreditado se valida; desconocido no genera falso error.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-082 — AIN-19E
- Obligación original: Configuración independiente de Segment, Node y LOD.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19E.md`:109 — - **RC-082 (E)** — P139–140/P148: configuración independiente. Comprobación propuesta: Editar LOD sin modificar Segment/Node; conservar vínculos explícitos.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:65): E: P139–140/P148: configuración independiente.
- Caso de contraste: Editar LOD sin modificar Segment/Node; conservar vínculos explícitos.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-085 — AIN-19E
- Obligación original: Inspector de Vertex Paint RGBA.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19E.md`:110 — - **RC-085 (D)** — P147/P164: interpretación RGBA contextual. Comprobación propuesta: Mostrar cuatro canales y significados solo acreditados por perfil.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:66): D: P147/P164: interpretación RGBA contextual.
- Caso de contraste: Mostrar cuatro canales y significados solo acreditados por perfil.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-087 — AIN-19E
- Obligación original: Estimación de presupuesto de texturas.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19E.md`:111 — - **RC-087 (P)** — P149: complejidad informativa, sin presupuesto universal. Comprobación propuesta: Mostrar dimensiones y estimación con método, unidad y origen; no declarar presupuesto obligatorio.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:67): P: P149: complejidad informativa, sin presupuesto universal.
- Caso de contraste: Mostrar dimensiones y estimación con método, unidad y origen; no declarar presupuesto obligatorio.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): RC estimación de texturas; P149 indicadores sin presupuestos universales. — Método, unidad y origen son detalle candidato útil; no imponer presupuesto, fórmula o umbral universal.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-030 — AIN-19F
- Obligación original: Presets de Markings.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19F.md`:86 — - **RC-030 (E)** — RAT-03/P28/P146: preset distinto de instancia, IMT no requerido. Comprobación propuesta: Aplicar preset y conservar parámetros/procedencia; salida longitudinal en _d.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:72): E: RAT-03/P28/P146: preset distinto de instancia, IMT no requerido.
- Caso de contraste: Aplicar preset y conservar parámetros/procedencia; salida longitudinal en _d.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-039 — AIN-19F
- Obligación original: Anclajes relativos y absolutos para Markings.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19F.md`:87 — - **RC-039 (P)** — RAT-03/P103/P122: referencia y marco explícitos. Comprobación propuesta: Cambiar geometría anfitriona: anclaje relativo sigue referencia; absoluto conserva coordenadas en marco declarado.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:73): P: RAT-03/P103/P122: referencia y marco explícitos.
- Caso de contraste: Cambiar geometría anfitriona: anclaje relativo sigue referencia; absoluto conserva coordenadas en marco declarado.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): B y RAT-03 anclajes relativos/absolutos; P103/122 marco explícito, P28/146 marcas. — Relativo sigue referencia, absoluto conserva coordenadas en marco declarado; no inferir API nativa ni algoritmo de transformación.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-088 — AIN-19G
- Obligación original: Diferenciar recursos obligatorios, opcionales y autogenerados.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-19G.md`:56 — - **RC-088 (D)** — P144/P157/P159: obligatorio, opcional y autogenerado solo acreditados. Comprobación propuesta: Consultar inventario con estado desconocido; no asumir autogeneración o exigencia universal.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:74): D: P144/P157/P159: obligatorio, opcional y autogenerado solo acreditados.
- Caso de contraste: Consultar inventario con estado desconocido; no asumir autogeneración o exigencia universal.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-022 — AIN-21B
- Obligación original: Copia directa de parámetros al Asset Editor.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-21B.md`:103 — - **RC-022 (E)** — P81/P158: copia para acción manual, no automatización. Comprobación propuesta: Copiar valor aplicable, unidad y nombre raw con origen y revisión; faltante no sustituido por cero.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:81): E: P81/P158: copia para acción manual, no automatización.
- Caso de contraste: Copiar valor aplicable, unidad y nombre raw con origen y revisión; faltante no sustituido por cero.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-034 — AIN-21B
- Obligación original: Panel de transferencia al Asset Editor.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-21B.md`:104 — - **RC-034 (E)** — P81/P158: panel manual con recursos aplicables. Comprobación propuesta: Abrir panel por familia/revisión; mostrar campos y archivos acreditados, no importar ni generar CRP.
- Dictamen R3 (AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:82): E: P81/P158: panel manual con recursos aplicables.
- Caso de contraste: Abrir panel por familia/revisión; mostrar campos y archivos acreditados, no importar ni generar CRP.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-006 — AIN-22A
- Obligación original: Vértices, cotas y coordenadas consultables.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-22A.md`:197 — - **RC-006 (P)** — P103/P107/P108/P137: coordenadas requieren marco y cuatro niveles de detalle. Comprobación propuesta: Seleccionar vértice/cota en XZ, XY, YZ; mostrar origen, unidad, marco y D1 general/D2 componentes/D3 funcional/D4 producción; dato exacto intacto.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:22): P: P103/P107/P108/P137: coordenadas requieren marco y cuatro niveles de detalle.
- Caso de contraste: Seleccionar vértice/cota en XZ, XY, YZ; mostrar origen, unidad, marco y D1 general/D2 componentes/D3 funcional/D4 producción; dato exacto intacto.
- R4.5 (`R4_5E_CONTRASTE_LITERAL.md`): 22A — R:45–51; T 01723 (UX-06), 05144 (CV01/03), 05157/05166 (P103/107/108), 05223/05231 (P122), 05478/05490 (P137); R3-D:22 — Coordenadas y cotas consultables con origen/referencia explícitos; X transversal, Y longitudinal, Z vertical (P122 corrige P102); precisión visual no cambia dato exacto; cuatro niveles de cotas. — P: consultar vértice/cota en XZ, XY, YZ y D1 general/D2 componentes/D3 funcional/D4 producción, según aplicabilidad. D: origen y signo concretos si no acreditados; no imponer transformación ni alterar raw nativo.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-059 — AIN-22A
- Obligación original: Separar geometría, apariencia y máscaras.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-22A.md`:198 — - **RC-059 (P)** — P100/P105/P106: separar representación, no solo alternar apariencia. Comprobación propuesta: Alternar físico, funcional, mesh, envolventes y máscaras según aplicabilidad; no crear geometría no definida.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:23): P: P100/P105/P106: separar representación, no solo alternar apariencia.
- Caso de contraste: Alternar físico, funcional, mesh, envolventes y máscaras según aplicabilidad; no crear geometría no definida.
- R4.5 (`R4_5E_CONTRASTE_LITERAL.md`): 22A — R:469–475; T 02567 (UX-59), 05157/05166 (P100/105/106), 05144 (CV04/05/07), 05478/05490 (P144/164); R3-D:23 — Separar geometría, apariencia y máscaras; representación técnica, funcional, producción y presentación; físico, funcional, mesh y envolventes diferenciados; capas aplicables no inventan geometría. — P: alternar capas sin alterar modelo; no se deduce que cada familia tenga todas las capas. D: interpretación de máscara/Alpha según shader y evidencia; no fabricar visuales ni simular efectos desconocidos.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-060 — AIN-22A
- Obligación original: Visualización independiente de máscaras.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-22A.md`:199 — - **RC-060 (E)** — P106/P144: máscara disponible separada de textura/geometría. Comprobación propuesta: Activar máscara acreditada sin alterar ambas; ausencia o desconocido explícitos.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:24): E: P106/P144: máscara disponible separada de textura/geometría.
- Caso de contraste: Activar máscara acreditada sin alterar ambas; ausencia o desconocido explícitos.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-073 — AIN-22A
- Obligación original: Interpretación contextual de Alpha.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-22A.md`:200 — - **RC-073 (D)** — P106/P144/P164: Alpha carece de interpretación universal. Comprobación propuesta: Comparar dos shaders/contextos, mostrar interpretación acreditada o desconocida sin deducir efecto.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:25): D: P106/P144/P164: Alpha carece de interpretación universal.
- Caso de contraste: Comparar dos shaders/contextos, mostrar interpretación acreditada o desconocida sin deducir efecto.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-083 — AIN-22A
- Obligación original: Representación contextual de máscaras Alpha.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-22A.md`:201 — - **RC-083 (D)** — P106/P144/P164: representación de Alpha condicionada por perfil. Comprobación propuesta: Mostrar canal acreditado o ausencia de evidencia; no simular efectos no documentados.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:26): D: P106/P144/P164: representación de Alpha condicionada por perfil.
- Caso de contraste: Mostrar canal acreditado o ausencia de evidencia; no simular efectos no documentados.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.

## RC-099 — AIN-22A
- Obligación original: Diferenciar simetría geométrica y funcional.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-22A.md`:202 — - **RC-099 (E)** — P72/P105: simetría física vs funcional. Comprobación propuesta: Dos secciones físicas simétricas con carriles asimétricos; estados distintos y geometría intacta.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:27): E: P72/P105: simetría física vs funcional.
- Caso de contraste: Dos secciones físicas simétricas con carriles asimétricos; estados distintos y geometría intacta.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-100 — AIN-22A
- Obligación original: Mostrar el límite entre sentidos independientemente del eje geométrico.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-22A.md`:203 — - **RC-100 (E)** — P105/P106: X0 no equivale al límite sentidos. Comprobación propuesta: Mostrar ambos ejes en sección asimétrica, consultar valores sin coincidir por defecto.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:28): E: P105/P106: X0 no equivale al límite sentidos.
- Caso de contraste: Mostrar ambos ejes en sección asimétrica, consultar valores sin coincidir por defecto.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-033 — AIN-23
- Obligación original: Thumbnails derivados del modelo.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-23.md`:112 — - **RC-033 (E)** — P116/P117/P119: derivar de revisión concreta. Comprobación propuesta: Solicitar thumbnail de A tras editar B; identifica modelo/versiones de A, no resultado de revisión activa equivocada.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:41): E: P116/P117/P119: derivar de revisión concreta.
- Caso de contraste: Solicitar thumbnail de A tras editar B; identifica modelo/versiones de A, no resultado de revisión activa equivocada.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-094 — AIN-23
- Obligación original: Perfiles de representación de miniaturas.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-23.md`:113 — - **RC-094 (E)** — RAT-03/P116–118: plantilla/perfil distintos de modelo. Comprobación propuesta: Cambiar perfil conservando fuente/revisión, geometría y tamaño nativo; plantilla por familia.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:42): E: RAT-03/P116–118: plantilla/perfil distintos de modelo.
- Caso de contraste: Cambiar perfil conservando fuente/revisión, geometría y tamaño nativo; plantilla por familia.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-097 — AIN-23
- Obligación original: Identidad gráfica configurable por proyecto.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-23.md`:114 — - **RC-097 (P)** — RAT-03/P123–132: paletas separadas, regionalidad, procedencia; HEX no aprobados. Comprobación propuesta: Cambiar identidad gráfica sin cambiar función, geometría ni título; registrar recursos gráficos y licencia/versión.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:43): P: RAT-03/P123–132: paletas separadas, regionalidad, procedencia; HEX no aprobados.
- Caso de contraste: Cambiar identidad gráfica sin cambiar función, geometría ni título; registrar recursos gráficos y licencia/versión.
- R4.5 (`R4_5E_CONTRASTE_LITERAL.md`): 23 — R:773–779; T 03123 (UX-97), 05223/05231 (P123–132); B §RC-097; RAT-03; R3-D:43 — Identidad gráfica configurable dentro de la resolución comunicada; paletas material/función/técnica/interfaz, variaciones regionales, procedencia/licencia/versión; mantener geometría y semántica. — P: variar presentación sin cambiar función, geometría o título por esa sola acción; no impedir edición explícita separada. D: HEX, alcance granular de override y símbolos definitivos no fijados; prototipo P132. No convertir el caso de B en nueva ratificación.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-018 — AIN-26A
- Obligación original: Comparación visual entre revisiones.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-26A.md`:88 — - **RC-018 (E)** — RAT-02/P119/P135: comparación aprobada; layout abierto. Comprobación propuesta: Comparar visualmente dos revisiones, identificar cambios; ninguna se modifica.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:58): E: RAT-02/P119/P135: comparación aprobada; layout abierto.
- Caso de contraste: Comparar visualmente dos revisiones, identificar cambios; ninguna se modifica.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-095 — AIN-26A
- Obligación original: Vista previa simultánea de recursos gráficos.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-26A.md`:89 — - **RC-095 (P)** — RAT-03/R6: propietario único 26A, 25E integración, S05 soporte de presentación. Comprobación propuesta: Mostrar thumbnail y tooltip simultáneos con revisión, plantilla y origen; abrir vista no regenera ni modifica; discrepancia visible.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:59): P: RAT-03/R6: propietario único 26A, 25E integración, S05 soporte de presentación.
- Caso de contraste: Mostrar thumbnail y tooltip simultáneos con revisión, plantilla y origen; abrir vista no regenera ni modifica; discrepancia visible.
- R4.5 (`R4_5E_CONTRASTE_LITERAL.md`): 26A — R:757–763 (dueño histórico 25E); T 03123 (UX-95), 05157/05166 (P117/119); B §RC-095/R6; RAT-03/R6; ticket AIN-26A §RC-095; R3-D:59 — R6 ratificada prevalece: 26A dueño único del contrato común de preview simultánea, identifica fuentes/revisiones; S05 presenta, 25E integra Props/Decals, 23/auxiliares proveedores; sin nuevas aristas. — P: IDs de plantilla, aviso discrepancia, abrir sin regenerar ni modificar son detalles de contraste B/R3-D, no ratificados autónomamente; no reubicar propietario en 25E ni exigir layout/panel específico.
- R6 prevalece: 26A propietario; S05 soporte; 25E integración; 23 y auxiliares proveedores.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.

## RC-102 — AIN-26A
- Obligación original: Diferenciar creación de candidato y edición de candidato existente.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-26A.md`:90 — - **RC-102 (E)** — P73/P79/P135: creación vs revisión. Comprobación propuesta: Crear AS nuevo; editar existente conserva AS y crea revisión solo al confirmar; cancelación intacta.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:60): E: P73/P79/P135: creación vs revisión.
- Caso de contraste: Crear AS nuevo; editar existente conserva AS y crea revisión solo al confirmar; cancelación intacta.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-098 — AIN-26C
- Obligación original: Regeneración selectiva de recursos.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-26C.md`:78 — - **RC-098 (E)** — P119/P161: regeneración selectiva y dependencia. Comprobación propuesta: Modificar recurso, identificar solo salidas relacionadas; conservar otros archivos/versiones.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:65): E: P119/P161: regeneración selectiva y dependencia.
- Caso de contraste: Modificar recurso, identificar solo salidas relacionadas; conservar otros archivos/versiones.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-044 — AIN-27
- Obligación original: Exportación de configuraciones reutilizables.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-27.md`:90 — - **RC-044 (E)** — RAT-03/P135/P156: biblioteca reusable distinta de paquete. Comprobación propuesta: Exportar configuración con esquema/identidad/versión origen; recuperar sin sobrescribir maestro silenciosamente.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:68): E: RAT-03/P135/P156: biblioteca reusable distinta de paquete.
- Caso de contraste: Exportar configuración con esquema/identidad/versión origen; recuperar sin sobrescribir maestro silenciosamente.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## RC-057 — AIN-27
- Obligación original: Configuraciones serializadas y versionadas.
- Ticket: `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-27.md`:91 — - **RC-057 (E)** — P135/P155: serialización versionada. Comprobación propuesta: Recuperar valores y versión exacta; faltantes permanecen explícitos.
- Dictamen R3 (AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:69): E: P135/P155: serialización versionada.
- Caso de contraste: Recuperar valores y versión exacta; faltantes permanecen explícitos.
- Disposición RI-07: equivalencia documental según dictamen previo, sin certificación funcional.

## Resultado
{'P': 45, 'D': 19, 'E': 40}
Precisiones RC R4.5 enlazadas: 45. RI-07 abierto: falta resolver la disposición de brechas y contrastar CV/CP/RI y capacidades sin ID.
