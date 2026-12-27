# Fuentes y protocolo de evidencia

Fuente local excluida: `addons.zip`, adjunta al proyecto original. Buscarla entre los archivos del proyecto o verificar el archivo montado antes de abrirlo. Contenido conocido:
- NetInfo_Master_v2.tsv (referencia de prefabs, preferir a versión anterior)
- NetInfo_Master.tsv (histórica)
- NetInfo_List.txt (lista de redes)
- NetInfo_Lanes.tsv
- NetInfo_LaneProps.tsv
- NetInfo_Nodes.tsv
- NetInfo_Segments.tsv

Consultar encabezados reales y claves de unión antes de extraer datos. Mantener valores donante inalterados y campos de diseño separados. No asumir que cada prefab es una carretera independiente: relacionar variantes de elevación. Clasificar por AI y familia. Verificar tipos/vehículos de lanes y dirección en la fuente. Los costes, mantenimiento y ruido AI no están en el volcado según la revisión anterior: pedir extracción adicional cuando sea necesaria. No duplicar la fuente en entregables.

Referencias a investigar (no son certificación de los anchos previos): US AASHTO Green Book, FHWA, NACTO Urban Street Design Guide, manuales oficiales estatales/municipales; ES Norma 3.1-IC y manuales urbanos; DE RASt/RAA/RAL según ámbito; IT DM 5 noviembre 2001 y guías urbanas aplicables; AU Austroads y suplementos estatales; JP MLIT Road Structure Ordinance y guías; PE MTC DG-2018 y normativa urbana correspondiente. Confirmar versión vigente, ámbito, y fuentes oficiales. Si material no accesible, consignar limitación, no fingir acceso. No extraer tablas de pago a partir de citas indirectas como si fueran texto original.

Cada dato regional deberá distinguir: norma/recomendación oficial, práctica observada, adaptación ARN, donante vanilla, dato pendiente. Registrar URL o referencia, edición/fecha, artículo/página/tabla, contexto y rango de aplicabilidad, unidad original, valor convertido y justificación. N/S/W son categorías ARN, no necesariamente categorías del estándar nacional. No trasladar automáticamente valores de autopistas a calles urbanas. Usar referencias actuales cuando sea pertinente.

## Registro US v1.1
Se consultaron las páginas oficiales listadas como US01–US32 en `perfiles/US/INVESTIGACION_US.md` (2026-12-02). Se verificó addons.zip mediante los encabezados y unión PrefabName de Master_v2 y Lanes; hallazgos específicos en `perfiles/US/VANILLA_CONTRASTE.md`. No se incorporan TSV originales. La edición comercial completa AASHTO sigue sin acceso directo.


## Registro ES v1.4
Fuentes ES01–ES07 con enlaces, ámbitos y localizadores en `perfiles/ES/INVESTIGACION_ES.md`. Se comprobó tabla 7.1 y secciones de Madrid y guía ciclista mediante lectura y capturas. Zaragoza: texto accesible; captura falló. No se realizó nueva extracción vanilla; no necesaria para el perfil inicial. Barcelona no verificada.


## Registro DE v1.5
DE01–DE20 en `perfiles/DE/INVESTIGACION_DE.md`, con URL, edición, localizador y categoría. Capturas verificadas de A30, B533, B311, EBE4/17 y presentación TU Berlin; intentos de captura ReStra 2026 y AV Berlín 2023 fallaron, texto extraído accesible. RASt/RAL/RAA comerciales no consultadas íntegramente. Sin nueva extracción vanilla ni validación CS1.


## Registro IT v1.6
IT01–IT09 en `perfiles/IT/INVESTIGACION_IT.md`. Capturas DM 2001 tabla 3.4.a verificadas (PDF 26–28); tabla 9 DM 2006 y planos/guía municipales con texto accesible, capturas fallidas. Fuente de 2004 ficha con fecha inconsistente; corroboración ministerial, no auditoría integral. Matriz EU deriva de los perfiles existentes, no nueva norma. Sin extracción vanilla.


## Registro AU v1.7
AU01–AU11 en `perfiles/AU/INVESTIGACION_AU.md`, URL/edición/localizador y categoría de evidencia. Austroads AGRD03-26 4.0 ficha oficial, descarga inaccesible; no confundir suplementos estatales con texto nacional nuevo. Capturas verificadas WA pp16/18/19, QLD pp9/10, Fishermans Bend p37. Capturas Sydney Streets Code, NSW Cycleway Toolbox, Norwest y Bourke fallidas, texto accesible. No se verificaron secciones as-built individuales. Sin extracción vanilla ni validación CS1.


## Actualización AU — v1.8
Consulta directa de AGRD03-26 ed.4.0 aportado por usuario; perfil AU v0.2, sección 11 prevalece sobre propuestas anteriores. WF-32 refinado parcialmente y permanece abierto para fuentes complementarias y comportamiento nativo. Estándar vinculante intacto. Siguiente JP.
AU12: PDF aportado por usuario, AGRD03-26, edición 4.0 junio 2026, pp49–54,79–87,102–144,294–295. No incluido en paquete.


## Registro JP/PE v1.9
JP01–JP06 y PE01–PE06, URLs y localizadores en perfiles respectivos. JP e-Gov dinámico sin texto íntegro; texto japonés reproducido y Tokio contrastados con traducción MLIT; captura MLIT p.64 verificada. PE DG PDF alternativo pp.190–193 capturas verificadas (tablas 304.01/02 incluidas); captura versión libro, GH.020 y manual ciclo 2024 fallida, texto extraído accesible; no se abrieron planos IMP individuales. Sin mediciones as-built JP/PE ni nueva extracción vanilla. addons.zip sigue separado.

## Registro de síntesis v1.10
[Comparación regional §1](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md) reabre los informes existentes del ZIP v1.9 y la matriz EU, conservando localizadores primarios de cada uno; AU §11 prevalece. No nuevas fuentes web ni auditoría de vigencia, ni acceso nuevo al PDF AU12, ni nueva extracción addons.zip. Comparaciones y ejemplos son inferencias aritméticas/propuestas, no nuevas normas o mediciones. Las brechas y prioridades P1/P2/X se documentan en §8 para refinamientos. Se mantienen las limitaciones de acceso previas.

## Registro PE v1.11
PE07–PE12 en [PE §9](perfiles/PE/INVESTIGACION_PE.md). Capturas escaneo GH.020 PDF pp.2–3 legibles, tabla contrastada con RNE ONPE (capturas ONPE fallidas); compendio MVCS mantiene edición 2011, proyecto 2024 no promulgación localizada. Anexo MTC 036-2024 (12.5 MB) inaccesible, copia textual no oficial pp.64–68 corroboró tablas 18–21, no equivalencia visual. CE.030 texto oficial §6.10, captura fallida. IMP A-32 y SEP COSAC 2019 texto/descripción disponible, capturas fallidas, ESIA inaccesible, cotas BRT no verificadas. Guía ATU v02 resolución corroborada, anexo no consultado. Pedir solo fuentes concretas §9.6; sin incluir PDFs ni addons.zip.

## Registro PE v1.12
[PE §10.1](perfiles/PE/INVESTIGACION_PE.md) registra los ocho adjuntos recibidos y localizadores, 734 láminas IMP abiertas para inventario, 16 cotejadas visualmente. Manual MTC definitivo pp.65–69,74,85,99,141–142 impresas; RD art.1. SEP PDF122/impresa121, imagen incrustada 600×450; EASC/ESIA PDF13,17,86–88. ATU D-001242-2026 p.2 y art.1/anexo p.4 (caso turístico, no guía). No se adjuntan fuentes originales; consulta local, no auditoría normativa integral ni mediciones as-built. Fuentes originales previas conservadas como historial de acceso.

## AU v1.14 — fuentes complementarias
AU13–AU19 en [AU §12](perfiles/AU/INVESTIGACION_AU.md), localizadores y estado de consulta. WA/QLD Part3 y Part4C revisados, capturas de tablas urbanas WA/QLD, rampa WA y plano típico verificadas; manual de puentes WA tabla 11 texto accesible, captura fallida. Part3 ed4.0 original no recuperado, Part4C nacional y Part6A PDF inaccesibles; fichas oficiales accesibles. DSAPT compilación 13/10/2026 §2.4 texto oficial, no auditoría de transitorios. Adjuntos prioritarios enumerados en AU §12.3. No incluir fuentes en ZIP.

## AU v1.15 — adjuntos recuperados
Australia.zip contiene AGRD03-26 ed4.0 (415 pp), AGRD04C-23 ed2.1 (117 pp), AGRD06A-26 ed2.2 (130 pp), AGRD06-26 ed5.0 (285 pp); [AU §13.1](perfiles/AU/INVESTIGACION_AU.md) localizadores AU12/AU20–22. Extracción textual dirigida y cotejo visual de tablas seleccionadas; no redistribución PDF, no auditoría de vigencia de suplementos. La limitación de acceso a los cuatro manuales indicada en v1.14 queda resuelta.

## Registro JP v1.16
JP07–JP10 en [JP §9.1](perfiles/JP/INVESTIGACION_JP.md): e-Gov 03/12/2026 sin texto al abrir, API XML fallida; reproducción japonesa y extractos oficiales contrastados, Tokio histórico no reabierto. Guía ciclo MLIT/NPA y resumen texto PDF, ETC p.28 texto PDF; capturas fallidas en todos, no cotejo visual. NPA límite local corroborado. Índices NEXCO/Shuto sin manual integral. Adjuntos §9.6; enlaces/localizadores únicamente, no PDF/XML ni fuentes originales en paquete. addons.zip inventariado sin extraer datos.

## JP v1.17 — adjuntos y alternativas públicas
Japon.zip: decreto `345CO0000000320_20201125_502CO0000000329_h1.pdf` (14 pp), `guideline.pdf` (141 pp), `shiro216.pdf` (2 pp); [JP §10.1](perfiles/JP/INVESTIGACION_JP.md) JP11–16 contiene localizadores y alcance. Identificador de revisión coincide con e-Gov al 03/12/2026. Extracción íntegra, cotejo visual local de tablas decreto pp.3–4 y guía pp.45/49/50/62/64/67/69. Captura web de guía fallida, resuelta con adjunto local; MLIT Hokuriku fig.2.7 y LRT p.15 capturas web verificadas. Fukushima texto inconsistente/captura fallida, no usar para cotas. Manuales operador/JRA no accesibles; no sustituir por norma genérica sin distinguir ámbito. shiro216 diseño sin cotas. No incluir fuentes originales ni imágenes extraídas en ZIP.

## IT v1.18
IT01/02b/04 y IT10–18 en [IT §11.1](perfiles/IT/INVESTIGACION_IT.md), URLs/localizadores y accesibilidad. Capturas verificadas IT01 índices 23–24/26–28, GU 2004 índice 32, DPR503 2–3, Ley177 15, dossier 448 194, Genova 0. Torino y Firenze capturas fallidas; DM236 texto corroborado, CNR apertura fallida. Ley177 art.15.2 decreto técnico no localizado; proyecto 448 en examen, no vigente. No incluir PDF ni imágenes. Investigación directa, sin subagente disponible.

## IT v1.19 — adjuntos y registro oficial de desarrollo
`Italia.zip`: DM236_1989.pdf 6 pp (reproducción Bosetti & Gatti, anexo omitido; p.5 §§8.2.1–3 cotejo visual local); Legge 25 novembre 2024.pdf 9 pp (GU art.1 y notas, p.1 cotejo visual local; no incluye art.15). IT11a/12a en [IT §12.1](perfiles/IT/INVESTIGACION_IT.md). IT12 art.15 HTML oficial reabierto; IT19 registro gubernamental 8299 consultado 03/12/2026, Adozione Non adottato; IT20 DD233 12/06/2025 pp.1–2 texto y capturas web verificados, nota MIT 11745 citada indirectamente. No copiar fuentes originales ni imágenes al ZIP. Sin auditoría integral, sin subagentes, sin nueva extracción addons.zip ni validación CS1.

## DE v1.20
DE21–28, URLs/localizadores y estado de acceso en [DE §12.1](perfiles/DE/INVESTIGACION_DE.md). Capturas verificadas RAA fig53 y figs3/5/6, RAL figs5–9 y ERA tabla5, proyectos A9/A6/B11. RASt, Berlín y BW/Bad Kreuznach texto accesible, capturas fallidas; no cotejo gráfico afirmado. Edición sucesora ERA anunciada pero publicación no confirmada. Investigación directa, sin subagente; no auditoría integral, medición ni validación CS1. No redistribuir fuentes.

## US v1.21
[US §8.1](perfiles/US/INVESTIGACION_US.md) US33–42 y fuentes US16/17/23/24/31 reabiertas, URLs/localizadores. Fig.8-3 TxDOT y Seattle Neighborhood Yield/Commercial Alley cotejo visual HTML; Portland TRN-8.06 PDF índices 17/18/30 capturas verificadas. US271 diap.7 y Armstrong p.97 capturas fallidas, texto sólo; no afirmar cota neta US271 ni cotejo visual barrera. AASHTO íntegro no accesible; fuentes federales y estatales distinguidas. Investigación directa sin subagentes; no redistribuir originales ni imágenes.

## ES v1.22
[ES §11.1](perfiles/ES/INVESTIGACION_ES.md) ES01/03/04 reabiertas, ES08–15 añadidas. Capturas 3.1-IC índices77–79, guía 2024 pp.6/7/12/16/17/20/21, A-54 índice7 verificadas. Vitoria capturas fallidas, memoria Zaragoza texto, Bilbao/València Gaspar extracto oficial, OC35 PDF íntegro no abierto pero tabla reproducida cotejada A-54; manual Barcelona final y guía completa no verificados. RD707/2026 cambios arts.32/47 desde 02/01/2027, no aplicar antes. Investigación directa sin subagentes ni mediciones. No redistribuir fuentes o imágenes.

## Disposición v1.23
Sin nuevas consultas ni adjuntos. Se mantienen los localizadores y las limitaciones anteriores. No exigir manuales exactos NEXCO/Shuto para rampas genéricas JP ni desarrollo de nuevas corsie para pistas convencionales IT; recuperar evidencia pertinente si se retoman dichos subtipos. Estado del registro italiano corresponde a consulta v1.19, no nueva verificación. addons.zip sigue separado.

## Registro nativo v1.24
`addons.zip` verificado y leído, siete archivos, claves y relaciones comprobadas; SHA256 y conteos en [investigación WF-05 §§1–2](nativo/INVESTIGACION_WF05.md). Donantes exactos y extractos analíticos en §3, no TSV originales ni volcado completo. DLC None en ambos maestros no acredita base game. Fuentes públicas CS01–CS06 en §9, oficiales para contenido/updates, comunitaria para semántica de editor con limitaciones. No ejecutar juego ni afirmar pruebas.

## Registro nativo v1.25
CS07: seis capturas de Asset Editor aportadas por usuario 04/12/2026, Basic, donantes identificados por usuario y cotejados con NetInfo_Lanes.tsv. Transcripción y límites en [WF-05 §10](nativo/INVESTIGACION_WF05.md); no se incluyen imágenes originales. CS06 revisitada 04/12/2026 (Stop Offset, Center Platform), documentación comunitaria no prueba de funcionamiento. Confirmación del usuario de tabla DLC de familia v1.24. No se han ejecutado pruebas ni modificado addons.zip.

## Registro nativo v1.26
CS08: confirmaciones textuales del usuario, 04/12/2026, de Center Platform activado y Stop Offset 0 en ambos lanes peatonales centrales consultados de Medium Road Tram, y parámetros solicitados compartidos entre niveles excepto paradas. [WF-05 §11](nativo/INVESTIGACION_WF05.md). No nueva captura ni ensayo, ni nueva consulta externa; distinguir de CS07 lane 10. No modificar addons.zip.

## Registro WF-08 v1.27
Consulta directa de addons.zip separado: Master_v2, Lanes, LaneProps y Segments; cabeceras restantes. [Biblioteca §§4–6](componentes/BIBLIOTECA_WF08.md) incluye filtro AIType, conteos y casos exactos, no volcado ni fuentes originales. Referencias dimensionales remiten a perfiles consolidados; no nueva auditoría de fuentes ni consulta web. Dimensiones de prop y huellas exactas de barrera no exportadas como tales; no inferir de malla o lanes. Sin subagentes ni pruebas.

## Registro WF-08 v1.28
Confirmaciones textuales del usuario (2026-12-04): P17 sí, «este tipo de network solo tiene un nivel»; P18 «Cs1 solo puede cambiar dinamicamente los arboles, el resto de props se hace con mods»; P19 sí, P20 sí. [Biblioteca §8](componentes/BIBLIOTECA_WF08.md) y ticket conservan la interpretación y alcance. No se reaudita addons.zip ni se hacen nuevas consultas externas o pruebas de motor; P18 es información aportada por usuario, no verificación independiente.

## Registro v1.30
Usuario 04/12/2026: P21–P26 sí; generación thumbnail 109×100 y tooltip 492×147, snapshot 1×1 permitido para ahorrar espacio, objetivo reconocimiento de características junto al nombre. CS09: documentación comunitaria consultada 04/12/2026, https://cslmodding.info/asset/building/ (apartado Images: dimensiones, snapshot mínimo y estados hover/active generados automáticamente) y https://steamcommunity.com/sharedfiles/filedetails/?id=877017064 (apartados Thumbnail/Tooltip: toolbar, nombres asset_thumb/asset_tooltip, tamaño; snapshot y preview Workshop distinguibles). Guías comunitarias, no verificación específica de RoadAI ni ensayo del editor. Nota oficial general https://store.steampowered.com/news/posts/?appids=255710&enddate=1432656056 (1.1.0: personalización thumbnail/tooltip para todo tipo de asset). Sin guardar páginas originales ni imágenes. No reconsultado addons.zip.

## Registro v1.31
Usuario 04/12/2026: P27–P31 matizadas según CONTEXTO y WF-40, props/decals incluidos y preocupación por 5/6 carriles. CS10: documentación comunitaria consultada 04/12/2026, https://cslmodding.info/asset/prop/ y https://cslmodding.info/shader/decal/ confirman las dimensiones de thumbnail/tooltip para prop y decal; prop documenta snapshot mínimo. No constituyen prueba de importación ni evidencia suficiente de forma exacta de iconos viales vanilla. No guardar fuentes originales. addons.zip no reconsultado por no ser material a esta decisión.

## Registro v1.32
Usuario 04/12/2026: P32 sí a perspectiva isométrica de carretera en thumbnails, tooltip por evaluar; P33 sí; P34 sí con evaluación de estandarización; P35 solicita explicar mejor. Referencia visual aportada `referencias thumbnail.zip`: inspección directa de cuatro PNG RGBA, nombres, tamaños, cajas alfa y observaciones en [WF-40](tickets/WF-40.md) tercera ronda. Tres son 109×75, uno 109×100; no inferir formato de importación desde los recortes ni autenticidad independiente. No incluir originales ni derivados en continuidad. No se reconsultó addons.zip ni se realizó prueba en CS1.

## Registro v1.33
Usuario 04/12/2026: P35 sí, proponer vista e iluminación en Blender; P36 únicamente representación gráfica. Solicita evaluar https://streetmix.net/-/3604500. CS11: URL exacta abierta 04/12/2026, solo solicitud de habilitar JavaScript; intento https://streetmix.net/api/v1/streets?namespacedId=3604500&creatorId=- no accesible; no se vio sección concreta. Documentación general oficial https://streetmix.readthedocs.io/en/latest/technical/segment-definitions/ y https://github.com/streetmix/streetmix/blob/main/README.md (sección transversal no perspectival, componentes visuales y orden). CS12: Blender Manual https://docs.blender.org/manual/en/latest/render/cameras.html?highlight=lens+type (ortográfica), https://docs.blender.org/manual/en/latest/render/cycles/render_settings/film.html (transparencia) y https://docs.blender.org/manual/en/latest/render/lights/light_object.html?highlight=lumens (Area lights y sombras suaves). Consultadas 04/12/2026. Preset y parámetros de encuadre/iluminación son propuesta propia, no extraídos de una norma ni probados. Sin reutilizar sprites Streetmix, originales, capturas ni reconsultar addons.zip.

## Registro v1.34
Usuario 04/12/2026: P37 solicita comprobar líneas y otras networks como barriers antes de aprobar; P38 sí, plantea origen de apoyo de semáforos de brazo largo/luminarias. CS13: Blender Python API https://docs.blender.org/api/current/bpy.types.Object.html?highlight=bound_box (Object.bound_box y camera_fit_coords: posición/escala ortográfica para abarcar coordenadas), Blender Manual https://docs.blender.org/manual/en/latest/render/cameras.html?highlight=lens+type (ortográfica), consultados 04/12/2026. Cálculo de encuadre y excepciones propuestos, no ejecutados en Blender. Ejemplos de marcas y auxiliares son esquemas propios, no pruebas ni normas. No se reconsultó addons.zip, no se guardaron fuentes originales.

## Registro v1.35
Usuario: P37 aprobado, continúa. Se usaron únicamente documentación de continuidad v1.34 y decisiones del usuario. Comparación propia de nueve pares ficticios rasterizados con Pillow (109×100 y 492×147, supersampling 3×), lámina separada `WF40_comparacion_nativa.png`; no fuente normativa, ni prueba del editor, ni render Blender, ni aprobación de nueva lámina. No se guardan imágenes ni referencias originales en ZIP. No se reconsultó addons.zip ni se realizaron consultas externas nuevas.


## Registro v1.36
Continuidad original v1.35 y lámina WF40_comparacion_nativa.png inspeccionadas; artefacto propio `WF20_prototipo_v0.1.html` separado y documento `prototipo/FLUJO_WF20.md`. Ejemplos ficticios, no evidencia normativa ni prueba CS1/Blender. No reconsulta addons.zip ni fuentes externas. Verificación sintáctica JS; verificación de navegador no completada. No fuentes originales ni HTML en ZIP.


## Registro v1.37
Observaciones directas del usuario sobre HTML v0.1 y aprobación P39–P43. Se releyeron HTML, continuidad v1.36, WF-08/05/19 y TSV NetInfo_Lanes/NetInfo_LaneProps de addons.zip; ejemplos concretos en flujo WF-20 §7. No se dispone de cotas de perfil de barrera ni medición física de bordillo a partir de estos TSV; no se copiaron fuentes originales ni se hicieron pruebas.

## Adenda v1.42 — referencias gráficas de movilidad (adjunto del usuario, 2026-12-04)
`Referenciasmovilidad.zip` inspeccionado directamente: 9 entradas, 8 PNG RGBA y 1 SVG. Referencia visual para futura biblioteca de pictogramas, no evidencia dimensional ni licencia de reutilización; no se incorporan originales al paquete ni al prototipo. No vectorizar todavía por instrucción del usuario.

| Archivo | Tamaño px | Observación visual / uso futuro |
|---|---:|---|
| Bus_Trolleybus.png | 1024×612 | Vistas laterales y frontales de bus y trolleybus; distinguir polos/tomas superiores. |
| tram frontal.png | 439×549 | Frente naranja, pantógrafo y parabrisas. |
| tram reverse.png | 378×536 | Vista opuesta de tranvía, pantógrafo y puertas/luces; diferenciar sentido sin inferir permisos. |
| train esquema.png | 382×412 | Frente de tren estilizado rojo; referencia ferroviaria, no prueba de tipo monorail. |
| monorail icon.svg | 400×400 | Icono vectorial frontal negro con soporte; referencia de monorail; no copiado. |
| Tree.png | 560×490 | Seis siluetas de árboles; variantes de copa y tronco. |
| vehicle1.png | 525×184 | Frente y trasera de coche azul. |
| vehicle2.png | 309×560 | Frentes y traseras de varios coches por color. |
| Logo_EsSalud.png | 3952×1273 | Logotipo ajeno a movilidad; excluir del uso gráfico ARN. |

Los dibujos actuales v0.3 son esquemáticos temporales propios; no se deducen dimensiones, marcas o derechos de uso del adjunto. Para fase SVG futura: separar frontal/trasera, sistema de transporte, soporte/pantógrafo/polos, árboles y capa compartida; conservar coherencia de gramática WF-40. No ratificar arte definitivo.

## Registro v1.44 — Road Builder y gravel
Fuentes consultadas vía GitHub, 2026-12-04, rama main. CSBlankRoadBuilder es mod CS1, README declara MIT y generación de propiedades/lanes/props/modelos desde Thumbnail Maker; no evaluación de licencias de recursos/dependencias ni copia de código. Referencia funcional, no norma regional ni acreditación vanilla. `fullike/RoadBuilder` es herramienta Unreal Engine, no fuente CS1; `JadHajjar/Thumbnail-Maker` (https://github.com/JadHajjar/Thumbnail-Maker) es aplicación visual externa relacionada, revisada en ronda previa. Código inspeccionado parcialmente, no compilado.

| Fuente | Blob SHA | Hallazgo |
|---|---|---|
| [README](https://github.com/FutureProg/CSBlankRoadBuilder/blob/main/README.md) | d10da33fb04726b4df7f3b648a95b11601c8f8b2 | alcance mod y dependencia del juego |
| [RoadInfo.cs](https://github.com/FutureProg/CSBlankRoadBuilder/blob/main/BlankRoadBuilder/ThumbnailMaker/RoadInfo.cs) | 6c7422c1809de7baf0f16a3c44b0585af80e3719 | tipo, texturas, lanes, elevaciones deshabilitadas |
| [RoadType.cs](https://github.com/FutureProg/CSBlankRoadBuilder/blob/main/BlankRoadBuilder/ThumbnailMaker/RoadType.cs) | cf4f958183adb97463f7887bed7795253d76e1c6 | Road, Highway, Pedestrian, Flat |
| [TextureType.cs](https://github.com/FutureProg/CSBlankRoadBuilder/blob/main/BlankRoadBuilder/ThumbnailMaker/TextureType.cs) | 44815244bb9d67669eb0767363c4870e52e0a3f4 | Ground pavement/gravel/ruined/asphalt; Bridge pavement/asphalt |
| [LaneType.cs](https://github.com/FutureProg/CSBlankRoadBuilder/blob/main/BlankRoadBuilder/ThumbnailMaker/LaneType.cs) | b030f3cb1bf1edd5bb36b39917d9dedb7bd01f87 | flags funcionales, no monorail en enum leído |
| [RoadUtils.cs](https://github.com/FutureProg/CSBlankRoadBuilder/blob/main/BlankRoadBuilder/Util/RoadUtils.cs#L64-L98) | 2a53d315bb2e8e32c2e427158bdb04b007fcd7b2 | cinco niveles existentes |
| [RoadBuilderUtil.cs](https://github.com/FutureProg/CSBlankRoadBuilder/blob/main/BlankRoadBuilder/Util/RoadBuilderUtil.cs) | 39d7b52e0ce1e02897d8227f715c3c213d8abe0e | 132–165 copia y adaptación; 225–240 deshabilita niveles (Slope/Tunnel conjuntamente); 268–302 surfaceLevel/PW/gravel/zoning; 450–520 pilares por ancho y cálculo, excluye stacked lanes |
| [MeshUtil.cs](https://github.com/FutureProg/CSBlankRoadBuilder/blob/main/BlankRoadBuilder/Util/MeshUtil.cs) | 702c63c0a78b06e49f62bd85a30c2862fe9bd4ec | 25–59 mesh por elevación; 80–87 barreras de puente; 202–205 textura/transición |
| [LaneDecorationPropsUtil.cs](https://github.com/FutureProg/CSBlankRoadBuilder/blob/main/BlankRoadBuilder/Util/Props/LaneDecorationPropsUtil.cs) | 3494a1592913719f223a5c4bb091015513f2bd20 | 25–43 vegetación condicionada; 144–147 OnlyOnGround; 239–252 iluminación Tunnel/Slope |

addons.zip, NetInfo_Master_v2.tsv, NetInfo_Lanes.tsv y NetInfo_Segments.tsv, unión PrefabName: Gravel Road, Gravel Road Elevated, Gravel Road Bridge. Valores nativos y límites en flujo §14. No textura ni madera verificable por nombres; observación visual del usuario diferenciada. Flag m_createGravel también presente en Highway y otras autopistas. No donante gravel de >2 carriles demostrado; no conclusión de imposibilidad física. No se incluyen TSV, repositorios o imágenes originales.

## Registro v1.45 — superficies de rodadura en estructuras rurales
Consulta web focalizada de fuentes técnicas públicas, 2026-12-04. No se incorporan archivos fuente ni se certifican diseños particulares.

| Fuente | Aporte y límite |
|---|---|
| [FHWA, SNBI code mapping, B.SP.10 Wearing Surface](https://www.fhwa.dot.gov/bridge/snbi/codemapping.cfm) | Clasifica hormigón, bituminoso, tablones de madera y grava/suelo; inventario, no norma de aplicabilidad ni límite de carriles. |
| [FHWA, Covered Bridge Manual, capítulo 5](https://www.fhwa.dot.gov/publications/research/infrastructure/structures/04098/05.cfm) | Tableros de madera, fricción y capas de rodadura; contexto específico de puentes cubiertos, no generalizar. |
| [FHWA, Covered Bridge Manual, capítulo 2](https://www.fhwa.dot.gov/publications/research/infrastructure/structures/04098/02.cfm) | Tablones de rodadura reemplazables y capas asfálticas posibles para tracción/durabilidad. |
| [FHWA, Connection Details for PBES, capítulo 2](https://www.fhwa.dot.gov/bridge/prefab/if09010/02.cfm) | Puentes de madera predominantemente en carreteras de bajo volumen; posible uso en otros contextos, condicionado al sistema. |
| [USDA Forest Service, Guidelines for design, installation, and maintenance of a waterproof wearing surface for timber bridge decks](https://research.fs.usda.gov/treesearch/9687) | Resumen: fisuración y separación de capas asfálticas/membranas; no solución universal. |
| [University of Minnesota CTS, Evaluation of Timber Bridge Wear Surfaces](https://www.cts.umn.edu/research/project/evaluation-of-timber-bridge-wear-surfaces) | Mecanismos de deterioro de pavimentos sobre tableros de madera. |
| [Applied Sciences 13(19), 10883 (2023)](https://www.mdpi.com/2076-3417/13/19/10883) | Estudio comparativo de superficies inventariadas, incluido agregado granular en contextos de bajo volumen; evidencia complementaria, no norma. |

No se revisaron originales de manuales PDF ni cargas/dimensionamiento. Ninguna fuente citada prueba madera obligatoria en vanilla o una imposibilidad universal de gravel >2 carriles; límite P54 es decisión de catálogo. Mantener P52 de sustitución de grava en derivados.

## Registro v1.46 — referencia visual wiki Roads
- [Cities: Skylines Wiki — Roads](https://skylines.paradoxwikis.com/Roads), aportado por el usuario 2026-12-04 para mejorar thumbnails. Se intentó abrir página directa, variante index.php y API MediaWiki (`action=parse&page=Roads&prop=images`); acceso fallido. Búsquedas alternativas no devolvieron los thumbnails específicos. Fuente registrada, pendiente de inspección, sin observaciones visuales atribuidas ni originales descargados.
- Evidencia histórica de cuatro PNG en `tickets/WF-40.md`, tercera ronda v1.32 (referencias thumbnail.zip): dimensiones y cajas alfa registradas; no equivale a inspección nueva del wiki. Usar como antecedente, no como sustituto de la fuente solicitada.

## Registro v1.47 — contraste tecnológico y acceso wiki
Consulta 2026-12-04: acceso a https://skylines.paradoxwikis.com/Roads sigue fallando; resultados alternativos no proporcionaron los PNG específicos. Sin inspección nueva ni descarga de originales. Solicitar muestra al usuario.
- [Qt for Python](https://doc.qt.io/qtforpython-6/), [QGraphicsScene](https://doc.qt.io/qtforpython-6/PySide6/QtWidgets/QGraphicsScene.html), [QSvgRenderer](https://doc.qt.io/qtforpython-6/PySide6/QtSvg/QSvgRenderer.html): escena 2D y render SVG en dispositivos QPaintDevice, incluido QImage. No se ha medido rendimiento ni comprobado paridad SVG con navegadores.
- [pyside6-deploy](https://doc.qt.io/qtforpython-6/deployment/deployment-pyside6-deploy.html), [licencias Qt for Python](https://doc.qt.io/qtforpython-6/commercial/index.html): despliegue escritorio y ediciones LGPL/GPL/comercial.
- [sqlite3](https://docs.python.org/3/library/sqlite3.html), [openpyxl](https://openpyxl.readthedocs.io/en/stable/): transacciones/backup y manejo de XLSX; no se presupone cálculo de fórmulas ni fidelidad de libros arbitrarios.
- [WPF](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/overview), [ClosedXML](https://docs.closedxml.io/en/latest/): vectores y binding Windows, XLSX sin Excel instalado.
- [Tauri 2 prerrequisitos](https://v2.tauri.app/start/prerequisites/), [instalador Windows](https://v2.tauri.app/distribute/windows-installer/): WebView2, herramientas de compilación y opciones de empaquetado.
- [Electron](https://www.electronjs.org/docs/latest), [modelo de procesos](https://www.electronjs.org/docs/latest/tutorial/process-model): Chromium/Node y arquitectura multiproceso.
Fuentes acreditan capacidades, no elección ni benchmark. Propuesta tecnológica §18 de flujo, pendiente P59.

## Registro v1.48 — corpus visual aportado y ratificación
- `Thumbnails_Vanilla.zip`, aportado por el usuario el 2026-12-04, SHA-256 `2d62415ba150d0fdfbd23829154471dbcfb8b9993e6e2509457ca562e9131388`. Inspección directa de 109 PNG RGBA distintos; 12 de 109×100, 20 de 109×75, 11 de 76×61 y 66 de otros tamaños. No contiene tooltips ni snapshots. Análisis visual y limitaciones [flujo §19](prototipo/FLUJO_WF20.md). Sustituye la necesidad inmediata de acceso al wiki, no acredita procedencia de cada imagen ni exhaustividad del catálogo. Fuente original excluida del ZIP de continuidad. No copiar como recursos definitivos; revisar derechos si procede. No se han generado nuevos thumbnails ni SVG.
- Ratificación directa del usuario P59/P60 («59. Si / 60. Sí»). Fuentes tecnológicas registradas en v1.47 siguen vigentes; no se ha medido rendimiento, fijado versiones ni implementado app.


## Registro WF-18 v1.52
E18-01–E18-11 en [informe](nativo/INVESTIGACION_WF18.md) con localizadores y límites. Auditoría directa de addons.zip, no incluido. Inventario histórico de API, código de mod histórico y documentación comunitaria no equivalen a motor instalado. Wiki Paradox y apertura directa Fandom fallaron; cifras UI secundarias solo contraste. Solicitar extracción AI, no inventar datos ni conversiones.

## Registro WF-18 v1.53
E18-12: NetInfo_AI.tsv adjunto por usuario (original externo); SHA-256 y localizadores, auditoría y tablas derivadas en [cotejo AI](nativo/COTEJO_AI_WF18.md). Cruce E18-01 por PrefabName. No metadata adjunta, no certificar versión o vanilla inalterada. E18-08 sigue secundaria; escala UI hipótesis, no dato de motor confirmado.

## Registro WF-18 v1.54
E18-13: `NetInfo_AI_metadata.txt` original externo, SHA-256 `f8877d755ee66df58e2db3d67a3e81c2f81b63f145641abe0ac8a104da18f238`, recuentos y formato en [cotejo §7](nativo/COTEJO_AI_WF18.md). E18-14: declaración del usuario de build 1.21.2-f5, game, «Todos los assets» y ningún mod modificador. No inventario independiente de DLC ni certificación vanilla. E18-08 secundaria: escala UI no ratificada. No incluir originales.

## Registro WF-38 v1.55
E38-01–E38-06 en [informe](nativo/INVESTIGACION_WF38.md). addons.zip auditado directamente (externo), guía comunitaria y código histórico de mod, anuncio oficial CCP, manual FHWA §1.1.2 con captura p. impresa 3 y operador JP. Sin documentación oficial exhaustiva del editor ni verificación de motor. Volcado complementario pendiente. Script separado, no incluir originales.

## Registro WF-38 v1.56
E38-07: ZIP original externo `WF38_Piers_20261205_010835_408.zip`, SHA-256 `caefa1f2a9a90ef250d1dcbf6cc87779a134656f9f994aa6261a349a543295ee`. Tres archivos cotejados directamente, cruce E38-01 por PrefabName. [Cotejo](nativo/COTEJO_PIERS_WF38.md) con localizadores, datos derivados y límites; build/entorno no rellenados, continuidad WF-18 supuesta si no cambió. No originales incluidos ni validación del motor.

## Registro WF-39 v1.57
E39-01–05 en [informe](nativo/INVESTIGACION_WF39.md): addons.zip original externo SHA-256 `1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7`, guía CSL Modding y TMPE consultadas 2026-12-04, cotejo AI previo y declaración usuario sobre Doubledecker. Sin documentación oficial exhaustiva ni mediciones de abertura o ejecución en motor. Sin originales incluidos.

## Actualización v1.58 — WF-06 en curso
WF-06: addons.zip externo, NetInfo_Master_v2.tsv y NetInfo_Lanes.tsv; filtro exacto EnableZoning=True (149). Síntesis regional §§2–3,5,7,22 y perfiles internos, WF-05/WF-18. No reconsulta de fuentes originales ni verificación motor; [propuesta](secciones/PROPUESTA_WF06.md).

## Actualización v1.59 — WF-06 ratificación
Fuente primaria de decisiones: respuesta expresa del usuario a P66–P71 (sí a todas, P66 ampliada con ciclovía o sentido único más parking unilateral). Ejercicios adicionales son aritmética derivada, no nueva evidencia normativa ni prueba de juego. Sin nuevas fuentes externas.

## Actualización v1.62 — WF-09 en curso
WF-09: relectura directa NetInfo_Master_v2.tsv de addons.zip, conteos por referencia resoluble con EnableZoning explícito; evidencia complementaria WF-38/39 conservada en informes. Sin consulta nueva de originales de pilares ni ejecución CS1.

## Actualización v1.63 — ratificación WF-09
Fuente primaria: respuesta del usuario P79–P86; P80 pavement (Map Theme) E/B/S; P82 cables/arcos según ancho; P84 Slope trinchera con muros laterales. No constituye evidencia nueva del motor ni prueba CS1. Sin fuentes externas nuevas.

## Actualización v1.64 — aplicabilidad N/S/W
Se reabrió el paquete v1.63 y cotejaron los perfiles y síntesis regional (§§2–3, 5–7, 10–22), WF-02/04/06/07/09/19. No reabiertos originales ni addons.zip; AU §13, JP §§9–11, PE §§9–11 y refinamientos prevalecen sobre tablas iniciales. No auditoría de normativa ni CS1. [Propuesta](secciones/PROPUESTA_WF12.md), pendiente P87–P94.

## Actualización v1.65 — uso de evidencia con WF-12 cerrado
No se reabrieron originales ni addons.zip. Las fuentes y tablas regionales conservan valores originales y su alcance. [WF-12](tickets/WF-12.md) aprueba política N/S/W, no todas las cifras. Perfiles mixtos como DE RQ36/RQ31.5 se conservan como evidencia; no son candidatos exactos de AIN por uniformidad vehicular, adaptar explícitamente o excluir sin promedio ni afirmación de conformidad. Transporte integrado bus/trolebús/tranvía de ancho ordinario o descarte de variante incompatible, sin inferir compatibilidad CS1.


## Actualización v1.66 — cotejo WF-10
Master_v2 de addons.zip abierto directamente, 761 registros y nombres de donante cotejados; método y hash en `catalogo/PROPUESTA_WF10.md` §2. No reabrir normas ni afirmar pruebas. Archivo histórico v0.3 excluido.

## Actualización v1.68
Fuente nueva de alcance: respuestas directas del usuario P101.01–36 registradas en `catalogo/RESOLUCION_P101.md`; no nuevo volcado, no evidencia experimental independiente. Conservar fuentes anteriores y datos crudos sin modificación.


## Actualización v1.69 — WF-03
Consulta directa de addons.zip (SHA-256 y recuentos en [investigación §1](nativo/INVESTIGACION_WF03.md)), Master_v2, Segments, Nodes, Lanes, LaneProps. Documentación comunitaria consultada 05/12/2026: https://cslmodding.info/asset/network/ (Properties, Segments, Nodes, Mesh, UV Mapping, Textures), https://cslmodding.info/dump/ (extracción de recursos), https://cslmodding.info/theme/ (texturas del tema), https://cslmodding.info/shader/decal/ (decal prop; referencia recuperada en búsqueda). Sin documentación oficial del motor, fuentes regionales originales reabiertas ni ejecución CS1. No incluir fuentes originales.

## v1.70 — Slope.zip
Archivo fuente separado aportado por el usuario; OBJ y seis capturas inspeccionados, textura vista, `.blend` no abierto nativamente. Ver [anexo](nativo/ANEXO_SLOPE_MODELO.md) para medidas y límites. No incluir fuente original en traspaso.

## Aclaración v1.71 — Slope AAH
Modelo personalizado AAH (W8/HW4), Bézier de referencia 64 m × 12 m, transición Slope automática de un único segmento sin nodos intermedios según el autor; conservar registros de nodo de donantes y distinguirlos de nodos físicos internos. No universalizar cotas ni inferir PW/C de la malla. Ver anexo v1.71.
Sin reapertura de tickets ni modificación del contrato conceptual WF-19; 39/40 cerrados, WF-11 disponible.
