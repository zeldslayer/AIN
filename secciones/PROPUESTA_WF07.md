# Secciones no zonables — propuesta HITL WF-07 (v1.60)
Estado: P72–P78 ratificadas en v1.61; ver adenda §6, que prevalece. Ground, no catálogo final ni N/S/W.

## 1. Evidencia
CONTEXTO y contrato WF-19 prevalecen; síntesis regional §§2,4,6,22 y refinamientos US §8, ES §11, DE §12, IT §9, AU §13, JP §§10–11, PE §7. Se cotejaron directamente Master_v2 y Lanes de addons.zip (separado): 761 filas, EnableZoning True 149, False 63 (RoadAI 53, RaceRoadAI 8, PedestrianZoneRoadAI 1, AlleyAI 1), N/A 549. N/A no significa False. Conteo de prefabs, no catálogo ni 63 assets publicables. No reabrir fuentes originales ni extraer TSV nuevos.

| Prefab | W/PW fuente | Carriles funcionales observados (X en m) |
|---|---|---|
| Highway | 22/2 | 3×4 Car F, X −4,0,4 |
| HighwayRamp | 12/2 | 1×4 Car F, X0 |
| Two Lane Highway | 16/2 | 2×3.85 Car F, X±2.3 |
| Two Lane Highway Twoway | 16/2 | 1+1 ×3.85 Car, X±2.3 |
| Asymmetric Highway | 20.8/1.4 | 1+2 ×3.85 Car, X−4,0,4 |
| Four Lane Highway | 26/2 | 4×3.85 Car F, X±2,±5.7 |
| Four Lane Two Way Highway | 26/2 | 2+2 ×3.85 Car, X±2,±5.7 |
| Highway with Bus Only Lane | 22/2 | 2 Car Vehicle +1 TransportVehicle Car, 4 m cada uno, F |
| Twoway Bus Only Expressway | 16/2 | 1+1 TransportVehicle Car, 3.85, X±2.3 |
| Bus Only Expressway Ramp | 12/2 | 1×4 TransportVehicle Car F |
| Industry Highway 01 | 19.8/3.5 | 3×3 Car F, X−4,0,4 |

No copiar PW1.4, ni offsets solapados (Four Lane: 3.7 entre centros con ancho 3.85), ni lanes None como prueba de superficie física. Industry Highway 01 contiene None fuera de HW. Highway Connection incluye TransportVehicle X8 y peatón X12 fuera de HW; especial contextual, no sección uniforme. No inferir permiso AI, enlace ni separación material a partir de lane alone. WF-05 contiene mapeo categorías y DLC; no declarar dependencias nuevas.

## 2. Matriz propuesta
Distribuciones izq+der, no lados absolutos del mapa. W orientativo solo si cada desglose cabe, no restricción adicional de editor.
| Familia | Distribuciones candidatas | Extensiones |
|---|---|---|
| Rural interurbana no zonable | 1+1, 2+1, 2+2 | acceso restringido/función distinta a rural zonable; bandas y arcenes, adelantamiento fijo, no confundir RQ9 con dos lanes normativos |
| Highway/Expressway no dividida | 1+1, 2+1, 2+2 | separación pintada, banda física cuando corresponda (entonces dividida), sin prometer adelantamiento alternante |
| Motorway/Freeway dividida | 2+2, 3+3, 4+4; asimetría 2+3/3+4 cuando justificada; 1+1 especial | mediana neta, arcenes interior/exterior, barrera/guardarraíl o verde, 5–6 por sentido excepcional |
| Calzada unidireccional independiente | 0+2,0+3,0+4; 0+1 especial; 0+5/6 justificados | par de networks independientes, mediana externa al asset, arcenes propios |
| Ramp / connector | 0+1,0+2,0+3 contextual; 1+1 y dividida según evidencia | anchos/arcenes específicos de ramal, curva/nariz no inferidas, conexión no garantizada |
| Collector-distributor / service | 0+1,0+2,1+1,0+3 contextual | network independiente; no integrar vía de servicio inoperante; zonable si acceso urbano corresponde |
| Especializada | bus expressway, ramp bus, managed lane estática, industrial logística, corredores exclusivos según evidencia | no duplicar por zoning, no control dinámico; peaje, aeropuerto y RaceRoad/Alley especiales no generalizados |

Highway/Expressway/Motorway son etiquetas funcionales/regionales, no tres copias de misma sección. Separar función, acceso, división, sentido, AI/UI y región. No producto cartesiano. Carriles auxiliares estáticos solo con utilidad real (incorporación/salida, ascenso, sobrepaso, colectora-distribuidora); longitud y nodo no se deducen de sección. No crear un cuarto carril por solape de connection prefab.

## 3. Geometría y variantes
C suma carriles, bandas, arcenes, mediana neta, barreras/separadores físicos y otras piezas disjuntas. Si una fuente agrega mediana+arcenes, descomponer en original antes de truncar; si incluye anchura de trabajo/resguardo, no añadir dos veces. PW Ground/Slope autopista fijo 1.5 por lado, no sustituye clear zone ni exige barrera; otras vías >=1.5. W libre, escoger ancho resultante y conservar exacto; si W<8, adaptar justificadamente o descartar, no reducir PW; si >64 considerar redes independientes o variante distinta justificada, no comprimir. No imponer 1.5 a niveles derivados (WF-09). Mediana pintada es overlay si solo marcas; banda neutral con ancho es componente; mediana física no lane. Distinguir arcén pavimentado, banda marginal, berma técnica y holgura. Barreras: huella, posición, resguardo y trabajo de sistema según evidencia; si no caben, cambiar sección o dejar pendiente, nunca certificar. No duplicar todos los tipos de barrera/mediana para cada configuración.

## 4. Ejercicios trazables (m, candidatos no ratificados)
Todos PW1.5 por lado Ground. C suma antes de añadir 3.0. Valores de adaptación de perfiles, no mínimos normativos universales.
| Caso | Desglose C | C | W | HW |
|---|---|---:|---:|---:|
| DE RQ11 rural | .5+3.5+3.5+.5 | 8 | 11 | 5.5 |
| DE RQ15.5 | .7+3.5+1+3.2+3.5+.5 | 12.4 | 15.4 | 7.7 |
| US freeway 2+2 | 4×3.6+2×3+2×1.2+1.2 | 24 | 27 | 13.5 |
| ES autovía 2+2 | 4×3.5+2×2.5+2×1.5+2 | 24 | 27 | 13.5 |
| JP urbana 2+2 | 4×3.2+2×1.2+2×.5+1.2 | 17.4 | 20.4 | 10.2 |
| PE primera 2+2 | 4×3.6+2×3+2×1.5+6 | 29.4 | 32.4 | 16.2 |
| ES calzada 3 lanes (ejercicio derivado) | 1.5+3×3.5+2.5 | 14.5 | 17.5 | 8.75 |
| US rampa 1 | .6+4.2+1.8 | 6.6 | 9.6 | 4.8 |
| ES rampa 1 lenta | .5+4+1.5 | 6 | 9 | 4.5 |
| DE Q1 | .7+4.5+.7 | 5.9 | 8.9 | 4.45 |
| DE Q3 2 unidir | .2+3.5+3.5+.2+2 | 9.4 | 12.4 | 6.2 |
| DE Q4 1+1 | .2+3.5+.5+3.5+.2 | 7.9 | 10.9 | 5.45 |
| IT rampa A1 | 1+4+1 | 6 | 9 | 4.5 |
| AU nacional 1 nariz | 2+4+1 | 7 | 10 | 5 |
| AU WA 1 | 3+4+0 | 7 | 10 | 5 |
| AU nacional 3 | 2+3×3.5+1 | 13.5 | 16.5 | 8.25 |
| JP14 conexión adaptada sin acera | 1.5+3.2+.7 | 5.4 | 8.4 | 4.2 |

AU nacional y WA igual W y distinto X (orden izq→der: X=+0.5 y +1.5). No aplicar a RHT por simple espejo garantizado. ES calzada independiente ejercicio no sección normativa publicada. DE RQ15.5 alternancia longitudinal no validada; candidato 2+1 fijo. JP14 conexión regional no autopista NEXCO/Shuto, réplicas diferidas. US/ES igual W distinto desglose; no deduplicar. US ejemplo 4+4 W66.8 en síntesis excede 64. PE rampas específicas no acreditadas. No fijar tripletas ni IDs.

## 5. Ronda P72–P78 (pendiente)
P72. ¿Reservar no zonable a vías con función/acceso distinto de calle zonable (incluidas interurbanas sin acceso directo), sin desactivar zoning para duplicar una calle rural/urbana ordinaria? Sí recomendado; clasificación regional separada de AI/UI.
P73. ¿Aprobar matriz §2 como base, incluyendo 1+1, 2+1 fijo, 2+2, 3+3, 4+4, asimetrías justificadas y calzadas unidir 2–4, superiores según regla existente, sin multiplicación indiscriminada? Sí; 2+1 alternante no garantizado.
P74. ¿Priorizar autopistas divididas como network única cuando mediana y W caben y también publicar calzadas independientes con arcenes propios para medianas amplias, enlaces y trazados separados, sin integrar vías de servicio inoperantes? Sí; no duplicar por etiquetas Highway/Expressway/Motorway.
P75. ¿Admitir rampas de 1 y 2 lanes como núcleo, 3 o más y 1+1/dividida solo documentadas y útiles, distinguiendo ramal/conector y lane auxiliar; preservar arcenes asimétricos y ancho libre, sin inferir radios/narices? Sí.
P76. ¿Aprobar familias de sección con arcén pavimentado/banda marginal, mediana pintada, física compacta o amplia verde y barrera/guardarraíl por utilidad, sin cruzar todo con todo ni imponer barrera a cada carretera? Sí; huella, resguardo y trabajo acreditados según caso, PW fijo no prueba contención.
P77. ¿Incluir corredores bus exclusivos, bus/managed lane estática, colectora-distribuidora, servicio independiente, logística y auxiliares estáticos documentados como familias condicionadas, sin prometer peaje, ALR dinámico, alternancia, permisos o conexión no acreditados? Sí; peaje/aeropuerto conservan familia separada.
P78. ¿Aceptar ejercicios §4 y procedimiento como plantilla, conservando W exacto y límites 8–64, dejando N/S/W a WF-12, adaptación por nivel a WF-09 y curación a WF-10? Sí.

No cierre hasta respuesta. No adjuntos adicionales necesarios para decisión de familias; fuentes específicas si futuro subtipo exige detalle. No fase de pruebas, app, CRP, Excel real, SVG, fuente original ni volcado nuevo.

## 6. Adenda ratificada v1.61
La matriz §2 y el procedimiento §§3–4 se aprueban como base funcional, no como catálogo dimensional definitivo. P72–P78: sí, con dos ampliaciones explícitas del usuario (P73 y P76); [resolución](../tickets/WF-07.md).

| Aplicación adicional | Configuración candidata | Condición de diseño |
|---|---|---|
| Entrada/salida de rampa sobre calzada dividida | Asimétrica 2+3, 3+4 u otra distribución justificada, con barrera | Mantener separación física donde proceda; compatibilidad de extremos, lado de incorporación y transición de barrera no inferidos |
| Autopista sin barrera integrada | Sección útil autónoma, incluida alternativa a una con barrera | IMT opcional para añadido posterior; reservar espacio apropiado si se prevé ese uso; no confundir ausencia de barrera con desaparición de mediana o arcén |
| Autopista con barrera integrada | Sección con huella y resguardos contabilizados en C | No depende de IMT; no deducir colisión ni contención real de geometría o apariencia |

La entrada de rampa fue expresamente ratificada; la salida y los ejemplos 2+3/3+4 son aplicaciones candidatas de la matriz existente, no nuevas ratificaciones dimensionales. La reserva geométrica y la ausencia de obligación de generar pares para todo el catálogo son criterios de interpretación conservadora de las reglas vigentes. No se fija la posición concreta de la barrera, su perfil ni su continuidad en nodo. No se ha verificado la operación de IMT en juego; el mod no es dependencia obligatoria, y no se presupone que su añadido cambie AI, lane, colisión o permisos. Mantener variantes vanilla funcionales por sí solas. Selección en WF-10; niveles en WF-09; N/S/W en WF-12.
