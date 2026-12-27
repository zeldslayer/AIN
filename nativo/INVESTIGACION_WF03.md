# WF-03 — Contrato visual mínimo, investigación v1.69
Fecha: 2026-12-05. Alcance: referencia para diseño, no fabricación ni validación CS1. [O] observado en exportación; [D] documentación comunitaria; [R] decisión previa ratificada; [A] recomendación técnica; [X] desconocido. No nueva decisión HITL.

## 1. Fuentes y método
[O] `addons.zip` SHA-256 `1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7`; lectura TSV con encabezados y vacíos conservados, unión por PrefabName y comprobación de ejemplos por índice. Master_v2 761 registros, Segments 1676, Nodes 2333, Lanes 4385, LaneProps 31508. Recuento de filas, no mallas únicas ni assets publicables. Campos `MeshX/Y/Z` y `SegmentMeshX/Y/Z`/`NodeMeshX/Y/Z` son bounds exportados, no cotas del perfil ni UV. Material y Shader son nombres, no contenido. No extraer archivos de origen al traspaso.
[D1] https://cslmodding.info/asset/network/ (Properties, Segments, Nodes, Mesh, UV Mapping, Textures), consultado 05/12/2026. [D2] https://cslmodding.info/dump/ (Network Segments & Nodes, Format Conversion, Protected Assets); [D3] https://cslmodding.info/theme/ (Pavement, Gravel, Upward Road); [D4] https://cslmodding.info/shader/decal/ (decal prop). Documentación comunitaria, no especificación oficial de Colossal Order ni prueba del motor. [R] CONTEXTO y WF-20 §10 (P45), §§14–19, WF-08, WF-09, WF-10/P101, WF-12, WF-19, WF-40; regionales según FUENTES y refinamientos. No reconsultadas normas originales. Investigación directa en sesión (sin subagente disponible).

## 2. Shaders y evidencia por nivel
| Shader (prefijo Custom/Net/) | Segments | Nodes |
|---|---:|---:|
| RoadBridge |628|839|
| Road |528|628|
| Electricity |168|338|
| TrainBridge |158|326|
| Metro |134|134|
| Otros |60|68|
| Total |1676|2333|
Otros: Building, Fence, Marker, EventRoadBridge, EventRoad y Water según tabla. No extrapolar conteos a carreteras.
| Prefab | W/PW crudos m | surfaceLevel | createPavement / createGravel | SegmentCount/NodeCount | Shader de segmento (índice) |
|---|---|---:|---|---|---|
| Basic Road |16/3|-0.3|T/F|3/1|Road 0–2|
| Gravel Road |10/1.875|0|F/T|1/2|Road 0|
| Highway |22/2|0|F/T|1/2|Road 0|
| Highway Barrier |22/2|0|T/F|1/4|Road 0|
| Highway Elevated |22/2|0|T/F|1/2|RoadBridge 0|
| Basic Road Bridge |12/3|-0.3|T/F|1/1|RoadBridge 0|
| Basic Road Slope |16/5|-0.3|T/F|2/2|Metro 0; RoadBridge 1|
| Basic Road Tunnel |16/5|-0.3|F/F|1/1|Metro 0|
| Highway Slope |22/2|0|T/F|2/3|Metro 0; RoadBridge 1|
| Highway Tunnel |22/2|0|F/F|1/1|Metro 0|
| Medium Road Tram |32/4.8|-0.3|T/F|3/5|Road 0; Electricity 1; TrainBridge 2|
| Asymmetric Highway Barrier |20.8/1.4|0|T/F|4/4|Road 0–3|
Todos estos ejemplos m_segmentLength=64. No convertir en longitud universal de construcción. `Highway Barrier` G tiene pavement flag, diferente de Highway G; no copiar automáticamente: AIN autopista G grava, E/B/S pavement por defecto. `Basic Road` mesh principal 128×25×128 y LOD aprox.16×0×64: no deducir grosor ni altura del bordillo. Highway Slope / Basic Road Slope tienen dos mallas, no dos segmentos consecutivos ni dos redes. Metro no implica AI metro. No se prescribe shader por nivel únicamente: identificar por pieza y donante.

## 3. Bordillo y continuidad
[R] P45 fija h ordinario 0.15 m, acera/mediana elevada ordinaria Y=0, calzada con bordillo/parking en calzada/mediana pintada Y=-0.15 m; ciclovía Y=0 según WF-20 consolidado, perfiles especiales documentados; autopista sin bordillo y pavimentada sin bordillo Y=0, gravel G Y=0; no deducir alturas especiales de datos nativos. Bordillo sin franja de ancho adicional, separador físico contabilizado una vez. VerticalOffset nativo independiente del datum físico. [O] Basic Road Car/Parking -0.3 y pedestrian 0; Highway y Gravel Road Car 0. El -0.3 de donante no es altura de diseño AIN ni ajuste automático. [A] Diseñar bordillo del segmento y del nodo con el mismo perfil y límite C/PW, conservar extremos, resolver bajadas, giros y transiciones de perfiles diferentes; registrar diferencias de cota y límites laterales. [D1] HW/PW intervienen en unión de nodos y Segment Length debe corresponder al recurso longitudinal. [X] Interoperabilidad exacta de bordillo 0.15 con vanilla 0.30 no acreditada; no pedir una nueva prueba, registrar riesgo para diseño por asset. C/X heredados, PW simétrico local >0 E/B/T, >=1.5 G/S; W 8–64 para carreteras; autopista PW=1.5 G/S, material independiente. Slope trinchera con muros; no replicar desaparición de parking/bici de donante. No árboles/césped en la sección E/B/S/T; no alterar terreno exterior.

## 4. Texturas, material y marcas
[D1/D2/D3] Diferenciar Diffuse (apariencia propia), Alpha (en Basic revela terreno; en Bridge semántica de transparencia), Pavement mask (Map Theme pavement, gravel para Rail), Road mask (asfalto del tema modulado por Road Color), Normal (no se muestra en Basic según guía), Specular. APR combina Alpha/Pavement/Road en exportación; no confundir mapas de autoría con contenedor empaquetado. No inferir canales específicos de un material solo por su nombre. UV transversal determina colocación; repetición longitudinal automática descrita como aproximada y dependiente de segmento, vertex color magenta permite UV que se estira con segmento; no usar eso para garantizar una longitud real de raya. Wire requiere tratamiento de malla propio. No fijar resolución, frecuencia, política LOD ni obligar Network Tiling (mod opcional si se estudia). Registrar referencia al material, shader, fuente, asignación por superficie, UV/tiling esperado, color y capas; si desconocido, pendiente, no cero. No copiar archivos vanilla sin necesidad ni asumir derecho de redistribución.
[R/A] Asfalto del tema, pavement E/B/S por defecto, gravel G autopista, Tunnel según diseño; pintura, bordillos, barreras, hormigón, acero, madera (gravel E/B candidato) y césped G tratados según función y región. Máscaras controlan superficies por shader; flags de terrain paint, alpha y máscara son distintos y pueden necesitar coherencia. No forzar una textura universal para todos los shaders. Marcas longitudinales permanentes integradas mediante textura/tiling (longitudes no garantizadas) o IMT opcional; flechas, letras y símbolos puntuales mediante decals/props; node/segment mesh cuando la forma depende del nodo. No usar IMT como requisito del núcleo ni inferir permisos por pintura. Registrar color, patrón, ancho, separación, longitud/intervalo fuente, desplazamiento X, referencia (eje/borde/lane), sentido, nivel, ámbito segmento/nodo, técnica, flags y diferencia entre valor gráfico/nativo/normativo. No ratificar nuevos anchos de marca ni velocidad de cartel; consultar perfiles para cada candidato. JP chevrón/parcial/completo y LHT, DE RQ9 sin central y lateral 1/1, Q4 banda central, Schutzstreifen visual/no funcional según P101, US MUTCD mph, ES catálogo RD465/2025; evidencia de perfiles, no revalidación normativa. P101: TWLTL visual, bike box no funcional, no serpentear dentro de segmento curvo o recto, preferir lanes ciclistas separados en apariencia compartida; no generar Bicycle Both.

## 5. Segmentos, nodos y elementos asociados
[O] Basic Road S0 mesh SmallRoadSegment: Required None y Forbidden StopBoth ambas direcciones; S1 SmallRoadSegmentBusSide: F StopLeft/!StopRight, B StopRight/!StopLeft; S2 SmallRoadSegmentBusBoth: StopBoth requerido ambas. Son condiciones de aparición, no reglas de acceso. Basic Road Bicycle usa las mismas tres referencias: compartir malla no implica equivalencia D/E/G/F/V. Paradas solo Ground AIN; conservar huella en derivados. Highway nodo 0 HighwayBaseNode sin Transition; nodo 1 HighwayBasePavement con Transition. Highway Barrier N0 HighwayBarrierNode Forbidden Transition, LevelCrossing; N1 HighwayBarrierPavement Transition/!LevelCrossing; N2 HighwayBasePavement LevelCrossing; N3 HighwayBasePavement sin flags. Asymmetric Highway Barrier S0 asymmetric3lanehighway_forward con Invert/Asym flags; S1/S2 con Bend y AsymForward/AsymBackward; S3 3LaneHighwayBarriers sin condiciones. No interpretar selección exclusiva a partir de nombres.
[O] Basic Road Slope S0 small-tunnel-segment Metro, S1 small-tunnel-slope RoadBridge; N0 small-tunnel-node Underground requerido; N1 SmallRoadSegment2 Underground prohibido. Highway Slope usa nodo HighwayBaseNode Forbidden UndergroundTransition y HighwayBasePavement Transition/!Underground además de nodo subterráneo; ver WF-39. Medium Road Tram S0 RoadMediumTramSegment Road, S1 TramWire2x2w Electricity (Collapsed prohibido ambas direcciones), S2 double_tram_segment_w TrainBridge. Registrar componentes por capa, no sumar anchos de riel/catenaria al vehicular. Monorail integrado X=0, E/B admitidos con diseño estructural, S/T no. Pilares BuildingInfo (WF-38) no PropInfo por defecto. Barreras con perfil/huella, altura/offset y final de tramo; no simulan contención ni ruido por sí solas (P101.36); parámetros de ruido en network.
[O] LaneProps: Basic Road lane 0 prop 0 Bus Stop Small: Stop/!Stop2, X=.75 Y=0 Z=2; prop 6 40 Speed Limit: !Inverted, EndRequired Transition, Angle180, SegmentOffset+1, Z=-5; prop 7 espejo Inverted, StartRequired Transition, Angle0, SegmentOffset-1, Z=+5. No copiar señal 40 a otra velocidad. Conservar las condiciones y lane anfitrión, XYZ relativo, orientación, repetición, MinLength, CornerAngle, Probability y referencia a prop/tree; global LHT según P101.05, no garantía de inversión de arte asimétrico.

## 6. Referencia mínima suficiente (A, derivada de decisiones existentes)
| Grupo | Indispensable para diseño/selección | Disponible en addons | Pendiente por pieza cuando importe |
|---|---|---|---|
| Identidad | prefab, AI, nivel, revisión/fuente, rol donante | sí, salvo revisiones externas | asignación final |
| Envolvente | HW/PW, C, W, segmentLength, superficie, cota física, X de bordes, resguardo | parcial (crudos) | cota/huella real, adaptación AIN |
| Entorno | createPavement/Gravel/Ruining, terrain offsets, clip/lower/flatten/follow, flatJunctions, clip/twist/straight ends, bending/middle, corner offsets, flags relevantes | sí | relación causal específica |
| Segmentos | índice, referencia a mesh/material/shader principal y variante, flags forward/back required/forbidden, EmptyTransparent, DisableBendNodes | sí | perfil y UV real, materiales/píxeles |
| Nodos | índice, rol, mesh/material/shader, flags, ConnectGroup/DirectConnect, extremos y perfil compatible | parcial | ajuste de borde, portal, transición |
| Material y patrón | máscaras por superficie, diffuse, UV/tiling, Road Color, técnica de marca | nombres shader/material únicamente | canales, mapas, escalas, color exacto |
| Props | lane anfitrión, referencia, flags, XYZ, ángulo, offset, repetición, probabilidad, dependencias | parcial | huella, escala real, DLC y permiso |
| Estructura | huella/canto/gálibo, perfil muros, soportes y relación con red | parcial (WF-38/39) | cotas reales y recursos |
| Apariencia y seguimiento | revisión semántica V, región, limitación visual/funcional, fuente, estado | no completa | equivalencia de apariencia no inferible |
LOD: conservar referencia existente si disponible, sin optimización, presupuesto, número de polígonos o resolución obligatorios. Datos de diseño no son prueba. Diferenciar dato desconocido, no aplicable y cero. Esta tabla es lista de referencia lógica, no nuevas entidades/campos físicos, DDL ni cambio de WF-19. En WF-11 consumir requisitos de evidencia y trazabilidad, sin definir aquí estados de entrega nuevos.

## 7. Cierre
Criterio de WF-03 satisfecho: mínimo suficiente para especificar y escoger referencias; no contrato de importación de recursos ni automatismo. No necesidad de nuevo volcado global. Si al diseñar un asset se requiere la reproducción exacta de su bordillo, patrón, máscara, UV o portal, recuperar solo mesh/material/texturas del donante concreto y documentar limitaciones (D2, extracción puede estar protegida). El paquete no contiene estos recursos ni una comprobación en CS1. Sin nuevos parámetros estéticos ratificados, sin implementación, sin nuevas fases de pruebas y sin nueva pregunta P103. WF-11 sigue disponible como último ticket HITL.

## Evidencia complementaria v1.70
[Anexo modelo Slope](../nativo/ANEXO_SLOPE_MODELO.md): análisis de OBJ y capturas aportadas por usuario; perfil longitudinal estructural, portal y prolongación cubierta; sin calzada central en la malla examinada. Medidas de ejemplo, no nuevas reglas ni validación de juego. Estado del ticket sin cambios.

## Aclaración v1.71 — Slope AAH
Modelo personalizado AAH (W8/HW4), Bézier de referencia 64 m × 12 m, transición Slope automática de un único segmento sin nodos intermedios según el autor; conservar registros de nodo de donantes y distinguirlos de nodos físicos internos. No universalizar cotas ni inferir PW/C de la malla. Ver anexo v1.71.
Sin reapertura de tickets ni modificación del contrato conceptual WF-19; 39/40 cerrados, WF-11 disponible.
