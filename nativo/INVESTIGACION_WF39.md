# WF-39 — Investigación nativa de entradas y transiciones Slope — v1.57

## 1. Alcance y fuentes
E39-01: addons.zip, original externo SHA-256 `1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7`. Lectura directa de NetInfo_Master_v2.tsv (761), Nodes (2333), Segments (1676), Lanes (4385), LaneProps (31508); unión por PrefabName y, para elementos, índice local. El volcado es de prefabs, no de geometría colocada en partida. Procedencia anterior WF-18 declarada por usuario; no certificar que ambos entornos sean idénticos.
E39-02: [CSL Modding, Network Asset Creation](https://cslmodding.info/asset/network/), consultado 2026-12-04, secciones Elevations, Half-width, Segment Length, Min/Max Height, Hidden Properties (terrain offsets, middle nodes, vehicle flags), Lane Props, Segments, Nodes y Flags. Guía comunitaria, no código oficial ni validación de motor. Distingue corte de terreno, selección de mallas y ajuste vertical de extremos.
E39-03: [TMPE, Nodes, Segments, Lanes](https://doc.tmpe.me/nodes-segments-lanes.html), consultado 2026-12-04, clasificación de elevaciones; documentación comunitaria de mod, no prueba del motor.
E39-04: [WF-18 cotejo AI](COTEJO_AI_WF18.md), ruido bruto positivo en 63/65 Slope y cero en 63/65 Tunnel; dos campos ausentes por grupo; no extrapolar ni confundir ruido con dB.
E39-05: declaración usuario en sesión WF-39: Doubledecker funcional requiere mods, pero considerar creación del pilar básico. Aclaración de alcance WF-38, no nueva resolución ni modelo.

## 2. Inventario y propiedades
118 referencias Slope y 118 Tunnel, mismas redes origen, 65 pares únicos; conjuntos de destino disjuntos. AI S/T: RoadTunnelAI 56/56, RaceRoadTunnelAI 3/3, TrainTrackTunnelAI 2/3, MetroTrackTunnelAI 2/1, PedestrianTunnelAI 2/2. 239/70 nodos, 199/65 segmentos, 3836/11 registros lane props respectivamente (no contar como instancias efectivas). Slope 2–8 segmentos de plantilla y 2–13 nodos; Tunnel 1 segmento cada uno, 63 con un nodo, 1 con tres y 1 con cuatro.

| Campo | Slope (65) | Tunnel (65) |
|---|---|---|
| m_segmentLength | 64 | 64 |
| m_minHeight | -1 | -1 (64), -4 (1) |
| m_maxHeight | 12 | 5 (62), 3 (2), 4 (1) |
| m_maxSlope | .25 (63), .5 (2) | .25 (63), .5 (2) |
| m_buildHeight | 0 | 0 |
| m_surfaceLevel | -.3 (47), 0 (16), .3 (2) | igual distribución |
| m_terrainStartOffset | 12 | 0 |
| m_terrainEndOffset | 0 | 0 |
| m_createPavement | true (61), false (4) | false |
| m_flattenTerrain / m_clipTerrain | true | false |
| m_followTerrain | false | false |
| m_enableBendingNodes / m_enableMiddleNodes | false | true |
| m_canCollide | true | true |
| m_setVehicleFlags | Transition | Underground |

Slope .5: Pedestrian Slope y Pedestrian Slope Bicycle. No convertir m_maxSlope a pendiente real sin confirmar semántica exacta. Según E39-02 Min/Max Height corresponde a envolvente de colisión, terrain offsets a modificación del terreno en extremos (no posición longitudinal); no usar como gálibo ni profundidad efectiva. Longitud de plantilla 64 no es longitud de rampa construida. Modelo de pendiente de diseño separado: i=ΔY/L_horizontal; si hay curva vertical o acuerdos, su longitud adicional depende del perfil, no de m_segmentLength. No establecer cotas normativas universales sin familia, modo, velocidad y perfil regional. Mantener perfil de proyecto y referencias reales existentes; sin certificación normativa.

## 3. Geometría y continuidad
39/118 orígenes con W distinto de su Slope; 7/118 con W distinto entre Slope y Tunnel (3 pares únicos: Small Road with Median Slope 20/Tunnel 16; Medium Road with Wide Sidewalks Slope 36/Tunnel 32; Medium Tram Road with Bikes Slope 36/Tunnel 32). 34/118 referencias cambian PW entre S/T (14 pares únicos). No copiar cambios nativos a AIN: P56–P58 C geométrica/funcional autoritativa Ground, PW simétrico local, W=C+2PW, parking en C, paradas solo Ground con huella conservada, monorail integrado sin S/T, gravel sin S/T por defecto. Donantes con PW Slope <1.5: Metro Oneway Track Slope 1.0, Asymmetric Highway Slope 1.4; no invalidar dato nativo ni rebajar regla AIN. Asymmetric Highway Tunnel PW 1.4, permitido por mínimo no aplicable en Tunnel. Basic Road Bicycle reutiliza Basic Road Slope/Tunnel sin bici; Basic Road pierde parking y desplaza peatones X±7 a X±5. Son excepciones nativas, no autorización para eliminar función en AIN. Si compatibilidad no demostrada, registrar conflicto/pendiente y conexión explícita, no asumir que igualdad de C garantiza conexión.

| Origen | W/PW Ground | W/PW Slope | W/PW Tunnel | Lanes G/S/T |
|---|---:|---:|---:|---:|
| Basic Road | 16/3 | 16/5 | 16/5 | 6/4/4 |
| Basic Road Bicycle | 16/3 | 16/5 | 16/5 | 6/4/4 |
| Medium Road | 32/4.8 | 32/6.8 | 32/5.8 | 9/7/7 |
| Large Road | 32/5 | 32/7 | 32/5 | 10/8/8 |
| Highway | 22/2 | 22/2 | 22/2 | 6/6/6 |
| HighwayRamp | 12/2 | 12/2 | 12/2 | 3/3/3 |
| Train Track | 10/1.875 | 10/1.875 | 10/1.875 | 2/2/2 |
| Small Road with Median | 16/3.4 | 20/5.4 | 16/3.4 | 4/4/4 |
| Medium Road with Wide Sidewalks | 32/10 | 36/12 | 32/10 | 7/7/7 |
| Medium Tram Road with Bikes | 32/3.4 | 36/5.4 | 32/5.4 | 13/13/13 |

Gravel Road no refiere S/T. Metro Track es destino Tunnel (no deducir rol de nombre). Categoría UI no permite identificar elevación: 60/65 por grupo vacía; usar referencia real y flags.

## 4. Nodos, mallas y props
Basic Road Slope, NetInfo_Segments.tsv índice 0 small-tunnel-segment, shader Custom/Net/Metro; índice 1 small-tunnel-slope, shader Custom/Net/RoadBridge; ambos sin restricciones direccionales capturadas. Nodos índice 0 small-tunnel-node Required Underground, índice 1 SmallRoadSegment2 Forbidden Underground. Medium Road Slope mismo patrón con medium-tunnel-slope_node. Highway Slope nodo 0 Underground requerido, 1 HighwayBaseNode Forbidden UndergroundTransition, 2 HighwayBasePavement Required Transition / Forbidden Underground. HighwayRamp Slope patrón de tres nodos análogo (HighwayRampNode1/2). Train Track Slope cuatro segmentos, cinco nodos, flags LevelCrossing y Collapsed entre otros. No deducir que todo nodo portal sea idéntico ni que dos mallas equivalgan a dos segmentos físicos consecutivos. Slope shaders: 90 RoadBridge, 65 Metro, 21 TrainBridge, 19 Electricity, 3 Road, 1 EventRoadBridge; los 65 segmentos Tunnel shader Metro. No interpretar bounds principales inflados (Basic Road Slope 128×65×128) como abertura; LOD 16.00029×15.10651×64 es envolvente visual, no gálibo ni longitud efectiva. No se han extraído vértices, coordenadas de abertura, colisiones ni terreno construido.

Basic Road Slope props: Tunnel Light Small Road Y=5 relativo a lane, SegmentOffset 0 y ±.5 con flags Underground en extremo correspondiente; 40 Speed Limit con Transition en extremo y SegmentOffset ±1, Z ±5. Highway Slope Tunnel Light Highway Y=5 y X ±.6 relativos al lane. Los props no prueban gálibo, posición absoluta ni visibilidad efectiva; conservar flags, posición relativa, orientación, repeat, min length. Tunnel solo 11 registros (rail buffer, powerline y caution), no implica ausencia de luz simulada o necesidad de copiar iluminación Slope a Tunnel. No copiar tráfico/señalización de donante sin validar función y reglas de paradas; señales de boca o iluminación son candidatos, no obligación normativa.

## 5. Biblioteca propuesta, no geometrías ratificadas
- Trinchera abierta: calzada en pendiente, muros laterales/alas o taludes, drenaje visual, barreras de borde cuando haya espacio. Distinción muros integrados a segmento de red frente a muro auxiliar independiente de un nivel; este no excava ni conecta por sí solo.
- Portal simple: marco de entrada y abertura asociada a transición S/T; no asumir BuildingInfo independiente. Localización y role de nodo/segmento a partir de donante. La posición exacta de la boca en malla es pendiente.
- Portal doble o separado: dos redes unidireccionales/aberturas o calzada bidireccional con separación física; no asumir conexiones ni bifurcación automatizadas. Registrar cada red y hueco, separación y compatibilidad. No equiparar doble boca a Doubledecker.
- Acceso ferroviario/metro/peatonal: familia específica, no copiar sección vial; gálibo de vehículo y equipamiento, catenaria donde corresponda, radios/pendientes por modo. Rampas de enlace de autopista separadas de rampa de entrada a túnel.
- Sección transversal: C/PW/W por reglas de AIN, ancho libre horizontal, altura libre vertical sobre rasante, espesor muro, huella, canto/techo, resguardo y ubicación. Longitudinal: rasantes de extremos, ΔY, longitud horizontal, pendiente, acuerdos verticales, retranqueo real de portal, orientación, profundidad y cota de terreno; no confundir terrain offsets con longitud. Gálibo = intradós/obstáculo más bajo menos rasante en sección pertinente; comprobar anchura y función; valores desconocidos explícitos.
- Registrar fuente, prefab y nivel, nodo/segmento/prop/network independiente, flags de ambos extremos y dirección, AI y materiales/shaders, offsets con marco, topología prevista, estados de evidencia y dependencias. No fijar catálogo definitivo ni DDL; WF-09 consume estos candidatos, WF-08/19 no se reabren.

## 6. Cierre y alcance
Investigación suficiente para decidir candidatos, restricciones y campos; no nueva extracción imprescindible. En diseño posterior, solo si una sección requiere cotas exactas de abertura o muros, usar sección acotada/mesh específica; no solicitar todos los modelos, no crear fase de pruebas ni certificar comportamiento real. No nuevas dimensiones, pendiente universal, viabilidad de portal personalizado, ni automatismos ratificados. Doubledecker: E39-05 establece inclusión de un pilar básico de apoyo común como componente opcional para superposición mediante mods, sin crear carretera Doubledecker funcional vanilla; tipología/dimensiones y asignación pendientes. Monorraíl integrado nativo separado. No se reabre WF-38.

## 7. Índice de los 65 pares nativos (derivado; no volcado original)
| Slope | Tunnel | W S/T | PW S/T | Nodos S/T | Segmentos S/T |
|---|---|---:|---:|---:|---:|
| Basic Road Slope | Basic Road Tunnel | 16/16 | 5/5 | 2/1 | 2/1 |
| Large Road Slope | Large Road Tunnel | 32/32 | 7/5 | 2/1 | 2/1 |
| Medium Road Slope | Medium Road Tunnel | 32/32 | 6.8/5.8 | 2/1 | 2/1 |
| Highway Slope | Highway Tunnel | 22/22 | 2/2 | 3/1 | 2/1 |
| HighwayRamp Slope | HighwayRamp Tunnel | 12/12 | 2/2 | 3/1 | 2/1 |
| Oneway Road Slope | Oneway Road Tunnel | 16/16 | 5/5 | 2/1 | 2/1 |
| Large Oneway Road Slope | Large Oneway Road Tunnel | 32/32 | 7/5 | 2/1 | 2/1 |
| Small 4 Lane Road Slope | Small 4 Lane Road Tunnel | 20/20 | 4.4/4.4 | 2/1 | 3/1 |
| Small 4 Lane Road with Bus Lanes Slope | Small 4 Lane Road with Bus Lanes Tunnel | 20/20 | 4.4/4.4 | 2/1 | 3/1 |
| Small 3 Lane 1 Way Road Slope | Small 3 Lane 1 Way Road Tunnel | 20/20 | 5.5/5.5 | 2/1 | 3/1 |
| Highway with Bus Only Lane Slope | Highway with Bus Only Lane Tunnel | 22/22 | 2/2 | 4/1 | 3/1 |
| Twoway Bus Only Expressway Slope | Twoway Bus Only Expressway Tunnel | 16/16 | 2/2 | 4/1 | 3/1 |
| Bus Only Expressway Ramp Slope | Bus Only Expressway Ramp Tunnel | 12/12 | 2/2 | 4/1 | 3/1 |
| Small 4 Lane 1 Way Road Slope | Small 4 Lane 1 Way Road Tunnel | 20/20 | 4.4/4.4 | 2/1 | 3/1 |
| Large Road with Median Slope | Large Road with Median Tunnel | 36/36 | 7.4/7.4 | 2/1 | 3/1 |
| Large Road with Tree Median and Bus Lanes Slope | Large Road with Tree Median and Bus Lanes Tunnel | 36/36 | 7.4/7.4 | 2/1 | 3/1 |
| Small Road with Median Slope | Small Road with Median Tunnel | 20/16 | 5.4/3.4 | 2/1 | 3/1 |
| Medium Road with Wide Sidewalks Slope | Medium Road with Wide Sidewalks Tunnel | 36/32 | 12/10 | 2/1 | 3/1 |
| 3 lane 1 Way Road with Bus lane Slope | 3 lane 1 Way Road with Bus lane Tunnel | 20/20 | 5.5/5.5 | 2/1 | 3/1 |
| Pedestrian Slope | Pedestrian Tunnel | 7.98/7.98 | 1.875/1.875 | 2/1 | 2/1 |
| Train Track Slope | Train Track Tunnel | 10/10 | 1.875/1.875 | 5/1 | 4/1 |
| Train Oneway Track Slope | Train Oneway Track Tunnel | 10/10 | 1.875/1.875 | 9/1 | 4/1 |
| Metro Track Slope 01 | Metro Track | 10/10 | 1.5/4.75 | 5/1 | 3/1 |
| Metro Oneway Track Slope | Metro Oneway Track Tunnel | 10/10 | 1/1.875 | 7/1 | 4/1 |
| Pedestrian Slope Bicycle | Pedestrian Tunnel Bicycle | 7.98/7.98 | 1.875/1.875 | 2/1 | 2/1 |
| Large Road Slope Bus | Large Road Tunnel Bus | 32/32 | 7/5 | 2/1 | 2/1 |
| Medium Road Slope Bus | Medium Road Tunnel Bus | 32/32 | 6.8/5.8 | 2/1 | 2/1 |
| Small Road with Tree Median and Bike Lanes Slope | Small Road with Tree Median and Bike Lanes Tunnel | 20/20 | 4/4 | 2/1 | 3/1 |
| Small 3 Lane 1 Way Road with Bike Slope | Small 3 Lane 1 Way Road with Bike Tunnel | 20/20 | 4.5/4.5 | 2/1 | 3/1 |
| Basic Road Slope Tram | Basic Road Tunnel Tram | 16/16 | 5/5 | 4/1 | 4/1 |
| Medium Road Slope Tram | Medium Road Tunnel Tram | 32/32 | 4.8/4.8 | 6/1 | 4/1 |
| Oneway Road Slope Tram | Oneway Road Tunnel Tram | 16/16 | 5/5 | 12/1 | 4/1 |
| Tram Track Slope | Tram Track Tunnel | 10/10 | 2/2 | 5/1 | 4/1 |
| Oneway Tram Track Slope | Oneway Tram Track Tunnel | 8/8 | 2/2 | 13/1 | 4/1 |
| Small 2 Lane Road with Tram Slope | Small 2 Lane Road with Tram Tunnel | 20/20 | 4.4/4.4 | 4/1 | 5/1 |
| Small 4 Lane Road with Shared Tram Slope | Small 4 Lane Road with Shared Tram Tunnel | 20/20 | 4.4/4.4 | 4/1 | 5/1 |
| Large Road with Tram Slope | Large Road with Tram Tunnel | 36/36 | 4.4/4.4 | 6/1 | 5/1 |
| Medium Tram Road with Bikes Slope | Medium Tram Road with Bikes Tunnel | 36/32 | 5.4/5.4 | 6/1 | 5/1 |
| Small Tram Road with Median Slope | Small Tram Road with Median Tunnel | 20/20 | 5.4/5.4 | 6/1 | 5/1 |
| Small Tram Road with Median and Bikes Slope | Small Tram Road with Median and Bikes Tunnel | 20/20 | 4/4 | 6/1 | 5/1 |
| Large Wide Tram Road Slope | Large Wide Tram Road Tunnel | 32/32 | 7/5 | 10/1 | 4/1 |
| Large Wide Tram Road Bikes Bus Slope | Large Wide Tram Road Bikes Bus Tunnel | 32/32 | 7/5 | 10/1 | 4/1 |
| Two Lane Highway Twoway Slope | Two Lane Highway Twoway Tunnel | 16/16 | 2/2 | 3/1 | 2/1 |
| Four Lane Highway Slope | Four Lane Highway Tunnel | 26/26 | 2/2 | 3/1 | 2/1 |
| Avenue Large With Grass Slope | Avenue Large With Grass Tunnel | 32/32 | 4.8/4.8 | 2/1 | 2/1 |
| Avenue Large With Buslanes Grass Slope | Avenue Large With Buslanes Grass Tunnel | 32/32 | 4.8/4.8 | 2/1 | 2/1 |
| Two Lane Highway Slope | Two Lane Highway Tunnel | 16/16 | 2/2 | 3/1 | 2/1 |
| Asymmetrical Three Lane Road Slope | Asymmetrical Three Lane Road Tunnel | 16/16 | 3.5/3.5 | 2/1 | 3/1 |
| Medium Asymmetric Road Slope | Medium Asymmetric Road Tunnel | 36/36 | 8.5/8.5 | 2/1 | 3/1 |
| Large Asymmetric Road Slope | Large Asymmetric Road Tunnel | 36/36 | 7.5/7.5 | 2/1 | 8/1 |
| Asymmetric Highway Slope | Asymmetric Highway Tunnel | 20.8/20.8 | 1.4/1.4 | 3/1 | 3/1 |
| Four Lane Two Way Highway Slope | Four Lane Two Way Highway Tunnel | 26/26 | 2/2 | 3/1 | 3/1 |
| Industry Road Medium 01 Slope | Industry Road Medium 01 Tunnel | 32/32 | 3.5/3.5 | 2/1 | 2/1 |
| Industry Road Small 01 Slope | Industry Road Small 01 Tunnel | 16/16 | 3.5/5 | 2/1 | 2/1 |
| Industry Road Small 01 Oneway Slope | Industry Road Small 01 Oneway Tunnel | 16/16 | 3.5/5 | 2/1 | 2/1 |
| Small 4 Lane Industry Road Slope | Small 4 Lane Industry Road Tunnel | 20/20 | 4/4 | 2/1 | 2/1 |
| Industry Road Large 01 Slope | Industry Road Large 01 Tunnel | 32/32 | 3.5/3.5 | 2/1 | 2/1 |
| Industry Highway Slope | Industry Highway Tunnel | 22/22 | 2/2 | 3/1 | 3/1 |
| Basic Road Slope Trolleybus | Basic Road Tunnel Trolleybus | 16/16 | 5/5 | 3/1 | 3/1 |
| Medium Road Slope Trolleybus | Medium Road Tunnel Trolleybus | 32/32 | 6.8/5.8 | 4/3 | 3/1 |
| Oneway Road Slope Trolleybus | Oneway Road Tunnel Trolleybus | 16/16 | 5/5 | 5/4 | 3/1 |
| Large Road with Median Slope Trolleybus | Large Road with Median Tunnel Trolleybus | 36/36 | 7.4/7.4 | 4/1 | 4/1 |
| Event Road Slope | Event Road Tunnel | 32/32 | 5/5 | 3/1 | 2/1 |
| Event Road Oneway Slope | Event Road Oneway Tunnel | 32/32 | 5/5 | 3/1 | 2/1 |
| Race Road Slope | Race Road Tunnel | 32/32 | 5/5 | 3/1 | 2/1 |

## Disposición posterior v1.63
La investigación se conserva como evidencia; la decisión de diseño [P84](../tickets/WF-09.md) exige trinchera con muros laterales para Slope. Taludes no son alternativa sustitutiva en AIN.

## Evidencia complementaria v1.70
[Anexo modelo Slope](../nativo/ANEXO_SLOPE_MODELO.md): análisis de OBJ y capturas aportadas por usuario; perfil longitudinal estructural, portal y prolongación cubierta; sin calzada central en la malla examinada. Medidas de ejemplo, no nuevas reglas ni validación de juego. Estado del ticket sin cambios.

## Aclaración v1.71 — Slope AAH
Modelo personalizado AAH (W8/HW4), Bézier de referencia 64 m × 12 m, transición Slope automática de un único segmento sin nodos intermedios según el autor; conservar registros de nodo de donantes y distinguirlos de nodos físicos internos. No universalizar cotas ni inferir PW/C de la malla. Ver anexo v1.71.
Sin reapertura de tickets ni modificación del contrato conceptual WF-19; 39/40 cerrados, WF-11 disponible.
