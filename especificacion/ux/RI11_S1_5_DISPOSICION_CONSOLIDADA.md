# RI-11/S1.5 — Disposición individual consolidada de las reservas R9

**Estado:** trabajo de disposición documental completo; no es aceptación funcional ni eliminación de R9. S1.8 conserva auditoría y aceptación global. S1.6 no iniciada.

## Alcance y precedencia

Se complementa el registro parcial, que permanece intacto como antecedente. R9 ratificada, requisitos originales, correcciones y ratificaciones vigentes prevalecen: R4.5 delimita los casos candidatos, sin promoverlos a obligaciones autónomas. Se mantienen 129 identidades y propietarios R4.4 (96 P, 33 D); no se reasignan tickets ni se cambia grafo, SPEC, código, C01 previo o gates. El trabajo autorizado es disposición documental; cualquier detalle de prueba que exceda lo ratificado es escenario candidato, no nuevo criterio normativo. La integración en SPEC/tracker corresponde a S1.7.

- **30 remisiones:** coincidencia integral de la brecha con condición ya incorporada, no equivalencia de todo el criterio.
- **53 solapamientos:** condición existente complementada por el residuo original explícito; ninguno se descarta por similitud.
- **17 independientes:** obligación conservada separadamente; 13 documentales y 4 D con evidencia técnica aún exigible.
- **29 técnicas vinculadas:** obligación conservada con evidencia contextual delimitada; no se ha ejecutado prueba.
- Balance independiente: 96 P y 33 D (29 vinculadas + 4 independientes). Algunas P también exigen evidencias funcionales/contextuales. El cómputo D no significa que el resto esté verificado.

Cada fila/sección conserva fuente R9/R3, dueño, categoría y referencias previas; la remisión es a anexos de S1.2–4 donde corresponda. Se usa el cotejo R4.5 como límite de interpretación de P, no se ratifican sus escenarios candidatos. Para D, la evidencia futura deberá identificar revisión/asset, fuente, versión y contexto (AI/elevación/shader/DLC/mod según corresponda), resultado, límites y decisión del responsable. Si es insuficiente, mantener desconocido; no declarar efecto ni incompatibilidad. No dispensar un gate vigente ni bloquear por hipótesis. La evidencia puede compartirse sin fusionar identidades.

## Disposiciones individuales

### Capacidad sin ID S01
- **Dueño:** AIN-S01. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:11; AIN_WF-UX-08_R3A_Contraste_Transversal.md:11; RI07_CONTRASTE_RESIDUAL76.md (capacidad S01); RI11_S1_1_CONCILIACION_SEMANTICA.md:15.
- **Brecha:** P: caso de selección de familia no demuestra independencia de equipos de cálculo, división/familia/AI/shader.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:93 (P067); RI11_S1_2_CRITERIOS.md:307 (P101); RI11_S1_2_CRITERIOS.md:576 (P163); RI11_S1_3_CRITERIOS.md:185 (P136).
- **Disposición individual:** P54–56/P136: conservar cuatro divisiones y cinco editores, contratos familia/AI antes de geometría auxiliar; mantener AI y shader independientes. Comprobar que seleccionar otra familia no reutiliza sus cálculos ni modifica recursos ajenos.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-001
- **Dueño:** AIN-S02. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:12; AIN_WF-UX-08_R3A_Contraste_Transversal.md:12; R4_5A_CONTRASTE_LITERAL.md:7; RI11_S1_1_CONCILIACION_SEMANTICA.md:16.
- **Brecha:** P: equivalencia de dos propiedades no demuestra identidad por entidad+nombre ni uso por todos los consumidores.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:106 (P068); RI11_S1_2_CRITERIOS.md:265 (P087).
- **Disposición individual:** Consumidores y clave entidad+nombre son justamente las dos carencias; ambas condiciones incorporadas. Conservar condiciones originales y límites del contraste R4.5.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-025
- **Dueño:** AIN-S02. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:13; AIN_WF-UX-08_R3A_Contraste_Transversal.md:13; R4_5A_CONTRASTE_LITERAL.md:8; RI11_S1_1_CONCILIACION_SEMANTICA.md:17.
- **Brecha:** P: enlace a definición no demuestra separación literal/traducción/interpretación.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:244 (P085); RI11_S1_2_CRITERIOS.md:255 (P086).
- **Disposición individual:** Literal inglés y separación de cuatro clases cubren la carencia. Conservar condiciones originales y límites del contraste R4.5.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-038
- **Dueño:** AIN-S02. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:14; AIN_WF-UX-08_R3A_Contraste_Transversal.md:14; R4_5B_CONTRASTE_LITERAL.md:7; RI11_S1_1_CONCILIACION_SEMANTICA.md:18.
- **Brecha:** P: distinguir unidad y procedencia no exige conservar raw, flags ni opciones ambiguas.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:244 (P085); RI11_S1_2_CRITERIOS.md:255 (P086); RI11_S1_3_CRITERIOS.md:23 (P089); RI11_S1_3_CRITERIOS.md:77 (P096).
- **Disposición individual:** P85–96: conservar raw del donante, literal y procedencia; consultar flags y opciones duplicadas conservando ambas hasta acreditar identidad. No inferir distintos valores internos por duplicación del nombre.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-062
- **Dueño:** AIN-S02. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:15; AIN_WF-UX-08_R3A_Contraste_Transversal.md:15; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:19.
- **Brecha:** D: caso presupone dependencia de Map Theme que debe acreditarse.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:286 (P097); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Donante/prefab, Map Theme identificado y superficie, configuración comparable con/sin tema, resultado observado; dependencia solo si acreditada, no equiparar disponibilidad con efecto.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-096
- **Dueño:** AIN-S02. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:16; AIN_WF-UX-08_R3A_Contraste_Transversal.md:16; R4_5B_CONTRASTE_LITERAL.md:8; RI11_S1_1_CONCILIACION_SEMANTICA.md:20.
- **Brecha:** P: conversión acreditada sin caso de falta de factor ni conservación raw; resolución aprobada dentro de alcance comunicado.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:376 (P108).
- **Disposición individual:** RAT-03: mostrar valor y unidades duales con factor y fuente acreditados; sin factor, conversión desconocida y raw intacto. No confundir incremento/precisión ni imponer redondeo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-010
- **Dueño:** AIN-S03. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:17; AIN_WF-UX-08_R3A_Contraste_Transversal.md:18; R4_5B_CONTRASTE_LITERAL.md:9; RI11_S1_1_CONCILIACION_SEMANTICA.md:21.
- **Brecha:** P: duplicar/reflejar seleccionados no comprueba edición múltiple y original intacto en la duplicación.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:518 (P142).
- **Disposición individual:** RAT-02: duplicación conserva original; edición múltiple afecta solo selección; reflexión e inversión son operaciones distintas. Comprobar original y elementos no seleccionados intactos; no imponer gesto o transacción interna.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-011
- **Dueño:** AIN-S03. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:18; AIN_WF-UX-08_R3A_Contraste_Transversal.md:19; R4_5A_CONTRASTE_LITERAL.md:13; RI11_S1_1_CONCILIACION_SEMANTICA.md:22.
- **Brecha:** P: deshacer/rehacer valor no distingue historial persistido de edición.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:161 (P073).
- **Disposición individual:** Separación de historial confirmado y edición. Conservar condiciones originales y límites del contraste R4.5.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-045
- **Dueño:** AIN-S03. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:19; AIN_WF-UX-08_R3A_Contraste_Transversal.md:20; R4_5B_CONTRASTE_LITERAL.md:10; RI11_S1_1_CONCILIACION_SEMANTICA.md:23.
- **Brecha:** P: rechazo de reordenamiento incompatible cubre negativo pero no entrega de ajuste explícito.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:172 (P074).
- **Disposición individual:** RAT-03: prevalidar incompatibilidad de reordenamiento, informar efecto y ajuste antes de confirmar; sin autorización o al cancelar, conservar original. No imponer algoritmo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-090
- **Dueño:** AIN-S03. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:20; AIN_WF-UX-08_R3A_Contraste_Transversal.md:21; R4_5B_CONTRASTE_LITERAL.md:11; RI11_S1_1_CONCILIACION_SEMANTICA.md:24.
- **Brecha:** P: preservar dirección tras reflexión física no prueba operación inversa ni diferencia de orientación nativa/mesh.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:518 (P142).
- **Disposición individual:** Ambas operaciones y distinción mesh/orientación cubiertas conjuntamente. No exigir todas las operaciones en todas las familias.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-014
- **Dueño:** AIN-S04. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:21; AIN_WF-UX-08_R3A_Contraste_Transversal.md:22; R4_5B_CONTRASTE_LITERAL.md:12; RI11_S1_1_CONCILIACION_SEMANTICA.md:25.
- **Brecha:** P: localizar entidad y motivo omite gravedad, revisión y alcance de bloqueo.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:192 (P076); RI11_S1_2_CRITERIOS.md:275 (P092).
- **Disposición individual:** Regla, gravedad, revisión y alcance más hipótesis no bloqueantes. R4.5-B: revisión/nivel universal por diagnóstico son detalles candidatos; no imponerlos. P160 rige verificación por revisión.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-041
- **Dueño:** AIN-S04. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:22; AIN_WF-UX-08_R3A_Contraste_Transversal.md:23; R4_5B_CONTRASTE_LITERAL.md:13; RI11_S1_1_CONCILIACION_SEMANTICA.md:26.
- **Brecha:** P: etiquetas no bastan si se confunde dependencia con verificación.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:286 (P097).
- **Disposición individual:** Clasificar Vanilla/DLC/Mod independientemente de evidencia; registrar desconocido/no verificado, sin deducir dependencia obligatoria por mera presencia. P160 aplica a verificaciones de revisión concreta.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-046
- **Dueño:** AIN-S04. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:23; AIN_WF-UX-08_R3A_Contraste_Transversal.md:24; R4_5B_CONTRASTE_LITERAL.md:14; RI11_S1_1_CONCILIACION_SEMANTICA.md:27.
- **Brecha:** P: previsualización genérica omite consecuencias desconocidas y cancelación.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:192 (P076); RI11_S1_2_CRITERIOS.md:214 (P079).
- **Disposición individual:** RAT-03: antes de confirmar mostrar consecuencias conocidas (dimensiones, diagnósticos) y las desconocidas; cancelar sin mutación. Diff es candidato, no formato obligatorio.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-066
- **Dueño:** AIN-S04. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:24; AIN_WF-UX-08_R3A_Contraste_Transversal.md:26; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:28.
- **Brecha:** D: no existe lista universal demostrada de exclusiones superficiales.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:275 (P092); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Par de superficies y combinación concreta, regla/fuente nativa, entorno y resultado compatible/incompatible; caso no probado permanece hipótesis, no lista universal.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-076
- **Dueño:** AIN-S04. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:25; AIN_WF-UX-08_R3A_Contraste_Transversal.md:27; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:29.
- **Brecha:** D: coincidencia geométrica no demuestra incompatibilidad funcional.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:345 (P105); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Mismas geometrías coincidentes, dos superficies con función y regla identificadas, evidencia del efecto funcional; coincidencia sola no prueba incompatibilidad ni autoriza autocorrección.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-104
- **Dueño:** AIN-S04. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:26; AIN_WF-UX-08_R3A_Contraste_Transversal.md:28; R4_5B_CONTRASTE_LITERAL.md:15; RI11_S1_1_CONCILIACION_SEMANTICA.md:30.
- **Brecha:** P: distinguir indicadores sin registrar procedencia y condición de obligatoriedad.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:286 (P097).
- **Disposición individual:** RAT-03: indicar procedencia y distinguir detectado, obligatorio acreditado y desconocido; falta solo bloquea salida afectada si requisito acreditado. No deducir DLC/mod.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-004
- **Dueño:** AIN-S05. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:27; AIN_WF-UX-08_R3A_Contraste_Transversal.md:30; R4_5A_CONTRASTE_LITERAL.md:9; RI11_S1_1_CONCILIACION_SEMANTICA.md:31.
- **Brecha:** P: redimensionamiento no verifica ocultar/restaurar ni contexto permanente.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:73 (P065); RI11_S1_2_CRITERIOS.md:83 (P066).
- **Disposición individual:** Ventana y paneles con contexto, ocultar/restaurar. Conservar condiciones originales y límites del contraste R4.5.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-005
- **Dueño:** AIN-S05. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:28; AIN_WF-UX-08_R3A_Contraste_Transversal.md:31; R4_5A_CONTRASTE_LITERAL.md:10; RI11_S1_1_CONCILIACION_SEMANTICA.md:32.
- **Brecha:** P: alternar una capa no demuestra aplicabilidad a cada familia.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:128 (P070); RI11_S1_2_CRITERIOS.md:355 (P106).
- **Disposición individual:** Aplicabilidad de capas y ausencia de contenido ficticio. Conservar condiciones originales y límites del contraste R4.5.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-008
- **Dueño:** AIN-S05. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:29; AIN_WF-UX-08_R3A_Contraste_Transversal.md:32; R4_5A_CONTRASTE_LITERAL.md:11; RI11_S1_1_CONCILIACION_SEMANTICA.md:33.
- **Brecha:** P: zoom+ajuste no cubre desplazamiento, indicador de escala y cuadrícula del contrato visual.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:139 (P071); RI11_S1_2_CRITERIOS.md:396 (P110).
- **Disposición individual:** Desplazamiento, cuadrícula, escala y ausencia de mutación. Conservar condiciones originales y límites del contraste R4.5.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-009
- **Dueño:** AIN-S05. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:30; AIN_WF-UX-08_R3A_Contraste_Transversal.md:33; R4_5A_CONTRASTE_LITERAL.md:12; RI11_S1_1_CONCILIACION_SEMANTICA.md:34.
- **Brecha:** P: escala visual sin etiqueta de exageración deja ambigua medida.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:139 (P071); RI11_S1_2_CRITERIOS.md:407 (P111).
- **Disposición individual:** Exageración explícita y no modifica dimensiones. Conservar condiciones originales y límites del contraste R4.5.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-024
- **Dueño:** AIN-S05. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:31; AIN_WF-UX-08_R3A_Contraste_Transversal.md:34; R4_5B_CONTRASTE_LITERAL.md:16; RI11_S1_1_CONCILIACION_SEMANTICA.md:35.
- **Brecha:** P: DPI usable no equivale a accesibilidad completa; sin umbrales numéricos aprobados.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:429 (P114).
- **Disposición individual:** RAT-03: comprobar cambio DPI con controles/textos utilizables y señales no solo cromáticas; no fijar matriz DPI, umbral ni certificar accesibilidad integral.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-020
- **Dueño:** AIN-S06. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:32; AIN_WF-UX-08_R3A_Contraste_Transversal.md:38; R4_5B_CONTRASTE_LITERAL.md:17; RI11_S1_1_CONCILIACION_SEMANTICA.md:36.
- **Brecha:** P: legibilidad sin verificar advertencias no cromáticas ni contenido.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:429 (P114).
- **Disposición individual:** RAT-02: alternar claro/oscuro sin cambiar candidato; comprobar texto y advertencias distinguibles; no fijar HEX ni diseño de paleta.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-021
- **Dueño:** AIN-S06. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:33; AIN_WF-UX-08_R3A_Contraste_Transversal.md:39; R4_5A_CONTRASTE_LITERAL.md:14; RI11_S1_1_CONCILIACION_SEMANTICA.md:37.
- **Brecha:** P: recuperar una preferencia no comprueba aislamiento respecto al candidato.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:224 (P080).
- **Disposición individual:** Aislamiento por ámbito respecto al candidato/restauración. Conservar condiciones originales y límites del contraste R4.5.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-026
- **Dueño:** AIN-S06. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:34; AIN_WF-UX-08_R3A_Contraste_Transversal.md:40; R4_5B_CONTRASTE_LITERAL.md:18; RI11_S1_1_CONCILIACION_SEMANTICA.md:38.
- **Brecha:** P: editar y confirmar omite cancelar y diferencia borrador/revisión.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:214 (P079).
- **Disposición individual:** R7-C1–C5 explícitos; ejecución de gate no acreditada. R7.1 vinculante solo C1–C5; gate no ejecutado. No promover otros detalles del caso.
- **Estado:** Remisión documental; prueba futura del criterio existente. R7.1 vinculante solo C1–C5; resto candidato.

### US-019
- **Dueño:** AIN-05. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:35; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:15; R4_5C_CONTRASTE_LITERAL.md:7; RI11_S1_1_CONCILIACION_SEMANTICA.md:39.
- **Brecha:** P: P74 requiere distinguir modos ancho; CA solo dice ancho libre.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:172 (P074).
- **Disposición individual:** Conservar Free/Fixed diferenciados y ajustes autorizados; no cambia reglas históricas de zoning. Conservar restricciones históricas zoning y alcance Road.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### US-025
- **Dueño:** AIN-05. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:36; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:18; R4_5C_CONTRASTE_LITERAL.md:8; RI11_S1_1_CONCILIACION_SEMANTICA.md:40.
- **Brecha:** P: P142 diferencia reflexión geométrica, función, mesh y orientación nativa; CA no distingue.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:518 (P142).
- **Disposición individual:** Las cuatro operaciones quedan diferenciadas; las condiciones históricas de asimetría siguen. No garantizar espejo nativo, barrera universal ni ancho automático.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-042
- **Dueño:** AIN-05. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:37; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:21; R4_5C_CONTRASTE_LITERAL.md:9; RI11_S1_1_CONCILIACION_SEMANTICA.md:41.
- **Brecha:** P: caso genérico de redistribución omite orden de preferencia y consentimiento.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:172 (P074).
- **Disposición individual:** Consentimiento y orden de preferencia US-020 quedan explícitos, sin imponer orden entre preferidos. No imponer orden estricto entre elementos preferidos ni ajuste automático de carril.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-092
- **Dueño:** AIN-05. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:38; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:22; R4_5C_CONTRASTE_LITERAL.md:10; RI11_S1_1_CONCILIACION_SEMANTICA.md:42.
- **Brecha:** P: RAT-03 alcance comunicado; cambiar incremento no es redondear precisión.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:376 (P108).
- **Disposición individual:** RAT-03: cambiar incremento de edición configurable sin alterar dimensiones hasta edición efectiva; separar redondeo de visualización; no fijar incremento ni fórmula.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-028
- **Dueño:** AIN-06. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:39; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:24; R4_5C_CONTRASTE_LITERAL.md:11; RI11_S1_1_CONCILIACION_SEMANTICA.md:43.
- **Brecha:** P: CA Y vertical es histórico, sustituido por P122; altura física no es VerticalOffset nativo.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:467 (P122).
- **Disposición individual:** Ejes sustituidos y altura física distinta de VerticalOffset. P122 prevalece; no migrar raw ni reinterpretar VerticalOffset.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### US-029
- **Dueño:** AIN-06. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:40; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:25; R4_5C_CONTRASTE_LITERAL.md:12; RI11_S1_1_CONCILIACION_SEMANTICA.md:44.
- **Brecha:** P: mismo conflicto de eje P122.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:467 (P122).
- **Disposición individual:** Ejes y plano vigente, sin migrar raw. P122 prevalece; no universalizar número de lanes.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### US-047
- **Dueño:** AIN-08A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:41; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:27; R4_5C_CONTRASTE_LITERAL.md:13; RI11_S1_1_CONCILIACION_SEMANTICA.md:45.
- **Brecha:** P: P85–88 exigen literal, interpretación, procedencia y contexto; CA enumera campos sin ese estado.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:244 (P085); RI11_S1_2_CRITERIOS.md:255 (P086); RI11_S1_2_CRITERIOS.md:265 (P087); RI11_S1_3_CRITERIOS.md:14 (P088).
- **Disposición individual:** En inspector lane conservar campos y selectores documentados con literal, interpretación, traducción, evidencia contextual y desconocidos diferenciados; P088 cubre ausencia de tooltip. No inferir Mixed ni campos no acreditados.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-029
- **Dueño:** AIN-08A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:42; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:29; R4_5C_CONTRASTE_LITERAL.md:14; RI11_S1_1_CONCILIACION_SEMANTICA.md:46.
- **Brecha:** P: RAT-03 compositor no implica drag/drop obligatorio; caso no separa geometrías.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:297 (P100); RI11_S1_2_CRITERIOS.md:345 (P105).
- **Disposición individual:** RAT-03: compositor admite composición compatible preservando elementos ajenos; distinguir geometrías física/funcional; no imponer drag/drop ni equiparar geometría y render.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-036
- **Dueño:** AIN-08A. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:43; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:30; R4_5C_CONTRASTE_LITERAL.md:15; RI11_S1_1_CONCILIACION_SEMANTICA.md:47.
- **Brecha:** P: RAT-03 caso dice usuarios permitidos pero requiere respaldo nativo.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** RAT-03/R4.5-C: etiquetar usuarios acreditados y distinguir permitido, prohibido y desconocido; evidencia contextual por combinación, no deducir acceso de geometría.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-055
- **Dueño:** AIN-08A. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:44; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:32; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:48.
- **Brecha:** D: principal/excepción distingue función, pero soporte nativo por combinación no demostrado.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:286 (P097); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Combinación de lane, sentido principal/excepción y usuarios, prefab/AI y observación de soporte nativo; distinguir permiso documentado de representación, no invertir mesh.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### US-074
- **Dueño:** AIN-08B. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:45; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:35; R4_5C_CONTRASTE_LITERAL.md:16; RI11_S1_1_CONCILIACION_SEMANTICA.md:49.
- **Brecha:** P: P105–111 exportación sin contaminación de zoom, precisión/exageración; CA solo capas.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:139 (P071); RI11_S1_2_CRITERIOS.md:345 (P105); RI11_S1_2_CRITERIOS.md:355 (P106); RI11_S1_2_CRITERIOS.md:366 (P107); RI11_S1_2_CRITERIOS.md:376 (P108); RI11_S1_2_CRITERIOS.md:386 (P109); RI11_S1_2_CRITERIOS.md:396 (P110); RI11_S1_2_CRITERIOS.md:407 (P111).
- **Disposición individual:** Exportar PNG CS1 sin overlays ni efectos de zoom/exageración/precisión; conservar distintivos y exclusión de props ordinarios según CA. Comparar misma revisión con ajustes visuales distintos sin exigir píxel idéntico.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-063
- **Dueño:** AIN-08C. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:46; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:37; R4_5C_CONTRASTE_LITERAL.md:17; RI11_S1_1_CONCILIACION_SEMANTICA.md:50.
- **Brecha:** P: P122/P152–153 separan recurso, colocación, preset, condición y referencias; CA X/Y/Z sin marco explícito.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:320 (P103); RI11_S1_2_CRITERIOS.md:467 (P122); RI11_S1_3_CRITERIOS.md:221 (P152); RI11_S1_3_CRITERIOS.md:230 (P153).
- **Disposición individual:** P152/153 y P122: diferenciar recurso, colocación, condición, preset, marco y referencia. Conservar lane auxiliar sin sumar ancho y reglas históricas de giro/repetición/flags/paso útil; no inferir huella ni compatibilidad.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-031
- **Dueño:** AIN-08C. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:47; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:38; R4_5C_CONTRASTE_LITERAL.md:18; RI11_S1_1_CONCILIACION_SEMANTICA.md:51.
- **Brecha:** P: P77/152 recurso y colocación no agotan preset/instancia definida.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:202 (P077); RI11_S1_3_CRITERIOS.md:221 (P152).
- **Disposición individual:** P77/P152: consultar definición de preset, recurso, colocación, condición e instancia por separado, conservando procedencia; edición no fusiona entidades. No imponer cardinalidad ni almacenamiento.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-040
- **Dueño:** AIN-08C. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:48; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:39; R4_5C_CONTRASTE_LITERAL.md:19; RI11_S1_1_CONCILIACION_SEMANTICA.md:52.
- **Brecha:** P: P103/122 coordenadas locales/globales necesitan origen/unidades; no reinterpretar offsets.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:320 (P103); RI11_S1_2_CRITERIOS.md:467 (P122).
- **Disposición individual:** Marco local/global, origen, unidades y offset literal. Conservar condiciones originales y límites del contraste R4.5.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-053
- **Dueño:** AIN-08C. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:49; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:41; R4_5C_CONTRASTE_LITERAL.md:20; RI11_S1_1_CONCILIACION_SEMANTICA.md:53.
- **Brecha:** P: RAT-03 presentación por categoría no acredita propiedades nativas.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:286 (P097).
- **Disposición individual:** RAT-03/P87/P152: mostrar campos aplicables por categoría y contexto; correspondencia nativa exige fuente, desconocido explícito. No certificar propiedad por categoría.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-023
- **Dueño:** AIN-08D. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:50; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:43; R4_5C_CONTRASTE_LITERAL.md:21; RI11_S1_1_CONCILIACION_SEMANTICA.md:54.
- **Brecha:** P: P69/85–89 procedencia no solo introducido/derivado.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:244 (P085); RI11_S1_2_CRITERIOS.md:255 (P086); RI11_S1_2_CRITERIOS.md:265 (P087); RI11_S1_3_CRITERIOS.md:23 (P089).
- **Disposición individual:** Inspector distingue valor introducido, derivado y donante con origen; preservar raw y desconocido por P89; no cerrar taxonomía ni transformar falta en cero.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-049
- **Dueño:** AIN-08D. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:51; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:44; R4_5C_CONTRASTE_LITERAL.md:22; RI11_S1_1_CONCILIACION_SEMANTICA.md:55.
- **Brecha:** P: case distingue campos pero falta efecto de editar uno; P122/RAT-03.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:467 (P122).
- **Disposición individual:** Eje vigente, diferencia Surface Elevation/VerticalOffset y edición independiente explícitas. Conservar condiciones originales y límites del contraste R4.5.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-051
- **Dueño:** AIN-08D. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:52; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:45; R4_5C_CONTRASTE_LITERAL.md:23; RI11_S1_1_CONCILIACION_SEMANTICA.md:56.
- **Brecha:** P: RAT-03 predeterminado no universal; caso carece del desconocido.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:286 (P097).
- **Disposición individual:** RAT-03: distinguir default acreditado contextual, personalizado y desconocido; conservar raw y fuente; no asignar predeterminado universal.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-054
- **Dueño:** AIN-08D. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:53; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:46; R4_5C_CONTRASTE_LITERAL.md:24; RI11_S1_1_CONCILIACION_SEMANTICA.md:57.
- **Brecha:** P: conversión visible bidireccional RAT-03; caso actual solo ida.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** RAT-03/R4.5-C y US-068: conversión visible bidireccional, 1.0 nominal = 50 km/h; conservar nombre/unidad; no deducir velocidad legal ni imponer precisión.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-061
- **Dueño:** AIN-08D. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:54; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:47; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:58.
- **Brecha:** D: disponibilidad de propiedad de superficie no demuestra comportamiento.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:286 (P097); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Propiedad de superficie, valor raw, AI/elevación, captura o fuente y efecto observado; acreditar campo separadamente del comportamiento; desconocido explícito.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-065
- **Dueño:** AIN-08D. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:55; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:48; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:59.
- **Brecha:** D: shader cambia campos solo según perfil acreditado.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:531 (P143); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Comparar dos perfiles de shader versionados manteniendo familia/AI y raw, registrar campos efectivamente disponibles y cambios observados; no inferir efecto de nombre.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-071
- **Dueño:** AIN-08D. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:56; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:49; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:60.
- **Brecha:** D: propiedades Wire dependen de evidencia.
- **Cobertura remitida:** RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Donante Wire, shader/versión, campos y valores raw, captura y observación contextual; campos no confirmados se muestran desconocidos.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-078
- **Dueño:** AIN-08D. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:57; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:50; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:61.
- **Brecha:** D: default textura solo si evidencia, no regla universal.
- **Cobertura remitida:** RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Mapa de textura ausente frente a explícito, shader/perfil y evidencia de valor efectivo/default; no convertir unset en supuesto ni universalizar default.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-079
- **Dueño:** AIN-08D. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:58; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:51; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:62.
- **Brecha:** D: significado RGB Wire por canal no acreditado universalmente.
- **Cobertura remitida:** RI11_S1_4_RESERVAS_TECNICAS.md:14 (P147); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Wire: mapa/canal R,G,B, shader y variación controlada por canal, evidencia de interpretación y efecto; no extrapolar a otro perfil ni combinación.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### US-033
- **Dueño:** AIN-09. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:59; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:54; R4_5C_CONTRASTE_LITERAL.md:25; RI11_S1_1_CONCILIACION_SEMANTICA.md:63.
- **Brecha:** P: P75/115 casos necesitan correspondencia explícita de roles y excepciones, no índices.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:182 (P075); RI11_S1_3_CRITERIOS.md:86 (P115).
- **Disposición individual:** Roles, excepciones y comparación sin edición explícitos en P075; P115 conserva obligación visual adicional. P115 complementa visualización; preservar excepciones y roles; no algoritmo obligatorio.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-032
- **Dueño:** AIN-09. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:60; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:59; R4_5C_CONTRASTE_LITERAL.md:26; RI11_S1_1_CONCILIACION_SEMANTICA.md:64.
- **Brecha:** P: RAT-03 excepción local no concede override global entre familias.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:182 (P075).
- **Disposición individual:** Excepciones locales y reglas de proyección, sin trasladar a otra familia. Excepción aplicable, no override universal.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-056
- **Dueño:** AIN-09. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:61; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:61; R4_5C_CONTRASTE_LITERAL.md:27; RI11_S1_1_CONCILIACION_SEMANTICA.md:65.
- **Brecha:** P: comparar unidades comunes no explicita referencia y cotas locales.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:182 (P075); RI11_S1_2_CRITERIOS.md:320 (P103).
- **Disposición individual:** C/PW/referencia local y comparación no mutante. No extender C/PW/W a auxiliares.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-084
- **Dueño:** AIN-09. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:62; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:62; R4_5C_CONTRASTE_LITERAL.md:28; RI11_S1_1_CONCILIACION_SEMANTICA.md:66.
- **Brecha:** P: RAT-03 superficie local no equivale independencia universal.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:182 (P075); RI11_S1_2_CRITERIOS.md:286 (P097).
- **Disposición individual:** RAT-03: editar superficie local aplicable preservando otros niveles salvo proyección exigida; mostrar referencia/exceptuación por rol; no garantizar independencia universal.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-038
- **Dueño:** AIN-10. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:63; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:67; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:67.
- **Brecha:** D: P53 madera E/B candidata, S/T evidencia excepcional.
- **Cobertura remitida:** RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Donante por elevación E/B o excepcional S/T, material, estructura y superficie de rodadura, fuente y resultado; madera candidata sin extrapolar autorización por aspecto.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### US-048
- **Dueño:** AIN-10. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:64; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:68; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:68.
- **Brecha:** D: ejemplares Medium Road Tram por lane aún no contrastados; P164.
- **Cobertura remitida:** RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Medium Road Tram: identificar prefab y lane, captura de Stop Offset/Center Platform y raw si disponible; cotejar 2/3 0/true y 10 0/false como antecedentes candidatos, no generalizar ni heredar paradas.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### US-040
- **Dueño:** AIN-11. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:65; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:71; R4_5C_CONTRASTE_LITERAL.md:29; RI11_S1_1_CONCILIACION_SEMANTICA.md:69.
- **Brecha:** P: P122 plano perfil longitudinal YZ y orígenes explícitos; CA ejemplo 64×12 no norma.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:320 (P103); RI11_S1_2_CRITERIOS.md:467 (P122).
- **Disposición individual:** YZ y orígenes explícitos; ejemplo 64×12 histórico no norma. 64×12 ejemplo, no regla universal de pendiente/longitud/gálibo.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### US-041
- **Dueño:** AIN-12A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:66; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:73; R4_5C_CONTRASTE_LITERAL.md:30; RI11_S1_1_CONCILIACION_SEMANTICA.md:70.
- **Brecha:** P: P150 separar soporte físico y campos nativos Pillar/Middle Pillar.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:212 (P150).
- **Disposición individual:** P150 incorporada: separar geometría de soporte físico y Pillar/Middle Pillar nativos; conservar configuraciones CA; bounds no certifican huella/colisión/gálibo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-043
- **Dueño:** AIN-12C. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:67; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:75; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:71.
- **Brecha:** D: P151 Doubledecker estructural opcional, dimensiones pendientes.
- **Cobertura remitida:** RI11_S1_4_RESERVAS_TECNICAS.md:23 (P151).
- **Disposición individual:** P151: donante/configuración de apoyo Double Decker, dimensiones y dependencia mod acreditadas, contraste AT-10; distinguir Double Length; sin crear segunda red automáticamente.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### US-045
- **Dueño:** AIN-13. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:68; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:78; R4_5C_CONTRASTE_LITERAL.md:31; RI11_S1_1_CONCILIACION_SEMANTICA.md:72.
- **Brecha:** P: P139–141 condiciones Segment/Node no están explícitas en CA.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:495 (P139); RI11_S1_2_CRITERIOS.md:506 (P140); RI11_S1_3_CRITERIOS.md:230 (P153).
- **Disposición individual:** P139–141/P153: relacionar Segment/Node Definitions múltiples y condiciones Native Flags con familia/nivel y matriz de transición; comparar W/PW/continuidad/barrera/apoyo; C igual no demuestra conexión.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-051
- **Dueño:** AIN-14. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:69; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:81; R4_5C_CONTRASTE_LITERAL.md:32; RI11_S1_1_CONCILIACION_SEMANTICA.md:73.
- **Brecha:** P: P101.15/16 exige conservar limitación 15 como consideración, fuente/unidad no inventadas.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** P101.15/16/18: preferir lane ciclista propio, riesgo de atasco mixto; conservar referencia literal a limitación del caso 15 sin inventar magnitud ni unidad; bus+bici condicionado.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-057
- **Dueño:** AIN-14. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:70; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:83; R4_5C_CONTRASTE_LITERAL.md:33; RI11_S1_1_CONCILIACION_SEMANTICA.md:74.
- **Brecha:** P: P25/142 separan Driving Side, reflexión física, inversión funcional, mesh y orientación nativa.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:518 (P142).
- **Disposición individual:** P25/P101.05: Driving Side del mapa independiente de las cuatro operaciones P142; conservar espejo explícito; no afirmar inversión de props/marcas ni selección por tramo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-055
- **Dueño:** AIN-15. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:71; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:87; R4_5C_CONTRASTE_LITERAL.md:34; RI11_S1_1_CONCILIACION_SEMANTICA.md:75.
- **Brecha:** P: P101.02/31 exige variantes concretas Bus Lanes/Tram Tracks y emergencia, no acceso general.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** P101.02/31: separar política distrital, calle simple y variantes Bus Lanes/Tram Tracks; servicio/emergencia/transporte distintos; no generalizar acceso ni control granular vanilla.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-058
- **Dueño:** AIN-15. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:72; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:89; R4_5C_CONTRASTE_LITERAL.md:35; RI11_S1_1_CONCILIACION_SEMANTICA.md:76.
- **Brecha:** P: P27 independencia Embedded Buildings no explícita en CA red/edificio.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** P27/P101.23/32: edificio requerido para peaje funcional y parada taxi especializada; diseño/producción del Embedded Building independiente de asignación a red; DLC específico solo acreditado.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### P101.02
- **Dueño:** AIN-15. Categoría S1.1: Independiente; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:73; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:91; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:77.
- **Brecha:** D: Plazas & Promenades emergencia condicionada, no coches generales.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** Regla condicionada Plazas & Promenades; evidencia futura identificar DLC, política de distrito/variante y observar permiso emergencia frente a coche general; sin prueba no certificar caso concreto.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### P101.16
- **Dueño:** AIN-14. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:74; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:105; R4_5C_CONTRASTE_LITERAL.md:36; RI11_S1_1_CONCILIACION_SEMANTICA.md:78.
- **Brecha:** P: considerar limitación 15; US-051 no la menciona; unidad/condición solo si acreditada.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** Conservar literalmente «considerar limitación de 15» y remitir a caso 15 coche+bici; riesgo atasco y preferencia lane propio; no convertir 15 en umbral ni inventar unidad.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### P101.17
- **Dueño:** AIN-14. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:75; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:106; R4_5C_CONTRASTE_LITERAL.md:37; RI11_S1_1_CONCILIACION_SEMANTICA.md:79.
- **Brecha:** P: US-052 excluye Schutzstreifen funcional pero no conserva motos como vehículos.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** Schutzstreifen funcional excluido; motos consideradas vehículos. No atribuir prioridad a una marca ni deducir función nativa de representación.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### P101.18
- **Dueño:** AIN-14. Categoría S1.1: Independiente; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:76; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:107; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:80.
- **Brecha:** D: bus+bici condiciones exactas no especificadas.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** Bus+bici condicionado; evidencia por prefab/lane, categoría de usuarios, entorno y comportamiento observado; condiciones exactas desconocidas, no prometer permiso.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### P101.23
- **Dueño:** AIN-15. Categoría S1.1: Independiente; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:77; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:112; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:81.
- **Brecha:** D: parada taxi especializada edificio DLC exacto por identificar.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** Parada taxi especializada es edificio DLC, no carretera; evidencia de edificio identificado, DLC y asignación correspondiente antes de declarar dependencia; DLC exacto pendiente.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### P101.26
- **Dueño:** AIN-15. Categoría S1.1: Independiente; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:78; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:115; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:82.
- **Brecha:** D: puertas lado plataforma, por vehículo concreto.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** Acceso por puertas al lado de plataforma BRT; acreditar modelo concreto de vehículo, orientación y lado de puerta/acceso; no inferir compatibilidad de todos.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### P101.31
- **Dueño:** AIN-15. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:79; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:120; R4_5C_CONTRASTE_LITERAL.md:38; RI11_S1_1_CONCILIACION_SEMANTICA.md:83.
- **Brecha:** P: US-055 debe distinguir política de distrito, simple vs Bus Lanes/Tram Tracks, servicio/emergencia/transporte.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** Reglas fijas de distrito y variantes Bus Lanes/Tram Tracks; sin bus en calle peatonal simple; Workshop + TM:PE solo control granular según configuración, no vanilla; separar servicio/emergencia/transporte.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-060
- **Dueño:** AIN-07A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:80; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:10; R4_5D_CONTRASTE_LITERAL.md:7; RI11_S1_1_CONCILIACION_SEMANTICA.md:84.
- **Brecha:** P: P77/P152–156: el CA no enumera condición y preset independientes.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:202 (P077); RI11_S1_3_CRITERIOS.md:221 (P152); RI11_S1_3_CRITERIOS.md:239 (P154); RI11_S1_3_CRITERIOS.md:248 (P156).
- **Disposición individual:** P152/154/156: distinguir recurso/colocación/condición/preset, identidad y revisión, definición/instancia y anfitrión; no confundir disponibilidad de biblioteca con inclusión en paquete.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-035
- **Dueño:** AIN-07A. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:81; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:15; R4_5D_CONTRASTE_LITERAL.md:8; RI11_S1_1_CONCILIACION_SEMANTICA.md:85.
- **Brecha:** P: P26 exige función y tipo nativo, incluidos Props/Trees.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** P26: función y tipo nativo en clasificación dual, incluidos Props/Trees; comprobar ambos ejes y no forzar taxonomía exhaustiva ni deducir tipo del símbolo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-062
- **Dueño:** AIN-07B. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:82; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:19; R4_5D_CONTRASTE_LITERAL.md:9; RI11_S1_1_CONCILIACION_SEMANTICA.md:86.
- **Brecha:** P: P29–33/P39/P43–46/P50/P54: CA genérico no sustituye contrato Quay.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:334 (P104); RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P29–33/P39/P43–46/P50/P54: Quay independiente; perfil/función/equipamiento (industrial incluido), peatón/bici condicionado; HW Corner Radius, PW raw sin cálculo salvo evidencia, Bridge referencia no exclusiva. No universalizar restricción W o nivel.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### Capacidad sin ID 07E
- **Dueño:** AIN-07E. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:83; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:23; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:87.
- **Brecha:** D: P54–56: dimensiones y AI Fence dependen de evidencia.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:334 (P104); RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_3_CRITERIOS.md:185 (P136); RI11_S1_2_CRITERIOS.md:576 (P163); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Donante Fence identificado, AI y clase, dimensiones y unidades de fuente, propiedades/efectos observados; sin extrapolar Road/Quay/Flood Wall, desconocido no cero.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### US-010
- **Dueño:** AIN-16. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:84; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:24; R4_5D_CONTRASTE_LITERAL.md:10; RI11_S1_1_CONCILIACION_SEMANTICA.md:88.
- **Brecha:** P: P43/P136: CA no distingue shader de AI/familia.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:185 (P136); RI11_S1_2_CRITERIOS.md:531 (P143).
- **Disposición individual:** P43/P136: elegir donante por función, AI, nivel y magnitud con nombre exacto y evidencia; shader/familia independientes; None no acredita juego base ni shader determina donante.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-071
- **Dueño:** AIN-16. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:85; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:27; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:89.
- **Brecha:** D: P53: correspondencia raw/UI no verificada.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:286 (P097); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Propiedad exacta, prefab, raw, captura UI y unidades en pares de datos comparables; raw/100 y raw×0.0016 hipótesis hasta cotejo; no aplicar conversiones no probadas.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### US-001
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:86; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:29; R4_5D_CONTRASTE_LITERAL.md:11; RI11_S1_1_CONCILIACION_SEMANTICA.md:90.
- **Brecha:** P: P54–55: filtros de catálogo único y cinco editores distintos.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:5 (P078); RI11_S1_3_CRITERIOS.md:257 (P184); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P078/P184/P54–55: filtro específico por familia en catálogo único mantiene AS y revisión con dos membresías según CA; cuatro divisiones, cinco editores, no duplicar catálogo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-004
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:87; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:30; R4_5D_CONTRASTE_LITERAL.md:12; RI11_S1_1_CONCILIACION_SEMANTICA.md:91.
- **Brecha:** P: P23–24/P58: gramática WF-04, asimetría de circulación independiente.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058).
- **Disposición individual:** P23–24/P58: gramática WF-04; Asymmetric Road solo circulación desigual, otras asimetrías con descriptores; alias/colisión no fusionan AS.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-005
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:88; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:31; R4_5D_CONTRASTE_LITERAL.md:13; RI11_S1_1_CONCILIACION_SEMANTICA.md:92.
- **Brecha:** P: P58/P44: W físico condicional título Road; no extrapolar auxiliar.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P44/P58/WF-04: título en inglés y regiones ordenadas +; W físico condicional en título Road, obligatorio código/ficha/imágenes pertinentes; evitar renombre automático de publicación o extrapolación a auxiliares.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-006
- **Dueño:** AIN-17. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:89; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:32; R4_5D_CONTRASTE_LITERAL.md:14; RI11_S1_1_CONCILIACION_SEMANTICA.md:93.
- **Brecha:** P: P25: CA de regiones no comprende cinco dimensiones independientes.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** P25: Design Region, Signage Style, Marking Style, Driving Side y Measurement System independientes; cambiar uno no implica los demás; PE+US y EU según CA, SHARED ambiguo no permitido.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### AT-12
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:90; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:33; R4_5D_CONTRASTE_LITERAL.md:15; RI11_S1_1_CONCILIACION_SEMANTICA.md:94.
- **Brecha:** P: P23–25/P58: caso original cubre AS pero falta independencia semántica.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058).
- **Disposición individual:** Conservar AT original AS inmutable, alias/colisión, PE+US y publicación; P23–25: contrastar circulación desigual frente a otras asimetrías y cinco dimensiones independientes sin sustituir AT.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-047
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:91; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:36; R4_5D_CONTRASTE_LITERAL.md:16; RI11_S1_1_CONCILIACION_SEMANTICA.md:95.
- **Brecha:** P: RAT-03: derivación expresa sin identidad/publicación mutable.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058).
- **Disposición individual:** RAT-03: derivación explícita de etiqueta conforme WF-04 sin mutar AS ni publicación; conservar alias; no fijar algoritmo o momento de actualización.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-048
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:92; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:37; R4_5D_CONTRASTE_LITERAL.md:17; RI11_S1_1_CONCILIACION_SEMANTICA.md:96.
- **Brecha:** P: RAT-03/P72: posición, dirección y nombre independientes.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058); RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:518 (P142).
- **Disposición individual:** RAT-03/P72: mover elemento sin modificar nombre ni dirección semántica; reflexión e inversión no son movimiento; permitir edición explícita independiente.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-002
- **Dueño:** AIN-18. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:93; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:40; R4_5D_CONTRASTE_LITERAL.md:18; RI11_S1_1_CONCILIACION_SEMANTICA.md:97.
- **Brecha:** P: P54–56: cuatro divisiones y contrato AI propio.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:185 (P136); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P54–56: conservar cuatro divisiones, 36 filas WF-10 y contrato familia/AI previo a implementación; BuildingInfo no forzado a PropInfo; no exigir módulos Road a auxiliares.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-013
- **Dueño:** AIN-18. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:94; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:43; R4_5D_CONTRASTE_LITERAL.md:19; RI11_S1_1_CONCILIACION_SEMANTICA.md:98.
- **Brecha:** P: P31/P40/P55: jerarquía real, clase y UI no agotan auxiliares.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:334 (P104); RI11_S1_3_CRITERIOS.md:185 (P136); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P31/P40/P55: mantener jerarquía nativa clase/AI/UI; separar perfil, función y equipamiento Quay, perfil, función y acabado Canal; Avenue no implica arterial, gravel no es lane.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-080
- **Dueño:** AIN-19A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:95; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:46; R4_5D_CONTRASTE_LITERAL.md:20; RI11_S1_1_CONCILIACION_SEMANTICA.md:99.
- **Brecha:** P: P26–27/P148/P152: tipo y función más independencia Embedded Building.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_3_CRITERIOS.md:221 (P152).
- **Disposición individual:** P26–27: clasificación de recurso por tipo nativo y función, incluidos Props/Trees; Embedded Building se diseña/produce independientemente de asignación a Network; no inferir formato.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-103
- **Dueño:** AIN-19A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:96; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:47; R4_5D_CONTRASTE_LITERAL.md:21; RI11_S1_1_CONCILIACION_SEMANTICA.md:100.
- **Brecha:** P: P135/P148/P157: inventario esperado por elevación existente y evidencia.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_3_CRITERIOS.md:176 (P135).
- **Disposición individual:** P135/P148/P157: inventario esperado por elevación/variante existente con Main/LOD relacionados, fuente y disponibilidad; desconocido no equivale a faltante obligatorio; no crear elevaciones ni exigir LOD universal.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### CP-04
- **Dueño:** AIN-19B. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:97; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:50; R4_5D_CONTRASTE_LITERAL.md:22; RI11_S1_1_CONCILIACION_SEMANTICA.md:101.
- **Brecha:** P: P139–142/P153: condiciones Segment y Node; propietario 19B con 19C colaborador.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:495 (P139); RI11_S1_2_CRITERIOS.md:506 (P140); RI11_S1_2_CRITERIOS.md:518 (P142); RI11_S1_3_CRITERIOS.md:230 (P153).
- **Disposición individual:** P139–142/P153: registrar condiciones nativas por Segment/Node Definition con diccionario Native Flags; multiplicidad permitida no cardinalidad obligatoria; 19B propietario, 19C colaborador; no inferir compatibilidad.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-063
- **Dueño:** AIN-19D. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:98; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:52; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:102.
- **Brecha:** D: P143–144/P164: compatibilidad por combinación depende de prueba.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:531 (P143); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Combinación nivel/modelo/textura, shader/perfil concreto y evidencia reproducible de compatibilidad; identificar casos sin evidencia y no extrapolar.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-068
- **Dueño:** AIN-19D. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:99; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:55; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:103.
- **Brecha:** D: P144/P157/P164: validación solo acreditada.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:275 (P092); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Regla de validación por shader/canal y recurso, fuente y prueba contextual positiva/negativa; distinguir compatible, incompatible acreditado y desconocido, no bloquear hipótesis.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-074
- **Dueño:** AIN-19D. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:100; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:57; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:104.
- **Brecha:** D: P144/P157 y 05490: reglas condicionales; _c/_i no exigibles Networks.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Tipo Networks frente a Props/Buildings, shader y mapa/canal con obligación acreditada; ausencia _c/_i Networks sin diagnóstico; no inferir obligatoriedad en otros tipos.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-075
- **Dueño:** AIN-19D. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:101; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:58; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:105.
- **Brecha:** D: P69/P144/P157: ausencia no es valor explícito ni default probado.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:286 (P097); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Mapa ausente, valor explícito y supuesto default por shader, raw y efecto observado; mantener estados distintos y default únicamente acreditado.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-086
- **Dueño:** AIN-19D. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:102; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:60; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:106.
- **Brecha:** D: P144/P149/P164: resolución medida no acredita límite técnico.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:203 (P149); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Textura identificada, resolución medida y shader/perfil; fuente o ensayo de límite aplicable antes de aplicar máximo; medir no demuestra umbral.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### CP-06
- **Dueño:** AIN-19D. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:103; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:62; R4_5D_CONTRASTE_LITERAL.md:23; RI11_S1_1_CONCILIACION_SEMANTICA.md:107.
- **Brecha:** P: P144/157 y 05490: tipo/procedencia, canales y estados; no exigir _c/_i Networks.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** P144/P157/05490: mapas por tipo y procedencia, estado y canales por shader acreditado; _c/_i ausentes en Networks sin diagnóstico, no extrapolar Props/Buildings ni exigir editor UV. Inventario técnico pendiente de evidencia.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-081
- **Dueño:** AIN-19E. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:104; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:64; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:108.
- **Brecha:** D: P147/P164: reglas por shader requieren evidencia.
- **Cobertura remitida:** RI11_S1_4_RESERVAS_TECNICAS.md:14 (P147); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** P147: shader/version, Main/LOD aplicable, datos Vertex Paint y prueba/contexto de canal; validar reglas acreditadas, no convertir desconocidos en error.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-085
- **Dueño:** AIN-19E. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:105; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:66; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:109.
- **Brecha:** D: P147/P164: interpretación RGBA contextual.
- **Cobertura remitida:** RI11_S1_4_RESERVAS_TECNICAS.md:14 (P147); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** P147: interpretación por canal RGBA y perfil, variaciones documentadas y efecto; no inferir semántica universal ni intercambiar canales.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-087
- **Dueño:** AIN-19E. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:106; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:67; R4_5D_CONTRASTE_LITERAL.md:24; RI11_S1_1_CONCILIACION_SEMANTICA.md:110.
- **Brecha:** P: P149: complejidad informativa, sin presupuesto universal.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:203 (P149).
- **Disposición individual:** P149 incorporada: informar complejidad como estimación; origen/método/unidad cuando existan, no hacer obligatoria fórmula, presupuesto o límite universal.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-066
- **Dueño:** AIN-19F. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:107; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:71; R4_5D_CONTRASTE_LITERAL.md:25; RI11_S1_1_CONCILIACION_SEMANTICA.md:111.
- **Brecha:** P: P143–148/P164: CA no explicita _d, Main/LOD y Vertex Paint por perfil.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:531 (P143); RI11_S1_3_CRITERIOS.md:194 (P146); RI11_S1_4_RESERVAS_TECNICAS.md:14 (P147); RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** P146/P147/P148/P164: longitudinales en _d, IMT no dependencia, Main/LOD y material/UV/tiling/máscaras/flags según perfil; Vertex Paint contextual, registrar UV sin editar; reglas no acreditadas diferidas.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-039
- **Dueño:** AIN-19F. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:108; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:73; R4_5D_CONTRASTE_LITERAL.md:26; RI11_S1_1_CONCILIACION_SEMANTICA.md:112.
- **Brecha:** P: RAT-03/P103/P122: referencia y marco explícitos.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:320 (P103); RI11_S1_2_CRITERIOS.md:467 (P122).
- **Disposición individual:** Marco y origen relativos/absolutos explícitos, sin reinterpretar raw. No inventar API o transformación nativa.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-088
- **Dueño:** AIN-19G. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:109; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:74; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:113.
- **Brecha:** D: P144/P157/P159: obligatorio, opcional y autogenerado solo acreditados.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:563 (P159); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Inventario por variante y salida/revisión, fuente que acredita obligatorio/opcional/autogenerado, presencia real y resultado; desconocido no prueba obligación ni autogeneración.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### CP-11
- **Dueño:** AIN-19G. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:110; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:75; R4_5D_CONTRASTE_LITERAL.md:27; RI11_S1_1_CONCILIACION_SEMANTICA.md:114.
- **Brecha:** P: P157/159 y 05490: faltantes obligatorios antes del paquete, sin falsos diagnósticos.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:563 (P159).
- **Disposición individual:** P157/P159/05490: comprobar integridad y disponibilidad de archivos obligatorios acreditados antes de paquete completo; distinguir borrador, ausencia y desconocido; no diagnosticar _c/_i Networks ni imponer hash como algoritmo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-067
- **Dueño:** AIN-21A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:111; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:79; R4_5D_CONTRASTE_LITERAL.md:28; RI11_S1_1_CONCILIACION_SEMANTICA.md:115.
- **Brecha:** P: P158/P163: separar ficha transversal y panel manual de 21B.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:553 (P158); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** Ficha 21A por tipo/revisión con medidas, AI/donante, lanes, props, estructuras y evidencia aplicables; distinguir panel manual 21B P158; desconocidos explícitos, no importación automática ni certificación.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-015
- **Dueño:** AIN-03. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:112; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:18; R4_5E_CONTRASTE_LITERAL.md:18; RI11_S1_1_CONCILIACION_SEMANTICA.md:116.
- **Brecha:** P: P54 restringe W/HW/PW/C a Roads, sin modificación del ticket protegido.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** P54: aclaración externa W/HW/PW/C solo Roads correspondiente; AIN-03 inalterado, v1.100 Windows 30/30 y control manual pendientes; no añadir CA ni extender fórmulas.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Aclaración externa; AIN-03 protegido.

### RC-006
- **Dueño:** AIN-22A. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:113; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:22; R4_5E_CONTRASTE_LITERAL.md:19; RI11_S1_1_CONCILIACION_SEMANTICA.md:117.
- **Brecha:** P: P103/P107/P108/P137: coordenadas requieren marco y cuatro niveles de detalle.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:320 (P103); RI11_S1_2_CRITERIOS.md:366 (P107); RI11_S1_2_CRITERIOS.md:376 (P108); RI11_S1_2_CRITERIOS.md:484 (P137).
- **Disposición individual:** Origen, marco, cuatro niveles y precisión incorporados; referencia de producción P137. D1–D4 y ejes según pertinencia; no imponer exportación universal.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-059
- **Dueño:** AIN-22A. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:114; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:23; R4_5E_CONTRASTE_LITERAL.md:20; RI11_S1_1_CONCILIACION_SEMANTICA.md:118.
- **Brecha:** P: P100/P105/P106: separar representación, no solo alternar apariencia.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:297 (P100); RI11_S1_2_CRITERIOS.md:345 (P105); RI11_S1_2_CRITERIOS.md:355 (P106).
- **Disposición individual:** Tipos y capas según aplicabilidad en lugar de alternar apariencia. Conservar condiciones originales y límites del contraste R4.5.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### RC-073
- **Dueño:** AIN-22A. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:115; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:25; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:119.
- **Brecha:** D: P106/P144/P164: Alpha carece de interpretación universal.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:355 (P106); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Alpha en dos perfiles concretos, mapa y contexto, interpretación/efecto documentados o desconocidos; no interpretar universalmente por disponibilidad de capa.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### RC-083
- **Dueño:** AIN-22A. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:116; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:26; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:120.
- **Brecha:** D: P106/P144/P164: representación de Alpha condicionada por perfil.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:355 (P106); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** Perfil/canal Alpha, recurso y evidencia de significado; representación gráfica comparada con fuente acreditada, sin simular efectos desconocidos.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### CV-14
- **Dueño:** AIN-22B. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:117; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:37; R4_5E_CONTRASTE_LITERAL.md:21; RI11_S1_1_CONCILIACION_SEMANTICA.md:121.
- **Brecha:** P: P54/P104/P163: especificidad de cinco familias requiere casos concretos.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:334 (P104); RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** Cinco familias identificadas con casos y contratantes; evidencia nativa sigue exigida. No extrapolar fórmulas Roads; evidencia nativa sigue pendiente.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### US-083
- **Dueño:** AIN-22C. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:118; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:38; R4_5E_CONTRASTE_LITERAL.md:22; RI11_S1_1_CONCILIACION_SEMANTICA.md:122.
- **Brecha:** P: P122/P137: orientación histórica corregida; composiciones independientes.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:320 (P103); RI11_S1_2_CRITERIOS.md:467 (P122); RI11_S1_2_CRITERIOS.md:484 (P137); RI11_S1_3_CRITERIOS.md:95 (P117).
- **Disposición individual:** P117/P122/P137: frontal XZ y planta XY PNG/SVG independientes del zoom/DPI, composición técnica independiente de thumbnail/tooltip; snapshot mínimo 1×1 distinto de preview Workshop; perfil YZ solo pertinente.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-077
- **Dueño:** AIN-23. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:119; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:40; R4_5E_CONTRASTE_LITERAL.md:23; RI11_S1_1_CONCILIACION_SEMANTICA.md:123.
- **Brecha:** P: P25/P58/P112: región y estilo independientes.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058); RI11_S1_3_CRITERIOS.md:122 (P125).
- **Disposición individual:** P25/P58/P112/P125: imágenes con W físico aplicable, región/edición, N/S/W solo ratificada y aplicable, función/cantidad/dirección/asimetría/distintivos; sin velocidad/nivel; variar región y estilo cromático independientemente.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-097
- **Dueño:** AIN-23. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:120; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:43; R4_5E_CONTRASTE_LITERAL.md:24; RI11_S1_1_CONCILIACION_SEMANTICA.md:124.
- **Brecha:** P: RAT-03/P123–132: paletas separadas, regionalidad, procedencia; HEX no aprobados.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:104 (P123); RI11_S1_3_CRITERIOS.md:113 (P124); RI11_S1_3_CRITERIOS.md:122 (P125); RI11_S1_4_RESERVAS_TECNICAS.md:5 (P132).
- **Disposición individual:** P123–132/RAT-03: paletas material/función/técnica/interfaz, variación regional y referencia de materiales con licencia/procedencia/versión; no cambiar geometría, función o título al variar color; HEX definitivos y prototipo pendientes.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### CV-11
- **Dueño:** AIN-23. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:121; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:44; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:125.
- **Brecha:** D: P132/P190: reconocimiento exige prototipo real a resolución nativa.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:440 (P116); RI11_S1_4_RESERVAS_TECNICAS.md:5 (P132).
- **Disposición individual:** P132: thumbnail real 109×100 a tamaño nativo de revisión identificada; inspeccionar reconocimiento de elementos/distintivos y registrar conflictos, sin umbral nuevo.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### AT-18
- **Dueño:** AIN-24. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:122; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:47; R4_5E_CONTRASTE_LITERAL.md:25; RI11_S1_1_CONCILIACION_SEMANTICA.md:126.
- **Brecha:** P: P106/P116–119: caso integra 23/24/22C, perfiles independientes.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:355 (P106); RI11_S1_2_CRITERIOS.md:440 (P116); RI11_S1_3_CRITERIOS.md:95 (P117); RI11_S1_2_CRITERIOS.md:451 (P118).
- **Disposición individual:** P116–119/P132: misma revisión con zoom/selección distintos, semántica igual; 109×100 transparente y 492×147 sin overlay/velocidad/nivel; snapshot 1×1 válido, composiciones independientes. Prototipo real y legibilidad no ejecutados.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### AT-19
- **Dueño:** AIN-24. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:123; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:48; R4_5E_CONTRASTE_LITERAL.md:26; RI11_S1_1_CONCILIACION_SEMANTICA.md:127.
- **Brecha:** P: P72/P105/P106: simetría y límites físicos/funcionales deben distinguirse.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:345 (P105); RI11_S1_2_CRITERIOS.md:355 (P106).
- **Disposición individual:** Simetría física/funcional, límites y capas distinguibles; conservar test original. Conservar parejas originales y prueba real pendiente.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### CV-12
- **Dueño:** AIN-24. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:124; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:49; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:128.
- **Brecha:** D: P132/P190: legibilidad requiere prototipo a resolución real.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:440 (P116); RI11_S1_4_RESERVAS_TECNICAS.md:5 (P132).
- **Disposición individual:** P132: tooltip real 492×147 a tamaño nativo de revisión identificada, casos densos; registrar atributos legibles y fallos, sin densidad máxima inventada.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### US-079
- **Dueño:** AIN-25A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:125; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:50; R4_5E_CONTRASTE_LITERAL.md:27; RI11_S1_1_CONCILIACION_SEMANTICA.md:129.
- **Brecha:** P: P39/P54/P163: contrato específico y fuente fiable; no extrapolar Road.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:334 (P104); RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P39/P45/46/P54/P118/P163: plantilla Quay independiente (axonometría, lateral/longitudinal y perfil pertinente), equipamiento acreditado; HW Corner Radius, PW raw sin cálculo; sin carriles ni cotas ficticias; agua/terreno no acreditados por aspecto.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### Capacidad sin ID 25B
- **Dueño:** AIN-25B. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:126; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:51; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:130.
- **Brecha:** D: P34–37/P45/P50/P118: Flood Wall representación depende de fuente.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** P34–37/P45/P50/P118: donante Flood Wall, Land/Water Side, perfil propio y pareja gráfica nativa; fuente de representación/colisión/bloqueo agua separada, no inferir efecto por dibujo.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### Capacidad sin ID 25C
- **Dueño:** AIN-25C. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:127; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:52; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:131.
- **Brecha:** D: P39–52/P118: Canal perfil propio sin agua inventada.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** P39–52/P118: donante Canal (Medium Canal si pertinente), perfil y extensión longitudinal, pareja nativa; fuente de agua/depresión/bloqueo y Ferry, sin inventar envolventes o permisos.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### Capacidad sin ID 25D
- **Dueño:** AIN-25D. Categoría S1.1: Técnica; R3: D.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:128; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:53; R3: evidencia contextual pendiente; RI11_S1_1_CONCILIACION_SEMANTICA.md:132.
- **Brecha:** D: P54–56/P118: apariencia Fence condicionada.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** P54–56/P118: referencia Fence acreditada, dimensiones/material y apariencia, pareja nativa; si falta fuente mostrar pendiente, no fabricar datos.
- **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia.

### AT-20
- **Dueño:** AIN-25E. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:129; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:56; R4_5E_CONTRASTE_LITERAL.md:28; RI11_S1_1_CONCILIACION_SEMANTICA.md:133.
- **Brecha:** P: P29–54/P116–119: caso transversal no certifica todos auxiliares.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:440 (P116); RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_3_CRITERIOS.md:95 (P117).
- **Disposición individual:** Conservar AT original auxiliar, señal/decal y brazo largo; plantilla aplicable, fuente conocida/pendiente y encuadre sin recorte/deformación/origen alterado; no inventar W vial ni convertir integración en certificación de familias.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-097
- **Dueño:** AIN-26A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:130; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:57; R4_5E_CONTRASTE_LITERAL.md:29; RI11_S1_1_CONCILIACION_SEMANTICA.md:134.
- **Brecha:** P: P119/P135/P160–161: 26A registra dependencia/revisión; 26B evalúa obsolescencia y 26C regenera.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:161 (P073); RI11_S1_2_CRITERIOS.md:214 (P079); RI11_S1_3_CRITERIOS.md:176 (P135); RI11_S1_2_CRITERIOS.md:563 (P159).
- **Disposición individual:** P119/P135/P160–161: registrar revisión y dependencias conservando publicación anterior; 26A registra, 26B evalúa obsolescencia selectiva, 26C regenera; nueva revisión no hereda certificación ni invalida recursos ajenos.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### RC-095
- **Dueño:** AIN-26A. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:131; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:59; R4_5E_CONTRASTE_LITERAL.md:30; RI11_S1_1_CONCILIACION_SEMANTICA.md:135.
- **Brecha:** P: RAT-03/R6: propietario único 26A, 25E integración, S05 soporte de presentación.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** R6: dueño único 26A contrato común de preview simultánea, fuentes/revisiones; S05 presentación, 25E integración Props/Decals, 23/auxiliares proveedores; no nuevas aristas ni regeneración automática al abrir.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. R6 dueño 26A; resto candidato.

### US-082
- **Dueño:** AIN-26C. Categoría S1.1: Independiente; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:132; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:63; R4_5E_CONTRASTE_LITERAL.md:31; RI11_S1_1_CONCILIACION_SEMANTICA.md:136.
- **Brecha:** P: P119/P161: regeneración individual/lote solo dependientes, override trazable.
- **Cobertura remitida:** ninguna de la población de 80; autoridad original independiente.
- **Disposición individual:** P119/P161: regeneración individual/lote de dependientes exclusivamente; preservar referencias no afectadas y override excepcional versionado/trazable; preview no es regeneración y no imponer algoritmo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-085
- **Dueño:** AIN-27. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:133; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:66; R4_5E_CONTRASTE_LITERAL.md:32; RI11_S1_1_CONCILIACION_SEMANTICA.md:137.
- **Brecha:** P: P135/P154–156: esquema, catálogo y entidades/versiones separados.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:176 (P135); RI11_S1_3_CRITERIOS.md:239 (P154); RI11_S1_3_CRITERIOS.md:248 (P156).
- **Disposición individual:** P135/P154–156: JSON intercambio/respaldo con versiones esquema/catálogo/entidad separadas y referencias a versiones concretas (P155); preservar faltantes/raw, biblioteca no paquete; no fijar serializador ni restauración automática.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### US-090
- **Dueño:** AIN-30A. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:134; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:73; R4_5E_CONTRASTE_LITERAL.md:33; RI11_S1_1_CONCILIACION_SEMANTICA.md:138.
- **Brecha:** P: P76/P114/P159: diagnóstico bloquea solo salida afectada, hipótesis no error probado.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:192 (P076); RI11_S1_2_CRITERIOS.md:275 (P092); RI11_S1_2_CRITERIOS.md:429 (P114); RI11_S1_2_CRITERIOS.md:563 (P159).
- **Disposición individual:** Bloqueo concreto, no hipótesis, señales no cromáticas y dimensiones independientes. No bloquear guardado/exportación de borrador identificado por hipótesis.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### US-093
- **Dueño:** AIN-30A. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:135; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:74; R4_5E_CONTRASTE_LITERAL.md:34; RI11_S1_1_CONCILIACION_SEMANTICA.md:139.
- **Brecha:** P: P159: seis estados históricos distintos de preparación/disponibilidad/verificación.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:563 (P159).
- **Disposición individual:** Seis estados preservados y tres dimensiones separadas. Seis estados originales; no crear nuevos ni promover automáticamente.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### US-092
- **Dueño:** AIN-30C. Categoría S1.1: Total; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:136; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:78; R4_5E_CONTRASTE_LITERAL.md:35; RI11_S1_1_CONCILIACION_SEMANTICA.md:140.
- **Brecha:** P: P159/P160: preparación, disponibilidad y verificación separadas.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:563 (P159).
- **Disposición individual:** Preparación, recurso y verificación independientes; P160 conserva revisión concreta. P160 conserva revisión concreta; no transferir verificación.
- **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo.

### US-096
- **Dueño:** AIN-31. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:137; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:82; R4_5E_CONTRASTE_LITERAL.md:36; RI11_S1_1_CONCILIACION_SEMANTICA.md:141.
- **Brecha:** P: P154–157: paquete distinto de biblioteca y salida por revisión.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:239 (P154); RI11_S1_3_CRITERIOS.md:248 (P156).
- **Disposición individual:** P154–157: exportar asset/selección/colección con manifiesto ID/revisión, fecha, plantilla, salida/estado, advertencias y archivos relativos; integridad/disponibilidad y biblioteca separada; no CRP ni hash obligatorio.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### AT-17
- **Dueño:** AIN-31. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:138; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:83; R4_5E_CONTRASTE_LITERAL.md:37; RI11_S1_1_CONCILIACION_SEMANTICA.md:142.
- **Brecha:** P: P148/P157–159: lote y formato real, diagnóstico por revisión.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_2_CRITERIOS.md:563 (P159).
- **Disposición individual:** Conservar lote de dos revisiones con manifiesto coherente, archivos relativos, formatos reales PNG/SVG técnico y XLSX/CSV/JSON, diagnóstico por revisión; no CRP ni exigir todos los formatos en cada exportación ordinaria.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

### AT-24
- **Dueño:** AIN-32. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:139; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:84; R4_5E_CONTRASTE_LITERAL.md:38; RI11_S1_1_CONCILIACION_SEMANTICA.md:143.
- **Brecha:** P: P54/P65–81/P163/P184: flujo histórico más cinco editores, gates y aceptación global.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:73 (P065); RI11_S1_2_CRITERIOS.md:93 (P067); RI11_S1_2_CRITERIOS.md:106 (P068); RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:128 (P070); RI11_S1_2_CRITERIOS.md:139 (P071); RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:161 (P073); RI11_S1_2_CRITERIOS.md:172 (P074); RI11_S1_2_CRITERIOS.md:182 (P075); RI11_S1_2_CRITERIOS.md:192 (P076); RI11_S1_2_CRITERIOS.md:202 (P077); RI11_S1_2_CRITERIOS.md:214 (P079); RI11_S1_2_CRITERIOS.md:224 (P080); RI11_S1_2_CRITERIOS.md:234 (P081); RI11_S1_2_CRITERIOS.md:576 (P163); RI11_S1_3_CRITERIOS.md:257 (P184).
- **Disposición individual:** Conservar flujo GUI Windows local catálogo→exportación y reapertura sin servidor; edición numérica, frontal/planta sincronizadas, flechas/modos/inspector, diff PW/Excel y selección/lote; P54/P163/P184 cinco editores y catálogo común; gates globales intactos, no certificar sin prueba.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

## Qué falta para el cierre

S1.5: disposición documental 129/129; no quedan registros sin tratamiento. La ratificación global y cualquier modificación de R9 quedan reservadas al propietario y a S1.8; no se pide repetir las decisiones ya ratificadas. Los 33 D se transfieren como reservas de evidencia, no como tareas ejecutadas; los escenarios de validación de P también quedan por ejecutar en fase autorizada. Si se exige eliminar aquellas reservas antes del cierre, se necesitarán las pruebas indicadas; no resulta procedente dar por cumplidas por análisis documental.

S1.6: cotejo y propagación exhaustiva de las ocho sustituciones; S1.7: consolidación SPEC/tracker bajo autorización; S1.8: auditoría final, revisión de suficiencia y resolución del propietario. RI-11 permanece abierto; RI-13 e implementación no iniciados.
