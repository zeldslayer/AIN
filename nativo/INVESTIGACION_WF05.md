# Carriles y comportamiento nativo — v0.3 / WF-05 (traspaso v1.26)
Fecha: 2026-12-03 (Lima). Investigación estática, no ejecución de CS1. O = observado en exportación; D = documentado externamente; A = adaptación candidata; X = no acreditado. No equivale a validación de asset. Fuente original separada `addons.zip` (SHA256 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7), registros de 30/09/2026. Se conservan las reglas de CONTEXTO, no se ratifican N/S/W ni se añade fase de pruebas.

## 1. Auditoría y claves [O]
- Lista 761 nombres, ambos Master 761 registros (Index/PrefabName coinciden; lista contiene el mismo conjunto); Master_v2 preferido. Lanes 4385, LaneProps 31508, Segments 1676, Nodes 2333. PrefabName único en maestro, (PrefabName,LaneIndex) único en lanes; todos enlazan y LaneCount coincide. Todas las relaciones de prop/segmento/nodo (NetInfoIndex,PrefabName) tienen padre; todos los props enlazan al lane por (PrefabName,LaneIndex). Los cuatro campos de referencia a elevación no vacíos resuelven nombres en maestro. No suponer relación 1:1: Basic Road Bicycle usa Basic Road Slope/Tunnel; HighwayRamp usa HighwayRampElevated para Elevated y Bridge. Los índices son claves del volcado, no IDs estables del catálogo.
- RoadAI 175, RoadBridgeAI 190, RoadTunnelAI 112 = 477 prefabs, 3529 lanes. Aparte PedestrianZoneRoadAI 25, PedestrianZoneBridgeAI 12, AlleyAI 1, RaceRoadAI 11/Bridge 7/Tunnel 6 y caminos/ferrocarriles/servicios; no confundir 761 con assets publicables.
- `DLCRequired` y `m_dlcRequired` son `None` en los 761 registros de ambos maestros, incluso tranvía y trolebús: no usar para certificar ausencia de DLC. Separar DLC de acceso al donante, DLC de servicio funcional, DLC de props/mesh y dependencia final; confirmar por asset antes de publicar. No inferir mod requerido de un dato ausente. No se conoce configuración de captura de LHT ni versión exacta del juego.
- Lane fields exportados: PrefabName, LaneIndex, Position, Width, VerticalOffset, LaneType, VehicleType, Direction, FinalDirection, SpeedLimit, StopType. Faltan Stop Offset, Allow Connect, Use Terrain Height, Center Platform, Elevated, entre otros de documentación comunitaria; no inventar sus valores. Master_v2 incluye m_connectGroup, m_canCrossLanes, m_setVehicleFlags, m_enableMiddleNodes y referencias de elevación; no contiene campos detallados RoadAI (p.ej. Highway Rules, Traffic Lights, reglas específicas bus/peatonal) ni economía/ruido. Mantener pendiente, sin nombres internos no verificados.

## 2. Inventario lane/vehicle (solo Road*, O)
| LaneType | VehicleType | Filas |
|---|---|---:|
| Vehicle | Car | 1297 |
| Pedestrian | None | 895 |
| None | None | 531 |
| TransportVehicle | Car | 112 |
| Vehicle | Car, Tram | 111 |
| Vehicle | Bicycle | 97 |
| Vehicle | Car, Trolleybus | 95 |
| None | TrolleybusLeftPole | 95 |
| None | TrolleybusRightPole | 95 |
| Vehicle | Tram | 81 |
| Parking | Car | 78 |
| Vehicle | Monorail | 40 |
| Vehicle | Trolleybus | 2 |
Los 4385 registros tienen Direction=FinalDirection en esta captura; valores Forward 1483, Backward 1005, Both 1354, None 424, AvoidBackward 60, AvoidForward 59. Mantener ambos campos originales; no deducir inversión runtime. Bicicleta: 105 filas en conjunto completo, 55 Forward/50 Backward; ninguna Both. No aparece combinación Car,Bicycle ni token Taxi en VehicleType. `1572880` aparece en Airport Area Taxiway; preservar valor bruto, no decodificar sin fuente.

## 3. Donantes y mapeo manual [O, valores fuente sin truncar]
Cada referencia usa nombre exacto y LaneIndex del TSV; solo extractos de evidencia, no copia de TSV. X centrado en red, ancho y offset en m; F=Forward, B=Backward, Both se conserva. StopType no es vehículo de circulación. Speed es valor editor nominal (km/h señal = 50×Speed, regla vinculante); no velocidad real garantizada.
| Donante | AI, W/PW, datos relevantes |
|---|---|
| Basic Road | RoadAI, 16/3 zonable; idx0/1 Pedestrian/None Both X±7 W2 Y0 Speed .25 Stop Car; idx2/3 Parking/Car B/F X±4 W2 Y−.3 Speed .8; idx4/5 Vehicle/Car B/F X±1.5 W3 Y−.3 Speed .8. |
| Basic Road Bicycle | W16/PW3; idx2/3 Vehicle/Bicycle B/F X±4 W2, Y−.3 Speed .8, no parking; resto Basic Road. Elevation Bike Elevated/Bridge, Basic Road Slope/Tunnel sin bici. |
| Pedestrian Pavement Bicycle | PedestrianPathAI W6/PW1.5; idx0/1 Vehicle/Bicycle X−1/+1 W2 B/F Y0 Speed1, idx2 None/None X0 W4; no peatón funcional en este donante. W6 original no modifica W8 ARN. |
| Small 4 Lane Road with Bus Lanes | RoadAI W16/PW2.4; idx0 None/None W0; idx1/2 peatón ±7 W2 Stop Car; idx3/5 Car Vehicle X±1.4 W2.8; idx4/6 TransportVehicle/Car X±4.2 W2.8; todos motorizados Y−.3 Speed .8. |
| Twoway Bus Only Expressway | RoadAI W16/PW2, no zonable, connectGroup Network; idx0/1 TransportVehicle/Car X+2.3/−2.3 W3.85 F/B Y0 Speed2; idx2/3 None/None X±7.3 W2; StopType None todo, no peatón. |
| Bus Only Expressway Ramp / HighwayRamp | W12/PW2 no zonable; idx0 X0 W4 F Speed1.6 Y0; TransportVehicle/Car vs Vehicle/Car; idx1/2 None/None ±5 W2; Network vs None. No parada. |
| Twoway Bus Only Expressway Connection | W16/PW2, Network, idx0/3 Pedestrian X±10 W3.85 F/B Stop Car, idx1/2/4 TransportVehicle X+6.15,+2.3,−6.15 W3.85, idx5 Vehicle/Car X−2.3 W3.85 B. Varios fuera de HW; especial contextual, no sección constante ni prueba de sobrepaso. |
| Basic Road Tram | RoadAI NarrowTram, W16/PW3; idx4/5 Vehicle/Car, Tram X±1.5 W3 B/F Y−.3 Speed .8; idx0/1 peatón Stop Car, Tram; parking igual Basic Road. |
| Medium Road Tram | RoadAI WideTram W32/PW4.8 m_canCrossLanes False; idx9/10 Vehicle/Tram X±3.1 W3 B/F Y−.3 Speed1, idx2/3 peatón X±.8 W1 Stop Tram Speed.2; idx0/1 peatón exterior Stop Car; idx8 None X0 W3.2. |
| Large Wide Tram Road Bikes Bus | RoadAI LargeWideTram W32/PW5; idx5/6 X−7.5 e idx7/8 X+7.5 W3 Y−.3, B/F respectivamente: Vehicle/Tram y TransportVehicle/Car superpuestos por par; idx3/4 bici X±10 W2; idx1/2 peatón Stop Car, Tram; idx9–12 tráfico general. No sumar 6 m por par. |
| Basic Road Trolleybus | NarrowTrolleybus W16/PW3; idx4/5 Vehicle/Car,Trolleybus X±1.5 W3 B/F Y−.3, peatones Stop Car,Trolleybus; idx6–9 None/TrolleybusRightPole o LeftPole X+2.1,+.9,−2.1,−.9 W.1 Y4.55 Speed0, direcciones F,F,B,B. Requiere contacto/catenaria visual y conectividad, no equiparar a bus. |
| Trolleybus Depot Road | Vehicle/Trolleybus en ambos sentidos: donante especial de depósito, no prueba de reserva general. |
| Medium Road Monorail Station | RoadAI W32/PW4.8, MonorailStation; idx6/7 Monorail X−1.5/+1.5 W3 Y8.5 AvoidForward/AvoidBackward; peatones de estación Stop Monorail con Avoid*, conservar donante y campos faltantes. |
| Medium Asymmetric Road | W32/PW6.5; idx4/5 Car B X−6,−3; idx6/7/8 Car F X0,+3,+6 W3; parking idx3/9 X±8.5 W2. |
| Asymmetric Highway | W20.8/PW1.4 original no zonable; idx0/1 F X0,+4, idx2 B X−4 W3.85 Speed2, idx3/4 None X±8 W2. Candidato 2+1 estático, no mecanismo alternante ni adelantamiento automático. |
| Small Pedestrian Street 01 | PedestrianZoneRoadAI W16/PW1.8, Pedestrian; idx0/1 None X0 W15 Both, idx2/3 Pedestrian Both X±3.5 W8, idx4–7 Vehicle/Car dos por sentido X±2.6/±4.6 W2 Speed .45/.3; espacios solapados, acceso no se explica por lane solo. |
| Small Pedestrian Street 01 with Bus Only Lanes | RoadAI W16/PW5, Network; idx4/5 Vehicle/Car B/F X±1.5 W3, no TransportVehicle pese al nombre; idx2/3 Pedestrian Stop Car X±5.5 W5; idx0/1 None X0 W15. No copiar solo tipo. |
| Cobblestone Alley | AlleyAI W8/PW.5 no zonable; idx0/1 Vehicle/Car B/F X±1.5 W3, idx2/3 Pedestrian X±4 W2 Both Stop Car (sobresalen). No extrapolar PW .5 a ARN Ground. |
| Pit Lane 1 Lane | RaceRoadAI W16/PW2; idx0 Vehicle/Car Both X0 W4 Speed1.6; único Vehicle/Car Both en volcado, contexto carrera. No acredita calle yield de un carril común. |
| Bus Station Stop / Bus Station Way | TransportPathAI W3/PW0; idx0 TransportVehicle/Car F X0 W3 Speed .5; Stop añade idx1 Pedestrian Both X3 W2 Y.3 Stop Car. Donantes internos, no adaptar W3 como network ARN pública. |
| Oneway Toll Road Medium 01 | RoadAI W22.4/PW2.2 no zonable, idx0–3 Vehicle/Car F X±2.4/±7.2 W3.2 Speed .5; no acredita cobro sin sistema/edificio. |
| Airport Area Taxiway | AirportAreaTaxiwayAI W32/PW4, Taxiways; idx0 Vehicle/1572880 F X0 W20 Speed1; no taxi urbano. |
| Gravel Road | RoadAI W10/PW1.875, OnGravel; Car idx2/3 X±1.5 W3 B/F speed .6; parking idx4/5 X±4 W2; peatón idx0/1 X±5.6 W.5. Donante físico y zoning efectivo 12 (usuario) separados. |

## 4. Implicaciones de integridad geométrica [O/A]
- 24 lanes Road* de tipos Vehicle/Pedestrian/Parking/TransportVehicle exceden nominalmente ±HW por |X|+Width/2 (incluye conexiones, Gravel Road e Industry Road Small 01). No corregir fuente ni autorizar automáticamente excepción ARN. Conexiones especializadas requieren interpretación longitudinal de mesh; no sumar widths como sección física. Ejemplo AlleyAI también excede; no incluido en 24. `LaneType=None` de ancho cero/ancho positivo es registro auxiliar, no superficie adicional obligatoria. Separar inventario original de validaciones del diseño; solapes intencionales de funciones documentadas deben distinguirse de errores. Mantener restricciones geométricas para componentes nuevos.
- 8 Parking/Car Road* no cumplen inclusión en C calculada (Gravel Road idx4/5; Avenue Large With Grass y Bridge/Elevated idx5/6). Basic Road sí. La regla vinculante parking íntegro en C es decisión de proyecto inspirada en vanilla, no universal en fuente; no modificarla ni copiar donantes literalmente. No alterar P13, PW Ground/Slope, W8–64 ni gravel zoning por estas excepciones.

## 5. Flags y elevaciones [O/D]
- LaneProps: Required/Forbidden del lane más Start/EndRequired/Forbidden de extremos; no son flags manuales de permiso vehicular. Basic Road idx0 `Bus Stop Small` Stop requerido, Stop2 prohibido; `40 Speed Limit` pares con Inverted y Transition intercambiados en extremos, Angle 180/0, SegmentOffset +1/−1. Flechas Road Arrow F/L/R y combinadas dependen de Forward/Left/Right y exclusiones; marcar no obliga la ruta. `Traffic Light 01/02` y `Mirror` con flags TrafficLights e Inverted. Ejemplo Basic Road Stop sign YieldEnd/YieldStart; no deducir prioridad solo por prop.
- Segmentos: campos ForwardRequired/Forbidden, BackwardRequired/Forbidden. Basic Road idx0 None/StopBoth para ambos, idx1 StopLeft/StopRight y StopRight/StopLeft, idx2 StopBoth/None ambos. Cambio de mesh localizado en parada, no añadido automático de lane funcional. Nodos: FlagsRequired/Forbidden, ConnectGroup, DirectConnect, mesh. 873 DirectConnect=True en todos los nodos; no implica conectividad arbitraria. `m_connectGroup` de red y ConnectGroup de nodo deben preservarse separados. m_canCrossLanes no es garantía de giro permitido o prioridad.
- `m_setVehicleFlags`: 0 (626), Transition (68), Underground (66), OnGravel (1); RoadTunnelAI 56 Transition y 56 Underground. Basic Road Slope W16/PW5, lanes vehiculares + peatones sin StopType, no parking; enlazar WF-39. No confundir Transition con Invert de segmentos ni Inverted de props. WF-38 conserva Doubledecker; offset vertical monorraíl demuestra lanes a alturas diferentes en donante, no valida doble tablero ni nodos independientes.
- D (comunitaria): documentación CSL Modding explica Position, Width, Vertical Offset, Stop Offset, Allow Connect, Center Platform, Elevated, prop XYZ relativo a lane, orientación Start/End, segment offset, flags y posibilidad de campos ocultos vía ModTools. No todos los campos documentados oficialmente; no sustituye extracción. Inversión automática de dirección en mapas LHT descrita allí; props/meshes/reglas de asimetría y circulación del asset concreto siguen X. No crear copia JP/AU automáticamente; registrar lado del perfil, mapa, posición/dirección nominal y política de espejo; no usar Inverted como sinónimo de LHT universal. Mantener mod de autoría separado de dependencias en juego.

## 6. DLC y permisos [D/O/X]
Fuentes primarias públicas del fabricante: After Dark (bicis y carriles bus originales; taxi de la expansión documentado), Snowfall (tranvía), Sunset Harbor (trolebús), Mass Transit (monorraíl), Plazas & Promenades (zonas peatonales, puntos de servicio y políticas), Airports (redes aeroportuarias). Update gratuito asociado a Plazas & Promenades documenta carreteras bus-priority (otros vehículos pueden girar), bus-only expressway y highway con bus-only lanes; por ello no exigir After Dark indiscriminadamente a todo bus lane. Update Roads & Vehicles 15/11/2022 y Hubs & Transport 22/03/2023 añaden combinaciones cross-DLC, algunas necesitan ambos DLC; confirmar por donante. Toll booths y road tolls introducidos por actualización gratuita de Industries, no inferir DLC Industries. Race Day free update documenta Alley para acceso de servicios en eventos; comprobar derecho de uso del prefab específico y políticas. No afirmar que Car en lane bus-only de zona peatonal implique circulación privada normal: documentación oficial describe contexto de servicio y emergencia, no extraíble de columnas actuales. No certificar exclusividad de taxi o bus/vehículos de emergencia a partir de Car.

## 7. Matriz de disposición (no ratificada)
| Familia | Evidencia y salida de diseño | Pendiente material |
|---|---|---|
| General, one-way, parking, peatón | O donantes Basic Road/Oneway Road; fichas manuales directas | campos faltantes cuando afecten parada/conexión |
| Bici exclusiva, camino bidir | O dos lanes F/B, no Both; dos sentidos de pista física agregada, dimensiones P13 del diseño | side-by-side en un lado/mediana recta y contraflujo no acreditados por estos donantes; LHT visual/funcional |
| Chevrón JP, Schutzstreifen DE, bus-bici, mixed yield | No Car,Bicycle observado; marcas no equivalen a permisos, no duplicar ancho | representación compartida real no acreditada; no prometer exclusividad, prioridad ni interacción por superponer lanes |
| IT pista 2.50 fuente | 2 lanes unidir contiguos son patrón O; 2×1.3 A conserva mínimo, 2×1.2 no; un único Both no observado | decisión WF-19/WF-12 donde aplique; corsie nuevas siguen diferidas |
| TWLTL/WCLT | visual sin lane funcional, regla anterior | no reabrir |
| 2+1, transición, ALR | Asymmetric Highway (2+1 fijo); candidato con segmentos de conexión, ALR estática | transición alternante y prioridad sin acreditar, no control dinámico |
| Alley/shared court/RQ9/single-lane seal | AlleyAI y Pit Lane 1 Lane donantes especiales; ambos sentidos en corredor único no generalizado | acceso restrictivo, lane Car Both en RoadAI no observado; separar geometría de operación |
| Bus/BRT | TransportVehicle Car en donantes; bus-only vs bus-priority no se distinguen solo por estos campos. Estaciones internas Bus Station Stop/Way; Connection con carriles extra no prueba sobrepaso | parada central, puertas lado correcto, sobrepaso, stop offset, permisos, AI especiales; no replicar COSAC exacto |
| Taxi | No VehicleType Taxi observado; familia conceptual, reserva visual candidata | exclusividad nativa no acreditada, mods solo opcionales |
| Tranvía/trolebús/monorraíl | donantes específicos, combinaciones de vehículos, pole lanes, stops y grupos | Stop Offset/Center Platform/Elevated, conexión y flags AI; no imponer mismos parámetros a elevaciones |
| Pedestrian zone | AI propio y RoadAI bus variants con solape; depende de servicio de área documentado | no extrapolar al shared street ordinario |
| Peaje/aeropuerto | donantes separados, AI/edificio/sistema y DLC | no decodificar máscara numérica ni simular cobro por lane |
| Parada con desvío posterior bici | exclusión funcional PE ratificada, conservar; otras regiones referencia geométrica | no afirmar funcionamiento ni reabrir PE |

## 8. Duda de editor y cierre
WF-05 avanzado abierto: mapeo básico y donantes completados; los campos/propiedades no exportados son bloqueador de una ficha manual completa para bus-priority vs bus-only y parada central. Consultar al usuario por evidencia del editor ya disponible: ¿qué propiedad (y valor) distingue, en RoadAI/lanes de los donantes Small 4 Lane Road with Bus Lanes, Twoway Bus Only Expressway y Small Pedestrian Street 01 with Bus Only Lanes, los permisos de vehículos (bus-only vs prioridad), y qué Stop Offset/Center Platform tiene Medium Road Tram? Puede aportar capturas o extracción complementaria, no se pide ejecutar prueba. Si no dispone de datos, conservar X y acordar explícitamente alcance de investigación antes de cierre. No exigir respuesta sobre cada subtipo ni inventar propiedades. WF-08/19 mantienen dependencia formal WF-05, pueden consultar evidencia; WF-06/07/03/04/18/38/39 siguen independientes. Preguntas sobre N/S/W, elección de nombres, geometry, persistencia y soporte quedan en sus tickets. No se crea fase de pruebas ni se exige CRP.

## 9. Registro de fuentes externas (consulta 03/12/2026)
- CS01, Paradox/Colossal Order, anuncio oficial contenido gratuito con Plazas & Promenades (bus-priority, bus-only), https://store.steampowered.com/news/posts/?appids=255710%2C369150%2C420610%2C515191%2C547501&enddate=1663182064&feed=steam_community_announcements ; https://store.steampowered.com/news/posts/?appids=255710%2C369150%2C420610%2C515191%2C547501&enddate=1668006009&feed=steam_community_announcements
- CS02, Paradox, After Dark https://www.paradoxinteractive.com/games/cities-skylines/add-ons/cities-skylines-after-dark ; Snowfall https://www.paradoxinteractive.com/games/cities-skylines/add-ons/cities-skylines-snowfall ; Mass Transit https://www.paradoxinteractive.com/games/cities-skylines/add-ons/cities-skylines-mass-transit ; Sunset Harbor https://www.paradoxinteractive.com/media/press-releases/paradox-interactive/cities-skylines-sunset-harbor-dlc-is-on-the-horizon-for-pc-and-console ; Airports https://www.paradoxinteractive.com/games/cities-skylines/add-ons/cities-skylines-airports
- CS03, Plazas & Promenades https://www.paradoxinteractive.com/games/cities-skylines/add-ons/cities-skylines-plazas-promenades ; anuncio de áreas/servicios https://store.steampowered.com/news/posts/?appids=255710&enddate=1661781630
- CS04, dev diary Roads & Vehicles y Hubs & Transport, combinaciones y restricciones https://store.steampowered.com/news/posts/?appids=255710&enddate=1679324456&feed=steam_community_announcements ; https://store.steampowered.com/news/posts/?appgroupname=Cities%3A+Skylines&appids=255710&enddate=1686556842&feed=steam_community_announcements ; https://store.steampowered.com/news/posts/?appids=255710&enddate=1679478330&feed=steam_community_announcements
- CS05, peaje actualización gratuita https://www.paradoxinteractive.com/media/press-releases/press-release/cities-skylines-industries-expansion-now-available ; Race Day Free Update https://store.steampowered.com/oldnews/?appgroupname=Cities%3A+Skylines&appids=255710&enddate=1775026800&feed=steam_community_announcements
- CS06, fuente comunitaria, no documentación oficial: CSL Modding, Network Asset Creation, secciones Properties, Hidden Properties, Lanes, Lane Props, Segments, Flags, https://cslmodding.info/asset/network/ . Usada para significado de campos, no acreditar funcionamiento ARN ni requisitos DLC. No consultar manuales de mods como evidencia de comportamiento vanilla.

## 10. Capturas de editor y aclaraciones P15/P16 (2026-12-04)
Prevalece sobre los estados anteriores de §§6–8. Evidencia E = captura directa suministrada por usuario; identificación de donantes confirmada mediante unión exacta Position/LaneType/VehicleType con NetInfo_Lanes.tsv de addons.zip. No equivale a prueba de comportamiento. Seis capturas numeradas según orden de presentación, no incluidas en ZIP.

### 10.1 P15 — resuelta como mapeo manual de categorías
| Donante Basic | Capturas | LaneIndex | X | Width | Y | Direction | LaneType | VehicleType | Category selector 1 | Category selector 2 | SpeedLimit |
|---|---|---:|---:|---:|---:|---|---|---|---|---|---:|
| Small Pedestrian Street 01 with Bus Only Lanes | 1–2 | 4 | -1.5 | 3 | -0.3 | Backward | Vehicle | Car | Bus | Mixed | 0.45 |
| Twoway Bus Only Expressway | 3 | 0 | 2.3 | 3.85 | 0 | Forward | TransportVehicle | Car | Bus | None | 2 |
| Small 4 Lane Road with Bus Lanes | 4–5 | 4 | -4.2 | 2.8 | -0.3 | Backward | TransportVehicle | Car | Mixed | Mixed | 0.8 |
Para los tres lanes seleccionados: Stop Offset=0, Stop Type=None, Allow Connect marcado, Use Terrain Height/Center Platform/Elevated no marcados. Las dos etiquetas se ven truncadas como Vehicle Category P…; se usan nombres provisionales selector 1 y selector 2 por orden, no nombres de API. No inferir máscaras numéricas ni extrapolar a lane simétrico/elevación. Captura 2, segundo selector del primer donante, marcadas: Ambulance, Hearse, Police, Disaster, FireTruck, VacuumTruck; no marcadas: PostTruck, GarbageTruck, MaintenanceTruck, ParkTruck, SnowTruck, AmbulanceCopter. Lista visible parcial. Captura 5, primer selector del tercer donante, marcadas visibles: Bicycle, PassengerCar, CargoTruck, Bus, Trolleybus, Taxi, PassengerPlane, CargoPlane, PrivatePlane, PassengerCopter, PassengerBalloon, PassengerBlimp. Lista visible parcial; no implica circulación aérea, ciclista ni de taxi exclusiva en ese lane, porque LaneType, VehicleType, AI y contexto siguen aplicando. Mixed es resumen de selección, no máscara determinada. No equiparar None a desconocido ni interpretar selectores como permitido/prohibido sin evidencia. Configuración de prioridad vs reserva acreditada como patrón de donantes; algoritmo de giros/excepciones no acreditado. Taxi existe como categoría seleccionable, corrigiendo cualquier inferencia de ausencia basada solo en VehicleType; no se acredita donante taxi-only ni combinación Car,Bicycle.

### 10.2 P16 — parcial
Captura 6 de Medium Road Tram Basic muestra seleccionado LaneIndex 10, Vehicle/Tram, X+3.1, Width 3, Y -0.3, Forward, SpeedLimit 1, StopType None, Stop Offset 0, categorías Mixed/Mixed, Allow Connect marcado; Use Terrain Height, Center Platform y Elevated no marcados. Center Platform sí figura como casilla, no campo numérico. No se puede inferir su valor en los lanes de andén. Usuario indica que solo existe Stop Offset; la captura muestra la casilla desactivada en el lane de vía. CSL Modding (CS06, revisitado 04/12/2026, https://cslmodding.info/asset/network/#center-platform ) describe Center Platform para lanes peatonales de paradas centrales y Stop Offset como desplazamiento de parada, fuente comunitaria no prueba nativa.
| LaneIndex | Position | Width | LaneType | VehicleType | Direction | StopType | Stop Offset | Center Platform |
|---:|---:|---:|---|---|---|---|---|---|
| 2 | -0.8 | 1 | Pedestrian | None | Both | Tram | X (no observado) | X (no observado) |
| 3 | +0.8 | 1 | Pedestrian | None | Both | Tram | X (no observado) | X (no observado) |
| 10 | +3.1 | 3 | Vehicle | Tram | Forward | None | 0 E | false E |
Solo falta seleccionar los dos Pedestrian,None,±0.8 y leer Stop Offset y la casilla Center Platform; no ejecutar prueba. Alternativamente acordar diferir este dato específico, manteniendo donantes y valores desconocidos. No asignar 0/false por defecto a 2/3.

### 10.3 DLC y disposición
Usuario confirma tabla de dependencias DLC comunicada en v1.24; no convierte None del volcado en evidencia ni acredita dependencias de cada asset final. P15 resuelta y DLC de familia confirmado; P16 parcial. WF-05 permanece abierto avanzado exclusivamente por la aclaración focalizada del andén o diferimiento expreso; WF-08/19 siguen formalmente bloqueados. Sin nuevos tickets, sin pruebas ni ratificación N/S/W. Conservar diferencias física/funcional y reglas de CONTEXTO.

## 11. Resolución P16 y cierre focalizado (2026-12-04)
Prevalece sobre estados y dudas anteriores, en particular §§8 y 10.2–10.3. Fuente CS08 = confirmaciones textuales del usuario en conversación, no nuevas capturas ni ensayo de juego. Usuario confirma Center Platform seleccionado y Stop Offset 0 para ambos lanes peatonales centrales consultados de Medium Road Tram Basic.

| LaneIndex | Position | Width | LaneType | VehicleType | Direction | StopType | Stop Offset | Center Platform |
|---:|---:|---:|---|---|---|---|---:|---|
| 2 | -0.8 | 1 | Pedestrian | None | Both | Tram | 0 (CS08) | true (CS08) |
| 3 | +0.8 | 1 | Pedestrian | None | Both | Tram | 0 (CS08) | true (CS08) |
| 10 | +3.1 | 3 | Vehicle | Tram | Forward | None | 0 (CS07) | false (CS07) |

Usuario añade que todos los parámetros solicitados, excepto las paradas, se comparten en todos los niveles. Registrar como aclaración de configuración para los parámetros consultados (tipos, categorías, permisos y Allow Connect), no como afirmación de igualdad universal de datos entre prefabs ni como regla sobre dimensiones, offsets geométricos, props, flags, AI, speed o elevaciones inexistentes. Propuesta WF-19: base compartida y excepciones/registro por elevación para StopType, Stop Offset y Center Platform; permitir preservar valores originales y diferencias documentadas. No completar máscaras Mixed ni valores no observados. No inferir que las paradas centrales existen en todos los niveles ni que las tres propiedades garantizan el comportamiento.

P15 resuelta por CS07, P16 resuelta por CS08, DLC de familia confirmado por usuario. Criterio del ticket (mapeo manual y preguntas de editor) satisfecho. WF-05 cerrado como investigación focalizada; incertidumbres de comportamiento especializado permanecen X, no funcionalidad garantizada ni nueva fase de pruebas. WF-08 y WF-19 desbloqueados, sus decisiones siguen abiertas. N/S/W no ratificados, WF-02 cerrado; reglas y diferimientos vigentes intactos.
