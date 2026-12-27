# RI-11 — P1: revisión individual de 30 remisiones totales

Base G7 SHA-256: 87f4ec2e02dfb90302bb9519aab8e3e9873e5f4278330f948ce97d55328814fa

30/30 identidades y propietarios, fuentes R9/R3/R4.5/S1.1, condiciones literales en anexos y SPEC, remisiones en ticket propietario. 24 directas; 6 transversales (10 pares condición–propietario no duplicados localmente, presentes en destinos ratificados). No reasignar ni añadir dependencias. No levantar R9 sin ratificación de disposición. Pruebas funcionales pendientes.

## RC-001 — AIN-S02
- Brecha: P: equivalencia de dos propiedades no demuestra identidad por entidad+nombre ni uso por todos los consumidores.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:12; AIN_WF-UX-08_R3A_Contraste_Transversal.md:12; R4_5A_CONTRASTE_LITERAL.md:7; RI11_S1_1_CONCILIACION_SEMANTICA.md:16.
- Disposición vigente: Consumidores y clave entidad+nombre son justamente las dos carencias; ambas condiciones incorporadas. Conservar condiciones originales y límites del contraste R4.5.
- P068 (RI11_S1_2_CRITERIOS.md:106, encabezado): Consultar la misma propiedad contextual desde inspector, diagnóstico, ayuda y ficha; las cuatro superficies consumen el diccionario central con la misma definición y procedencia, sin duplicar o contradecir registros. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S02.
- P087 (RI11_S1_2_CRITERIOS.md:265, encabezado): Consultar propiedades homónimas de dos entidades; identificarlas por entidad y nombre nativo, conservar registros independientes, y resolver la misma entrada contextual en los consumidores. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S02.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-025 — AIN-S02
- Brecha: P: enlace a definición no demuestra separación literal/traducción/interpretación.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:13; AIN_WF-UX-08_R3A_Contraste_Transversal.md:13; R4_5A_CONTRASTE_LITERAL.md:8; RI11_S1_1_CONCILIACION_SEMANTICA.md:17.
- Disposición vigente: Literal inglés y separación de cuatro clases cubren la carencia. Conservar condiciones originales y límites del contraste R4.5.
- P085 (RI11_S1_2_CRITERIOS.md:244, encabezado): Comparar descripción inglesa mostrada con fuente nativa y conservarla literalmente, incluidas grafías; traducción/interpretación separadas. Si no existe tooltip, indicarlo sin reconstruirlo; panel manual conserva nombre nativo. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S02, AIN-21B.
- P086 (RI11_S1_2_CRITERIOS.md:255, encabezado): Consultar propiedad con descripción nativa, traducción, interpretación técnica y comportamiento observado como cuatro campos distinguibles y con evidencia correspondiente; una hipótesis o descripción no se presenta como observación; ausencia no se rellena. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S02.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-011 — AIN-S03
- Brecha: P: deshacer/rehacer valor no distingue historial persistido de edición.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:18; AIN_WF-UX-08_R3A_Contraste_Transversal.md:19; R4_5A_CONTRASTE_LITERAL.md:13; RI11_S1_1_CONCILIACION_SEMANTICA.md:22.
- Disposición vigente: Separación de historial confirmado y edición. Conservar condiciones originales y límites del contraste R4.5.
- P073 (RI11_S1_2_CRITERIOS.md:161, encabezado): Editar un borrador, Undo y Redo, confirmar según contrato; historial de edición y revisiones persistidas son independientes; Undo/Redo no reescribe automáticamente una revisión confirmada/publicada ni promueve un borrador. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S03, AIN-26A.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-090 — AIN-S03
- Brecha: P: preservar dirección tras reflexión física no prueba operación inversa ni diferencia de orientación nativa/mesh.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:20; AIN_WF-UX-08_R3A_Contraste_Transversal.md:21; R4_5B_CONTRASTE_LITERAL.md:11; RI11_S1_1_CONCILIACION_SEMANTICA.md:24.
- Disposición vigente: Ambas operaciones y distinción mesh/orientación cubiertas conjuntamente. No exigir todas las operaciones en todas las familias.
- P072 (RI11_S1_2_CRITERIOS.md:150, encabezado): Reflejar físicamente sin invertir función; en caso independiente invertir función sin reflejar físicamente. Mostrar estados distintos para simetría física y funcional; ninguna operación deduce reflexión mesh u orientación nativa. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S03, AIN-22A.
- P142 (RI11_S1_2_CRITERIOS.md:518, encabezado): Ejercitar por separado reflexión física, inversión funcional, reflexión de mesh y orientación nativa: una no desencadena implícitamente las demás. Registrar valores/condiciones nativas acreditadas, no inferirlas por geometría ni efecto de mesh. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S03, AIN-05, AIN-19B, AIN-19C.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-014 — AIN-S04
- Brecha: P: localizar entidad y motivo omite gravedad, revisión y alcance de bloqueo.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:21; AIN_WF-UX-08_R3A_Contraste_Transversal.md:22; R4_5B_CONTRASTE_LITERAL.md:12; RI11_S1_1_CONCILIACION_SEMANTICA.md:25.
- Disposición vigente: Regla, gravedad, revisión y alcance más hipótesis no bloqueantes. R4.5-B: revisión/nivel universal por diagnóstico son detalles candidatos; no imponerlos. P160 rige verificación por revisión.
- P076 (RI11_S1_2_CRITERIOS.md:192, encabezado): Navegar desde diagnóstico hasta entidad/regla/revisión afectada, distinguiendo gravedad y alcance exacto de bloqueo; un error impide únicamente la salida afectada y la advertencia/hipótesis sin evidencia no bloquea por sí sola. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S04.
- P092 (RI11_S1_2_CRITERIOS.md:275, encabezado): Registrar hipótesis no verificada como tal; consultar diagnóstico e intentar salida: la hipótesis por sí sola no la bloquea. Impedir únicamente salidas con incumplimiento acreditado de regla aplicable, sin inventar umbrales ni validar comportamiento por presencia. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S02, AIN-S04.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-004 — AIN-S05
- Brecha: P: redimensionamiento no verifica ocultar/restaurar ni contexto permanente.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:27; AIN_WF-UX-08_R3A_Contraste_Transversal.md:30; R4_5A_CONTRASTE_LITERAL.md:9; RI11_S1_1_CONCILIACION_SEMANTICA.md:31.
- Disposición vigente: Ventana y paneles con contexto, ocultar/restaurar. Conservar condiciones originales y límites del contraste R4.5.
- P065 (RI11_S1_2_CRITERIOS.md:73, encabezado): Desde una única ventana principal navegar Roads, Quays, Flood Walls, Canals y Fences y acceder al editor especializado correspondiente; cambiar familia no uniformiza cálculos ni obliga a abrir otra ventana principal. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S05.
- P066 (RI11_S1_2_CRITERIOS.md:83, encabezado): Redimensionar, ocultar y restaurar paneles dentro del workspace; en cada transición mantener visible contexto del candidato activo y familia, sin mutar candidato ni revisión. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S05.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-005 — AIN-S05
- Brecha: P: alternar una capa no demuestra aplicabilidad a cada familia.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:28; AIN_WF-UX-08_R3A_Contraste_Transversal.md:31; R4_5A_CONTRASTE_LITERAL.md:10; RI11_S1_1_CONCILIACION_SEMANTICA.md:32.
- Disposición vigente: Aplicabilidad de capas y ausencia de contenido ficticio. Conservar condiciones originales y límites del contraste R4.5.
- P070 (RI11_S1_2_CRITERIOS.md:128, encabezado): En cada familia y contexto aplicable activar, ocultar y combinar capas configurables; las no aplicables no crean gráficos y las desconocidas no simulan datos; ninguna operación modifica datos. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S05, AIN-22A.
- P106 (RI11_S1_2_CRITERIOS.md:355, encabezado): Contrastar las 16 capas aprobadas: Physical Geometry, Functional Geometry, Mesh Geometry, Dimensions, Coordinates, Direction, Props & Trees, Markings, Terrain, Water, Collision Envelope, Water Blocking, Structures, Reference, Diagnostics, Selection. Cada una tiene aplicabilidad por familia/contexto; ausencia o desconocido no genera datos, ni activa regla técnica sin evidencia. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S05, AIN-22A.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-008 — AIN-S05
- Brecha: P: zoom+ajuste no cubre desplazamiento, indicador de escala y cuadrícula del contrato visual.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:29; AIN_WF-UX-08_R3A_Contraste_Transversal.md:32; R4_5A_CONTRASTE_LITERAL.md:11; RI11_S1_1_CONCILIACION_SEMANTICA.md:33.
- Disposición vigente: Desplazamiento, cuadrícula, escala y ausencia de mutación. Conservar condiciones originales y límites del contraste R4.5.
- P071 (RI11_S1_2_CRITERIOS.md:139, encabezado): Ejecutar zoom, pan, encuadre y exageración vertical y regresar a escala normal; dimensiones, coordenadas, identidad y geometría almacenadas permanecen idénticas antes/después. Transformaciones exclusivamente visuales. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S05, AIN-22A.
- P110 (RI11_S1_2_CRITERIOS.md:396, encabezado): Ejecutar zoom, pan, encuadre, mostrar cuadrícula e indicador de escala; a escala normal comprobar proporcionalidad y relación indicada con distancias conocidas, operaciones sin mutación geométrica ni cambio de identidad. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S05, AIN-22A.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-009 — AIN-S05
- Brecha: P: escala visual sin etiqueta de exageración deja ambigua medida.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:30; AIN_WF-UX-08_R3A_Contraste_Transversal.md:33; R4_5A_CONTRASTE_LITERAL.md:12; RI11_S1_1_CONCILIACION_SEMANTICA.md:34.
- Disposición vigente: Exageración explícita y no modifica dimensiones. Conservar condiciones originales y límites del contraste R4.5.
- P071 (RI11_S1_2_CRITERIOS.md:139, encabezado): Ejecutar zoom, pan, encuadre y exageración vertical y regresar a escala normal; dimensiones, coordenadas, identidad y geometría almacenadas permanecen idénticas antes/después. Transformaciones exclusivamente visuales. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S05, AIN-22A.
- P111 (RI11_S1_2_CRITERIOS.md:407, encabezado): Activar exageración vertical, identificar explícitamente que está activa (factor cuando corresponda), restaurar proporcionalidad; cotas, geometría interna y referencias permanecen sin cambio. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S05, AIN-22A.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-021 — AIN-S06
- Brecha: P: recuperar una preferencia no comprueba aislamiento respecto al candidato.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:33; AIN_WF-UX-08_R3A_Contraste_Transversal.md:39; R4_5A_CONTRASTE_LITERAL.md:14; RI11_S1_1_CONCILIACION_SEMANTICA.md:37.
- Disposición vigente: Aislamiento por ámbito respecto al candidato/restauración. Conservar condiciones originales y límites del contraste R4.5.
- P080 (RI11_S1_2_CRITERIOS.md:224, encabezado): Cambiar preferencia en ámbito A, cerrar/reabrir; A restaura su valor, B conserva el suyo y las revisiones del candidato quedan intactas. Sin propagación automática entre ámbitos. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S06.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-026 — AIN-S06
- Brecha: P: editar y confirmar omite cancelar y diferencia borrador/revisión.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:34; AIN_WF-UX-08_R3A_Contraste_Transversal.md:40; R4_5B_CONTRASTE_LITERAL.md:18; RI11_S1_1_CONCILIACION_SEMANTICA.md:38.
- Disposición vigente: R7-C1–C5 explícitos; ejecución de gate no acreditada. R7.1 vinculante solo C1–C5; gate no ejecutado. No promover otros detalles del caso.
- P079 (RI11_S1_2_CRITERIOS.md:214, encabezado): Aplicar los cinco casos completos R7-C1–C5 (R7.1): borrador distinguible, recuperación ofrecida sin sustituir A, identidad y revisión base conservadas, confirmar/cancelar sin alterar historial y ausencia de borrador sin inventarlo. El contrato mínimo S06→26A y el gate completo S06→32 no cambian. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S06.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## US-019 — AIN-05
- Brecha: P: P74 requiere distinguir modos ancho; CA solo dice ancho libre.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:35; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:15; R4_5C_CONTRASTE_LITERAL.md:7; RI11_S1_1_CONCILIACION_SEMANTICA.md:39.
- Disposición vigente: Conservar Free/Fixed diferenciados y ajustes autorizados; no cambia reglas históricas de zoning. Conservar restricciones históricas zoning y alcance Road.
- P074 (RI11_S1_2_CRITERIOS.md:172, encabezado): Editar dimensiones en Free Width y Fixed Width distinguiendo variación de ancho total y restricción fija; ante incompatibilidad en Fixed mostrar propuesta de ajustes con prioridad vigente US-020 (aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último, sin ordenar estrictamente los preferidos) o rechazar, y aplicar solo tras autorización expresa; cancelar conserva dimensiones. Sin redistribución automática. — SPEC: literal; propietario: literal; destinos acreditados: AIN-05.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## US-025 — AIN-05
- Brecha: P: P142 diferencia reflexión geométrica, función, mesh y orientación nativa; CA no distingue.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:36; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:18; R4_5C_CONTRASTE_LITERAL.md:8; RI11_S1_1_CONCILIACION_SEMANTICA.md:40.
- Disposición vigente: Las cuatro operaciones quedan diferenciadas; las condiciones históricas de asimetría siguen. No garantizar espejo nativo, barrera universal ni ancho automático.
- P072 (RI11_S1_2_CRITERIOS.md:150, encabezado): Reflejar físicamente sin invertir función; en caso independiente invertir función sin reflejar físicamente. Mostrar estados distintos para simetría física y funcional; ninguna operación deduce reflexión mesh u orientación nativa. — SPEC: literal; propietario: remisión, no copia local; destinos acreditados: AIN-S03, AIN-22A.
- P142 (RI11_S1_2_CRITERIOS.md:518, encabezado): Ejercitar por separado reflexión física, inversión funcional, reflexión de mesh y orientación nativa: una no desencadena implícitamente las demás. Registrar valores/condiciones nativas acreditadas, no inferirlas por geometría ni efecto de mesh. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S03, AIN-05, AIN-19B, AIN-19C.
- Dictamen: Remisión transversal acreditada; mantener hasta ratificación de disposición.

## RC-042 — AIN-05
- Brecha: P: caso genérico de redistribución omite orden de preferencia y consentimiento.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:37; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:21; R4_5C_CONTRASTE_LITERAL.md:9; RI11_S1_1_CONCILIACION_SEMANTICA.md:41.
- Disposición vigente: Consentimiento y orden de preferencia US-020 quedan explícitos, sin imponer orden entre preferidos. No imponer orden estricto entre elementos preferidos ni ajuste automático de carril.
- P074 (RI11_S1_2_CRITERIOS.md:172, encabezado): Editar dimensiones en Free Width y Fixed Width distinguiendo variación de ancho total y restricción fija; ante incompatibilidad en Fixed mostrar propuesta de ajustes con prioridad vigente US-020 (aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último, sin ordenar estrictamente los preferidos) o rechazar, y aplicar solo tras autorización expresa; cancelar conserva dimensiones. Sin redistribución automática. — SPEC: literal; propietario: literal; destinos acreditados: AIN-05.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## US-028 — AIN-06
- Brecha: P: CA Y vertical es histórico, sustituido por P122; altura física no es VerticalOffset nativo.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:39; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:24; R4_5C_CONTRASTE_LITERAL.md:11; RI11_S1_1_CONCILIACION_SEMANTICA.md:43.
- Disposición vigente: Ejes sustituidos y altura física distinta de VerticalOffset. P122 prevalece; no migrar raw ni reinterpretar VerticalOffset.
- P122 (RI11_S1_2_CRITERIOS.md:467, encabezado): Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A, AIN-21A, AIN-06, AIN-08C, AIN-08D, AIN-11, AIN-22C, AIN-19F.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## US-029 — AIN-06
- Brecha: P: mismo conflicto de eje P122.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:40; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:25; R4_5C_CONTRASTE_LITERAL.md:12; RI11_S1_1_CONCILIACION_SEMANTICA.md:44.
- Disposición vigente: Ejes y plano vigente, sin migrar raw. P122 prevalece; no universalizar número de lanes.
- P122 (RI11_S1_2_CRITERIOS.md:467, encabezado): Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A, AIN-21A, AIN-06, AIN-08C, AIN-08D, AIN-11, AIN-22C, AIN-19F.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-040 — AIN-08C
- Brecha: P: P103/122 coordenadas locales/globales necesitan origen/unidades; no reinterpretar offsets.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:48; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:39; R4_5C_CONTRASTE_LITERAL.md:19; RI11_S1_1_CONCILIACION_SEMANTICA.md:52.
- Disposición vigente: Marco local/global, origen, unidades y offset literal. Conservar condiciones originales y límites del contraste R4.5.
- P103 (RI11_S1_2_CRITERIOS.md:320, encabezado): En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A, AIN-21A, AIN-22B, AIN-08C, AIN-19F.
- P122 (RI11_S1_2_CRITERIOS.md:467, encabezado): Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A, AIN-21A, AIN-06, AIN-08C, AIN-08D, AIN-11, AIN-22C, AIN-19F.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-049 — AIN-08D
- Brecha: P: case distingue campos pero falta efecto de editar uno; P122/RAT-03.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:51; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:44; R4_5C_CONTRASTE_LITERAL.md:22; RI11_S1_1_CONCILIACION_SEMANTICA.md:55.
- Disposición vigente: Eje vigente, diferencia Surface Elevation/VerticalOffset y edición independiente explícitas. Conservar condiciones originales y límites del contraste R4.5.
- P122 (RI11_S1_2_CRITERIOS.md:467, encabezado): Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A, AIN-21A, AIN-06, AIN-08C, AIN-08D, AIN-11, AIN-22C, AIN-19F.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## US-033 — AIN-09
- Brecha: P: P75/115 casos necesitan correspondencia explícita de roles y excepciones, no índices.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:59; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:54; R4_5C_CONTRASTE_LITERAL.md:25; RI11_S1_1_CONCILIACION_SEMANTICA.md:63.
- Disposición vigente: Roles, excepciones y comparación sin edición explícitos en P075; P115 conserva obligación visual adicional. P115 complementa visualización; preservar excepciones y roles; no algoritmo obligatorio.
- P075 (RI11_S1_2_CRITERIOS.md:182, encabezado): Comparar Ground, Elevated, Bridge, Slope y Tunnel existentes con C compartido cuando corresponde, PW local, referencias, correspondencia explícita de roles (no por índices) y excepciones explícitas; diferenciar cambios proyectados y locales. La comparación no edita, elimina huérfanos ni sobrescribe excepciones; toda adaptación sigue reglas de proyección y confirmación vigentes, sin extender excepciones a otra familia. — SPEC: literal; propietario: literal; destinos acreditados: AIN-09.
- P115 (RI11_S1_3_CRITERIOS.md:86, encabezado): Comparar elevaciones mostrando diferencias mediante estados visuales según aplicabilidad; conservar proyección y datos originales. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A, AIN-09.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-032 — AIN-09
- Brecha: P: RAT-03 excepción local no concede override global entre familias.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:60; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:59; R4_5C_CONTRASTE_LITERAL.md:26; RI11_S1_1_CONCILIACION_SEMANTICA.md:64.
- Disposición vigente: Excepciones locales y reglas de proyección, sin trasladar a otra familia. Excepción aplicable, no override universal.
- P075 (RI11_S1_2_CRITERIOS.md:182, encabezado): Comparar Ground, Elevated, Bridge, Slope y Tunnel existentes con C compartido cuando corresponde, PW local, referencias, correspondencia explícita de roles (no por índices) y excepciones explícitas; diferenciar cambios proyectados y locales. La comparación no edita, elimina huérfanos ni sobrescribe excepciones; toda adaptación sigue reglas de proyección y confirmación vigentes, sin extender excepciones a otra familia. — SPEC: literal; propietario: literal; destinos acreditados: AIN-09.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-056 — AIN-09
- Brecha: P: comparar unidades comunes no explicita referencia y cotas locales.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:61; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:61; R4_5C_CONTRASTE_LITERAL.md:27; RI11_S1_1_CONCILIACION_SEMANTICA.md:65.
- Disposición vigente: C/PW/referencia local y comparación no mutante. No extender C/PW/W a auxiliares.
- P075 (RI11_S1_2_CRITERIOS.md:182, encabezado): Comparar Ground, Elevated, Bridge, Slope y Tunnel existentes con C compartido cuando corresponde, PW local, referencias, correspondencia explícita de roles (no por índices) y excepciones explícitas; diferenciar cambios proyectados y locales. La comparación no edita, elimina huérfanos ni sobrescribe excepciones; toda adaptación sigue reglas de proyección y confirmación vigentes, sin extender excepciones a otra familia. — SPEC: literal; propietario: literal; destinos acreditados: AIN-09.
- P103 (RI11_S1_2_CRITERIOS.md:320, encabezado): En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente. — SPEC: literal; propietario: remisión, no copia local; destinos acreditados: AIN-22A, AIN-21A, AIN-22B, AIN-08C, AIN-19F.
- Dictamen: Remisión transversal acreditada; mantener hasta ratificación de disposición.

## US-040 — AIN-11
- Brecha: P: P122 plano perfil longitudinal YZ y orígenes explícitos; CA ejemplo 64×12 no norma.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:65; AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md:71; R4_5C_CONTRASTE_LITERAL.md:29; RI11_S1_1_CONCILIACION_SEMANTICA.md:69.
- Disposición vigente: YZ y orígenes explícitos; ejemplo 64×12 histórico no norma. 64×12 ejemplo, no regla universal de pendiente/longitud/gálibo.
- P103 (RI11_S1_2_CRITERIOS.md:320, encabezado): En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente. — SPEC: literal; propietario: remisión, no copia local; destinos acreditados: AIN-22A, AIN-21A, AIN-22B, AIN-08C, AIN-19F.
- P122 (RI11_S1_2_CRITERIOS.md:467, encabezado): Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A, AIN-21A, AIN-06, AIN-08C, AIN-08D, AIN-11, AIN-22C, AIN-19F.
- Dictamen: Remisión transversal acreditada; mantener hasta ratificación de disposición.

## RC-039 — AIN-19F
- Brecha: P: RAT-03/P103/P122: referencia y marco explícitos.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:108; AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md:73; R4_5D_CONTRASTE_LITERAL.md:26; RI11_S1_1_CONCILIACION_SEMANTICA.md:112.
- Disposición vigente: Marco y origen relativos/absolutos explícitos, sin reinterpretar raw. No inventar API o transformación nativa.
- P103 (RI11_S1_2_CRITERIOS.md:320, encabezado): En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A, AIN-21A, AIN-22B, AIN-08C, AIN-19F.
- P122 (RI11_S1_2_CRITERIOS.md:467, encabezado): Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A, AIN-21A, AIN-06, AIN-08C, AIN-08D, AIN-11, AIN-22C, AIN-19F.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-006 — AIN-22A
- Brecha: P: P103/P107/P108/P137: coordenadas requieren marco y cuatro niveles de detalle.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:113; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:22; R4_5E_CONTRASTE_LITERAL.md:19; RI11_S1_1_CONCILIACION_SEMANTICA.md:117.
- Disposición vigente: Origen, marco, cuatro niveles y precisión incorporados; referencia de producción P137. D1–D4 y ejes según pertinencia; no imponer exportación universal.
- P103 (RI11_S1_2_CRITERIOS.md:320, encabezado): En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A, AIN-21A, AIN-22B, AIN-08C, AIN-19F.
- P107 (RI11_S1_2_CRITERIOS.md:366, encabezado): Cambiar entre D1 general, D2 componentes, D3 funcional y D4 producción; verificar nivel de detalle y cotas conforme al contrato visual, sin alterar valores del modelo ni forzar datos no aplicables. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A.
- P108 (RI11_S1_2_CRITERIOS.md:376, encabezado): Cambiar precisión visual de cotas y comparar datos almacenados y resultados internos antes/después: idénticos; redondeo de presentación no cambia incremento ni precisión del cálculo. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A.
- P137 (RI11_S1_2_CRITERIOS.md:484, encabezado): Con la revisión de origen, entregar tabla de coordenadas y geometría de referencia para producción, con marco, origen, unidades y ejes P122. Conservar parámetros raw CS1 separados; no equiparar referencia a mesh ni generar mesh automático. — SPEC: literal; propietario: literal; destinos acreditados: AIN-21A, AIN-22A.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## RC-059 — AIN-22A
- Brecha: P: P100/P105/P106: separar representación, no solo alternar apariencia.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:114; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:23; R4_5E_CONTRASTE_LITERAL.md:20; RI11_S1_1_CONCILIACION_SEMANTICA.md:118.
- Disposición vigente: Tipos y capas según aplicabilidad en lugar de alternar apariencia. Conservar condiciones originales y límites del contraste R4.5.
- P100 (RI11_S1_2_CRITERIOS.md:297, encabezado): Consultar desde el mismo candidato representaciones técnica, funcional, de producción y de presentación como modos distinguibles; compartir datos no implica equivalencia de geometría ni composición gráfica. Ningún modo altera los datos ni fabrica mesh. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A.
- P105 (RI11_S1_2_CRITERIOS.md:345, encabezado): En un candidato con límites no coincidentes, distinguir geometría física, funcional, mesh y envolventes de comportamiento, cada una con significado y evidencia propios; ausencia de mesh/envolvente acreditada no produce geometría ficticia ni inferencia de efecto. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22A.
- P106 (RI11_S1_2_CRITERIOS.md:355, encabezado): Contrastar las 16 capas aprobadas: Physical Geometry, Functional Geometry, Mesh Geometry, Dimensions, Coordinates, Direction, Props & Trees, Markings, Terrain, Water, Collision Envelope, Water Blocking, Structures, Reference, Diagnostics, Selection. Cada una tiene aplicabilidad por familia/contexto; ausencia o desconocido no genera datos, ni activa regla técnica sin evidencia. — SPEC: literal; propietario: literal; destinos acreditados: AIN-S05, AIN-22A.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## CV-14 — AIN-22B
- Brecha: P: P54/P104/P163: especificidad de cinco familias requiere casos concretos.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:117; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:37; R4_5E_CONTRASTE_LITERAL.md:21; RI11_S1_1_CONCILIACION_SEMANTICA.md:121.
- Disposición vigente: Cinco familias identificadas con casos y contratantes; evidencia nativa sigue exigida. No extrapolar fórmulas Roads; evidencia nativa sigue pendiente.
- P104 (RI11_S1_2_CRITERIOS.md:334, encabezado): Comparar vistas especializadas Roads, Quays, Flood Walls, Canals y Fences según contrato de familia; sólo representar parámetros y capas aplicables. Fence y otros datos sin evidencia permanecen desconocidos, no se extrapolan vistas viales. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22B, AIN-22A.
- P118 (RI11_S1_2_CRITERIOS.md:451, encabezado): Comprobar plantillas específicas Roads, Quays, Flood Walls, Canals y Fences, incluidas composiciones pertinentes de thumbnail/tooltip según contratos respectivos; no aplicar W/PW/C Roads a auxiliares ni inventar agua/aspecto Fence. Verificación de representación y evidencia nativa pendientes. — SPEC: literal; propietario: literal; destinos acreditados: AIN-22B, AIN-23, AIN-24, AIN-25A, AIN-25B, AIN-25C, AIN-25D.
- P163 (RI11_S1_2_CRITERIOS.md:576, encabezado): Recorrer producción de las cinco familias (Roads, Quays, Flood Walls, Canals, Fences) con contratos, lógica y parámetros propios en cada etapa aplicable; componentes/servicios comunes no imponen reglas incompatibles ni fórmulas Road a auxiliares. Preservar datos desconocidos, gates de familia/AI y producción manual. — SPEC: literal; propietario: remisión, no copia local; destinos acreditados: AIN-21B, AIN-S01, AIN-07B, AIN-07C, AIN-07D, AIN-07E.
- Dictamen: Remisión transversal acreditada; mantener hasta ratificación de disposición.

## AT-19 — AIN-24
- Brecha: P: P72/P105/P106: simetría y límites físicos/funcionales deben distinguirse.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:123; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:48; R4_5E_CONTRASTE_LITERAL.md:26; RI11_S1_1_CONCILIACION_SEMANTICA.md:127.
- Disposición vigente: Simetría física/funcional, límites y capas distinguibles; conservar test original. Conservar parejas originales y prueba real pendiente.
- P072 (RI11_S1_2_CRITERIOS.md:150, encabezado): Reflejar físicamente sin invertir función; en caso independiente invertir función sin reflejar físicamente. Mostrar estados distintos para simetría física y funcional; ninguna operación deduce reflexión mesh u orientación nativa. — SPEC: literal; propietario: remisión, no copia local; destinos acreditados: AIN-S03, AIN-22A.
- P105 (RI11_S1_2_CRITERIOS.md:345, encabezado): En un candidato con límites no coincidentes, distinguir geometría física, funcional, mesh y envolventes de comportamiento, cada una con significado y evidencia propios; ausencia de mesh/envolvente acreditada no produce geometría ficticia ni inferencia de efecto. — SPEC: literal; propietario: remisión, no copia local; destinos acreditados: AIN-22A.
- P106 (RI11_S1_2_CRITERIOS.md:355, encabezado): Contrastar las 16 capas aprobadas: Physical Geometry, Functional Geometry, Mesh Geometry, Dimensions, Coordinates, Direction, Props & Trees, Markings, Terrain, Water, Collision Envelope, Water Blocking, Structures, Reference, Diagnostics, Selection. Cada una tiene aplicabilidad por familia/contexto; ausencia o desconocido no genera datos, ni activa regla técnica sin evidencia. — SPEC: literal; propietario: remisión, no copia local; destinos acreditados: AIN-S05, AIN-22A.
- Dictamen: Remisión transversal acreditada; mantener hasta ratificación de disposición.

## US-090 — AIN-30A
- Brecha: P: P76/P114/P159: diagnóstico bloquea solo salida afectada, hipótesis no error probado.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:134; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:73; R4_5E_CONTRASTE_LITERAL.md:33; RI11_S1_1_CONCILIACION_SEMANTICA.md:138.
- Disposición vigente: Bloqueo concreto, no hipótesis, señales no cromáticas y dimensiones independientes. No bloquear guardado/exportación de borrador identificado por hipótesis.
- P076 (RI11_S1_2_CRITERIOS.md:192, encabezado): Navegar desde diagnóstico hasta entidad/regla/revisión afectada, distinguiendo gravedad y alcance exacto de bloqueo; un error impide únicamente la salida afectada y la advertencia/hipótesis sin evidencia no bloquea por sí sola. — SPEC: literal; propietario: remisión, no copia local; destinos acreditados: AIN-S04.
- P092 (RI11_S1_2_CRITERIOS.md:275, encabezado): Registrar hipótesis no verificada como tal; consultar diagnóstico e intentar salida: la hipótesis por sí sola no la bloquea. Impedir únicamente salidas con incumplimiento acreditado de regla aplicable, sin inventar umbrales ni validar comportamiento por presencia. — SPEC: literal; propietario: remisión, no copia local; destinos acreditados: AIN-S02, AIN-S04.
- P114 (RI11_S1_2_CRITERIOS.md:429, encabezado): Sin distinguir colores, comprobar que estados, advertencias y diferencias funcionales se reconocen mediante texto, símbolo u otra señal no cromática, tanto en diagnóstico como en vistas aplicables; no certificar accesibilidad integral ni imponer umbrales no aprobados. — SPEC: literal; propietario: remisión, no copia local; destinos acreditados: AIN-S04, AIN-S05.
- P159 (RI11_S1_2_CRITERIOS.md:563, encabezado): Registrar preparación del diseño/documental, disponibilidad de recursos y verificación efectiva como dimensiones independientes; comparar diseño preparado con archivo faltante y archivo disponible sin prueba real. Conservar seis estados SPEC §4.8, revisión de evidencia y bloqueo solo de salida afectada; no promover a verificado por preparar/exportar. — SPEC: literal; propietario: literal; destinos acreditados: AIN-19G, AIN-30B, AIN-30A, AIN-30C.
- Dictamen: Remisión transversal acreditada; mantener hasta ratificación de disposición.

## US-093 — AIN-30A
- Brecha: P: P159: seis estados históricos distintos de preparación/disponibilidad/verificación.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:135; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:74; R4_5E_CONTRASTE_LITERAL.md:34; RI11_S1_1_CONCILIACION_SEMANTICA.md:139.
- Disposición vigente: Seis estados preservados y tres dimensiones separadas. Seis estados originales; no crear nuevos ni promover automáticamente.
- P159 (RI11_S1_2_CRITERIOS.md:563, encabezado): Registrar preparación del diseño/documental, disponibilidad de recursos y verificación efectiva como dimensiones independientes; comparar diseño preparado con archivo faltante y archivo disponible sin prueba real. Conservar seis estados SPEC §4.8, revisión de evidencia y bloqueo solo de salida afectada; no promover a verificado por preparar/exportar. — SPEC: literal; propietario: literal; destinos acreditados: AIN-19G, AIN-30B, AIN-30A, AIN-30C.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## US-092 — AIN-30C
- Brecha: P: P159/P160: preparación, disponibilidad y verificación separadas.
- Autoridad: RI07_DISPOSICION_INTEGRAL.md:136; AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md:78; R4_5E_CONTRASTE_LITERAL.md:35; RI11_S1_1_CONCILIACION_SEMANTICA.md:140.
- Disposición vigente: Preparación, recurso y verificación independientes; P160 conserva revisión concreta. P160 conserva revisión concreta; no transferir verificación.
- P159 (RI11_S1_2_CRITERIOS.md:563, encabezado): Registrar preparación del diseño/documental, disponibilidad de recursos y verificación efectiva como dimensiones independientes; comparar diseño preparado con archivo faltante y archivo disponible sin prueba real. Conservar seis estados SPEC §4.8, revisión de evidencia y bloqueo solo de salida afectada; no promover a verificado por preparar/exportar. — SPEC: literal; propietario: literal; destinos acreditados: AIN-19G, AIN-30B, AIN-30A, AIN-30C.
- Dictamen: Remisión directa acreditada; candidata a levantar brecha documental, no aceptación funcional.

## Continuidad
63/129 revisadas: 33 D y 30 P. 66 P pendientes (53 P2, 13 P3). 0 levantadas. RI-11 abierto. RI-13, juego e implementación no iniciados.
