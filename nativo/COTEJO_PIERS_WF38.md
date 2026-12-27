# WF-38 — Cotejo de apoyos nativos v1.56
Fecha: 2026-12-04 (Lima; exportación UTC 20261205_010835_408). Resolución de investigación, no ratificación de modelos. Complementa INVESTIGACION_WF38.md; prevalece en evidencia local.

## 1. Integridad y procedencia
E38-07: `WF38_Piers_20261205_010835_408.zip` externo, SHA-256 `caefa1f2a9a90ef250d1dcbf6cc87779a134656f9f994aa6261a349a543295ee`. Tres archivos: NetInfo_PierFields.tsv, PierBuilding_Fields.tsv, Pier_metadata.txt. Exportador AIN_WF38_Piers_v1.0; Unity 5.6.7f1, Application.version=1.0; 761 slots/redes/nombres únicos, cero nulos/duplicados/errores, EXPORT_COMPLETE. Build y configuración no rellenados; se usa WF-18 (1.21.2-f5, game, todos los assets y ningún mod modificador declarado) solo como supuesto de continuidad, no nueva confirmación. Informar únicamente si cambió. 
Cruce exacto por PrefabName con E38-01 addons.zip: 761/761, 0 diferencias de nombres o AI; no usar índice de carga. NetInfo: 2368 filas, 1497 OK, 732 NULL_VALUE, 117 NO_MATCHING_FIELDS, 22 ARRAY_EMPTY_OR_MULTIDIM (valor 0 en todos). BuildingInfo: 2294 filas, 72 nombres, 58 de referencia directa, 14 solo por nombre; 321 filas de bounds (incluidos LOD, no 321 mallas principales). 398 referencias directas; 274 registros estructurales por campos de pilar/pylon, 248 redes y 41 BuildingInfo distintos (incluye Empty Pillar y 5 Cable Car Pylon, no 41 pilares viales sólidos). Otros 124 registros, 17 edificios distintos, ajenos a esos campos; no promover conexiones exteriores/instalaciones o candidatos por nombre a biblioteca.

| Campo | Referencias no nulas | Redes | BuildingInfo distintos |
|---|---:|---:|---:|
| `m_bridgePillarInfo` | 207 | 207 | 25 |
| `m_bridgePillarInfo2` | 3 | 3 | 1 |
| `m_bridgePillarInfo3` | 3 | 3 | 1 |
| `m_bridgePillarInfos` | 16 | 4 | 4 |
| `m_middlePillarInfo` | 40 | 40 | 6 |
| `m_pylonInfo` | 5 | 1 | 5 |

## 2. Elevated / Bridge
Los 232 destinos de E38-01 tienen campo principal; 189 con referencia no nula y 43 nulos. Al incluir roles alternativos/arrays, 229/232 tienen alguna referencia de pilar. Elevated 131/134 (principal 130; 4 nulos); Bridge 104/104 (principal 64; 40 nulos); 6 destinos compartidos. Tres sin referencia en campos capturados: ccp8-euro2lane Elevated, ccp8-euro6lane Elevated, ccp8-europed Elevated. No prueba ausencia de geometría integrada u otros mecanismos. No asumir que referencia no nula garantiza pilar colocado.
40/40 con m_doubleLength=True tienen m_middlePillarInfo no nulo, 195/195 False tienen middle nulo. Los 40 True también tienen m_enableBendingSegments=True en Master_v2; la recomendación de E38-02 de desactivar bending no es una regla universal respaldada por este corpus. No se verificó conducta efectiva del motor. Middle offset no nulo tampoco prueba uso: diez False tienen 48. Industry Highway 01 Bridge: principal HighwayBridgePillar, middle Empty Pillar, Double Length True, middle offset 0; Empty Pillar sin mesh directa y m_size=0;4;0, collisionHeight=4, no equiparar a referencia nula ni asumir colisión cero.

| Prefab | Principal | Middle | Offset principal | Offset middle | Double Length |
|---|---|---|---:|---:|---|
| Basic Road Elevated | HighwayRampPillar | NULL_VALUE | 0 | 0 | False |
| Basic Road Bridge | RoadSmallBridgePillar | NULL_VALUE | 0 | 0 | False |
| Medium Road Elevated | HighwayBridgePillar | NULL_VALUE | 0 | 0 | False |
| Medium Road Bridge | MediumBridgePillar | NULL_VALUE | 0 | 0 | False |
| Large Road Elevated | HighwayBridgePillar | NULL_VALUE | 0 | 0 | False |
| Large Road Bridge | NULL_VALUE | LargeRoadBridgeSuspensionPillar | 0 | 43.5 | True |
| Highway Elevated | HighwayBridgePillar | NULL_VALUE | 0 | 0 | False |
| Highway Bridge | NULL_VALUE | HighwayBridgeSuspensionPillar | 0 | 48 | True |
| HighwayRampElevated | HighwayRampPillar | NULL_VALUE | 0 | 0 | False |
| Gravel Road Elevated | GravelBridgePillar | NULL_VALUE | 0.4 | 0 | False |
| Gravel Road Bridge | GravelBridgePillar | NULL_VALUE | 0.4 | 0 | False |
| Train Track Elevated | RailwayElevatedPillar | NULL_VALUE | 0 | 0 | False |
| Train Track Bridge | RailwayBridgePillar | NULL_VALUE | -0.25 | 0 | False |
| Small Road Monorail Elevated | HighwayRampPillar | NULL_VALUE | 0 | 0 | False |
| Small Road Monorail Bridge | RoadSmallBridgePillar | NULL_VALUE | 0 | 0 | False |
| Medium Road Monorail Elevated | HighwayBridgePillar | NULL_VALUE | 0 | 0 | False |
| Large Road with Monorail Elevated | HighwayBridgePillar | NULL_VALUE | 0 | 0 | False |
| Large Road with Monorail Bridge | NULL_VALUE | LargeRoadBikeBridgeSuspensionPillar | 0 | 43.5 | True |
| Monorail Track | Monorail Pylon | NULL_VALUE | 8 | 0 | False |
| Monorail Track - No Pylons | NULL_VALUE | NULL_VALUE | 8 | 0 | False |

Offsets brutos: principal de −7.9 a 8; middle 0, 32, 43.5, 48. No reinterpretar como altura libre, separación longitudinal efectiva ni coordenada de columna. m_segmentLength=64 no prueba distancia de apoyo. Campos adicionales observados: m_bridgePillarInfo2/3 para MonorailTrackAI, arrays m_bridgePillarInfos para rutas peatonales, m_pylonInfo para teleférico. Los tres monorail con pylons (Track, Station Track, Oneway Track) tienen tres referencias; variantes Track/Station Track - No Pylons las tienen nulas, aunque offset principal 8. Cuatro redes de caminos con arrays de Wooden Footbridge Pillar 6/12/18/24; no inferir umbrales de selección desde nombres.

## 3. Dimensiones derivadas de m_mesh.bounds (locales XYZ)
E38-07, PierBuilding_Fields.tsv, campo m_mesh.bounds, diferencia max−min, redondeo de presentación a 0.001. Conservar originales fuera del paquete. 40/41 referencias estructurales tienen bounds principales y todos estos 40 tienen Ymin=−16. No confundir extensión total con altura emergente, huella, ancho de columna ni volumen de colisión. m_size y m_collisionHeight separados y no prueban volumen de colisión; no mezclar bounds LOD con principal. Empty Pillar sin mesh directa.
| BuildingInfo | ΔX | ΔY | ΔZ |
|---|---:|---:|---:|
| Cable Car Pylon 12 | 5.891 | 29.396 | 3.830 |
| Cable Car Pylon 24 | 5.891 | 41.396 | 3.830 |
| Cable Car Pylon 36 | 5.891 | 54.737 | 10.383 |
| Cable Car Pylon 48 | 5.891 | 66.737 | 10.383 |
| Cable Car Pylon 60 | 5.891 | 78.737 | 10.383 |
| Four Lane Highway Bridge Pillar | 18.433 | 46.500 | 3.698 |
| Four Lane Highway Suspension Pillar | 36.805 | 97.029 | 7.848 |
| GravelBridgePillar | 14.800 | 40.500 | 8.800 |
| HighwayBridgePillar | 18.433 | 46.500 | 3.698 |
| HighwayBridgeSuspensionPillar | 32.805 | 97.029 | 7.848 |
| HighwayRampPillar | 7.262 | 46.500 | 3.698 |
| LargeRoadBikeBridgeSuspensionPillar | 42.805 | 92.494 | 7.848 |
| LargeRoadBridgeSuspensionPillar | 38.805 | 92.494 | 7.848 |
| MediumBridgePillar | 29.336 | 47.000 | 4.000 |
| Monorail Pylon | 4.579 | 23.380 | 2.071 |
| Monorail Pylon 2 | 12.785 | 23.380 | 2.071 |
| Monorail Pylon 3 | 7.198 | 23.180 | 7.198 |
| Overground Metro Bridge Pillar 01 | 12.924 | 46.250 | 5.324 |
| Overground Metro Elevated Pillar 01 | 8.400 | 46.250 | 1.500 |
| Pedestrian Elevated Pillar | 3.532 | 46.000 | 3.532 |
| RailOnewayBridgePillar | 12.469 | 46.250 | 4.896 |
| RailOnewayElevatedPillar | 11.715 | 47.508 | 2.924 |
| RailwayBridgePillar | 14.010 | 46.250 | 4.896 |
| RailwayElevatedPillar | 13.275 | 47.508 | 2.924 |
| RoadSmallBridgePillar | 13.569 | 47.000 | 4.000 |
| Two Lane Highway Bridge Pillar | 13.179 | 37.807 | 2.644 |
| Two Lane Highway Suspension Pillar | 23.456 | 73.936 | 5.611 |
| Wooden Footbridge Pillar 12 | 8.000 | 27.077 | 4.400 |
| Wooden Footbridge Pillar 18 | 8.000 | 33.455 | 4.400 |
| Wooden Footbridge Pillar 24 | 8.000 | 39.122 | 4.400 |
| Wooden Footbridge Pillar 6 | 8.000 | 21.772 | 3.388 |
| ccp8-euro4lane_pillar | 39.572 | 53.651 | 6.560 |
| ccp8-eurorail1_pillar | 13.615 | 37.006 | 4.961 |
| ccp8-eurorail2_pillar | 8.000 | 47.095 | 4.800 |
| ccp8-highway_pillar | 13.000 | 96.700 | 4.000 |
| ccp8-hstrail_pillar | 6.050 | 96.400 | 4.388 |
| ccp8-na2lane_pillar | 13.615 | 37.006 | 4.961 |
| ccp8-na4lane_pillar | 31.573 | 89.914 | 5.505 |
| ccp8-na6lane_pillar | 38.641 | 50.957 | 11.600 |
| ccp8-naped_pillar | 7.914 | 46.411 | 4.200 |

Ejemplo: Monorail Pylon m_size=3.11434221;7.379999;2.070684; ΔX mesh 4.5792. Pylon 2 m_size casi igual, ΔX 12.785234, minX −8.295635/maxX 4.489599 (asimetría). Pylon 3 m_size=3.26499;7.18;3.26499, ΔX/ΔZ 7.19787168. No clasificar como columna/pórtico por bounds; las variantes no prueban selección dinámica ni espacio inferior utilizable. HighwayBridgePillar m_size X=11 frente ΔX=18.432508. Mantener origen, m_centerOffset, valores fuente, roles y límites separados. 
## 4. Entrega y límites
Para WF-09/08/19: catálogo candidato de soporte por identidad BuildingInfo, rol de campo/array, prefab y nivel, referencia y estado explícito (nulo, array vacío, ausente, no capturado, observado); bounds min/max y tamaños derivados separados de m_size, m_collisionHeight, huella a cota y colisión. La asociación por nivel no es selección automática ni permiso para invadir carril; usar donante equivalente o marcar compatibilidad pendiente. Aplicar P49 ya acordada (monorail X=0, central si espacio documentado, pórtico si espacio lateral, conflicto si ninguno), sin ratificar forma de los tres pylons ni cotas nuevas. Donantes monorail integrado Small/Medium/Large usan apoyos viales o de suspensión, no automáticamente Monorail Pylon. No confundir apoyo del conjunto elevado con estructura interna del monorraíl.
Doubledecker: se conservan A/B/C de investigación previa. Monorail Y8.5 acredita dos cotas de lanes, no dos tableros viales completos; ninguna de las referencias nuevas acredita dos redes independientes apiladas funcionalmente sin mods ni sus conexiones/colisiones. No incluir Doubledecker genérico como asset funcional validado; evaluar como candidato en WF-09/10, no eliminar alcance ni ratificar A/B/C. Apoyo común no crea lanes; cada tablero conserva ancho/canto/rasante/gálibos/conexiones propios. No imponer mods. Sin cotas de proyecto, forma de columnas ni compatibilidad aprobadas.
Cierre WF-38 como investigación suficiente: inventario, donantes, campos y límites documentados; no es validación de juego. No pedir otro volcado para este alcance. Si más adelante la huella exacta decide una sección, solicitar imagen/sección acotada o geometría por cota de ese apoyo concreto; no derivarla del AABB. Si se requiere comportamiento de colocación, conservar pendiente sin abrir fase de pruebas. No reabrir WF-08/19/05 ni modificar aristas. WF-09 sigue bloqueado por WF-06/07/39. Próximo recomendado WF-39, no iniciado.
