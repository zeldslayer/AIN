# RI-07 — disposición residual RC

Se conservan los dictámenes previos: 45 P y 19 D. Esta disposición no ratifica escenarios ni modifica tickets.

## RC-001 — AIN-S02
- Brecha/condición: P: equivalencia de dos propiedades no demuestra identidad por entidad+nombre ni uso por todos los consumidores.
- Obligación original: Diccionario central de nomenclatura.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P68 (04683/04715): diccionario centralizado utilizado por inspector, diagnósticos, ayudas y fichas; P87 (04997/05003): entidad y nombre. — Restituir ambos núcleos; consulta cruzada y colisión de nombres son casos observables congruentes, no requisitos de arquitectura.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-025 — AIN-S02
- Brecha/condición: P: enlace a definición no demuestra separación literal/traducción/interpretación.
- Obligación original: Ayuda contextual y glosario.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P85–88 (04997/05003): literal inglés, separación descripción/traducción/interpretación/observación y distinción de ausencia de tooltip. — Caso congruente en esos aspectos; no exige traducir una descripción inexistente ni fija diseño de ayuda.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-038 — AIN-S02
- Brecha/condición: P: distinguir unidad y procedencia no exige conservar raw, flags ni opciones ambiguas.
- Obligación original: Diccionario de parámetros nativos y derivados.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04997/05003 P85–97: conservar descripciones, identidad, donantes no verificados, flags, opciones ambiguas y separación de tags. PropertiesC.txt líneas 97–103 repite WaitingPath. — Conservar literal y ambigüedad; no afirmar que las dos opciones tienen identidades internas distintas. Comparación nativo/derivado es escenario, no formato obligatorio.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-062 — AIN-S02
- Brecha/condición: D: caso presupone dependencia de Map Theme que debe acreditarse.
- Obligación original: Identificación de superficies dependientes del Map Theme.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-096 — AIN-S02
- Brecha/condición: P: conversión acreditada sin caso de falta de factor ni conservación raw; resolución aprobada dentro de alcance comunicado.
- Obligación original: Unidades métricas y unidades del juego.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 03967 ratifica P25 (Measurement System independiente); P68/87 ratificados; CP13 conserva nombres nativos. B RC-096 y RAT-03: unidades duales, conversión documentada. — Mostrar unidades y fuente cuando exista; desconocido si falta factor. No imponer conversión universal ni redondeo; CP13 por sí solo no exige conservar raw numérico.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-010 — AIN-S03
- Brecha/condición: P: duplicar/reflejar seleccionados no comprueba edición múltiple y original intacto en la duplicación.
- Obligación original: Duplicación, reflexión y edición múltiple.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P72/73 y 05490 P142: reflexión independiente de inversión funcional e historial separado. B RC-010/RAT-02 aprueba duplicación y edición múltiple. — Casos separados, originales conservados y lote limitado a selección según B; no fijar gestos, mecanismo de selección o transacción interna.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-011 — AIN-S03
- Brecha/condición: P: deshacer/rehacer valor no distingue historial persistido de edición.
- Obligación original: Deshacer y rehacer.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P73 (04683/04715): diferenciar Undo/Redo de historial de revisiones persistidas. — Caso de edición y confirmación congruente; no define política de historial publicado ni mecanismo de almacenamiento.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-045 — AIN-S03
- Brecha/condición: P: rechazo de reordenamiento incompatible cubre negativo pero no entrega de ajuste explícito.
- Obligación original: Reordenamiento visual con validación previa.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P74/76: ajustes autorizados y diagnóstico con gravedad/alcance. B RC-045/RAT-03: prevalidar reordenamiento incompatible e informar antes de confirmar, original intacto. — Caso válido complementario, no exigir algoritmo de reordenamiento ni diálogo específico; ajuste solo con autorización.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-090 — AIN-S03
- Brecha/condición: P: preservar dirección tras reflexión física no prueba operación inversa ni diferencia de orientación nativa/mesh.
- Obligación original: Separar inversión física y funcional.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P72 y 05490 P142: cuatro operaciones conceptualmente distintas. — Reflexión sin inversión y acción funcional explícita congruentes; no inferir orientación nativa ni mesh. No exigir que todas las familias soporten las cuatro operaciones.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-014 — AIN-S04
- Brecha/condición: P: localizar entidad y motivo omite gravedad, revisión y alcance de bloqueo.
- Obligación original: Diagnósticos navegables.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P76 y 05166 P114: navegación, gravedad, alcance de bloqueo y señales no exclusivamente cromáticas; CV10. — Entidad y motivo, gravedad y alcance respaldados. Identificador de revisión y nivel en cada diagnóstico son detalles candidatos; no imponerlos universalmente.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-041 — AIN-S04
- Brecha/condición: P: etiquetas no bastan si se confunde dependencia con verificación.
- Obligación original: Indicadores Vanilla/DLC/Mod/No verificado.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P69 y 05003 P92/97: estado, aplicabilidad, evidencia y prohibición de bloquear por hipótesis. RC-041 obligación histórica: indicadores Vanilla/DLC/Mod/No verificado. — Separar categorías de dependencia y evidencia; no deducir obligatoriedad de presencia. Granularidad por revisión no se deduce de P69/92/97 solos; P160 aplica a verificaciones.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-046 — AIN-S04
- Brecha/condición: P: previsualización genérica omite consecuencias desconocidas y cancelación.
- Obligación original: Previsualización de consecuencias antes de aplicar cambios.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P74/76; B RC-046/RAT-03: mostrar consecuencias conocidas, dimensiones/diagnósticos y desconocidos antes de confirmar; cancelar intacto. — Previsualización respaldada en alcance comunicado; diff es forma candidata, no formato obligatorio ni predicción de efectos desconocidos.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-066 — AIN-S04
- Brecha/condición: D: no existe lista universal demostrada de exclusiones superficiales.
- Obligación original: Exclusión mutua de efectos de superficie.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-076 — AIN-S04
- Brecha/condición: D: coincidencia geométrica no demuestra incompatibilidad funcional.
- Obligación original: Advertencias de superficies coincidentes.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-104 — AIN-S04
- Brecha/condición: P: distinguir indicadores sin registrar procedencia y condición de obligatoriedad.
- Obligación original: Diferenciar dependencias detectadas y dependencias obligatorias.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P69, 05003 P97 y 05490 P159; B RC-104/RAT-03: separar detección y obligatoriedad acreditada, desconocido permanece desconocido. CP12 prohíbe inventar valores. — Bloqueo limitado a obligación incumplida acreditada, no a mera detección. No fijar representación ni exigir inferencia de DLC/mod.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-004 — AIN-S05
- Brecha/condición: P: redimensionamiento no verifica ocultar/restaurar ni contexto permanente.
- Obligación original: Espacio de trabajo con paneles redimensionables.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P66 (04683/04715): paneles redimensionables y ocultables, contexto permanente del candidato. — Ocultar/restaurar/redimensionar comprueba núcleo; familia siempre visible no se desprende literalmente de P66, conservar como detalle candidato.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-005 — AIN-S05
- Brecha/condición: P: alternar una capa no demuestra aplicabilidad a cada familia.
- Obligación original: Capas gráficas independientes.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P70 (04683/04715): capas configurables según familia y contexto; P106 (05157/05166): 16 capas según aplicabilidad. — Alternar en Roads y auxiliar es muestra, no cobertura de todas las familias. No exigir una presentación concreta de no aplicabilidad.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-008 — AIN-S05
- Brecha/condición: P: zoom+ajuste no cubre desplazamiento, indicador de escala y cuadrícula del contrato visual.
- Obligación original: Zoom, desplazamiento y ajuste a selección.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P71 (04683/04715): zoom, desplazamiento, encuadre y exageración sin alterar datos; P110 (05157/05166): zoom, pan, encuadre, cuadrícula y escala. — Núcleo congruente; encuadre específicamente de selección y persistencia de selección lógica son detalles del caso, no texto literal P110.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-009 — AIN-S05
- Brecha/condición: P: escala visual sin etiqueta de exageración deja ambigua medida.
- Obligación original: Escala vertical configurable.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P71 (04683/04715) y P111 (05157/05166): exageración vertical sin alterar datos, identificada explícitamente. — Cotas constantes e identificación respaldadas; retorno a proporcional es escenario de prueba, no obligación autónoma de control específico.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-024 — AIN-S05
- Brecha/condición: P: DPI usable no equivale a accesibilidad completa; sin umbrales numéricos aprobados.
- Obligación original: Accesibilidad y escalado DPI.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P66 y 05166 P114; CV10; B RC-024/RAT-03: DPI usable y señales no cromáticas. — Cambio DPI y controles/textos utilizables respaldados; no imponer matriz de DPI ni certificación de accesibilidad numérica.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-020 — AIN-S06
- Brecha/condición: P: legibilidad sin verificar advertencias no cromáticas ni contenido.
- Obligación original: Temas claro y oscuro.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P80 y 05166 P112 (paleta adaptable, corrección colores de calzadas), P114; B RC-020/RAT-02: claro/oscuro sin cambiar candidato, advertencias distinguibles. — Caso congruente; colores exactos no ratificados. No imponer diseño de paleta.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-021 — AIN-S06
- Brecha/condición: P: recuperar una preferencia no comprueba aislamiento respecto al candidato.
- Obligación original: Persistencia de preferencias de interfaz.
- R4.5 (`R4_5A_CONTRASTE_LITERAL.md`): P80 (04683/04715): preferencias diferenciadas por ámbito. — Restauración tras reapertura es caso candidato; P80 por sí solo no establece persistencia de cada preferencia. Mantener separación de revisión y preferencia, sin ampliar alcance.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-026 — AIN-S06
- Brecha/condición: P: editar y confirmar omite cancelar y diferencia borrador/revisión.
- Obligación original: Indicador de cambios sin confirmar.
- R4.5 (`R4_5B_CONTRASTE_LITERAL.md`): T 04715 P73/79; B RC-026/RAT-03; R7.1 C1/C4: indicador distingue borrador y revisión, confirmación/cancelación coherentes. — Vinculante en alcance R7.1; no promover revisión por indicador ni exigir almacenamiento nuevo; historial confirmado preservado.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-042 — AIN-05
- Brecha/condición: P: caso genérico de redistribución omite orden de preferencia y consentimiento.
- Obligación original: Distribución controlada del espacio disponible.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): RC distribución controlada; US-020 CA prioriza aceras/mobiliario/arbolado/parking/mediana, arcén último; P74. — Propuesta autorizada, nunca ajuste automático de carril; no inventar orden estricto entre elementos preferidos.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-092 — AIN-05
- Brecha/condición: P: RAT-03 alcance comunicado; cambiar incremento no es redondear precisión.
- Obligación original: Incrementos dimensionales configurables.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 incremento configurable, P74/P108 precisión visual independiente. — Cambio de incremento no cambia dimensión hasta edición; no fijar incremento, redondeo o algoritmo.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-029 — AIN-08A
- Brecha/condición: P: RAT-03 compositor no implica drag/drop obligatorio; caso no separa geometrías.
- Obligación original: Compositor visual.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 composición compatible, geometrías física/funcional distintas; P105. — Composición sin alterar ajenos; drag/drop no obligatorio; no confundir dominio con renderizado.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-036 — AIN-08A
- Brecha/condición: P: RAT-03 caso dice usuarios permitidos pero requiere respaldo nativo.
- Obligación original: Identificación explícita de usuarios de Shared Lanes.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 usuarios documentados; P105/CV04. — Etiquetar usuarios acreditados; desconocido no equivale a prohibido ni permitido.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-055 — AIN-08A
- Brecha/condición: D: principal/excepción distingue función, pero soporte nativo por combinación no demostrado.
- Obligación original: Dirección principal y excepciones funcionales.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-031 — AIN-08C
- Brecha/condición: P: P77/152 recurso y colocación no agotan preset/instancia definida.
- Obligación original: Presets de Props.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): RC presets; P77 definiciones/presets/instancias/procedencia y P152. — Distinguir recurso y colocación; dos instancias son escenario analítico, no cardinalidad obligatoria ni esquema de almacenamiento.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-040 — AIN-08C
- Brecha/condición: P: P103/122 coordenadas locales/globales necesitan origen/unidades; no reinterpretar offsets.
- Obligación original: Coordenadas locales y globales de Props.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): RC coordenadas locales/globales; P103/P122. — Identificar origen y referencia; no transformar offsets sin evidencia; unidades según contrato, no fórmula universal.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-053 — AIN-08C
- Brecha/condición: P: RAT-03 presentación por categoría no acredita propiedades nativas.
- Obligación original: Inspector especializado por categoría de Prop.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 inspector por categoría; P87/P152. — Campos aplicables y desconocidos; no certificar propiedades nativas por categoría sin evidencia.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-023 — AIN-08D
- Brecha/condición: P: P69/85–89 procedencia no solo introducido/derivado.
- Obligación original: Indicadores de procedencia de datos.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): RC indicadores de procedencia; P69/P86/P88/P89. — Distinguir introducido, derivado y donante, conservar desconocido; no exigir taxonomía cerrada ni sustituir desconocido por cero.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-049 — AIN-08D
- Brecha/condición: P: case distingue campos pero falta efecto de editar uno; P122/RAT-03.
- Obligación original: Distinguir Surface Elevation de Lane Vertical Offset.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 superficie física y VerticalOffset independientes; P122. — Edición no altera silenciosamente el otro campo; no excluir relaciones explícitas acreditadas.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-051 — AIN-08D
- Brecha/condición: P: RAT-03 predeterminado no universal; caso carece del desconocido.
- Obligación original: Distinguir ancho predeterminado y personalizado.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 default y personalizado; P69/P89. — Default acreditado o desconocido; no inventar valor universal.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-054 — AIN-08D
- Brecha/condición: P: conversión visible bidireccional RAT-03; caso actual solo ida.
- Obligación original: Conversión visible km/h ↔ Speed Limit.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 conversión visible bidireccional, 50 km/h = 1.0 nominal; US-068. — Conservar nombre/unidad; no inferir velocidad legal ni precisión de redondeo.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-061 — AIN-08D
- Brecha/condición: D: disponibilidad de propiedad de superficie no demuestra comportamiento.
- Obligación original: Inspector de propiedades nativas de superficies.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-065 — AIN-08D
- Brecha/condición: D: shader cambia campos solo según perfil acreditado.
- Obligación original: Inspector dinámico según shader.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-071 — AIN-08D
- Brecha/condición: D: propiedades Wire dependen de evidencia.
- Obligación original: Inspector especializado para Wire.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-078 — AIN-08D
- Brecha/condición: D: default textura solo si evidencia, no regla universal.
- Obligación original: Visualización de valores predeterminados de texturas.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-079 — AIN-08D
- Brecha/condición: D: significado RGB Wire por canal no acreditado universalmente.
- Obligación original: Inspector RGB especializado para Wire.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-032 — AIN-09
- Brecha/condición: P: RAT-03 excepción local no concede override global entre familias.
- Obligación original: Configuración global y excepciones.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 proyección y excepciones locales; P75/P93/CV14. — Conservar excepción aplicable y mostrar diferencia; no override universal entre familias.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-056 — AIN-09
- Brecha/condición: P: comparar unidades comunes no explicita referencia y cotas locales.
- Obligación original: Comparación de dimensiones entre elevaciones.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): RC comparación de cotas en unidades comunes; P75/P115 y P103 referencias. — Comparar cotas aplicables con referencia explícita; C/PW/W no se extrapolan fuera dominio vial P54.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-084 — AIN-09
- Brecha/condición: P: RAT-03 superficie local no equivale independencia universal.
- Obligación original: Configuración de superficies por elevación.
- R4.5 (`R4_5C_CONTRASTE_LITERAL.md`): B y RAT-03 superficie local aplicable; P75/P93/P136/CV14. — Conservar otros niveles salvo proyección exigida; no independencia universal.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-035 — AIN-07A
- Brecha/condición: P: P26 exige función y tipo nativo, incluidos Props/Trees.
- Obligación original: Clasificación semántica de componentes.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): RC clasificación semántica; P26 función y tipo nativo, incluidos Props y Trees. — Conservar ambos ejes; dos funciones y dos tipos son ejemplo, no taxonomía exhaustiva.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-047 — AIN-17
- Brecha/condición: P: RAT-03: derivación expresa sin identidad/publicación mutable.
- Obligación original: Etiquetas automáticas derivadas del candidato.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): B y RAT-03 derivación de etiquetas; P58 autoridad WF-04. — Actualizar etiqueta pertinente sin renombrar publicación ni cambiar AS; algoritmo y momento de actualización no fijados.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-048 — AIN-17
- Brecha/condición: P: RAT-03/P72: posición, dirección y nombre independientes.
- Obligación original: Separar nombre, dirección y posición de componentes.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): B y RAT-03 independencia de nombre/dirección/posición; P72 distingue reflexión e inversión. — Mover sin mutar nombre o dirección semántica; no imponer esquema de campos ni prohibir edición explícita.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-080 — AIN-19A
- Brecha/condición: P: P26–27/P148/P152: tipo y función más independencia Embedded Building.
- Obligación original: Clasificación Mesh, Prop y Embedded Building.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): RC Mesh/Prop/Embedded Building; P26/27/148/152. — Clasificación dual y diseño/producción de Embedded Building independiente de asignación; no inferir formato nativo.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-103 — AIN-19A
- Brecha/condición: P: P135/P148/P157: inventario esperado por elevación existente y evidencia.
- Obligación original: Inventario de recursos esperados por elevación.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): RC inventario esperado por elevación; P135/148/157 y CP11. — Mostrar disponibilidad por variante existente; desconocido no es faltante acreditado; no crear elevaciones ni exigir LOD universal.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-063 — AIN-19D
- Brecha/condición: D: P143–144/P164: compatibilidad por combinación depende de prueba.
- Obligación original: Matriz de compatibilidad de texturas por nivel y modelo.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-068 — AIN-19D
- Brecha/condición: D: P144/P157/P164: validación solo acreditada.
- Obligación original: Validación de compatibilidad de texturas.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-074 — AIN-19D
- Brecha/condición: D: P144/P157 y 05490: reglas condicionales; _c/_i no exigibles Networks.
- Obligación original: Diferenciar texturas obligatorias y opcionales.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-075 — AIN-19D
- Brecha/condición: D: P69/P144/P157: ausencia no es valor explícito ni default probado.
- Obligación original: Distinguir texturas ausentes y valores explícitos.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-086 — AIN-19D
- Brecha/condición: D: P144/P149/P164: resolución medida no acredita límite técnico.
- Obligación original: Validación de resolución de texturas.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-081 — AIN-19E
- Brecha/condición: D: P147/P164: reglas por shader requieren evidencia.
- Obligación original: Validación de canales de Vertex Paint.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-085 — AIN-19E
- Brecha/condición: D: P147/P164: interpretación RGBA contextual.
- Obligación original: Inspector de Vertex Paint RGBA.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-087 — AIN-19E
- Brecha/condición: P: P149: complejidad informativa, sin presupuesto universal.
- Obligación original: Estimación de presupuesto de texturas.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): RC estimación de texturas; P149 indicadores sin presupuestos universales. — Método, unidad y origen son detalle candidato útil; no imponer presupuesto, fórmula o umbral universal.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-039 — AIN-19F
- Brecha/condición: P: RAT-03/P103/P122: referencia y marco explícitos.
- Obligación original: Anclajes relativos y absolutos para Markings.
- R4.5 (`R4_5D_CONTRASTE_LITERAL.md`): B y RAT-03 anclajes relativos/absolutos; P103/122 marco explícito, P28/146 marcas. — Relativo sigue referencia, absoluto conserva coordenadas en marco declarado; no inferir API nativa ni algoritmo de transformación.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-088 — AIN-19G
- Brecha/condición: D: P144/P157/P159: obligatorio, opcional y autogenerado solo acreditados.
- Obligación original: Diferenciar recursos obligatorios, opcionales y autogenerados.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-006 — AIN-22A
- Brecha/condición: P: P103/P107/P108/P137: coordenadas requieren marco y cuatro niveles de detalle.
- Obligación original: Vértices, cotas y coordenadas consultables.
- R4.5 (`R4_5E_CONTRASTE_LITERAL.md`): 22A — R:45–51; T 01723 (UX-06), 05144 (CV01/03), 05157/05166 (P103/107/108), 05223/05231 (P122), 05478/05490 (P137); R3-D:22 — Coordenadas y cotas consultables con origen/referencia explícitos; X transversal, Y longitudinal, Z vertical (P122 corrige P102); precisión visual no cambia dato exacto; cuatro niveles de cotas. — P: consultar vértice/cota en XZ, XY, YZ y D1 general/D2 componentes/D3 funcional/D4 producción, según aplicabilidad. D: origen y signo concretos si no acreditados; no imponer transformación ni alterar raw nativo.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-059 — AIN-22A
- Brecha/condición: P: P100/P105/P106: separar representación, no solo alternar apariencia.
- Obligación original: Separar geometría, apariencia y máscaras.
- R4.5 (`R4_5E_CONTRASTE_LITERAL.md`): 22A — R:469–475; T 02567 (UX-59), 05157/05166 (P100/105/106), 05144 (CV04/05/07), 05478/05490 (P144/164); R3-D:23 — Separar geometría, apariencia y máscaras; representación técnica, funcional, producción y presentación; físico, funcional, mesh y envolventes diferenciados; capas aplicables no inventan geometría. — P: alternar capas sin alterar modelo; no se deduce que cada familia tenga todas las capas. D: interpretación de máscara/Alpha según shader y evidencia; no fabricar visuales ni simular efectos desconocidos.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-073 — AIN-22A
- Brecha/condición: D: P106/P144/P164: Alpha carece de interpretación universal.
- Obligación original: Interpretación contextual de Alpha.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-083 — AIN-22A
- Brecha/condición: D: P106/P144/P164: representación de Alpha condicionada por perfil.
- Obligación original: Representación contextual de máscaras Alpha.
- Disposición RI-07: mantener condición de evidencia; no declarar equivalencia incondicional.
- Disposición propuesta: Mantener condición de evidencia específica; no certificar comportamiento ni sustituir desconocido.

## RC-097 — AIN-23
- Brecha/condición: P: RAT-03/P123–132: paletas separadas, regionalidad, procedencia; HEX no aprobados.
- Obligación original: Identidad gráfica configurable por proyecto.
- R4.5 (`R4_5E_CONTRASTE_LITERAL.md`): 23 — R:773–779; T 03123 (UX-97), 05223/05231 (P123–132); B §RC-097; RAT-03; R3-D:43 — Identidad gráfica configurable dentro de la resolución comunicada; paletas material/función/técnica/interfaz, variaciones regionales, procedencia/licencia/versión; mantener geometría y semántica. — P: variar presentación sin cambiar función, geometría o título por esa sola acción; no impedir edición explícita separada. D: HEX, alcance granular de override y símbolos definitivos no fijados; prototipo P132. No convertir el caso de B en nueva ratificación.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

## RC-095 — AIN-26A
- Brecha/condición: P: RAT-03/R6: propietario único 26A, 25E integración, S05 soporte de presentación.
- Obligación original: Vista previa simultánea de recursos gráficos.
- R4.5 (`R4_5E_CONTRASTE_LITERAL.md`): 26A — R:757–763 (dueño histórico 25E); T 03123 (UX-95), 05157/05166 (P117/119); B §RC-095/R6; RAT-03/R6; ticket AIN-26A §RC-095; R3-D:59 — R6 ratificada prevalece: 26A dueño único del contrato común de preview simultánea, identifica fuentes/revisiones; S05 presenta, 25E integra Props/Decals, 23/auxiliares proveedores; sin nuevas aristas. — P: IDs de plantilla, aviso discrepancia, abrir sin regenerar ni modificar son detalles de contraste B/R3-D, no ratificados autónomamente; no reubicar propietario en 25E ni exigir layout/panel específico.
- Disposición RI-07: mantener brecha del criterio base; precisión externa delimitada, no declarar equivalencia del ticket por presencia.
- Disposición propuesta: Mantener obligación original y precisión externa R4.5; equivalencia del criterio base no acreditada.

