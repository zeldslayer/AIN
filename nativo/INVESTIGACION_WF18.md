# Calibración económica y ruido — investigación WF-18 v0.1
Fecha: 2026-12-04. CS1; AIN (ARN histórico). Investigación directa en esta sesión, sin ejecución del juego ni subagentes simulados. WF-16 fija la inclusión de los cuatro campos y velocidad nominal; no autoriza inventar valores. WF-18 sigue abierto a la extracción imprescindible; no hay nueva arista ni fase de pruebas.

## 1. Auditoría del corpus local
Fuente E18-01: addons.zip externo, entradas fechadas 2026-09-30; versión del juego, DLC activos y posible alteración por mods no registrados en el ZIP. Inspección de encabezados y filas completas mediante csv.DictReader TSV, no solo búsqueda de nombres. Master_v2 preferido; Master histórico no aporta los campos.

| Entrada | Filas sin encabezado | Columnas |
|---|---:|---:|
| NetInfo_Master_v2.tsv | 761 | 51 |
| NetInfo_Master.tsv | 761 | 17 |
| NetInfo_Lanes.tsv | 4385 | 11 |
| NetInfo_LaneProps.tsv | 31508 | 27 |
| NetInfo_Nodes.tsv | 2333 | 30 |
| NetInfo_Segments.tsv | 1676 | 31 |

NetInfo_List.txt es inventario de nombres, no exportación AI. Master_v2: 761 PrefabName únicos; todas las referencias no vacías ElevatedInfo/BridgeInfo/SlopeInfo/TunnelInfo resuelven en ese Master; todos los nombres de Lanes resuelven también. Unión exacta PrefabName (no UIName, no asumir Index estable entre sesiones). AIType/AIBaseType son etiquetas, no serialización de campos. SpeedLimit existe en Lanes, no hay encabezados de coste, mantenimiento o ruido en los seis TSV. Ausencia de columna ≠ valor 0 ni campo inexistente en runtime. No certificar vanilla sin procedencia: el corpus incluye juego base y DLC y diversas familias de redes; 175 RoadAI, 190 RoadBridgeAI, 112 RoadTunnelAI, 25 PedestrianZoneRoadAI y otras clases.

## 2. Fuentes externas y semántica
Consultadas 2026-12-04. No se obtuvo código original de la versión instalada ni observación del editor. Las declaraciones de clases son documentación comunitaria histórica (2017), y el código TMPE es un mod histórico, fuente primaria de su propia implementación, no prueba directa del motor actual.

| ID | Fuente y localizador | Resultado y límite |
|---|---|---|
| E18-02 | [PlayerNetAI, inventario de API](https://github-wiki-see.page/m/klparrot/Assembly-CSharp/wiki/PlayerNetAI), Fields/Methods, 21-03-2017 | int m_constructionCost y m_maintenanceCost; getters con y sin posiciones; no fórmula/unidad interna publicada. |
| E18-03 | [RoadBaseAI](https://github-wiki-see.page/m/klparrot/Assembly-CSharp/wiki/RoadBaseAI), Fields/Methods, 21-03-2017 | int m_noiseAccumulation, float m_noiseRadius, herencia PlayerNetAI, GetNoiseAccumulation. |
| E18-04 | [NetAI](https://github-wiki-see.page/m/klparrot/Assembly-CSharp/wiki/NetAI), Methods, 21-03-2017 | Interfaz de getters de coste y ruido; no garantiza que toda clase tenga los mismos campos o implemente la misma semántica. |
| E18-05 | [TMPE histórico, CustomRoadAI.cs](https://github.com/VictorPhilipp/Cities-Skylines-Traffic-Manager-President-Edition/blob/master/TLM/TLM/Custom/AI/CustomRoadAI.cs), OriginalSimulationStep node/segment, líneas de vista web 3463–3500, 3518–3568 y 3917–3930 | Usa posiciones, altura en construcción, llamadas GetMaintenanceCost y GetConstructionCost y m_noiseDensity; intensidad de ruido depende del tráfico, radio se utiliza como alcance y para espaciar aportes. Código modificado/histórico; no deducir fórmula actual de UI, economía o intensidad de todas las clases. |
| E18-06 | [CSL Modding, Network](https://cslmodding.info/asset/network/), Noise Accumulation / Radius y Speed Limit | Describe efectos sobre simulación; 1.0 = 50 km/h nominal de señal vanilla. No documenta escala de costes. |
| E18-07 | [Skylines Fandom, Road](https://skylines.fandom.com/wiki/Road) | Resultado indexado muestra columnas Cost ₡/cell y Upkeep ₡/week/cell; apertura directa falló, no usar tabla no inspeccionada. |
| E18-08 | [Rappy World, guía inicial CS1](https://www.rappy-world.com/guide/cities_skylines_beginner_guide_how_to_start_your_first_city), tabla Road | Referencia secundaria indexada de UI, no volcado AI, ni verificación de versión o elevación. |
| E18-09 | [Paradox wiki Roads](https://skylines.paradoxwikis.com/Roads) | Apertura falló; no usar valores de esa página como consultados. |
| E18-10 | [Anuncios oficiales CS1 en Steam, recopilación](https://store.steampowered.com/news/posts/?appgroupname=Cities%3A+Skylines&appids=255710&enddate=1686556842&feed=steam_community_announcements) | Extracto indexado: redes industriales más baratas y más ruidosas; contraste cualitativo, no coeficientes ni valores de prefab. |
| E18-11 | [ModTools, CSL Modding](https://cslmodding.info/modtools/) | Ruta de inspección del prefab en editor; herramienta de autoría, no dependencia de ejecución de AIN. |

Separar tres capas: (a) valor bruto de campo AI, con tipo/unidad interna y clase declarante; (b) valor presentado por Asset Editor, si difiere; (c) UI de juego en moneda ficticia, construcción por celda longitudinal y upkeep por semana/celda, con contexto y precisión. Una celda longitudinal no es ancho ni área de la carretera. Si se acredita celda=8 m para la UI, dividir la tasa por 8 para expresarla por metro; no dividir el campo AI bruto por 8 ni convertirlo a moneda sin factor verificado. No se acredita conversión AI↔editor↔UI; no aplicar factor de edificios ni igualar getter a moneda. No inferir el valor AI invirtiendo UI redondeada. Radio: float de distancia espacial en el código histórico, interpretación métrica probable pero confirmar escala de extracción; no dB, no área fija, no promesa de alcance real efectivo. Noise Accumulation: parámetro de magnitud interna, no suma acústica en dB ni ruido constante por carril; tráfico y lógica AI intervienen. No convertir a dBA, no sumar por componente ni imponer 0 a Tunnel. Speed nominal km/h = SpeedLimit × 50 (regla WF-16, E18-06); no implica velocidad simulada instantánea, límite legal ni velocidad de proyecto.

## 3. Contraste local de donantes
E18-01: Master_v2 y Lanes, unión PrefabName; columna speed de lanes Vehicle/TransportVehicle con VehicleType que contiene Car, no velocidad de todos los lanes. Valores nativos brutos, no propuestas de geometría AIN. UI indicativa E18-08 para los cinco tipos básicos de superficie, no se incorpora como dato AI.

| PrefabName | AIType | W m | Speed bruto | nominal km/h |
|---|---|---:|---:|---:|
| Gravel Road | RoadAI | 10 | 0.6 | 30 |
| Basic Road | RoadAI | 16 | 0.8 | 40 |
| Basic Road Decoration Grass | RoadAI | 16 | 0.8 | 40 |
| Basic Road Decoration Trees | RoadAI | 16 | 0.8 | 40 |
| Medium Road | RoadAI | 32 | 1 | 50 |
| Large Road | RoadAI | 32 | 1.2 | 60 |
| Highway | RoadAI | 22 | 2 | 100 |
| Highway Barrier | RoadAI | 22 | 2 | 100 |
| HighwayRamp | RoadAI | 12 | 1.6 | 80 |
| Basic Road Elevated / Bridge | RoadBridgeAI | 12 | 0.8 | 40 |
| Basic Road Slope / Tunnel | RoadTunnelAI | 16 | 0.8 | 40 |
| Highway Elevated / Bridge | RoadBridgeAI | 22 | 2 | 100 |
| Highway Slope / Tunnel | RoadTunnelAI | 22 | 2 | 100 |
| Small 4 Lane Road with Bus Lanes | RoadAI | 16 | 0.8 | 40 |
| Basic Road Tram | RoadAI | 16 | 0.8 | 40 |
| Basic Road Trolleybus | RoadAI | 16 | 0.8 | 40 |
| Medium Road Monorail | RoadAI | 32 | 1 | 50 |
| Small Pedestrian Street 01 | PedestrianZoneRoadAI | 16 | 0.3 / 0.45 | 15 / 22.5 |

Referencia UI secundaria E18-08: gravel 20/0.19; basic 40/0.32; four-lane 60/0.80; six-lane 80/0.96 (₡/celda y ₡/semana/celda). No equivalen a campos AI ni acreditan valores exactos del corpus; no usar para ajustar coeficientes. Medium y Large tienen W=32 pero función/cantidad de carriles y speed diferentes; un ajuste solo por W no distingue ambas. Basic Road, Decoration Grass y Decoration Trees referencian exactamente Basic Road Elevated, Bridge, Slope, Tunnel; no se justifica recargo de Ground en los cuatro niveles. Highway y Highway Barrier también comparten sus cuatro referencias. HighwayRamp usa HighwayRampElevated para Elevated y Bridge; no duplicar observaciones. Gravel Road solo tiene Elevated/Bridge en el volcado; Medium Road Monorail solo Elevated; no crear niveles inexistentes. No usar tipo AI por sí solo como equivalencia: las variantes de suelo, decoradas, industriales, transporte y barrera requieren comparaciones pareadas.

## 4. Método propuesto (sin calibración numérica)
1. Prioridad: donante exacto por configuración funcional, superficie, AI, nivel y procedencia; uso directo solo con dato observado y equivalencia documentada, siempre distinguiendo valor de diseño del original. No reemplazar automáticamente valor editado al cambiar geometría; marcar revisión pendiente.
2. Donante próximo: cotejar pares de igual AI/nivel y función (Basic/Grass/Trees; Highway/Barrier; Basic/Tram/Trolleybus; Industry Road Small 01/Basic, evaluando diferencias reales). Registrar W físico, C/PW, carriles funcionales, modos, superficie, decoración, geometría y soporte estructural; TWLTL visual no es carril funcional. No cargar recargos por región, PW, ancho de zoning, props o pilar sin pares que los identifiquen. Dos networks independientes conservan valores propios; no confundir con una network dividida.
3. Si existe base suficiente, evaluar diferencias observadas por campo, no un factor conjunto para cuatro magnitudes; interpolación acotada dentro de una familia y mismo nivel solo si comparables, con fórmula, donantes, dominio y error documentados. Extrapolación fuera de dominio no automática; revisión explícita o dejar pendiente. No ratificar un modelo lineal ni monotonicidad por número de carriles, ni descuento acústico por árboles o barreras sin datos. Para ruido, comparar acumulación y radio separadamente y no predecir efecto efectivo en ciudad.
4. Redes auxiliares, peatonales, ferrocarriles, barreras y demás AI: primero confirmar aplicabilidad y campos/semántica propios; no heredar parámetros RoadAI. Props/decals no reciben automáticamente economía de red; un componente integrado no implica campo AI propio. Slope no es Tunnel aunque comparta clase.
5. Estados por magnitud: observado bruto, adaptado/propuesto con método, desconocido con motivo, no aplicable comprobado. Separar estado de evidencia de publicación y compatibilidad; no convertir null en cero. Si no hay dato acreditado, no emitir número listo para introducir en editor. Los valores de UI referenciales pueden mostrarse etiquetados en ficha de investigación, nunca en campos AI editables. No imponer límite de rango ni redondeo salvo tipo/regla comprobada.

## 5. Evidencia imprescindible (una extracción)
Solicitar un TSV adicional, preferentemente NetInfo_AI.tsv, una fila por PrefabName exacto de Master_v2, incluyendo variantes enlazadas (no repetir por asset), con:
- PrefabName, AIType, m_constructionCost, m_maintenanceCost, m_noiseAccumulation, m_noiseRadius. Leer campos de la instancia real de m_netAI e incluir heredados, no constantes/defaults de clase. Conservar precisión, sin redondear; indicar por campo ausencia verificada o error de lectura (p. ej. FIELD_ABSENT/READ_ERROR, no 0). Opcional si fácil: clase declarante por campo, nombres equivalentes encontrados en otras clases.
- Metadatos una vez: versión/build CS1, DLC activos, entorno editor/juego, si hay mods que cambian prefabs/economía/ruido (nombre o ninguno conocido). No necesita reinstalar ni generar CRP. Si los 761 se pueden exportar en una sola operación, preferible a capturas repetidas; si no, mínimo de anclas: Gravel Road; Basic Road, sus dos Decoration y sus cuatro niveles; Medium Road; Large Road; Highway, Highway Barrier y sus cuatro niveles compartidos; HighwayRamp y sus niveles existentes; Industry Road Small 01; Small 4 Lane Road with Bus Lanes; Basic Road Tram; Basic Road Trolleybus; Medium Road Monorail; Small Pedestrian Street 01. Agregar los donantes de AI auxiliares solo si se van a calibrar.
- Para confirmar conversión, ideal en la misma extracción: valores de GetConstructionCost()/GetMaintenanceCost() sin argumentos y, si el exportador ya lo permite, valores de getters para tramo de referencia documentado (longitud, alturas, unidades devueltas). Alternativa: propiedades editor y tooltip UI de Basic Road y un donante contrastante (Highway o Medium Road), en caso de estar ya accesibles, junto con raw. No pedir pruebas de construcción ni sesiones dedicadas; no es imprescindible para guardar raw y continuar con comparación relativa, sí para declarar factor UI/AI general. Si no se consigue, mantener conversión pendiente. Lecturas de UI redondeadas no bastan para validar todos los factores ni niveles; verificar contra código de versión si disponible.

## 6. Disposición y continuidad
Resultado parcial suficiente para especificar qué falta y evitar falsa calibración. WF-18 continúa abierto sin dependencia nueva, a la espera de extracción; el criterio permite cerrar por limitación declarada si se decide diferir explícitamente la calibración numérica, pero no se presume ese diferimiento. Se conserva WF-16 cerrado. 30/40 cerrados, 6 disponibles (WF-18 a la espera de evidencia, 5 alternativas), 4 bloqueados. No se reabre ningún ticket ni se modifica arista. No se crea fase de pruebas, app, SVG, CRP, XLSX, datos maestros ni fuente original en el ZIP.

## 7. Actualización v1.53
La extracción solicitada en §5 fue recibida y auditada. Consultar [cotejo AI v1.53](COTEJO_AI_WF18.md), que prevalece sobre las brechas históricas de §1–6. No repetir volcado. Metadatos del entorno pendientes; escala UI solo hipótesis.
