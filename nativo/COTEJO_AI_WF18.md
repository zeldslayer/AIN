# WF-18 — Cotejo del volcado AI v1.53 (2026-12-04)

## 1. Evidencia y alcance
E18-12: NetInfo_AI.tsv aportado por usuario, SHA-256 `151de4012592da9d873649fec7f7714aa3ddd46860b33bf956a899680a16cf34`. E18-01: addons.zip, SHA-256 `1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7`; Master_v2. Originales externos al paquete. 761 filas, 23 columnas en AI; unión exacta por PrefabName, cobertura 761/761, sin duplicados, sin diferencias AIType; 155 índices de carga distintos. 43 clases. No se adjuntó metadata: versión, DLC, entorno y mods aún por confirmar. Los valores observados corresponden al entorno exportado, no se certifica vanilla inalterada.

| Campo | Numéricos | Ausentes | Cero observado | Tipo |
|---|---:|---:|---:|---|
| m_constructionCost | 743 | 18 | 83 | Int32 |
| m_maintenanceCost | 725 | 36 | 84 | Int32 |
| m_noiseAccumulation | 601 | 160 | 89 | Int32 |
| m_noiseRadius | 601 | 160 | 89 | Single |

601 filas tienen los cuatro campos; 477 son RoadAI/RoadBridgeAI/RoadTunnelAI y todos ellos completos. Ausencias exclusivamente FIELD_ABSENT, sin READ_ERROR. 743/743 getters de construcción y 725/725 de mantenimiento coinciden con los campos existentes. En los 18 y 36 casos de campo ausente respectivamente el getter devuelve 0: no convertir ausencia de campo a cero de campo. Noise Accumulation y Radius ausentes en las mismas 160 filas; ceros simultáneos en 89. Construction declarado PlayerNetAI (725) o DecorationWallAI (18); maintenance PlayerNetAI (725); ruido declarado RoadBaseAI (540), TrainTrackBaseAI (35), MetroTrackBaseAI (18), ShipDockAI (5), RunwayAI (3).

## 2. Donantes Ground, valores brutos observados
| PrefabName | W m | Construcción | Mantenimiento | Acumulación | Radio |
|---|---:|---:|---:|---:|---:|
| Gravel Road | 10.0 | 2000 | 120 | 18 | 45 |
| Basic Road | 16.0 | 4000 | 200 | 12 | 40 |
| Basic Road Decoration Grass | 16.0 | 5000 | 250 | 5 | 40 |
| Basic Road Decoration Trees | 16.0 | 6000 | 300 | 3 | 40 |
| Medium Road | 32.0 | 6000 | 500 | 18 | 45 |
| Large Road | 32.0 | 8000 | 600 | 24 | 50 |
| Highway | 22.0 | 7000 | 600 | 40 | 55 |
| Highway Barrier | 22.0 | 9000 | 800 | 15 | 55 |
| HighwayRamp | 12.0 | 3000 | 200 | 30 | 40 |
| Industry Road Small 01 | 16.0 | 3000 | 155 | 24 | 50 |
| Basic Road Tram | 16.0 | 7000 | 350 | 12 | 40 |
| Basic Road Trolleybus | 16.0 | 4500 | 225 | 12 | 40 |
| Medium Road Monorail | 32.0 | 11000 | 1100 | 18 | 45 |
| Small 4 Lane Road with Bus Lanes | 16.0 | 4000 | 200 | 12 | 40 |
| Small Pedestrian Street 01 | 16.0 | 4000 | 200 | 5 | 10 |

## 3. Comparación por nivel (prefabs distintos por referencia, no por sufijo)
| Donante | Nivel | PrefabName | Construcción | Mant. | Ruido | Radio |
|---|---|---|---:|---:|---:|---:|
| Basic Road | Ground | Basic Road | 4000 | 200 | 12 | 40 |
| Basic Road | Elevated | Basic Road Elevated | 10000 | 500 | 12 | 40 |
| Basic Road | Bridge | Basic Road Bridge | 12000 | 600 | 12 | 40 |
| Basic Road | Slope | Basic Road Slope | 24000 | 1200 | 12 | 40 |
| Basic Road | Tunnel | Basic Road Tunnel | 24000 | 1200 | 0 | 0 |
| Medium Road | Ground | Medium Road | 6000 | 500 | 18 | 45 |
| Medium Road | Elevated | Medium Road Elevated | 15000 | 1000 | 18 | 45 |
| Medium Road | Bridge | Medium Road Bridge | 18000 | 1500 | 18 | 45 |
| Medium Road | Slope | Medium Road Slope | 36000 | 3000 | 18 | 45 |
| Medium Road | Tunnel | Medium Road Tunnel | 36000 | 3000 | 0 | 0 |
| Large Road | Ground | Large Road | 8000 | 600 | 24 | 50 |
| Large Road | Elevated | Large Road Elevated | 24000 | 1800 | 24 | 50 |
| Large Road | Bridge | Large Road Bridge | 24000 | 1800 | 24 | 50 |
| Large Road | Slope | Large Road Slope | 48000 | 3600 | 24 | 50 |
| Large Road | Tunnel | Large Road Tunnel | 48000 | 3600 | 0 | 0 |
| Highway | Ground | Highway | 7000 | 600 | 40 | 55 |
| Highway | Elevated | Highway Elevated | 18000 | 1300 | 35 | 55 |
| Highway | Bridge | Highway Bridge | 21000 | 1600 | 35 | 55 |
| Highway | Slope | Highway Slope | 42000 | 3200 | 35 | 55 |
| Highway | Tunnel | Highway Tunnel | 42000 | 3200 | 0 | 0 |
| HighwayRamp | Ground | HighwayRamp | 3000 | 200 | 30 | 40 |
| HighwayRamp | Elevated | HighwayRampElevated | 6000 | 400 | 30 | 40 |
| HighwayRamp | Bridge | HighwayRampElevated | 6000 | 400 | 30 | 40 |
| HighwayRamp | Slope | HighwayRamp Slope | 18000 | 1200 | 30 | 40 |
| HighwayRamp | Tunnel | HighwayRamp Tunnel | 18000 | 1200 | 0 | 0 |
| Gravel Road | Ground | Gravel Road | 2000 | 120 | 18 | 45 |
| Gravel Road | Elevated | Gravel Road Elevated | 10000 | 500 | 12 | 40 |
| Gravel Road | Bridge | Gravel Road Bridge | 12000 | 600 | 12 | 40 |
| Industry Road Small 01 | Ground | Industry Road Small 01 | 3000 | 155 | 24 | 50 |
| Industry Road Small 01 | Elevated | Industry Road Small 01 Elevated | 7000 | 350 | 24 | 50 |
| Industry Road Small 01 | Bridge | Industry Road Small 01 Bridge | 9000 | 450 | 24 | 50 |
| Industry Road Small 01 | Slope | Industry Road Small 01 Slope | 18000 | 900 | 24 | 50 |
| Industry Road Small 01 | Tunnel | Industry Road Small 01 Tunnel | 18000 | 900 | 0 | 0 |

Basic/Grass/Trees y Highway/Barrier comparten las cuatro referencias de nivel; no aplicar recargo Ground a los niveles compartidos. HighwayRamp comparte Elevated y Bridge; no duplicar observaciones. Gravel no tiene Slope/Tunnel; Medium Road Monorail solo Elevated. 65 prefabs distintos referenciados como Slope: 63 con ruido y radio positivos, 2 campos ausentes. 65 Tunnel: 63 con ambos cero, 2 campos ausentes; no imponer cero a cualquier AI por nombre ni inferir silencio efectivo de la simulación. La clase RoadTunnelAI incluye Slope y Tunnel.

## 4. Contrastes y límites de estimación
- Basic→Grass: +1000 construcción, +50 mantenimiento, -7 acumulación, radio igual. Basic→Trees: +2000/+100/-9, radio igual. Highway→Barrier: +2000/+200/-25, radio igual. Comparaciones de prefabs completos, no coeficientes de cada prop ni barrera lateral.
- Basic→Industry Road Small 01: -1000/-45/+12/+10; diferencias de geometría funcional impiden aislar efecto superficie. Basic→Tram: +3000/+150, ruido igual; Basic→Trolleybus: +500/+25, ruido igual. Medium→Monorail: +5000/+600, ruido igual. Small 4 Lane Road with Bus Lanes y Basic tienen valores idénticos pese a diferentes lanes; no coste fijo por lane.
- Basic Elevated/Ground = 2.5 construcción y mantenimiento; Basic Bridge/Ground = 3 ambos; Slope/Tunnel = 6 ambos. Medium Elevated/Ground = 2.5 construcción pero 2 mantenimiento. Highway Elevated/Ground = 18000/7000 construcción y 1300/600 mantenimiento. No factor universal de nivel.
- Adoptar observación del donante exacto si equivalencia documentada en función, superficie, nivel y AI; para adaptación preferir comparables y diferencias separadas por magnitud, con procedencia y dominio. Una diferencia observada no demuestra causalidad aislada ni permite acumular recargos. No validar extrapolación a regiones/anchos no observados; dejar revisión pendiente. No se generan valores para assets AIN inexistentes ni fórmulas globales.

## 5. Unidades y evidencia residual
Contraste con E18-08 (secundaria): raw/100 reproduce las cuatro cifras UI de construcción; raw×0.0016 reproduce mantenimiento 0.32, 0.80, 0.96 y 0.192≈0.19. Hipótesis de escala para esas cuatro anclas, no conversión verificada ni universal; getters sin argumentos no prueban coste por tramo ni escala monetaria. No aplicar a exportación. Radio espacial no dB. No se ha confirmado correspondencia directa con controles UI Asset Editor en instalación.
Imprescindible para procedencia: NetInfo_AI_metadata.txt de la misma carpeta o versión/build, DLC, modo y mods que alteran redes, economía o ruido. Para validar escala UI si se pretende publicarla: tooltips existentes de Basic Road y Highway o Medium Road (con unidad, contexto, presupuesto si afecta), preferible contraste directo de propiedades del editor si accesible; alternativa código de versión. No construir tramos ni abrir fase de pruebas. Si solo se necesitan valores brutos AI no se exige nuevo volcado masivo; conversión UI puede permanecer desconocida con límite explícito.

## 6. Estado
WF-18 sigue abierto mientras se completa procedencia y se decide si se exige conversión UI. La brecha de los cuatro campos queda resuelta, no solicitar de nuevo el TSV. No se difiere unilateralmente la calibración de assets; adaptación de cada configuración deberá registrar donante, método y revisión. 30/40 cerrados, 6 disponibles y 4 bloqueados; ninguna arista cambia. WF-16/19 siguen cerrados. No abrir otro ticket, no nuevas fases de prueba.

## 7. Resolución y procedencia v1.54 (prevalece sobre pendientes de §§1, 5 y 6)
E18-13: `NetInfo_AI_metadata.txt` original externo, SHA-256 `f8877d755ee66df58e2db3d67a3e81c2f81b63f145641abe0ac8a104da18f238`. Exporter AIN_WF18_AI_v1.0; UTC 20261205_004424_049 (2026-12-04 19:44:24.049 Lima); Application.version=1.0 no identifica build; Unity 5.6.7f1; Assembly-CSharp 0.0.0.0. LoadedCount=RowsWritten=UniquePrefabNames=761; DuplicatePrefabNames=NullPrefabSlots=NullAI=FieldReadErrors=GetterAbsentCells=GetterErrors=0; FieldAbsentCells=374 (18+36+160+160); EXPORT_COMPLETE. Formato InvariantCulture, round-trip y sin conversiones. Hashes E18-01/12 verificados contra originales.
E18-14: confirmación directa del usuario en conversación: CS1 1.21.2-f5, entorno game (partida normal), DLC «Todos los assets», mods modificadores «Ninguno». Las cuatro entradas manuales del archivo eran placeholders; esta confirmación complementa, no modifica el original. «Todos los assets» es declaración de alcance, no inventario individual de DLC. No se verificó independientemente ausencia de modificaciones.
Resolución: WF-18 cerrado como investigación suficiente, con escala UI y correspondencia exacta con controles del editor sin verificar; las hipótesis §5 no se ratifican ni usan para exportar. Se conserva el método §4, con adaptación/interpolación solo dentro de dominio evidenciado, por magnitud, y pendientes explícitos en los demás casos. No se exige otra extracción. WF-16/19 cerrados, sin aristas nuevas ni generación de catálogo. No se declara ruido efectivo cero en Tunnel, solo parámetros observados. 31/40 cerrados, 5 disponibles, 4 bloqueados.
