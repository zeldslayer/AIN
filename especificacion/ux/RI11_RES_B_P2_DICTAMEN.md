# RI-11 — P2: cotejo individual de 53 solapamientos parciales

Base SHA-256: eeb833c93eb92d08b9ee788d95678949291cffd48e79fabefb923268d81b7e0a

Alcance: cotejo de incorporación literal del residuo S1.5, identidad, propietario y anclajes de remisión. No equivale a nueva auditoría semántica de todas las fuentes originales ni a aceptación funcional. Mantener 53 reservas hasta disposición formal.

## Capacidad sin ID S01
- **Dueño:** AIN-S01. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:11; AIN_WF-UX-08_R3A_Contraste_Transversal.md:11; RI07_CONTRASTE_RESIDUAL76.md (capacidad S01); RI11_S1_1_CONCILIACION_SEMANTICA.md:15.
- **Brecha:** P: caso de selección de familia no demuestra independencia de equipos de cálculo, división/familia/AI/shader.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:93 (P067); RI11_S1_2_CRITERIOS.md:307 (P101); RI11_S1_2_CRITERIOS.md:576 (P163); RI11_S1_3_CRITERIOS.md:185 (P136).
- **Disposición individual:** P54–56/P136: conservar cuatro divisiones y cinco editores, contratos familia/AI antes de geometría auxiliar; mantener AI y shader independientes. Comprobar que seleccionar otra familia no reutiliza sus cálculos ni modifica recursos ajenos.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2211; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-S01.md:85.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:93 (P067); RI11_S1_2_CRITERIOS.md:307 (P101); RI11_S1_2_CRITERIOS.md:576 (P163); RI11_S1_3_CRITERIOS.md:185 (P136).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-038
- **Dueño:** AIN-S02. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:14; AIN_WF-UX-08_R3A_Contraste_Transversal.md:14; R4_5B_CONTRASTE_LITERAL.md:7; RI11_S1_1_CONCILIACION_SEMANTICA.md:18.
- **Brecha:** P: distinguir unidad y procedencia no exige conservar raw, flags ni opciones ambiguas.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:244 (P085); RI11_S1_2_CRITERIOS.md:255 (P086); RI11_S1_3_CRITERIOS.md:23 (P089); RI11_S1_3_CRITERIOS.md:77 (P096).
- **Disposición individual:** P85–96: conservar raw del donante, literal y procedencia; consultar flags y opciones duplicadas conservando ambas hasta acreditar identidad. No inferir distintos valores internos por duplicación del nombre.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2214; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-S02.md:169.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:244 (P085); RI11_S1_2_CRITERIOS.md:255 (P086); RI11_S1_3_CRITERIOS.md:23 (P089); RI11_S1_3_CRITERIOS.md:77 (P096).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-096
- **Dueño:** AIN-S02. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:16; AIN_WF-UX-08_R3A_Contraste_Transversal.md:16; R4_5B_CONTRASTE_LITERAL.md:8; RI11_S1_1_CONCILIACION_SEMANTICA.md:20.
- **Brecha:** P: conversión acreditada sin caso de falta de factor ni conservación raw; resolución aprobada dentro de alcance comunicado.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:376 (P108).
- **Disposición individual:** RAT-03: mostrar valor y unidades duales con factor y fuente acreditados; sin factor, conversión desconocida y raw intacto. No confundir incremento/precisión ni imponer redondeo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2216; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-S02.md:171.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:376 (P108).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-010
- **Dueño:** AIN-S03. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:17; AIN_WF-UX-08_R3A_Contraste_Transversal.md:18; R4_5B_CONTRASTE_LITERAL.md:9; RI11_S1_1_CONCILIACION_SEMANTICA.md:21.
- **Brecha:** P: duplicar/reflejar seleccionados no comprueba edición múltiple y original intacto en la duplicación.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:518 (P142).
- **Disposición individual:** RAT-02: duplicación conserva original; edición múltiple afecta solo selección; reflexión e inversión son operaciones distintas. Comprobar original y elementos no seleccionados intactos; no imponer gesto o transacción interna.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2217; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-S03.md:116.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:518 (P142).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-045
- **Dueño:** AIN-S03. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:19; AIN_WF-UX-08_R3A_Contraste_Transversal.md:20; R4_5B_CONTRASTE_LITERAL.md:10; RI11_S1_1_CONCILIACION_SEMANTICA.md:23.
- **Brecha:** P: rechazo de reordenamiento incompatible cubre negativo pero no entrega de ajuste explícito.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:172 (P074).
- **Disposición individual:** RAT-03: prevalidar incompatibilidad de reordenamiento, informar efecto y ajuste antes de confirmar; sin autorización o al cancelar, conservar original. No imponer algoritmo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2219; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-S03.md:118.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:172 (P074).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-041
- **Dueño:** AIN-S04. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:22; AIN_WF-UX-08_R3A_Contraste_Transversal.md:23; R4_5B_CONTRASTE_LITERAL.md:13; RI11_S1_1_CONCILIACION_SEMANTICA.md:26.
- **Brecha:** P: etiquetas no bastan si se confunde dependencia con verificación.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:286 (P097).
- **Disposición individual:** Clasificar Vanilla/DLC/Mod independientemente de evidencia; registrar desconocido/no verificado, sin deducir dependencia obligatoria por mera presencia. P160 aplica a verificaciones de revisión concreta.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2222; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-S04.md:167.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:286 (P097).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-046
- **Dueño:** AIN-S04. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:23; AIN_WF-UX-08_R3A_Contraste_Transversal.md:24; R4_5B_CONTRASTE_LITERAL.md:14; RI11_S1_1_CONCILIACION_SEMANTICA.md:27.
- **Brecha:** P: previsualización genérica omite consecuencias desconocidas y cancelación.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:192 (P076); RI11_S1_2_CRITERIOS.md:214 (P079).
- **Disposición individual:** RAT-03: antes de confirmar mostrar consecuencias conocidas (dimensiones, diagnósticos) y las desconocidas; cancelar sin mutación. Diff es candidato, no formato obligatorio.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2223; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-S04.md:168.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:192 (P076); RI11_S1_2_CRITERIOS.md:214 (P079).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-104
- **Dueño:** AIN-S04. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:26; AIN_WF-UX-08_R3A_Contraste_Transversal.md:28; R4_5B_CONTRASTE_LITERAL.md:15; RI11_S1_1_CONCILIACION_SEMANTICA.md:30.
- **Brecha:** P: distinguir indicadores sin registrar procedencia y condición de obligatoriedad.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:286 (P097).
- **Disposición individual:** RAT-03: indicar procedencia y distinguir detectado, obligatorio acreditado y desconocido; falta solo bloquea salida afectada si requisito acreditado. No deducir DLC/mod.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2226; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-S04.md:171.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:286 (P097).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-024
- **Dueño:** AIN-S05. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:31; AIN_WF-UX-08_R3A_Contraste_Transversal.md:34; R4_5B_CONTRASTE_LITERAL.md:16; RI11_S1_1_CONCILIACION_SEMANTICA.md:35.
- **Brecha:** P: DPI usable no equivale a accesibilidad completa; sin umbrales numéricos aprobados.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:429 (P114).
- **Disposición individual:** RAT-03: comprobar cambio DPI con controles/textos utilizables y señales no solo cromáticas; no fijar matriz DPI, umbral ni certificar accesibilidad integral.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2231; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-S05.md:203.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:429 (P114).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-020
- **Dueño:** AIN-S06. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:32; AIN_WF-UX-08_R3A_Contraste_Transversal.md:38; R4_5B_CONTRASTE_LITERAL.md:17; RI11_S1_1_CONCILIACION_SEMANTICA.md:36.
- **Brecha:** P: legibilidad sin verificar advertencias no cromáticas ni contenido.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:429 (P114).
- **Disposición individual:** RAT-02: alternar claro/oscuro sin cambiar candidato; comprobar texto y advertencias distinguibles; no fijar HEX ni diseño de paleta.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2232; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-S06.md:139.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:429 (P114).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-092
- **Dueño:** AIN-05. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:38; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:22; R4_5C_CONTRASTE_LITERAL.md:10; RI11_S1_1_CONCILIACION_SEMANTICA.md:42.
- **Brecha:** P: RAT-03 alcance comunicado; cambiar incremento no es redondear precisión.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:376 (P108).
- **Disposición individual:** RAT-03: cambiar incremento de edición configurable sin alterar dimensiones hasta edición efectiva; separar redondeo de visualización; no fijar incremento ni fórmula.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2238; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-05.md:173.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:376 (P108).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-047
- **Dueño:** AIN-08A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:41; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:27; R4_5C_CONTRASTE_LITERAL.md:13; RI11_S1_1_CONCILIACION_SEMANTICA.md:45.
- **Brecha:** P: P85–88 exigen literal, interpretación, procedencia y contexto; CA enumera campos sin ese estado.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:244 (P085); RI11_S1_2_CRITERIOS.md:255 (P086); RI11_S1_2_CRITERIOS.md:265 (P087); RI11_S1_3_CRITERIOS.md:14 (P088).
- **Disposición individual:** En inspector lane conservar campos y selectores documentados con literal, interpretación, traducción, evidencia contextual y desconocidos diferenciados; P088 cubre ausencia de tooltip. No inferir Mixed ni campos no acreditados.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2241; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-08A.md:124.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:244 (P085); RI11_S1_2_CRITERIOS.md:255 (P086); RI11_S1_2_CRITERIOS.md:265 (P087); RI11_S1_3_CRITERIOS.md:14 (P088).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-029
- **Dueño:** AIN-08A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:42; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:29; R4_5C_CONTRASTE_LITERAL.md:14; RI11_S1_1_CONCILIACION_SEMANTICA.md:46.
- **Brecha:** P: RAT-03 compositor no implica drag/drop obligatorio; caso no separa geometrías.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:297 (P100); RI11_S1_2_CRITERIOS.md:345 (P105).
- **Disposición individual:** RAT-03: compositor admite composición compatible preservando elementos ajenos; distinguir geometrías física/funcional; no imponer drag/drop ni equiparar geometría y render.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2242; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-08A.md:125.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:297 (P100); RI11_S1_2_CRITERIOS.md:345 (P105).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-074
- **Dueño:** AIN-08B. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:45; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:35; R4_5C_CONTRASTE_LITERAL.md:16; RI11_S1_1_CONCILIACION_SEMANTICA.md:49.
- **Brecha:** P: P105–111 exportación sin contaminación de zoom, precisión/exageración; CA solo capas.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:139 (P071); RI11_S1_2_CRITERIOS.md:345 (P105); RI11_S1_2_CRITERIOS.md:355 (P106); RI11_S1_2_CRITERIOS.md:366 (P107); RI11_S1_2_CRITERIOS.md:376 (P108); RI11_S1_2_CRITERIOS.md:386 (P109); RI11_S1_2_CRITERIOS.md:396 (P110); RI11_S1_2_CRITERIOS.md:407 (P111).
- **Disposición individual:** Exportar PNG CS1 sin overlays ni efectos de zoom/exageración/precisión; conservar distintivos y exclusión de props ordinarios según CA. Comparar misma revisión con ajustes visuales distintos sin exigir píxel idéntico.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2245; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-08B.md:102.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:139 (P071); RI11_S1_2_CRITERIOS.md:345 (P105); RI11_S1_2_CRITERIOS.md:355 (P106); RI11_S1_2_CRITERIOS.md:366 (P107); RI11_S1_2_CRITERIOS.md:376 (P108); RI11_S1_2_CRITERIOS.md:386 (P109); RI11_S1_2_CRITERIOS.md:396 (P110); RI11_S1_2_CRITERIOS.md:407 (P111).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-063
- **Dueño:** AIN-08C. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:46; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:37; R4_5C_CONTRASTE_LITERAL.md:17; RI11_S1_1_CONCILIACION_SEMANTICA.md:50.
- **Brecha:** P: P122/P152–153 separan recurso, colocación, preset, condición y referencias; CA X/Y/Z sin marco explícito.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:320 (P103); RI11_S1_2_CRITERIOS.md:467 (P122); RI11_S1_3_CRITERIOS.md:221 (P152); RI11_S1_3_CRITERIOS.md:230 (P153).
- **Disposición individual:** P152/153 y P122: diferenciar recurso, colocación, condición, preset, marco y referencia. Conservar lane auxiliar sin sumar ancho y reglas históricas de giro/repetición/flags/paso útil; no inferir huella ni compatibilidad.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2246; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-08C.md:137.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:320 (P103); RI11_S1_2_CRITERIOS.md:467 (P122); RI11_S1_3_CRITERIOS.md:221 (P152); RI11_S1_3_CRITERIOS.md:230 (P153).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-031
- **Dueño:** AIN-08C. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:47; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:38; R4_5C_CONTRASTE_LITERAL.md:18; RI11_S1_1_CONCILIACION_SEMANTICA.md:51.
- **Brecha:** P: P77/152 recurso y colocación no agotan preset/instancia definida.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:202 (P077); RI11_S1_3_CRITERIOS.md:221 (P152).
- **Disposición individual:** P77/P152: consultar definición de preset, recurso, colocación, condición e instancia por separado, conservando procedencia; edición no fusiona entidades. No imponer cardinalidad ni almacenamiento.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2247; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-08C.md:138.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:202 (P077); RI11_S1_3_CRITERIOS.md:221 (P152).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-053
- **Dueño:** AIN-08C. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:49; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:41; R4_5C_CONTRASTE_LITERAL.md:20; RI11_S1_1_CONCILIACION_SEMANTICA.md:53.
- **Brecha:** P: RAT-03 presentación por categoría no acredita propiedades nativas.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:286 (P097).
- **Disposición individual:** RAT-03/P87/P152: mostrar campos aplicables por categoría y contexto; correspondencia nativa exige fuente, desconocido explícito. No certificar propiedad por categoría.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2249; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-08C.md:140.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:286 (P097).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-023
- **Dueño:** AIN-08D. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:50; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:43; R4_5C_CONTRASTE_LITERAL.md:21; RI11_S1_1_CONCILIACION_SEMANTICA.md:54.
- **Brecha:** P: P69/85–89 procedencia no solo introducido/derivado.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:244 (P085); RI11_S1_2_CRITERIOS.md:255 (P086); RI11_S1_2_CRITERIOS.md:265 (P087); RI11_S1_3_CRITERIOS.md:23 (P089).
- **Disposición individual:** Inspector distingue valor introducido, derivado y donante con origen; preservar raw y desconocido por P89; no cerrar taxonomía ni transformar falta en cero.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2250; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md:180.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:244 (P085); RI11_S1_2_CRITERIOS.md:255 (P086); RI11_S1_2_CRITERIOS.md:265 (P087); RI11_S1_3_CRITERIOS.md:23 (P089).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-051
- **Dueño:** AIN-08D. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:52; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:45; R4_5C_CONTRASTE_LITERAL.md:23; RI11_S1_1_CONCILIACION_SEMANTICA.md:56.
- **Brecha:** P: RAT-03 predeterminado no universal; caso carece del desconocido.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:286 (P097).
- **Disposición individual:** RAT-03: distinguir default acreditado contextual, personalizado y desconocido; conservar raw y fuente; no asignar predeterminado universal.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2252; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-08D.md:182.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:286 (P097).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-084
- **Dueño:** AIN-09. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:62; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:62; R4_5C_CONTRASTE_LITERAL.md:28; RI11_S1_1_CONCILIACION_SEMANTICA.md:66.
- **Brecha:** P: RAT-03 superficie local no equivale independencia universal.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:182 (P075); RI11_S1_2_CRITERIOS.md:286 (P097).
- **Disposición individual:** RAT-03: editar superficie local aplicable preservando otros niveles salvo proyección exigida; mostrar referencia/exceptuación por rol; no garantizar independencia universal.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2262; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-09.md:234.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:182 (P075); RI11_S1_2_CRITERIOS.md:286 (P097).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-041
- **Dueño:** AIN-12A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:66; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:73; R4_5C_CONTRASTE_LITERAL.md:30; RI11_S1_1_CONCILIACION_SEMANTICA.md:70.
- **Brecha:** P: P150 separar soporte físico y campos nativos Pillar/Middle Pillar.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:212 (P150).
- **Disposición individual:** P150 incorporada: separar geometría de soporte físico y Pillar/Middle Pillar nativos; conservar configuraciones CA; bounds no certifican huella/colisión/gálibo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2266; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-12A.md:67.
- Anclajes comprobados: RI11_S1_3_CRITERIOS.md:212 (P150).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-045
- **Dueño:** AIN-13. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:68; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:78; R4_5C_CONTRASTE_LITERAL.md:31; RI11_S1_1_CONCILIACION_SEMANTICA.md:72.
- **Brecha:** P: P139–141 condiciones Segment/Node no están explícitas en CA.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:495 (P139); RI11_S1_2_CRITERIOS.md:506 (P140); RI11_S1_3_CRITERIOS.md:230 (P153).
- **Disposición individual:** P139–141/P153: relacionar Segment/Node Definitions múltiples y condiciones Native Flags con familia/nivel y matriz de transición; comparar W/PW/continuidad/barrera/apoyo; C igual no demuestra conexión.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2268; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-13.md:60.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:495 (P139); RI11_S1_2_CRITERIOS.md:506 (P140); RI11_S1_3_CRITERIOS.md:230 (P153).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-057
- **Dueño:** AIN-14. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:70; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:83; R4_5C_CONTRASTE_LITERAL.md:33; RI11_S1_1_CONCILIACION_SEMANTICA.md:74.
- **Brecha:** P: P25/142 separan Driving Side, reflexión física, inversión funcional, mesh y orientación nativa.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:518 (P142).
- **Disposición individual:** P25/P101.05: Driving Side del mapa independiente de las cuatro operaciones P142; conservar espejo explícito; no afirmar inversión de props/marcas ni selección por tramo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2270; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-14.md:194.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:518 (P142).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-060
- **Dueño:** AIN-07A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:80; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:10; R4_5D_CONTRASTE_LITERAL.md:7; RI11_S1_1_CONCILIACION_SEMANTICA.md:84.
- **Brecha:** P: P77/P152–156: el CA no enumera condición y preset independientes.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:202 (P077); RI11_S1_3_CRITERIOS.md:221 (P152); RI11_S1_3_CRITERIOS.md:239 (P154); RI11_S1_3_CRITERIOS.md:248 (P156).
- **Disposición individual:** P152/154/156: distinguir recurso/colocación/condición/preset, identidad y revisión, definición/instancia y anfitrión; no confundir disponibilidad de biblioteca con inclusión en paquete.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2280; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-07A.md:182.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:202 (P077); RI11_S1_3_CRITERIOS.md:221 (P152); RI11_S1_3_CRITERIOS.md:239 (P154); RI11_S1_3_CRITERIOS.md:248 (P156).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-062
- **Dueño:** AIN-07B. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:82; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:19; R4_5D_CONTRASTE_LITERAL.md:9; RI11_S1_1_CONCILIACION_SEMANTICA.md:86.
- **Brecha:** P: P29–33/P39/P43–46/P50/P54: CA genérico no sustituye contrato Quay.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:334 (P104); RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P29–33/P39/P43–46/P50/P54: Quay independiente; perfil/función/equipamiento (industrial incluido), peatón/bici condicionado; HW Corner Radius, PW raw sin cálculo salvo evidencia, Bridge referencia no exclusiva. No universalizar restricción W o nivel.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2282; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-07B.md:86.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:334 (P104); RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_2_CRITERIOS.md:576 (P163).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-010
- **Dueño:** AIN-16. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:84; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:24; R4_5D_CONTRASTE_LITERAL.md:10; RI11_S1_1_CONCILIACION_SEMANTICA.md:88.
- **Brecha:** P: P43/P136: CA no distingue shader de AI/familia.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:185 (P136); RI11_S1_2_CRITERIOS.md:531 (P143).
- **Disposición individual:** P43/P136: elegir donante por función, AI, nivel y magnitud con nombre exacto y evidencia; shader/familia independientes; None no acredita juego base ni shader determina donante.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2284; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-16.md:125.
- Anclajes comprobados: RI11_S1_3_CRITERIOS.md:185 (P136); RI11_S1_2_CRITERIOS.md:531 (P143).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-001
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:86; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:29; R4_5D_CONTRASTE_LITERAL.md:11; RI11_S1_1_CONCILIACION_SEMANTICA.md:90.
- **Brecha:** P: P54–55: filtros de catálogo único y cinco editores distintos.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:5 (P078); RI11_S1_3_CRITERIOS.md:257 (P184); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P078/P184/P54–55: filtro específico por familia en catálogo único mantiene AS y revisión con dos membresías según CA; cuatro divisiones, cinco editores, no duplicar catálogo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2286; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md:215.
- Anclajes comprobados: RI11_S1_3_CRITERIOS.md:5 (P078); RI11_S1_3_CRITERIOS.md:257 (P184); RI11_S1_2_CRITERIOS.md:576 (P163).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-004
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:87; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:30; R4_5D_CONTRASTE_LITERAL.md:12; RI11_S1_1_CONCILIACION_SEMANTICA.md:91.
- **Brecha:** P: P23–24/P58: gramática WF-04, asimetría de circulación independiente.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058).
- **Disposición individual:** P23–24/P58: gramática WF-04; Asymmetric Road solo circulación desigual, otras asimetrías con descriptores; alias/colisión no fusionan AS.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2287; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md:216.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:63 (P058).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-005
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:88; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:31; R4_5D_CONTRASTE_LITERAL.md:13; RI11_S1_1_CONCILIACION_SEMANTICA.md:92.
- **Brecha:** P: P58/P44: W físico condicional título Road; no extrapolar auxiliar.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P44/P58/WF-04: título en inglés y regiones ordenadas +; W físico condicional en título Road, obligatorio código/ficha/imágenes pertinentes; evitar renombre automático de publicación o extrapolación a auxiliares.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2288; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md:217.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:63 (P058); RI11_S1_2_CRITERIOS.md:576 (P163).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## AT-12
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:90; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:33; R4_5D_CONTRASTE_LITERAL.md:15; RI11_S1_1_CONCILIACION_SEMANTICA.md:94.
- **Brecha:** P: P23–25/P58: caso original cubre AS pero falta independencia semántica.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058).
- **Disposición individual:** Conservar AT original AS inmutable, alias/colisión, PE+US y publicación; P23–25: contrastar circulación desigual frente a otras asimetrías y cinco dimensiones independientes sin sustituir AT.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2290; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md:219.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:63 (P058).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-047
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:91; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:36; R4_5D_CONTRASTE_LITERAL.md:16; RI11_S1_1_CONCILIACION_SEMANTICA.md:95.
- **Brecha:** P: RAT-03: derivación expresa sin identidad/publicación mutable.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058).
- **Disposición individual:** RAT-03: derivación explícita de etiqueta conforme WF-04 sin mutar AS ni publicación; conservar alias; no fijar algoritmo o momento de actualización.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2291; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md:220.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:63 (P058).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-048
- **Dueño:** AIN-17. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:92; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:37; R4_5D_CONTRASTE_LITERAL.md:17; RI11_S1_1_CONCILIACION_SEMANTICA.md:96.
- **Brecha:** P: RAT-03/P72: posición, dirección y nombre independientes.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058); RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:518 (P142).
- **Disposición individual:** RAT-03/P72: mover elemento sin modificar nombre ni dirección semántica; reflexión e inversión no son movimiento; permitir edición explícita independiente.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2292; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-17.md:221.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:63 (P058); RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:518 (P142).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-002
- **Dueño:** AIN-18. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:93; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:40; R4_5D_CONTRASTE_LITERAL.md:18; RI11_S1_1_CONCILIACION_SEMANTICA.md:97.
- **Brecha:** P: P54–56: cuatro divisiones y contrato AI propio.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:185 (P136); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P54–56: conservar cuatro divisiones, 36 filas WF-10 y contrato familia/AI previo a implementación; BuildingInfo no forzado a PropInfo; no exigir módulos Road a auxiliares.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2293; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-18.md:139.
- Anclajes comprobados: RI11_S1_3_CRITERIOS.md:185 (P136); RI11_S1_2_CRITERIOS.md:576 (P163).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-013
- **Dueño:** AIN-18. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:94; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:43; R4_5D_CONTRASTE_LITERAL.md:19; RI11_S1_1_CONCILIACION_SEMANTICA.md:98.
- **Brecha:** P: P31/P40/P55: jerarquía real, clase y UI no agotan auxiliares.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:334 (P104); RI11_S1_3_CRITERIOS.md:185 (P136); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P31/P40/P55: mantener jerarquía nativa clase/AI/UI; separar perfil, función y equipamiento Quay, perfil, función y acabado Canal; Avenue no implica arterial, gravel no es lane.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2294; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-18.md:140.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:334 (P104); RI11_S1_3_CRITERIOS.md:185 (P136); RI11_S1_2_CRITERIOS.md:576 (P163).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-080
- **Dueño:** AIN-19A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:95; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:46; R4_5D_CONTRASTE_LITERAL.md:20; RI11_S1_1_CONCILIACION_SEMANTICA.md:99.
- **Brecha:** P: P26–27/P148/P152: tipo y función más independencia Embedded Building.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_3_CRITERIOS.md:221 (P152).
- **Disposición individual:** P26–27: clasificación de recurso por tipo nativo y función, incluidos Props/Trees; Embedded Building se diseña/produce independientemente de asignación a Network; no inferir formato.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2295; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-19A.md:114.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_3_CRITERIOS.md:221 (P152).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-103
- **Dueño:** AIN-19A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:96; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:47; R4_5D_CONTRASTE_LITERAL.md:21; RI11_S1_1_CONCILIACION_SEMANTICA.md:100.
- **Brecha:** P: P135/P148/P157: inventario esperado por elevación existente y evidencia.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_3_CRITERIOS.md:176 (P135).
- **Disposición individual:** P135/P148/P157: inventario esperado por elevación/variante existente con Main/LOD relacionados, fuente y disponibilidad; desconocido no equivale a faltante obligatorio; no crear elevaciones ni exigir LOD universal.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2296; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-19A.md:115.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_3_CRITERIOS.md:176 (P135).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## CP-04
- **Dueño:** AIN-19B. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:97; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:50; R4_5D_CONTRASTE_LITERAL.md:22; RI11_S1_1_CONCILIACION_SEMANTICA.md:101.
- **Brecha:** P: P139–142/P153: condiciones Segment y Node; propietario 19B con 19C colaborador.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:495 (P139); RI11_S1_2_CRITERIOS.md:506 (P140); RI11_S1_2_CRITERIOS.md:518 (P142); RI11_S1_3_CRITERIOS.md:230 (P153).
- **Disposición individual:** P139–142/P153: registrar condiciones nativas por Segment/Node Definition con diccionario Native Flags; multiplicidad permitida no cardinalidad obligatoria; 19B propietario, 19C colaborador; no inferir compatibilidad.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2297; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-19B.md:73.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:495 (P139); RI11_S1_2_CRITERIOS.md:506 (P140); RI11_S1_2_CRITERIOS.md:518 (P142); RI11_S1_3_CRITERIOS.md:230 (P153).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## CP-06
- **Dueño:** AIN-19D. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:103; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:62; R4_5D_CONTRASTE_LITERAL.md:23; RI11_S1_1_CONCILIACION_SEMANTICA.md:107.
- **Brecha:** P: P144/157 y 05490: tipo/procedencia, canales y estados; no exigir _c/_i Networks.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** P144/P157/05490: mapas por tipo y procedencia, estado y canales por shader acreditado; _c/_i ausentes en Networks sin diagnóstico, no extrapolar Props/Buildings ni exigir editor UV. Inventario técnico pendiente de evidencia.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2303; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-19D.md:208.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-087
- **Dueño:** AIN-19E. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:106; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:67; R4_5D_CONTRASTE_LITERAL.md:24; RI11_S1_1_CONCILIACION_SEMANTICA.md:110.
- **Brecha:** P: P149: complejidad informativa, sin presupuesto universal.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:203 (P149).
- **Disposición individual:** P149 incorporada: informar complejidad como estimación; origen/método/unidad cuando existan, no hacer obligatoria fórmula, presupuesto o límite universal.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2306; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-19E.md:159.
- Anclajes comprobados: RI11_S1_3_CRITERIOS.md:203 (P149).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-066
- **Dueño:** AIN-19F. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:107; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:71; R4_5D_CONTRASTE_LITERAL.md:25; RI11_S1_1_CONCILIACION_SEMANTICA.md:111.
- **Brecha:** P: P143–148/P164: CA no explicita _d, Main/LOD y Vertex Paint por perfil.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:531 (P143); RI11_S1_3_CRITERIOS.md:194 (P146); RI11_S1_4_RESERVAS_TECNICAS.md:14 (P147); RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- **Disposición individual:** P146/P147/P148/P164: longitudinales en _d, IMT no dependencia, Main/LOD y material/UV/tiling/máscaras/flags según perfil; Vertex Paint contextual, registrar UV sin editar; reglas no acreditadas diferidas.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2307; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-19F.md:125.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:531 (P143); RI11_S1_3_CRITERIOS.md:194 (P146); RI11_S1_4_RESERVAS_TECNICAS.md:14 (P147); RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_4_RESERVAS_TECNICAS.md:32 (P164).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## CP-11
- **Dueño:** AIN-19G. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:110; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:75; R4_5D_CONTRASTE_LITERAL.md:27; RI11_S1_1_CONCILIACION_SEMANTICA.md:114.
- **Brecha:** P: P157/159 y 05490: faltantes obligatorios antes del paquete, sin falsos diagnósticos.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:563 (P159).
- **Disposición individual:** P157/P159/05490: comprobar integridad y disponibilidad de archivos obligatorios acreditados antes de paquete completo; distinguir borrador, ausencia y desconocido; no diagnosticar _c/_i Networks ni imponer hash como algoritmo.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2310; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-19G.md:94.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:563 (P159).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-067
- **Dueño:** AIN-21A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:111; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:79; R4_5D_CONTRASTE_LITERAL.md:28; RI11_S1_1_CONCILIACION_SEMANTICA.md:115.
- **Brecha:** P: P158/P163: separar ficha transversal y panel manual de 21B.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:553 (P158); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** Ficha 21A por tipo/revisión con medidas, AI/donante, lanes, props, estructuras y evidencia aplicables; distinguir panel manual 21B P158; desconocidos explícitos, no importación automática ni certificación.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2311; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-21A.md:96.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:553 (P158); RI11_S1_2_CRITERIOS.md:576 (P163).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-083
- **Dueño:** AIN-22C. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:118; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:38; R4_5E_CONTRASTE_LITERAL.md:22; RI11_S1_1_CONCILIACION_SEMANTICA.md:122.
- **Brecha:** P: P122/P137: orientación histórica corregida; composiciones independientes.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:320 (P103); RI11_S1_2_CRITERIOS.md:467 (P122); RI11_S1_2_CRITERIOS.md:484 (P137); RI11_S1_3_CRITERIOS.md:95 (P117).
- **Disposición individual:** P117/P122/P137: frontal XZ y planta XY PNG/SVG independientes del zoom/DPI, composición técnica independiente de thumbnail/tooltip; snapshot mínimo 1×1 distinto de preview Workshop; perfil YZ solo pertinente.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2318; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-22C.md:83.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:320 (P103); RI11_S1_2_CRITERIOS.md:467 (P122); RI11_S1_2_CRITERIOS.md:484 (P137); RI11_S1_3_CRITERIOS.md:95 (P117).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-077
- **Dueño:** AIN-23. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:119; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:40; R4_5E_CONTRASTE_LITERAL.md:23; RI11_S1_1_CONCILIACION_SEMANTICA.md:123.
- **Brecha:** P: P25/P58/P112: región y estilo independientes.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:63 (P058); RI11_S1_3_CRITERIOS.md:122 (P125).
- **Disposición individual:** P25/P58/P112/P125: imágenes con W físico aplicable, región/edición, N/S/W solo ratificada y aplicable, función/cantidad/dirección/asimetría/distintivos; sin velocidad/nivel; variar región y estilo cromático independientemente.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2319; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-23.md:155.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:63 (P058); RI11_S1_3_CRITERIOS.md:122 (P125).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## RC-097
- **Dueño:** AIN-23. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:120; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:43; R4_5E_CONTRASTE_LITERAL.md:24; RI11_S1_1_CONCILIACION_SEMANTICA.md:124.
- **Brecha:** P: RAT-03/P123–132: paletas separadas, regionalidad, procedencia; HEX no aprobados.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:104 (P123); RI11_S1_3_CRITERIOS.md:113 (P124); RI11_S1_3_CRITERIOS.md:122 (P125); RI11_S1_4_RESERVAS_TECNICAS.md:5 (P132).
- **Disposición individual:** P123–132/RAT-03: paletas material/función/técnica/interfaz, variación regional y referencia de materiales con licencia/procedencia/versión; no cambiar geometría, función o título al variar color; HEX definitivos y prototipo pendientes.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2320; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-23.md:156.
- Anclajes comprobados: RI11_S1_3_CRITERIOS.md:104 (P123); RI11_S1_3_CRITERIOS.md:113 (P124); RI11_S1_3_CRITERIOS.md:122 (P125); RI11_S1_4_RESERVAS_TECNICAS.md:5 (P132).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## AT-18
- **Dueño:** AIN-24. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:122; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:47; R4_5E_CONTRASTE_LITERAL.md:25; RI11_S1_1_CONCILIACION_SEMANTICA.md:126.
- **Brecha:** P: P106/P116–119: caso integra 23/24/22C, perfiles independientes.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:355 (P106); RI11_S1_2_CRITERIOS.md:440 (P116); RI11_S1_3_CRITERIOS.md:95 (P117); RI11_S1_2_CRITERIOS.md:451 (P118).
- **Disposición individual:** P116–119/P132: misma revisión con zoom/selección distintos, semántica igual; 109×100 transparente y 492×147 sin overlay/velocidad/nivel; snapshot 1×1 válido, composiciones independientes. Prototipo real y legibilidad no ejecutados.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2322; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-24.md:152.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:355 (P106); RI11_S1_2_CRITERIOS.md:440 (P116); RI11_S1_3_CRITERIOS.md:95 (P117); RI11_S1_2_CRITERIOS.md:451 (P118).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-079
- **Dueño:** AIN-25A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:125; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:50; R4_5E_CONTRASTE_LITERAL.md:27; RI11_S1_1_CONCILIACION_SEMANTICA.md:129.
- **Brecha:** P: P39/P54/P163: contrato específico y fuente fiable; no extrapolar Road.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:334 (P104); RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_2_CRITERIOS.md:576 (P163).
- **Disposición individual:** P39/P45/46/P54/P118/P163: plantilla Quay independiente (axonometría, lateral/longitudinal y perfil pertinente), equipamiento acreditado; HW Corner Radius, PW raw sin cálculo; sin carriles ni cotas ficticias; agua/terreno no acreditados por aspecto.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2325; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-25A.md:74.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:334 (P104); RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_2_CRITERIOS.md:576 (P163).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## AT-20
- **Dueño:** AIN-25E. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:129; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:56; R4_5E_CONTRASTE_LITERAL.md:28; RI11_S1_1_CONCILIACION_SEMANTICA.md:133.
- **Brecha:** P: P29–54/P116–119: caso transversal no certifica todos auxiliares.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:440 (P116); RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_3_CRITERIOS.md:95 (P117).
- **Disposición individual:** Conservar AT original auxiliar, señal/decal y brazo largo; plantilla aplicable, fuente conocida/pendiente y encuadre sin recorte/deformación/origen alterado; no inventar W vial ni convertir integración en certificación de familias.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2329; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-25E.md:101.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:440 (P116); RI11_S1_2_CRITERIOS.md:451 (P118); RI11_S1_3_CRITERIOS.md:95 (P117).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-097
- **Dueño:** AIN-26A. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:130; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:57; R4_5E_CONTRASTE_LITERAL.md:29; RI11_S1_1_CONCILIACION_SEMANTICA.md:134.
- **Brecha:** P: P119/P135/P160–161: 26A registra dependencia/revisión; 26B evalúa obsolescencia y 26C regenera.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:161 (P073); RI11_S1_2_CRITERIOS.md:214 (P079); RI11_S1_3_CRITERIOS.md:176 (P135); RI11_S1_2_CRITERIOS.md:563 (P159).
- **Disposición individual:** P119/P135/P160–161: registrar revisión y dependencias conservando publicación anterior; 26A registra, 26B evalúa obsolescencia selectiva, 26C regenera; nueva revisión no hereda certificación ni invalida recursos ajenos.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2330; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-26A.md:126.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:161 (P073); RI11_S1_2_CRITERIOS.md:214 (P079); RI11_S1_3_CRITERIOS.md:176 (P135); RI11_S1_2_CRITERIOS.md:563 (P159).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-085
- **Dueño:** AIN-27. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:133; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:66; R4_5E_CONTRASTE_LITERAL.md:32; RI11_S1_1_CONCILIACION_SEMANTICA.md:137.
- **Brecha:** P: P135/P154–156: esquema, catálogo y entidades/versiones separados.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:176 (P135); RI11_S1_3_CRITERIOS.md:239 (P154); RI11_S1_3_CRITERIOS.md:248 (P156).
- **Disposición individual:** P135/P154–156: JSON intercambio/respaldo con versiones esquema/catálogo/entidad separadas y referencias a versiones concretas (P155); preservar faltantes/raw, biblioteca no paquete; no fijar serializador ni restauración automática.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2333; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-27.md:101.
- Anclajes comprobados: RI11_S1_3_CRITERIOS.md:176 (P135); RI11_S1_3_CRITERIOS.md:239 (P154); RI11_S1_3_CRITERIOS.md:248 (P156).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## US-096
- **Dueño:** AIN-31. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:137; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:82; R4_5E_CONTRASTE_LITERAL.md:36; RI11_S1_1_CONCILIACION_SEMANTICA.md:141.
- **Brecha:** P: P154–157: paquete distinto de biblioteca y salida por revisión.
- **Cobertura remitida:** RI11_S1_3_CRITERIOS.md:239 (P154); RI11_S1_3_CRITERIOS.md:248 (P156).
- **Disposición individual:** P154–157: exportar asset/selección/colección con manifiesto ID/revisión, fecha, plantilla, salida/estado, advertencias y archivos relativos; integridad/disponibilidad y biblioteca separada; no CRP ni hash obligatorio.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2337; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-31.md:76.
- Anclajes comprobados: RI11_S1_3_CRITERIOS.md:239 (P154); RI11_S1_3_CRITERIOS.md:248 (P156).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## AT-17
- **Dueño:** AIN-31. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:138; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:83; R4_5E_CONTRASTE_LITERAL.md:37; RI11_S1_1_CONCILIACION_SEMANTICA.md:142.
- **Brecha:** P: P148/P157–159: lote y formato real, diagnóstico por revisión.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_2_CRITERIOS.md:563 (P159).
- **Disposición individual:** Conservar lote de dos revisiones con manifiesto coherente, archivos relativos, formatos reales PNG/SVG técnico y XLSX/CSV/JSON, diagnóstico por revisión; no CRP ni exigir todos los formatos en cada exportación ordinaria.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.
- Cotejo SPEC v1.1: línea 2338; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-31.md:77.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:541 (P148); RI11_S1_2_CRITERIOS.md:563 (P159).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.

## AT-24
- **Dueño:** AIN-32. Categoría S1.1: Parcial; R3: P.
- **Autoridad:** RI07_DISPOSICION_INTEGRAL.md:139; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:84; R4_5E_CONTRASTE_LITERAL.md:38; RI11_S1_1_CONCILIACION_SEMANTICA.md:143.
- **Brecha:** P: P54/P65–81/P163/P184: flujo histórico más cinco editores, gates y aceptación global.
- **Cobertura remitida:** RI11_S1_2_CRITERIOS.md:73 (P065); RI11_S1_2_CRITERIOS.md:93 (P067); RI11_S1_2_CRITERIOS.md:106 (P068); RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:128 (P070); RI11_S1_2_CRITERIOS.md:139 (P071); RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:161 (P073); RI11_S1_2_CRITERIOS.md:172 (P074); RI11_S1_2_CRITERIOS.md:182 (P075); RI11_S1_2_CRITERIOS.md:192 (P076); RI11_S1_2_CRITERIOS.md:202 (P077); RI11_S1_2_CRITERIOS.md:214 (P079); RI11_S1_2_CRITERIOS.md:224 (P080); RI11_S1_2_CRITERIOS.md:234 (P081); RI11_S1_2_CRITERIOS.md:576 (P163); RI11_S1_3_CRITERIOS.md:257 (P184).
- **Disposición individual:** Conservar flujo GUI Windows local catálogo→exportación y reapertura sin servidor; edición numérica, frontal/planta sincronizadas, flechas/modos/inspector, diff PW/Excel y selección/lote; P54/P163/P184 cinco editores y catálogo común; gates globales intactos, no certificar sin prueba.
- **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo.

## Qué falta para el cierre

S1.5: disposición documental 129/129; no quedan registros sin tratamiento. La ratificación global y cualquier modificación de R9 quedan reservadas al propietario y a S1.8; no se pide repetir las decisiones ya ratificadas. Los 33 D se transfieren como reservas de evidencia, no como tareas ejecutadas; los escenarios de validación de P también quedan por ejecutar en fase autorizada. Si se exige eliminar aquellas reservas antes del cierre, se necesitarán las pruebas indicadas; no resulta procedente dar por cumplidas por análisis documental.

S1.6: cotejo y propagación exhaustiva de las ocho sustituciones; S1.7: consolidación SPEC/tracker bajo autorización; S1.8: auditoría final, revisión de suficiencia y resolución del propietario. RI-11 permanece abierto; RI-13 e implementación no iniciados.
- Cotejo SPEC v1.1: línea 2339; ticket .scratch/ain-vanilla-edition/revision_ux/issues/AIN-32.md:70.
- Anclajes comprobados: RI11_S1_2_CRITERIOS.md:73 (P065); RI11_S1_2_CRITERIOS.md:93 (P067); RI11_S1_2_CRITERIOS.md:106 (P068); RI11_S1_2_CRITERIOS.md:116 (P069); RI11_S1_2_CRITERIOS.md:128 (P070); RI11_S1_2_CRITERIOS.md:139 (P071); RI11_S1_2_CRITERIOS.md:150 (P072); RI11_S1_2_CRITERIOS.md:161 (P073); RI11_S1_2_CRITERIOS.md:172 (P074); RI11_S1_2_CRITERIOS.md:182 (P075); RI11_S1_2_CRITERIOS.md:192 (P076); RI11_S1_2_CRITERIOS.md:202 (P077); RI11_S1_2_CRITERIOS.md:214 (P079); RI11_S1_2_CRITERIOS.md:224 (P080); RI11_S1_2_CRITERIOS.md:234 (P081); RI11_S1_2_CRITERIOS.md:576 (P163); RI11_S1_3_CRITERIOS.md:257 (P184).
- Dictamen: Residuo explícito reproducido en SPEC y propietario; mantener reserva hasta disposición formal y evidencia aplicable.
