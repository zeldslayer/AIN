# Matriz del catálogo y Vanilla Edition — propuesta WF-10 (v1.66)
Estado: HITL P95–P102 pendientes. Base v1.65. No catálogo definitivo, CRP, IDs permanentes ni Excel. Los grupos son candidatos y la prioridad es propuesta, no orden de fabricación obligatorio.

## 1. Autoridad y alcance
CONTEXTO (adendas WF-06/07/09/12), WF-04/05/08/17/19/23/38/39/40, síntesis regional §§2–7,22 y adenda v1.65. No reabrir normas originales: usar refinamientos prevalentes. Catálogo histórico de 112 filas no incluido en el ZIP (README); no conciliación fila a fila posible. Sustituir sus reglas obsoletas, no afirmar que se inspeccionó ni descartar evidencia que aparezca después. Un diseño es distinto de variante, nivel, donor, revisión, publicación y pertenencia. Vanilla Edition única, cuatro divisiones descriptivas; piezas estructurales BuildingInfo no se fuerzan a PropInfo. Familia funcional y categoría UI separadas. Las redes de transporte exclusivas no son automáticamente auxiliares de un nivel: depende del tipo funcional; categoría provisional en tabla no sustituye naturaleza de red.

## 2. Cotejo directo de fuente nativa
addons.zip separado, Master_v2: 761 registros, 362 nombres distintos referenciados por E/B/S/T, todos resueltos en el maestro, 399 registros no referenciados como destino. De ellos RoadAI 175 (122 zoning True, 53 False), PedestrianZoneRoadAI 25 (24 True,1 False), RaceRoadAI 11 (3 True,8 False), PedestrianWayAI 24, DecorationWallAI 18, PedestrianPathAI 13, otros 133. No son conteos de assets independientes ni universo exhaustivo de donantes; algunos son conexiones y piezas especiales. Todos los nombres de prefab indicados en la matriz se cotejaron por igualdad exacta en Master_v2; función/compatibilidad se apoya en WF-05 y no se deduce solo del nombre. LaneProps/BuildingInfo/AI bruto cotejos anteriores, no reextraídos. m_dlcRequired=None no prueba juego base. SHA256 addons.zip: 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7.

## 3. Matriz de familias, variantes y donantes candidatos
A = prioridad base propuesta; B = extensión condicionada; C = concepto no acreditado funcionalmente. No equivale a estado de producción ni implica crear todos los cruces. "7 perfiles" significa evaluar, no elegibilidad acreditada. Donante de geometría/función ilustrativo, no asignación final; vacío significa pendiente o no aplica según clase de pieza.

| División | Familia | Distribución | Variantes/condiciones | Donantes candidatos (nombres exactos) | Contextos a evaluar | Prioridad |
|---|---|---|---|---|---|---|
| Roads | Residential / Local | 0+1, 0+2, 1+1, 1+2 | N/S/W selectivo; W8 condicionado, W16/24; parking 0/1/2, bici y laterales | Basic Road; Oneway Road; Asymmetrical Three Lane Road | US/ES/DE/IT/AU/JP/PE | A |
| Roads | Collector | 1+1, 1+2, 2+2, 0+2/3 | N/S/W selectivo; mediana, parking, bici, bus | Medium Road; Asymmetrical Three Lane Road; Small 4 Lane Road with Bus Lanes | 7 perfiles | A |
| Roads | Arterial | 2+2, 2+3, 3+3, 4+4; unidireccional | N/S/W contextual; mediana, bici, reserva transporte, TWLTL visual | Medium Road; Large Road; Medium Asymmetric Road; Large Asymmetric Road | 7 perfiles | A |
| Roads | Avenue / Boulevard | 1+1 a 4+4 justificados | Mediana física o laterales arbolados; no sinónimo de arterial | Avenue Large With Grass; Large Road | 7 perfiles | A |
| Roads | Industrial / Service zonable | 0+1, 1+1, 2+2 | S preferido; pesado, parking/arcén C según función | Industry Road Small 01; Industry Road Medium 01; Industry Road Large 01 | 7 perfiles | A |
| Roads | Rural zonable | 1+1, acceso condicionado | Módulo Ground; arcén C, sin bordillo cuando aplica | Basic Road; Gravel Road | 7 perfiles | A |
| Roads | Gravel | 1+1; excepción >2 justificada | W físico10/efectivo12 confirmado, no extrapolar | Gravel Road | Contextual | A |
| Roads | Shared Street / Alley | Acceso restringido, 0+1 candidato | W8/16; bidir compartido no acreditado | Cobblestone Alley | Contextual | B |
| Roads | Pedestrian zone | 16/32 de referencia | AI y políticas de área; variantes con bus/tram/trolleybus separadas por función | Small Pedestrian Street 01; Large Pedestrian Street 01; Small Pedestrian Street 01 with Bus Only Lanes | Contextual | B |
| Roads | Rural interurbana no zonable | 1+1, 2+1, 2+2 | S por clase; acceso restringido, arcenes, 2+1 fijo | Two Lane Highway Twoway; Asymmetric Highway | 7 perfiles | A |
| Roads | Highway no dividida | 1+1, 2+1, 2+2 | Separación pintada, sin alternancia automática | Two Lane Highway Twoway; Asymmetric Highway; Four Lane Two Way Highway | 7 perfiles | A |
| Roads | Motorway dividida | 2+2, 3+3, 4+4; asim. 1+2/2+3/3+4 | Barrera/mediana, versión sin barrera cuando útil; 5–6 especiales | Four Lane Two Way Highway Barrier; Asymmetric Highway Barrier | 7 perfiles | A |
| Roads | Calzada independiente | 0+2,0+3,0+4; 0+1/5/6 especial | Arcenes propios, mediana externa, W libre | Two Lane Highway; Highway; Four Lane Highway | 7 perfiles | A |
| Roads | Ramp / Connector | 0+1,0+2,0+3 condicionado, 1+1 especial | S por número/clase, sin inferir nariz ni conexión | HighwayRamp; Two Lane Highway; Asymmetric Highway Connection | US/ES/DE/IT/AU/JP; PE pendiente específico | A |
| Roads | Collector-distributor / Service independiente | 0+1,0+2,1+1,0+3 condicionado | No integrar redes laterales inoperantes; función diferenciada | HighwayRamp; Two Lane Highway | Contextual | B |
| Roads | Industrial highway | 1–4 por sentido según contexto | Uniformidad y logística; S preferido | Industry Highway 01 | Contextual | B |
| Roads | Managed lanes / ALR | Reserva estática; auxiliares | No control dinámico ni prioridad no acreditada | Highway with Bus Only Lane | US/AU y otros con evidencia | B |
| Roads | Bus integrado | Compartido, reservado central/lateral | Ancho ordinario igual, categoría selectores WF-05 | Small 4 Lane Road with Bus Lanes; Medium Road Bus; Large Road Bus | Contextual | A |
| Roads | Bus expressway / ramp | 0+1,1+1, multicarril condicionado | Bus-only por evidencia; no transferir a taxi | Twoway Bus Only Expressway; Bus Only Expressway Ramp; Highway with Bus Only Lane | Contextual | A |
| Roads | BRT | Inter-estación, estación con/sin sobrepaso | Estación localizada; COSAC genérico no exacto, paradas Ground | Twoway Bus Only Expressway; Bus Station Stop; Bus Station Way | PE y otros contextual | B |
| Roads | Taxi | Reserva visual candidata | Exclusividad no acreditada; no prometer funcionamiento |  | Contextual | C |
| Roads | Tram integrado | Compartido/dedicado central/lateral | Ancho ordinario o exclusión, catenaria y parada Ground | Basic Road Tram; Small 4 Lane Road with Shared Tram; Medium Road Tram | Contextual | A |
| Roads | Trolleybus integrado | Compartido/reservado según evidencia | Ancho ordinario o exclusión; catenaria | Basic Road Trolleybus; Medium Road Trolleybus; Oneway Road Trolleybus | Contextual | B |
| Roads | Monorail integrado | Conjunto X=0 | Ground, E/B condicionados, sin S/T; no doble conteo overlay | Medium Road Monorail; Small Road Monorail | Contextual | B |
| Roads | Bicicleta integrada | C/PW, unidir/bidir según evidencia | Mediana recta; separadores, IT pista convencional, no desvío posterior funcional PE | Basic Road Bicycle; Medium Road Bicycle; Medium Tram Road with Bikes | Contextual | A |
| Roads | Peaje | Unidir/bidir, sección especial | Sistema/edificio aparte; no simular cobro solo con lane | Oneway Toll Road Medium 01; Twoway Toll Road Medium 01 | Contextual | B |
| Roads | Aeropuerto vial | Accesos/terminal/carga | Familia especial, no extrapolar pistas/taxiway a calle | Airport Terminal Road; Medium Cargo Airport Road 01; Large Cargo Airport Road | Contextual | B |
| Roads | Eventos / circuito | Event Road, Race Road, pit lane | AI propio; candidato de utilidad no requisito de núcleo | Event Road; Race Road; Pit Lane 1 Lane | Contextual | B |
| Auxiliary Networks | Ciclovía y camino peatonal independiente | Unidir/bidir; ancho propio | Sin N/S/W motor; un nivel si auxiliar independiente | Pedestrian Pavement Bicycle; Pedestrian Pavement | Contextual | A |
| Auxiliary Networks | Tranvía exclusivo | Unidir/bidir | Dimensiones propias; tratar red de transporte funcional según niveles acreditados, no asumir auxiliar decorativa | Tram Track; Oneway Tram Track | Contextual | B |
| Auxiliary Networks | Barreras y guardarraíles independientes | Hormigón, metal | Un nivel, huella/resguardo no inferidos, W<8 permitido | Race Barriers Concrete; Race Barriers Metal | Contextual | A |
| Auxiliary Networks | Vallas/pantallas/muros | Valla, pantalla acústica, muro | Un nivel; no excavación funcional implícita | Park Fence 01; Quay | Contextual | B |
| Props | Pilares, portales y estructuras auxiliares | Central, pareado, pórtico, cabezal, estribo, Doubledecker | Tipo BuildingInfo cuando aplica, no clasificar automáticamente como PropInfo ni publicar cada pieza |  | Contextual | B |
| Props | Señales, semáforos, alumbrado | Kit común + regional necesario | Props fijos requieren variante si no reemplazables en vanilla; árboles dinámicos |  | 7 perfiles | A |
| Props | Mobiliario, bolardos, vegetación | Kit común y regional | Huella y paso libre, props predeterminados |  | Contextual | A |
| Decals | Marcas puntuales | Flechas, letras, símbolos | Longitudinales permanentes integradas cuando corresponde; no ancho extra |  | 7 perfiles | A |

## 4. Ejemplos de selección y no equivalencia
Geometría Ground en m, propuesta no final. PW=(W−C)/2. En todos los derivados C y X se conservan, PW local y pavement E/B/S, trinchera S obligatoria, stops G solo. No exigir 5 niveles. Conservar W8–64, excepción gravel10/12, uniformidad vehicular y truncamiento de nominales. No ajustar carril para rellenar módulo. Los ejemplos son semillas, no fichas completas; acera útil, huellas, materiales, función, velocidad, economía y donante final pendientes.

| Semilla | Desglose C | W | PW | Disposición |
|---|---|---:|---:|---|
| R16-US/PE | 2×3+2×2.4 parking | 16 | 2.6 | E y D iguales; G/F/V pendientes; PE local genérica no principal GH.020 |
| R16-EU | 2×3+2×2 parking | 16 | 3 | Adaptación genérica ES/DE/IT, no IT F estricta/Berlín; no atribuir EU sin acreditar cada perfil |
| R16-local | 2×3 | 16 | 5 | Plantilla dimensional; no asignar siete regiones automáticamente |
| W8 sentido único | 1×3+2 parking unilateral | 8 | 1.5 | Cabida aritmética; acera útil y compatibilidad pendientes |
| W16 2+2 N | 4×3 | 16 | 2 | US candidato Collector; cabida lateral pendiente |
| W24 2+2 S | 4×3.3 | 24 | 5.4 | Misma función, distinto módulo; US candidato |
| W10 gravel | 2×3 | 10 | 2 | Solo caso efectivo12 confirmado, adaptación no copia |
| US freeway | 4×3.6+2×3+2×1.2+1.2 | 27 | 1.5 | No fusionar con ES/IT/AU W27 |
| ES autovía | 4×3.5+2×2.5+2×1.5+2 | 27 | 1.5 | G distinta de US |
| DE RQ31 | 4×3.7+2×(3+0.7)+2×0.7+4 | 30.6 | 1.5 | Adaptación truncada, no norma exacta |
| IT A urbana | 4×3.7+2×3+2×0.7+1.8 | 27 | 1.5 | G distinta |
| AU rural AADT alto | 4×3.5+2×3+2×1+2 | 27 | 1.5 | G distinta; mediana adaptada |
| JP urbana | 4×3.2+2×1.2+2×0.5+1.2 | 20.4 | 1.5 | Genérica no NEXCO/Shuto |
| PE primera | 4×3.6+2×3+2×1.5+6 | 32.4 | 1.5 | No sustituir separador de segunda |
| AU nacional rampa | 2+4+1 | 10 | 1.5 | X carril +0.5, orden izq→der |
| AU WA rampa | 3+4+0 | 10 | 1.5 | X carril +1.5, no misma G |
| ES rampa 1 | 0.5+4+1.5 | 9 | 1.5 | No confundir IT rampa 1+4+1 |

Fuentes: síntesis §§4–5, WF-06 §3, WF-07 §4, WF-12 §6. DE RQ36/RQ31.5 y RQ15.5 histórico de ancho mixto: conservar original; excluir copia exacta; adaptación uniforme solo justificada y separada. US W66.8 4+4 no admisible; considerar calzadas independientes o diseño nuevo documentado. PE rampa específica pendiente; IT corsie nuevas y JP réplicas exactas diferidas. No contar propuestas como diseños terminados.

## 5. D/E/G/F/V y donantes
D dimensiones con significado; E envolvente por nivel y zoning efectivo; G componentes ordenados, X/Y, anchos útiles, separación, restricciones; F lanes, asociación, sentido, permisos, AI, speed, stops, niveles, DLC; V materiales, marcas, props, mallas, flags y lado de circulación. Comparar también valores de ficha técnica/economía y requisitos reales. Resultado por eje: igual/diferente/no acreditado/no aplica. No inferir equivalencia de datos desconocidos. G igual permite referencia de geometría, no identidad AS; G/F/V y parámetros finales equivalentes permiten un asset y varias membresías. Espejo solo si transformación explícita y comportamiento/visual acreditados; no espejo automático LHT. Si F/V difieren materialmente, assets separados según utilidad; diferencia cosmética no obliga a crear variante. Árboles dinámicos según P18, otros props mods opcionales; señales mph/kmh y velocidad pueden distinguir. No ID real aún. Donante principal por función/AI, por nivel referencia propia, componentes/props y economía WF-18 por magnitud/nivel; registrar origen exacto, diferencias y evidencia. Donante de geometría no tiene autoridad sobre dimensiones AIN. No declarar comportamiento probado, ni DLC por None.

## 6. Colecciones propuestas (membresías N:M)
- AIN Vanilla Edition — índice general de contenido elegible. No paquete obligatorio de suscripción masiva ni segunda edición.
- AIN US / ES / DE / IT / AU / JP / PE — colecciones regionales; EU índice agregado si útil, no octavo perfil. Solo relaciones acreditadas, regiones explícitas + en ficha/código según WF-04.
- AIN Urban Streets; AIN Rural & Industrial Roads; AIN Highways & Interchanges; AIN Public Transport; AIN Walking & Cycling; AIN Special Roads (peaje/aeropuerto/zonas peatonales separadas por subcolección cuando útil); AIN Auxiliary Networks; AIN Props & Decals. Nombres propuestos en inglés; agrupar por utilidad, no duplicar por membresía.
- Filtro/colección base game sin DLC confirmados; agrupación por DLC requerido o combinación útil, no exigir cada producto cartesiano de DLC. After Dark, Snowfall, Sunset Harbor, Mass Transit, Plazas & Promenades, Airports y otros según donante; bus-only/peajes no atribuir automáticamente DLC de expansión asociada a update gratuito. Separar requisito de autoría y de uso final. Núcleo sin mods obligatorios; IMT, Doubledecker y opciones dependientes de mods identificadas, no prometer función vanilla de accesorio. No publicar aquí.

## 7. Ronda HITL (pendiente)
P95: Ratificar cuatro divisiones y matriz de familias/configuraciones, con prioridad A/B/C como curaduría flexible; especiales separados, no producto cartesiano. Sí recomendado.
P96: Ratificar selección de semillas regionales por contexto, Standard primero, N/W selectivas, dimensiones concretas no aprobadas en bloque; adaptación uniforme documentada o exclusión de perfiles mixtos. Sí.
P97: Ratificar comparación D/E/G/F/V y ficha/elevaciones/dependencias con estado desconocido separado, reutilizar geometría cuando G coincide y un único asset solo si equivalencia completa acreditada. Sí.
P98: Ratificar donantes por función/AI y nivel, con referencias separadas de piezas/economía; no copiar geometría o DLC ciegamente. Sí.
P99: Ratificar colecciones regionales y funcionales N:M dentro de Vanilla Edition, EU agregado opcional sin región nueva. Sí.
P100: Ratificar organización por DLC y mods opcionales, filtro base game acreditado, dependencias de uso separadas de autoría; sin dependencia mod obligatoria núcleo. Sí.
P101: Ratificar tratamiento de casos no acreditados: candidato condicionado o visual identificado, no ofrecer función no probada; exclusiones y diferimientos ratificados intactos. Sí.
P102: Ratificar prioridad de utilidad para generación posterior, sin cuota fija y sin importar como aprobado catálogo histórico; si reaparece v0.3, conciliar candidato por candidato; conservar descartes y razones. Sí.

## 8. Límites
No se dispone del Excel histórico de 112 carreteras ni de fuentes normativas originales en ZIP. No se ha validado CS1, ni el donante final por configuración, ni dependencias exactas de cada asset. No se ratifica número total, dimensiones, compatibilidad ni publicación. No nueva fase de pruebas; WF-11 sigue bloqueado hasta resolución. Las cuatro divisiones y la ubicación provisional de redes exclusivas se plantean para discusión, sin cambio de modelo de datos ni DDL.

## 9. Ratificación parcial v1.67 (prevalece sobre estados de §7)
P95,96,97,98,99,102 Sí; P100 Sí con identificación expresa de cada DLC requerido por asset. P101 pendiente de respuestas a [inventario P101.01–36](PENDIENTES_P101.md). Mantener WF-10 abierto, no asignar IDs reales ni ratificar filas finales.

## 10. Ratificación completa v1.68
P95–P102 ratificadas con precisiones P100 y [P101](RESOLUCION_P101.md). Matriz y reglas de curaduría aprobadas; aplicar exclusiones y restricciones P101 antes de seleccionar cada candidato. No confundir prioridad con estado de producción. No catálogo final de assets ni asignación de IDs.
