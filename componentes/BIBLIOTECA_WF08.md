# Biblioteca conceptual de componentes, props y barreras — WF-08 v0.2
Fecha: 2026-12-04. Estado: decisión HITL cerrada en su alcance conceptual (P17–P20); dimensiones y candidatos específicos no ratificados, no catálogo de assets aprobado.
Autoridad: [CONTEXTO](../CONTEXTO.md); [WF-05 §11](../nativo/INVESTIGACION_WF05.md); [síntesis regional §22](../perfiles/COMPARATIVA/SINTESIS_REGIONAL.md). No modifica N/S/W, esquema maestro ni decisiones cerradas. Una categoría de esta biblioteca no es una tabla, ID, clase UI ni prefab obligatorio.

## 1. Distinciones de dominio
- Componente físico: franja transversal disjunta que aporta ancho una sola vez a W; subdividir si hace falta, sin sumar padre y subfranjas. Superficie, altura, ancho útil y uso pueden diferir. Lane: elemento del editor, asociado a una franja o superpuesto (0..N, incluyendo auxiliares None); no volver a sumar ancho. La relación puede cruzar varias franjas si se acredita el caso, no inventar un lane por prop.
- Marca: representación gráfica continua o localizada; no otorga permisos ni dirección AI. Una zona pintada (mediana, TWLTL, gore) sí puede ser franja física; su pintura no agrega otro ancho. Bordillo integrado visualmente, sin franja extra; separador físico sí tiene huella.
- Prop/árbol: objeto instanciado, distinto de su colocación. Incluye señal, luminaria, poste, mobiliario, decal, bolardo. Modelo visual no es ancho útil ni evidencia de colisión. Un prop puede ocupar parte de una franja; reservar espacio y no sumarlo otra vez.
- Barrera integrada: elemento de separación asociado a carretera (segmento/nodo, prop cuando proceda), con huella y resguardo identificables. No equivale a network auxiliar ni a simulación de contención.
- Network auxiliar: red lineal independiente (barrera, valla, muro según alcance), no carril de carretera ni decoración que deba sumar al W de la red anfitriona. Si está junto a una carretera, registrar relación y posible solape físico; no inferir conexión o colisión. P17 aprobada: W<8 permitido y un solo nivel; reglas geométricas propias, sin aplicar automáticamente HW/PW de carretera.
- Tratamiento localizado: estación/parada, refugio, terminal de barrera, acceso, estrechamiento, cruce; no extender automáticamente a toda sección uniforme. Piers y Doubledecker WF-38; portales y transiciones WF-39. No definirlos por anticipado.
- Variante visual/regional: distinto de geometría y de configuración nativa. Equivalencias D/E/G/F/V de síntesis §5; catálogo común con variantes cuando haya diferencia material, según P18; selección concreta en WF-10. N/S/W se decide en WF-12.

## 2. Biblioteca transversal propuesta
| Grupo | Componentes/variantes candidatas | Zona/elevación elegible (no selección de asset) | Regla dimensional/funcional |
|---|---|---|---|
| Circulación general | carril motor, auxiliar giro/entrada/salida, sobrepaso 2+1, compartido/yield | C; por nivel y familia | ancho nominal P13, velocidad y permiso por lane; no representar TWLTL como lane; conectividad especial X |
| Reserva transporte | bus, taxi, BRT, tranvía, trolleybus, combinaciones justificadas | C; paradas laterales/centrales localizadas; no extrapolar elevación | ancho de reserva vs lanes, entre-ejes/cotas separadas; patrón WF-05, DLC por familia; no garantizar exclusividad |
| Bicicleta | lane pintado, pista protegida uni/bidir, compartida solo con evidencia; tradicional IT, genérica JP | C/PW; mediana solo rectas; paradas según evidencia | ancho útil, banda y huella; suma única; no inferir Mixed, carriles bidir ni contraflujo de marcas |
| Parking | paralelo unilateral/bilateral | íntegramente C; según familia/nivel | lane y franja corresponden; resguardo apertura puerta según interfaz; batería/manual fuera núcleo |
| Peatón | acera total, paso útil, franja borde/fachada, senda, andén/espera y refugio | PW habitual; C para islas/medianas/andenes; según elevación | lane peatón = paso útil; obstáculos fuera del paso continuo; físico vs útil |
| Espacio lateral | césped, arbolado, mobiliario, servicios, franja libre, berma/grava, drenaje superficial candidato | PW habitual; C en medianas | grass y mobiliario distintos; PW simétrico límites, contenido asimétrico; autopista Ground/Slope PW1.5 por lado |
| Arcenes/bandas | interior/exterior, pavimentado/no sellado, emergencia, marginal incluida | C, niveles según familia | distinguir arcén total y subfranjas; no duplicar línea ni holgura incluida |
| Medianeras | pintada/cebrada, TWLTL visual, elevada, verde, arbolada, rígida/guardarraíl | C; rectas para bici central | neta excluye arcenes; ancho agregado de fuente conservado; TWLTL no cuenta como circulación |
| Separación ciclista/peatonal | marcas simples/dobles, buffer, bordillo, isla, bolardos, separador continuo | C/PW según interfaz | huella física dentro de buffer si cabe; marca lineal no suma; ampliar si no cabe |
| Estructura/borde | parapeto, borde de tablero, muro lateral | Elevated/Bridge/Tunnel/Slope según diseño | no imponer PW1.5 salvo Ground/Slope; detalle WF-09/38/39 |

W carreteras 8–64, HW=W/2, PW único simétrico, C=2(HW−PW). Todos los anchos nominales P13 a décima truncada, no coordenadas, alturas, sumas, fuentes ni donantes. W zonable módulos de 8 salvo gravel 10/12 observado; no trasladar esa excepción. Reservas de ancho útil/huella verifican cabida geométrica, no accesibilidad, contención ni validación de juego. No forzar un ancho de carril para rellenar.

## 3. Props, marcas y colocaciones propuestas
| Familia | Candidatos | Colocación y comportamiento |
|---|---|---|
| Control | semáforo normal/mirror, peatonal, stop, prohibición giro | lane anfitrión/flags de nodo, orientación y estado; no deducir reglas AI de objeto |
| Señales | velocidad, nombre calle, motorway, dirección, advertencia, parking, señales bici/bus | aplicación directa lane props; resto opcional, pórticos suspendidos opcionales; variante regional sin red duplicada por defecto; si difieren props fijos requeridos sin mods, evaluar assets distintos en WF-10 |
| Decals | flechas (7 combinaciones vanilla), BUS/BUS ONLY, bici, tranvía, SLOW, letras/escudos, símbolos | punto o repetición; flags de movimiento/nodo, dirección y lado; permiso independiente |
| Marcas continuas | línea borde/eje/separación, continua/discontinua/doble, paso peatonal y cebrado, stop line | permanentes por textura/tiling; tratamientos puntuales decal si viable; IMT opcional, no requisito; WF-03 resuelve visual y límites nodo/segmento |
| Alumbrado | calle simple/doble/avenida, autopista, túnel, industrial, peatonal | X/Y/Z, ángulo, repetición y probabilidad; altura y alcance físico documentados si disponibles |
| Mobiliario | árboles, alcorque, bancos, papeleras, bolardos, delineadores, tapas, vegetación | franja prevista; no bloquear paso útil; Random Street Prop no garantiza composición, dimensión ni resultado |
| Transporte | señal parada, marquesina, poste tranvía/trole, catenaria si donante, plataforma | parada localizada y flags; no trasladar StopType/Offset/Center Platform a todos los niveles; distinguir poste de andén |
| Especial | barrera/garita peaje, cruce ferroviario, instalaciones zona peatonal/aeropuerto | familia separada, AI/flags/DLC por dependencia; no atribuir comportamiento al prop |
| Complemento regional | postes, señales, decals, guardarraíles y mobiliario regional | ARN propio o vanilla; terceros no obligatorios; variantes opcionales si precisan mods, solo árboles intercambiables dinámicamente de forma nativa; otros props requieren mods según usuario |

Ficha conceptual de pieza: función, tipo de representación, origen ARN/vanilla, nombre exacto donante, región, dimensiones físicas ancho/alto/longitud y huella (desconocido si no hay datos), referencia y DLC. Ficha conceptual de colocación: lane anfitrión o segmento/nodo/red independiente, marco de referencia, X/Y/Z, orientación, SegmentOffset, RepeatDistance, MinLength, CornerAngle, Probability, ColorMode, flags de lane/inicio/fin requeridos/prohibidos; distinguir valores crudos y transformaciones calculadas. No convertir PositionX local en X absoluto sin marco confirmado; no interpretar SegmentOffset como metros. Un registro RepeatDistance=0 no autoriza interpretar aparición única en toda red. No inventar valores de prop bounding boxes, mallas ni API. Mantener parámetros por elevación según evidencia; la aclaración WF-05 solo afecta parámetros consultados, no props/flags.

## 4. Contraste directo addons.zip
Leídos Master_v2, Lanes, LaneProps y Segments, además de cabeceras Master/List/Nodes. 31,508 registros LaneProps, 597 nombres de prefab, 134 PropName no vacíos distintos y 5 TreeName no vacíos distintos (todo el volcado, no exclusivamente carreteras; filas no equivalen a modelos). Filtro explícito AIType RoadAI/RoadBridgeAI/RoadTunnelAI/PedestrianZoneRoadAI/PedestrianZoneBridgeAI: 29,773 registros, 458 nombres de prefab con props, 92 PropName no vacíos y 2 TreeName no vacíos (Tree2, Tree2variant). No es universo completo de redes viales (p. ej. RaceRoadAI y AlleyAI fuera del filtro); no es catálogo de disponibilidad/DLC. Reproducir mediante conteo de filas y valores distintos, excluyendo cadena vacía; no se copia el volcado.

| Donante exacto, LaneIndex | Prop | Evidencia de colocación (cruda) |
|---|---|---|
| Basic Road, 4 | Road Arrow F | X0 Y0 Z−4, Angle180, SegmentOffset0.8, Repeat0, MinLength8, Required Forward, Forbidden LeftRight |
| Basic Road, 0/1 | Traffic Light 01 | X+1.5/−1.5, Angle90/270, Offset+1/−1, CornerAngle0.5, ColorMode EndState/StartState; TrafficLights requerido y LevelCrossing prohibido en extremo correspondiente; lane Forbidden JoinedJunctionInverted |
| Small 4 Lane Road with Bus Lanes, 4 | Bus Lane | X0 Y0 Z4, Angle180, Offset−0.9, Repeat0, MinLength8, StartFlagsForbidden Middle |
| Twoway Bus Only Expressway, 0 | Bus Only Lane | mismo conjunto numérico anterior; nombre diferente, permiso según WF-05 |
| Medium Road Tram, 8 | Tram Pole Center | X0 Y−0.6 Z0, Angle0; dos registros observados Offset−1 y 0, CornerAngle1 y 0, Repeat0 |
| Highway, 5 | New Street Light Highway | X/Y/Z0, Angle0, Offset0, Repeat40, Probability100 |
| Highway, 4 | Motorway Overroad Signs | X/Y0, Z−5/+5, Angle0/180, Offset+1/−1, MinLength10, flags Inverted alternos y Junction/OneWayOutTrafficLights en extremo correspondiente |
| Small Pedestrian Street 01 with Bus Only Lanes, 0 | Pedestrian Street Bollard Static | X±7.5, Y/Z0, Angle0, Offset0.95, EndFlagsForbidden LevelCrossing |

Donantes exactos no son aprobaciones de uso en ARN ni de dependencia por asset. No extrapolar marcos, máscaras o funciones. `DLCRequired=None` no acredita base game. P15/P16 y DLC de familia cerrados WF-05, no volver a consultar.

### 4.1 Barreras: evidencia independiente de LaneProps
| Prefab | AIType | W bruto | PW bruto | LaneCount | MeshName segmento 0 |
|---|---|---:|---:|---:|---|
| Highway | RoadAI | 22 | 2 | 6 | HighwayBaseSegment |
| Highway Barrier | RoadAI | 22 | 2 | 6 | HighwayBarrierSegment |
| Highway Barrier Connection | RoadAI | 22 | 2 | 7 | HighwayBarrierSegment |
| Race Barriers Concrete | DecorationWallAI | 1 | 1 | 0 | RaceBarriers_Concrete |
| Race Barriers Metal | DecorationWallAI | 0.8 | 1 | 0 | RaceBarriers_Metal |
| Suburban Fence | DecorationWallAI | 0.3 | 1 | 0 | Suburban_Fence |

Highway y Highway Barrier lanes Vehicle/Car 0–2 X−4/0/+4, Width4 y speed2 idénticos; None auxiliares laterales X±10 Width2 pasan a ±9.5 Width1, lane None central W22 permanece. Los 49 registros LaneProps de cada prefab no prueban misma colocación ni la geometría física de la barrera. Malla distinta y auxiliares modificados; no inferir huella 1 ni contención. DecorationWallAI ejemplos tienen m_canCollide True crudo, no prueba de colisión efectiva/contención. PW bruto excede HW para auxiliares: no aplicar validador de carretera a estas redes (P17 aprobada); no corregir donantes.

## 5. Barreras y separadores: catálogo de candidatos
| Tipo | Uso integrado candidato | Independiente candidato | Variables |
|---|---|---|---|
| Rígida hormigón (perfil simple/doble, parapeto) | borde/mediana/tablero | sí | base, corona, altura, cara, offset, transición |
| Semirrígida metálica (guardarraíl una/dos caras) | borde/mediana | sí | ancho físico, poste, altura, espaciado, terminal |
| Flexible cables | mediana/borde si hay reserva | sí, opcional según evidencia | anclaje, poste, ancho de trabajo, deflexión |
| Separador bajo/alto continuo, bolardo puntual | ciclo, refugio, borde | según uso; prop o network no equivalentes | huella, altura, longitud/repetición, resguardo |
| Valla peatonal/industrial, pantalla acústica, muro | borde/mediana según caso | auxiliar independiente admitida por P17 | espesor/altura, poste/juntas, uso; no atribuir contención ni reducción de ruido |
| Terminal/transición/apertura | tratamiento localizado | pieza o red según evidencia | continuidad longitudinal y geometría, no inferir lógica automática |

Separar huella física, altura, longitud modular, offset a cara/pie/poste, holgura, ancho de trabajo/deflexión (pueden incluirse mutuamente según definición), nivel de contención real, evidencia y región. Ancho de trabajo de EN1317 W1–8 no W de network. No calcular contención por anchura de malla ni por m_canCollide. Si la reserva ocupa arcén o mediana existente, registrar inclusión; si una huella física invade paso/lane útil, rediseñar o marcar conflicto explícito; regla aprobada P19. Si una barrera toca límite C/PW, repartir ocupación a cada lado sin contabilizarla dos veces. No crear un lane funcional de barrera; auxiliares None solo cuando donante/configuración lo justifique.

## 6. Referencias dimensionales regionales (ejemplos trazables, no ratificación)
| Región | Ejemplos de dimensiones/componentes | Referencia previa y cautela |
|---|---|---|
| US | SSCB base 24in=0.6096→0.6 nominal, corona 8in=0.2032→0.2 nominal, altura 42in=1.0668 (vertical sin truncar); MGS altura 31±1in=0.7874±0.0254; offset 1ft=0.3048→0.3 | [US §8.6](../perfiles/US/INVESTIGACION_US.md), US35/36/41; valores contextuales y método P13, no certificación ni generalizar offset |
| ES | ciclo 1.40+0.30+0.15=1.85 fuente, 1.8 P13 o 1.9 A; separador bajo 0.10, bordillo 0.15→0.1 nominal si franja, puntual alto 0.30, continuo alto 0.40; parking resguardo 0.9/0.7 excepcional | [ES §11](../perfiles/ES/INVESTIGACION_ES.md), ES04 tablas 4/5/8/9; no interpretar dimensión de tabla8 como altura sin fuente específica; W1–8 distinto ancho red |
| DE | refugio profundidad 2 peatón/2.5–3 bici/silla; espera parada ≥2.5, isla marquesina ≥3; buffer parking W2 0.75; protección Berlín1.0 | [DE §12](../perfiles/DE/INVESTIGACION_DE.md); condiciones locales, no sumar buffer ya incluido, distinguir longitud y profundidad |
| IT | pista propia separador ≥0.50; 2.50 agregado original pista doble, 2×1.25 → 2×1.2 o 2×1.3 A; gálibo accesibilidad 2.10, desnivel óptimo 0.025 vs máximo0.15 | [IT §§11–13](../perfiles/IT/INVESTIGACION_IT.md); alturas sin P13, pista convencional admitida, nuevas corsie diferidas |
| AU | offset rural rápido/freeway urbana ≥3.0 NDD, urbana otras 1.0 (condiciones y excepciones §13.6); mediana hormigón 0.8 restringida o 1.6 sin arcenes; flexible 2.2–6.2 envolvente | [AU §13.6](../perfiles/AU/INVESTIGACION_AU.md), AU12/22; no ancho físico universal ni PW, trabajo depende sistema |
| JP | arbolado estándar1.5; center strip fuente 4.5=0.75+3+0.75→4.4; 2.25=0.5+1.25+0.5→2.2; reducciones según clase/condición | [JP §§9–11](../perfiles/JP/INVESTIGACION_JP.md); no prescribir por elevación de juego; genéricos admitidos, réplicas exactas diferidas |
| PE | buffer ciclo 0.6 a ≤50, 0.8 >50–<100, 1.0 ≥100; segregación física ≥0.15 o ≥0.50 continua según velocidad; 2×0.10 marcas incluidas; parking contiguo ≥0.8 | [PE §10](../perfiles/PE/INVESTIGACION_PE.md), PE08/09; preservar original y advertir si P13 reduce mínimo; PE BRT genérico, desvío posterior excluido |

Otros anchos de aceras/carriles/parking/medianas/rampas se toman de los perfiles por clase/contexto, no se duplican tablas completas ni se seleccionan N/S/W en esta etapa. Dimensiones desconocidas de bancos, luminarias, señal, bolardos, parapetos regionales, longitudes modulares y anclajes quedan pendientes a selección de pieza/donante. No inventar una biblioteca exhaustiva de modelos ni medidas.

## 7. Aplicación por familia (candidatos, no taxonomía final)
| Familia conceptual | Kit base | Extensiones condicionadas |
|---|---|---|
| Residencial/local/colectora | acera útil, borde, calzada, señal/semáforo, marcas, alumbrado | parking C, bici C/PW, césped/arbolado/mobiliario, refugios |
| Arterial/avenida/bulevar | anterior + mediana, carriles auxiliares y control | bus/taxi, tranvía/BRT, bici protegida, andenes localizados, barrera según contexto |
| Industrial/servicio/rural | calzada, arcén o franja lateral, señalización, alumbrado según contexto | mobiliario industrial, guardarraíl, vía servicio independiente, drenaje candidato |
| Highway/expressway/motorway/ramp | calzada, arcenes C, PW técnico Ground/Slope, marcas, señales | barrera integrada borde/mediana, independiente, delineadores, pórticos opcionales, gore; no certificar |
| Shared/pedestrian/alley | franja útil, superficie, señal y bolardo | acceso restringido según donante, mobiliario; no crear lane funcional sin evidencia |
| Transporte especializado | reserva física, lanes, marcas/prop de modo, plataforma | postes/catenaria, señales, marquesinas, parada central/lateral, DLC |
| Peaje/zonas peatonales/aeropuerto | kit especializado según donante | AI/flags y dependencia, no trasladar al resto |
| Elevated/Bridge/Slope/Tunnel | kit según elevación | parapeto, luminaria túnel, muro, portal/pier solo en WF-09/38/39 |

## 8. Resolución HITL — P17–P20 (v1.28)
- P17: sí, el usuario aclara que este tipo de network tiene un solo nivel. Barreras, guardarraíles, vallas, pantallas acústicas y muros independientes según utilidad, con W inferior a 8 m permitido y envolvente propia; no imponer módulos, límites ni PW de carretera. No significa un nuevo límite numérico para auxiliares, ni acredita colisión. No generar cinco elevaciones ni identificar automáticamente el nivel con un enum Ground: representación concreta pendiente WF-19. Barreras integradas siguen reglas de la carretera anfitriona.
- P18: el usuario precisa «Cs1 solo puede cambiar dinamicamente los arboles, el resto de props se hace con mods». Se interpreta como aceptación del kit común con esta corrección, no como permiso para mods obligatorios. Reutilización en diseño no equivale a sustitución en juego; árboles admiten cambio dinámico nativo, los demás props requieren mods para cambiarse dinámicamente. Mantener props predeterminados ARN/vanilla y dependencias explícitas; si una variante regional exige otros props fijos sin mods, considerar asset distinto aun con geometría igual. No generar duplicados por defecto; selección WF-10, contrato WF-19. No se ha verificado esta capacidad independientemente ni se prescribe un mod.
- P19: sí. Reservar huella física dentro del anfitrión y conservar ancho útil libre; registrar conflicto si invade carril/paso útil; distinguir superposición gráfica intencionada de ocupación. No duplicar huella ni resguardo ya incluido. No inferir contención, colisión o accesibilidad real.
- P20: sí. Kit genérico amplio inicial, dimensiones verificadas o pendientes; particularizar terminales, transiciones y detalles al seleccionar subtipo. No sustituir WF-38/39, ni ratificar N/S/W, dimensiones regionales o modelos. No inventar faltantes.

WF-08 cerrado en su alcance de decisión conceptual. WF-19 disponible sin ratificar; WF-10 conserva sus demás bloqueos. Sin pruebas, CRP, app, Excel, capturas, fuentes originales ni nuevo trabajo de investigación. La evidencia de §§4–6 se conserva tal como se documentó en v1.27.

## Insumo WF-38 v1.55 (candidatos no ratificados)
[Investigación §§3–4](../nativo/INVESTIGACION_WF38.md): central, lateral/desplazado, pareado/multicolumna, pórtico, pila maciza, cabezal/estribo y torres especiales según evidencia. Soporte asociado a nivel/nodo/estructura, no lane ni suma a W/C; no asignar dimensión desde bounds de tablero. No reabrir WF-08.

## Insumo WF-38 v1.56
[Cotejo](../nativo/COTEJO_PIERS_WF38.md): biblioteca candidata por BuildingInfo/rol/nivel; 41 referencias estructurales incluyen Empty Pillar y teleférico, no todas viales. Bounds no describen huella de columna. No reabrir WF-08 ni ratificar formas.

## Adenda v1.57 — insumos de investigación
[WF-39 §§4–5](../nativo/INVESTIGACION_WF39.md): portal, muros/alas, trinchera y props por nivel y función. Auxiliares independientes de un nivel no crean conexión S/T ni corte automáticamente. Por aclaración del usuario, incluir un pilar Doubledecker básico opcional; dos redes superpuestas requieren mods, sin modificar el núcleo vanilla. Tipología y dimensiones pendientes, no modelos.
