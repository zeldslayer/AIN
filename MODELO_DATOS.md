# Modelo de datos — contrato conceptual aprobado v1.30; propuestas históricas, no implementación

Un catálogo maestro único, con vistas/exportadores de aplicación y Excel. Propuesta de entidades relacionadas (IDs estables, independientes de medidas y nombres públicos):

| Entidad | Campos mínimos propuestos |
|---|---|
| RegionalProfile | id, región, país(es), RHT/LHT, fuentes |
| DimensionRule | id, perfil, contexto/clase, velocidad, componente, N/S/W, valor/rango original, unidad original, conversión exacta m, valor ARN, regla de truncamiento, evidencia, adaptación |
| Asset | id estable legible, código descriptivo, título, familia, categoría UI, perfil(es), edición, zonificación, AI, DLC, estado |
| Section | id, asset_id, variante N/S/W, elevación, W/HW/PW físicos, W_zoning_efectivo (si aplica, con evidencia), donante_id, restricción de uso |
| Component | id, section_id, orden, tipo, zona PW_L/C/PW_R, ancho físico, función visual/funcional, X inicial/final/centro, altura, material, ancho útil, fuente |
| Lane | id, section_id, component_id, tipo, vehículos, dirección, X, ancho, offset vertical, speed_kmh, speed_editor |
| Prop | id, título, familia, perfil, ancho/alto/longitud, origen ARN/vanilla, DLC, dependencia |
| PropPlacement | id, section_id, lane_id opcional, prop_id, X/Y/Z, marco de referencia, ángulo, repetición, flags |
| Donor | id fuente, prefab, AI, elevación, referencia; sin copiar fuente original |
| Economy | section_id, coste, mantenimiento, ruido acumulado, radio, unidad AI, donante, método, estado evidencia |
| CompatibilityRecord | asset_id, versión, criterio, resultado pendiente/compatible/no compatible/no aplica, evidencia, fecha, notas |
| Collection | id, nombre, región/función, integrantes, estado publicación |

Reglas de cálculo preliminares: suma de componentes físicos = W; zonas laterales suman PW cada una y C suma 2(HW−PW); X parte de −HW y acumula anchos en orden izquierda→derecha; X centro=(inicio+fin)/2. No sumar elementos visuales superpuestos como bordillo o marcas; barreras necesitan comprobar espacio ocupado sin doble conteo. Los lanes se relacionan con componentes físicos pero no deben sumar una segunda vez la anchura. Chequear HW/PW, modularidad si zonable (excepción gravel W_físico=W_zoning_efectivo−2; caso 10/12 confirmado por usuario, otros anchos efectivos no verificados), parking en C, PW≥1.5 solo Ground/Slope (PW autopista fijo 1.5 en estos niveles; no imponer mínimo en Elevated/Bridge/Tunnel), TWLTL sin lane funcional, ausencia de anchos negativos y posiciones fuera de sección. Comparar con tolerancia numérica explícita; mostrar hasta 3 decimales en resultados, conservar precisión interna; truncar todos los anchos nominales de componentes de diseño, nunca coordenadas o sumas. Dirección y lateralidad nativas requieren tratamiento separado. Prop X relativo a lane vs eje absoluto debe etiquetarse; no asumir marco de referencia del editor hasta confirmar. Una regla técnica calculada no constituye validación en juego.

Excel previsto: catálogo, secciones, componentes, lanes, props, posiciones, perfiles y fuentes, restricciones, economía, compatibilidad y colecciones. Aplicación prevista: edición y ambas vistas, controles/alertas, exportación PNG/SVG, XLSX/CSV. Persistencia/formato maestro resueltos en adenda v1.30; tecnología UI pendiente; no imponer framework. No crear una app que genere redes proceduralmente dentro del juego.


### Propuesta adicional a evaluar (DE, v1.5; no ratificada)
Separar velocidad de proyecto, límite legal (nullable para Autobahn sin límite general), recomendación y Speed Limit de juego. Para DimensionRule registrar si el ancho de referencia incluye marcas, bandas o protección y su desglose; evitar doble conteo. Para secciones 2+1 registrar par espejo y transición pendiente, no implicar conectividad nativa.


### Propuesta adicional a evaluar (IT/EU v1.6; no ratificada)
Distinguir ancho agregado de pista bidireccional y ancho nominal de cada lane. 2×1.25 original no implica dos lanes ARN de 1.25; aplicar truncamiento a cada lane (2.4 total) o elegir explícitamente 2.6 como diseño alternativo, sin declarar cumplimiento falso. En WF-19/WF-10 estudiar identidad de geometría vs configuración funcional/visual regional. No modificar reglas vinculantes.


### Propuesta adicional a evaluar (AU v1.7; no ratificada)
Distinguir handedness del perfil y del mapa, geometría espejo cuando proceda, orientación real de lanes/props/flags y evidencia de inversión nativa. No exigir assets duplicados por LHT si funciona inversión nativa. Registrar entre-ejes de vías y gálibos como geometría de referencia, no ancho nominal de lane. WCLT separador visual, sin lane; ALR estática no gestión dinámica; single-lane seal y hook turn candidatos pendientes de WF-05. Registrar tipo de vehículo de diseño y AADT vs PCU como contexto de DimensionRule, no equivalencia numérica.


## Actualización AU — v1.8
Consulta directa de AGRD03-26 ed.4.0 aportado por usuario; perfil AU v0.2, sección 11 prevalece sobre propuestas anteriores. WF-32 refinado parcialmente y permanece abierto para fuentes complementarias y comportamiento nativo. Estándar vinculante intacto. Siguiente JP.
Registrar procedencia NDD/EDD/local/adaptación, velocidad y AADT condicionantes como propuesta de metadatos; arcén total incluye sellado, no duplicar.


### Propuestas adicionales JP/PE v1.9 (no ratificadas)
Registrar ancho agregado fuente y desglose de bandas marginales/mediana neta (JP), berma interior/exterior y separador neto (PE). Distinguir calzada sin lanes demarcados de lane individual, y stopping lane de parking. Guardar límites legales por vigencia/condición (JP 01/09/2026), clase original y restricciones de vehículo. Distinguir volumen ciclista unidireccional vs agregado, ancho de confinamiento incluido/excluido y contexto temporal/permanente. Mantener fuente original y evidencia de discrepancias de traducción. No inferir comportamiento compartido o LHT a partir de ancho.

### Propuesta adicional de síntesis v1.10 (no ratificada)
[Comparación regional §§5 y 7](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md): distinguir equivalencia D (dimensión), E (envolvente), G (geometría ordenada), F (funcionalidad) y V (apariencia). Una geometría candidata puede relacionarse con varias reglas regionales y etiquetas N/S/W por contexto; no multiplicar entidades Asset por país cuando todo sea idéntico, ni usar solo W/carril como clave. Considerar relación reutilizable de geometría a configuración regional y colección en WF-19/WF-10, sin imponer esquema ni crear IDs. Desglosar componentes fuente y adaptados, banda/arcén, protección/holgura, ancho físico/útil/agregado, clase y condición de elegibilidad. Mantener espejos/lateralidad y evidencia nativa explícitos; distinguir equivalencia de diseño de validación. No altera las entidades anteriores hasta aprobación HITL.

### Propuesta adicional PE v1.11 (no ratificada)
[PE §9](perfiles/PE/INVESTIGACION_PE.md): cota de vereda física fuente, franja continua útil y posición/obstáculos separados; tipo habilitación, local principal/secundaria, presencia separador y número módulos original, no inferir N/S/W. Buffer ciclista por interfaz (motor/ciclo, parking/ciclo, peatón/ciclo), marcas incluidas y ancho espacio interior distinto de ancho separador. BRT sección inter-estación vs estación con/sin sobrepaso, plataforma física/útil, cota de proyecto/as-built, no inferir puertas ni AI. Mantener propuesta D/E/G/F/V, sin ratificación ni esquema nuevo.

### Propuesta adicional PE v1.12 (no ratificada)
Distinguir derecho de vía LP–LP, ancho agregado PP/PS/TP, número de flechas y cota individual confirmada o inferida; fuente, código, tramo/distrito, fecha cartela/ordenanza, plan/proyecto/as-built. VAR no es ancho numérico. Corredor compuesto no es un Asset; relaciones entre networks independientes conforme CONTEXTO. Ciclovía contraflujo excepcional (franja pintada acotada 0.3, no sumar pintura), paradero como tratamiento localizado, no sección uniforme; registrar isla física/útil, rampa y cruce, estado nativo. BRT sección troncal 4.0×2+1.0×2 proyecto vs estación no acotada. No implementar esquema ni alterar decisiones vinculantes.

### Actualización v1.13 (regla de PW vinculante; estructura de datos propuesta)
La elevación gobierna la aplicabilidad del mínimo PW. No usar validador universal PW≥1.5: Ground/Slope sí, Elevated/Bridge/Tunnel no; no negativo y PW<HW como coherencia geométrica, sin inferir aceptación de PW=0 por el motor. Grava predeterminada de PW autopista solo Ground; pavement (Map Theme) predeterminado E/B/S, Tunnel según diseño (P80 v1.63). En D/E/G/F/V considerar geometría y elevación de apoyos y entradas según WF-38/39. Candidatos de campos, no esquema aprobado: referencia de soporte/portal, clase, elevación elegible, donante/DLC, dimensiones físicas/huella, gálibo, posiciones, separación longitudinal y marco de referencia, reglas de selección/colocación/flags y evidencia; distinguir pieza asociada a segmento/nodo de sección transversal. No inventar nombres de campos de CS1. Ciclovía preexistente documentada: registrar contexto, fuente, condición histórica/existente, diferencia respecto a norma actual; no marcar conformidad automática. BRT genérico con referencia COSAC; réplica exacta de estación diferida. Fig.81 desvío posterior: referencia documental excluida del catálogo funcional, no candidato. WF-19 decide estructura definitiva.

### Propuesta v1.14 — double-decker y ámbito estatal AU (no ratificada)
WF-38 investiga estructura de doble tablero, no asumir que una sección o prefab implica dos redes. Campos candidatos conceptuales: referencia independiente de cada tablero/red y elevación, anchos, cotas verticales de rasante/intradós y canto, gálibo entre niveles e inferior, soporte común o independiente, huella/colisión, conexión y transiciones, dependencia/donante y evidencia funcional/visual. No inventar nombres de campos CS1. En perfiles AU guardar ámbito (nacional/WA/QLD/local), edición y base referenciada por suplemento, NDD/EDD/DE y condiciones, dimensiones fuente vs nominales; separar arcén izquierdo/derecho en sentido de marcha de PW simétrico. Ancho entre bordillos distinto de W. WF-19 decidirá contrato definitivo.

### Propuesta v1.15 — geometría AU y holguras (no ratificada)
Registrar número de lanes en sección y nariz, arcenes izq/der según sentido, offsets calculados, contexto longitudinal y fuente; E igual no implica G. En caminos/aceras/andenes distinguir superficie física, paso libre, zonas laterales y holguras no incluidas. Separar ancho agregado de bus+bici y reserva tranviaria de componentes funcionales. Para barrera registrar offset desde borde de lane, ancho físico, working width/deflexión según sistema y condiciones; no doble conteo con arcén, mediana o PW; no promesa de simulación de contención. No aprobar esquema hasta WF-19.

### Propuesta v1.16 — JP (no ratificada)
Registrar clase y elegibilidad ordinaria/pequeña, prohibiciones de acceso y contexto reducido (art.5/27/28), sección normal/localizada y vehículo de diseño separado de lane. Marca chevrón: ancho gráfico original, longitud, repetición, referencia lateral y función visual vs espacio útil/compartido, sin lane extra automático. Center strip agregado vs banda y neta; ramal vs troncal y contexto peaje/manual/fecha. No equiparar velocidad legal, diseño y valor editor. WF-19 decide esquema definitivo; PW por elevación intacto.

### Propuesta v1.17 — JP (no ratificada)
Guardar sección fuente y adaptación separadas, ancho agregado real vs módulo zonable, número de carriles, ubicación bici C/PW, dirección y carácter transitorio de pista bidir, gráfico vs ancho útil. Stopping temporal no se convierte automáticamente a parking ni duplica lane; registrar lado y configuración de sección longitudinal A/B/C. Para enlace JP14 distinguir acera sin cota, C calzada+arcenes, contexto regional y exclusión de réplica exacta aún no ratificada. LRT concepto visual/estudio vs ejecutado. WF-19 decide esquema, sin campos internos de CS1 inventados.

### Propuesta v1.18 — IT (no ratificada)
Guardar ámbito obra nueva/adecuación/existente/proyecto, clase, nota y fecha de vigencia; proyecto normativo no vigente separado. Pista 2.50 agregado y 1.25 fuente vs 1.2 truncado o 1.3 A elegido (2.6); no usar ancho agregado como dos lanes exactos; marcas incluidas, separador independiente. Corsia potencialmente compartida, contraflujo, zona y tratamiento nodo separados. Accesibilidad ancho útil/obstáculo/altura y ensanchamiento longitudinal, plaza reservada longitud, no inferir operación. TPL reservado/mixto/privado sin doble conteo; PW derivado 2.85 no redondear ni subdividir en nominales imposibles. WF-19 decide esquema, WF-05 funcionalidad.

### Propuesta v1.19 — IT accesibilidad y ámbito (no ratificada)
[IT §12](perfiles/IT/INVESTIGACION_IT.md): distinguir pista propia/reservada DM557 de corsia 12-bis potencialmente mixta, y estado normativo (en vigor/no adoptado/proyecto) con fecha de consulta. Registrar ancho útil, obstáculos, altura libre, desnivel vertical, pendiente longitudinal/transversal, descansos/maniobras localizados y orientación de plaza accesible; no convertir altura 0.025 a ancho nominal ni plaza reservada en área 3.20 a ancho longitudinal. Mantener 2.50 fuente/2.6 A y P13; no ratificar esquema, no doble conteo de lane compartido.

### Propuesta v1.20 — DE (no ratificada)
[DE §12](perfiles/DE/INVESTIGACION_DE.md): clase EKA/EKL/RQ y posición lane, tramo ordinario/adelantamiento, sentido Q1–4, envolvente pavimentada vs ancho entre marcas (RQ9), mediana pintada vs neta y bandas por elevación. Guardar anchura útil vs envolvente con marcas/protección, referencia mínima/normal y adaptación deliberada A distinta de P13; buffer parking incluido en franja multifunción, acera total/útil, profundidad refugio transversal vs longitud paralela, espera/parada vs andén. No inventar campos internos CS1; WF-19 decide.

### Propuesta v1.21 — US (no ratificada)
[US §8](perfiles/US/INVESTIGACION_US.md): convención de mediana fuente (incluye o excluye hombros, punto de medida), valores original/exacto/P13, arcenes mínimo/objetivo, rampa curbed/uncurbed y barrera/estructura. Pista bidir ancho agregado/individual/útil, resguardo y buffer sin doble conteo. Yield espacio compartido único, alley y shared court corredor libre integrado, no inventar lane o comportamiento. MGS/SSCB altura y huella distintas de deflexión, offset y anchura de trabajo; mph fuente y speed nominal separado. WF-19 decide.

### Propuesta v1.22 — ES (no ratificada)
[ES §11](perfiles/ES/INVESTIGACION_ES.md): distinguir mediana/terciana, arcén origen de ramal y semiplataforma separada; clase anchura trabajo W1–8 distinta W red, huella, deflexión y nivel contención. Ciclo ancho útil + separación + resguardo, separador dentro de franja sin doble conteo; estructuras longitud/gálibo libre, cotas verticales independientes de P13; estación envolvente total vs andén. Fecha efectiva frente a publicación normativa. WF-19 decide.

### Disposición de alcance v1.23 (no ratificación de esquema)
WF-02 cerrado; perfil de trabajo no equivale a asset aprobado. Proponer registrar por subtipo alcance admitido/diferido, decisión de alcance y condición de reincorporación, separados de evidencia y estado funcional: JP réplicas NEXCO/Shuto diferidas, IT nuevas corsie diferidas; genéricos JP/pistas tradicionales IT admitidos. No inventar dimensiones faltantes. WF-19 sigue abierto y bloqueado por WF-05; N/S/W en WF-12. CONTEXTO prevalece.

## Adenda nativa v1.24 (candidatos WF-19, no esquema ratificado)
[WF-05 investigación §§1–7](nativo/INVESTIGACION_WF05.md): separar Component (franja física única) y Lane (0..N registros con relación al mismo componente/intervalo, incluso None auxiliar, Width=0 permitido para soporte observado; distinguir overlay intencional de conflicto). Lane: conservar LaneIndex del donante, valores brutos LaneType/VehicleType/Direction/FinalDirection/StopType/Position/Width/VerticalOffset/SpeedLimit; tipos combinados o desconocidos, sin inventar decodificación. Añadir candidatos Stop Offset/Allow Connect/Center Platform/Use Terrain Height/Elevated como pendientes, no rellenar por defecto. Distinguir rango físico, útil y registro de lane; validar diseño ARN, no mutar donante ni usar anomalías para autorizar excepciones. AI/red/nodo: ConnectGroup red vs nodo, DirectConnect, m_canCrossLanes, m_setVehicleFlags, referencias elevación separadas; flags props lane/start/end requeridos/prohibidos distintos de mesh Forward/Backward y nodo. PropPlacement XYZ relativo a lane según documentación comunitaria, conservar marco y orientación; no asumir fórmula espejo universal. DLC del donante/servicio/recursos/dependencia final con evidencia separada, None fuente no equivale a base game. Guardar estado de evidencia observado/documentado/adaptación/no acreditado distinto de CompatibilityRecord de validación. No ratificar esquema ni permitir solapes arbitrarios.

## Adenda nativa v1.25 (propuesta, no esquema ratificado)
[WF-05 §10](nativo/INVESTIGACION_WF05.md): añadir a Lane dos selectores independientes de categoría vehicular (nombres internos pendientes), resumen bruto Bus/Mixed/None y lista de categorías seleccionadas/no seleccionadas con indicador de completitud y evidencia por donante/lane/elevación. Mixed no es máscara reproducible, None observado no es null desconocido. No inferir permisos efectivos de la lista ni de VehicleType. Taxi categoría candidata, no exclusividad validada. Center Platform booleano y Stop Offset numérico independientes, ambos nullable por falta de evidencia; conservar false/0 observados en Medium Road Tram lane 10 sin propagarlos a 2/3. Usuario confirma dependencias DLC de familia; preservar separación de DLC por donante/servicio/recurso/asset final. WF-19 sigue bloqueado, sin aprobar esquema.

## Adenda nativa v1.26 (propuesta, no esquema ratificado)
[WF-05 §11](nativo/INVESTIGACION_WF05.md): campos Stop Offset 0 y Center Platform true confirmados por usuario para lanes peatonales 2/3 de Medium Road Tram. Lane 10 conserva 0/false. Parámetros solicitados compartidos entre niveles salvo paradas. Candidato a configuración base compartida (LaneType/VehicleType, categorías vehiculares, permisos/Allow Connect consultados) con valores de parada específicos de cada elevación (StopType, Stop Offset, Center Platform); conservar evidencia, null desconocido, overrides explícitos y diferencias originales por prefab. No heredar geometría, offsets físicos, props, flags, AI ni crear niveles inexistentes por esta aclaración. No completar Mixed ni garantizar funcionalidad. WF-19 desbloqueado, esquema sigue pendiente de aprobación.

## Adenda WF-08 v1.27 (no ratificada)
[Biblioteca propuesta §§1–8](componentes/BIBLIOTECA_WF08.md). Candidatos conceptuales, no entidades/IDs/campos aprobados: distinguir definición de pieza de colocación, zona física disjunta de overlay, marca puntual/continua, barrera integrada de network auxiliar, tratamiento localizado de sección uniforme; conservar marco de referencia, huella física, ancho útil, offset, ancho de trabajo/deflexión, límites de evidencia, origen y dependencia. No asumir que dimensiones o parámetros de carretera aplican a DecorationWallAI. P17–P20 pendientes; WF-19 sigue disponible e independiente. No añadir tablas ni validar esquema antes de HITL.

## Adenda WF-08 v1.28 — insumos vinculantes, representación no ratificada
P17–P20 aprobadas en alcance conceptual según [resolución](tickets/WF-08.md). Las ecuaciones y validadores v0 se aplican a carreteras, no automáticamente a redes auxiliares independientes: un solo nivel, W<8 admitido, envolvente y restricciones propias. WF-19 debe decidir cómo representar alcance/validadores y nivel único sin presuponer Ground, ni rellenar campos de carretera no aplicables con cero. Separar reutilización de definición de pieza, colocación/selección predeterminada, identidad del asset y posibilidad de sustitución: árboles nativa, otros props dinámica solo con mods según usuario; núcleo no depende de mods. Evaluar cómo conservar huella, ancho útil, superposición visual intencional, conflicto físico y medida desconocida; no convertir faltante en cero. No se aprueban entidades, campos, IDs, enums, formato, persistencia, N/S/W ni dimensiones por esta adenda.

## Propuesta consolidada WF-19 — v1.29 (pendiente HITL)
[Contrato maestro v0.1](datos/CONTRATO_WF19.md) organiza las adendas anteriores en entidades lógicas, relaciones, reglas, faltantes, persistencia y versionado. P21–P26 pendientes; SQLite/JSON/Excel y revisión explícita son recomendaciones no ratificadas. CONTEXTO prevalece, no hay esquema implementado.

## Resolución WF-19 v1.30 y extensión visual pendiente
[Contrato maestro §9](datos/CONTRATO_WF19.md) prevalece: P21–P26 aprobados, modelo lógico y SQLite/JSON/Excel con revisión y validación; no esquema físico aprobado. Los nombres y tablas anteriores siguen ilustrativos. No ratificar N/S/W. Nuevo requisito expreso de thumbnail 109×100, tooltip 492×147 y snapshot mínimo 1×1. [WF-40](tickets/WF-40.md) decidirá su diseño; considerar imagen derivada vinculada a asset/revisión y plantilla versionada, referencias de salida y obsolescencia, sin ratificar estructura ni decidir BLOB vs archivo. No duplicar datos de carretera para imágenes.

## Adenda visual v1.31 (alcance confirmado, diseño pendiente)
[WF-40](tickets/WF-40.md): imágenes de identificación por asset publicable (network, prop, decal), no por nivel ni colocación. Una representación semántica común, dos plantillas de composición como propuesta; thumbnail estética vanilla y tooltip esquemático, misma información esencial y sin velocidad ni elevaciones. Candidatos a referencia de entrada visual de prop/decal, revisión de plantilla/salida y agrupación de carriles derivada exclusivamente para visualización. No añadir tablas, campos obligatorios ni mutar geometría; no confundir imagen de identificación con textura funcional. WF-19 permanece cerrado.

## Adenda visual v1.32
P32–P34 aprobadas con matices según [WF-40](tickets/WF-40.md). El thumbnail isométrico/axonométrico y tooltip de perspectiva pendiente comparten semántica de P33; no velocidad/elevación. Posible normalización únicamente gráfica y agrupación sin modificar datos maestros; pendiente P36. P35 propone referencias visuales de prop/decal por identidad/revisión, fuente conocida y tipo de entrada (malla/material, imagen, patrón, silueta fiable, pendiente), generación y override trazables por salida; no ratificar esquema físico ni asumir archivos disponibles. No reabrir WF-19.

## Adenda visual v1.33
[WF-40](tickets/WF-40.md): P35/P36 aprobadas; fuentes gráficas existentes y normalización exclusivamente de representación. Preset Blender externo propuesto (revisión de plantilla, cámara/iluminación y referencia a render), no obligación ni dependencia de ejecución del núcleo. Tooltip frontal tipo Streetmix candidato, franja semántica derivada de configuración, sin duplicar datos, sin cambiar geometría real. P37/P38 pendientes. No añadir DDL ni reabrir WF-19.

## Adenda visual v1.34
P38 aprobada en alcance externo. [WF-40](tickets/WF-40.md) distingue origen funcional del prop (no modificar) y centro/escala de encuadre derivados de extensión visible proyectada; parámetros de plantilla por formato/familia son candidatos de presentación, no geometría del asset ni nuevos campos ratificados. P37 pendiente: líneas derivadas de marcas reales, banda en planta no añade ancho, barrera integrada vs auxiliar independiente con plantilla propia. No duplicar fuente maestra de geometría, marcas y función; no ratificar DDL ni reabrir WF-19.

## Adenda visual v1.35 — WF-40 resuelto
P37/P38 aprobadas, [resolución WF-40](tickets/WF-40.md). Salidas derivadas de la misma semántica, no geometría duplicada. Plantilla carretera frontal+planta y auxiliar longitudinal+perfil, thumbnail axonométrico, props/decals desde entrada visual acreditada. Conservar origen funcional y centro de encuadre derivado; normalización gráfica no persiste como dimensiones reales. Revisiones, obsolescencia y overrides trazables; aún no DDL ni almacenamiento físico de imagen decidido. WF-20 disponible, refinamiento de códigos, tipografía y microcomposición en prototipo, sin reabrir WF-19 ni ratificar N/S/W.


## Adenda v1.36 — flujo WF-20 propuesto
[Flujo](prototipo/FLUJO_WF20.md) ilustra edición de componentes y diagnóstico por nivel, revisión del asset, imágenes obsoletas y simulación de importación por revisión. Modelo conceptual WF-19 intacto; implementación HTML de demostración no constituye esquema físico ni decisión tecnológica. Pendientes P39–P43; no inferir parámetros nativos ni aprobar N/S/W.


## Adenda v1.37 — revisión del editor
P39–P43 aprobadas (Windows personal, importación Excel y regeneración por lotes MVP). Propuestas P44–P47 en flujo WF-20 §7: perfiles predimensionados de barrera, cotas físicas verticales independientes del VerticalOffset nativo, lanes auxiliares para props y adaptación de niveles desde Ground dentro del mismo asset con excepciones explícitas. No DDL ni cotas ratificadas; no sumar lanes/props superpuestos al ancho físico.

## Adenda v1.38 — candidatos de interacción, no nuevos campos ratificados
[Flujo WF-20 §8](prototipo/FLUJO_WF20.md): perfil de barrera reutilizable y colocación/orientación independiente, cota física relativa y desnivel derivados separados de VerticalOffset nativo, soporte auxiliar de props no sumable al ancho físico y vínculo de base por rol/instancia con diferencias explícitas para adaptación Ground. Distinguir parámetros compartidos ya aprobados y datos específicos de parada; no imponer herencia geométrica o de props/flags/AI. Ejemplos no ratificados, sin DDL ni modificación del contrato maestro aprobado. P44–P47 siguen pendientes.

## Adenda v1.39 — decisiones de interacción ratificadas y cota pendiente
[Flujo §9](prototipo/FLUJO_WF20.md): P44 perfil documentado de cualquier sistema de protección con ámbito y colocación por familia/nivel; P46 lane auxiliar opcional y PropPlacement con parámetros de NetInfo_LaneProps.tsv (XYZ, Angle, SegmentOffset, RepeatDistance, MinLength, CornerAngle, Probability, ColorMode, flags de lane/inicio/fin), sin añadir ancho físico; P47 adaptación por diff explícito antes de aceptar. P45 referencia local acera=0, calzada con bordillo negativa, autopista superficies base=0, sin bordillo; h fijo ordinario 0.15 m solo propuesta. Mantener cota física, desnivel, VerticalOffset y elevación global separados. No DDL ni modificación del contrato maestro; conservar incertidumbres y evidencia.

## Adenda v1.40 — cota física ordinaria ratificada (P45)
Regla conceptual para representación y cálculo: h ordinario fijo=0.15 m; Y local acera y mediana elevada ordinaria=0.00 m; Y local calzada urbana con bordillo, parking en calzada y mediana pintada=−h; autopistas sin bordillo, superficies base=0.00 m en todos sus niveles aplicables. El desnivel es diferencia física entre superficies; no suma ancho de bordillo integrado ni se trunca por P13 (regla de anchos). Cotas de perfiles especiales, andenes y ciclovías segregadas según evidencia, no inferir datum de otras vías sin acera/bordillo. Mantener cota física local independiente de VerticalOffset bruto y elevación global; no conversión automática. No DDL, no modificar contrato maestro ni valores nativos de donantes. [Flujo §10](prototipo/FLUJO_WF20.md) sustituye propuestas de P45 de adendas anteriores.

## Adenda v1.41 — representación demostrativa
[Flujo §11](prototipo/FLUJO_WF20.md) documenta HTML v0.2: ID de instancia en memoria, perfiles con evidencia incompleta explícita, cotas Y físicas separadas de offsets, capas auxiliares no sumables a W, propuesta de adaptación con revisión y conflictos. No constituye DDL ni altera contrato maestro WF-19; sin inferir permisos, paradas o anchos útiles.

## Adenda v1.42 — adaptación y escena gráfica demostrativas
[Flujo §12](prototipo/FLUJO_WF20.md): v0.3 usa ID de instancia y baseline de propuesta por destino para conservar divergencias; proyección Ground → Elevated/Bridge sustituye vegetación por franja dura candidata del mismo ancho. Cualquier cambio se previsualiza y acepta; errores geométricos permanecen como borrador. Superposición monorail no agrega W ni implica gálibo/offset; tram y coche apilados son roles de misma franja. Tooltip usa escena de sección y planta del snapshot Ground; no cambia contrato maestro WF-19 ni DDL. Sin copia automática de props, offsets o paradas.

## Adenda v1.43 — autoridad de C, superficie y roles
[Flujo §13](prototipo/FLUJO_WF20.md) precisa P45/P47. En el mismo asset, la geometría de C deriva de Ground por identidad estable y orden, con proyección por nivel y sin edición local; PW permanece geometría local y admite propuestas por diff. La revisión de Ground propaga C de forma automática (no preview adicional). Distinguir material continuo del network gravel a Y=0 de roles funcionales por lane; ciclovía Y=0 en ambas zonas; separador ciclista ancho y mediana pintada ancha tienen ancho físico propio sin lane, mediana dura/hormigón como tipo independiente. No DDL ni alteración del contrato maestro WF-19; documentar futuras reglas de migración de referencias huérfanas y excepciones, sin deducir offsets nativos ni paradas de geometría.

## Adenda v1.44 — tipología, proyección por nivel y vistas
P48–P53 aprobadas; [flujo §§14–15](prototipo/FLUJO_WF20.md) es referencia del comportamiento. Distinguir tipología constructiva a nivel asset de familia/función, zoning, superficie base por elevación, componente físico, lane y decoraciones. Gravel no es tipo de lane ni flag suficiente; transformación material derivada sin cambiar identidad o rol. C geométrica hereda automáticamente Ground, PW simétrico propio del nivel. Suprimir árboles/césped internos en derivados sin cambiar ancho de C. Monorail es superposición estructural centrada X=0 del asset; selección soporte por huella/espacio documentado y compatibilidad del nivel, no centro de componente. Representaciones editor (capas técnicas) y CS1 (filtro identificativo) derivan de revisión común; no mostrar props ordinarios de carretera en thumbnail/tooltip; no afecta salidas de props independientes. P54–P57 propuestas (alcance gravel, material/activación por nivel, continuidad monorail, parámetros locales y huérfanos), no decisiones ni DDL. No modificar contrato maestro WF-19 ni ratificar N/S/W.

## Adenda v1.45 — separación de superficies y exclusión de paradas en derivados
[Flujo §16](prototipo/FLUJO_WF20.md): P54–P57 ratificadas. Tipología gravel a nivel asset, superficie por nivel y material del sistema estructural son dimensiones semánticas distintas; dos carriles vehiculares ordinarios, excepción documentada >2. No derivar límites estructurales de esa restricción de catálogo. Monorail integrado impide habilitar Slope/Tunnel en ese asset; mantener explícita la topología de conexión. Bloqueo de C geométrica no impide offsets/props locales compatibles ni modifica parámetros compartidos WF-05. **Paradas exclusivas de Ground** prevalece sobre interpretaciones de paradas específicas en todos los niveles en §§ y adendas históricas; distinguir configuración de parada de lane de transporte, datos de donante originales y estado no aplicable. En derivados no generar parada activa ni sus props exclusivos; no asumir valores nativos de StopType, Stop Offset o Center Platform por defecto, ni falsificar datos observados. Mantener huérfanos por ID para resolución explícita; no borrar silenciosamente. P58 pendiente: adaptación física de instalaciones dedicadas de parada sin cambiar C. No DDL ni cambios retroactivos al contrato histórico WF-19.

## Adenda v1.46 — P58
Infraestructura física de parada separada de función activa y props asociados. Derivados conservan huella de Ground dentro de C, sin redistribución ni alta automática de lane; andenes/islas pasan a franjas duras no destinadas a parada, bahías a franja neutral o función compatible documentada; si no hay transformación definida, diagnóstico. Solo Ground tiene paradas activas. No inventar valores nativos de desactivación. Mantener registros locales huérfanos hasta resolución explícita. [Flujo §17](prototipo/FLUJO_WF20.md). No DDL ni cambios retroactivos a WF-19.

## Adenda v1.47 — arquitectura candidata (no DDL)
[Flujo §18](prototipo/FLUJO_WF20.md) propone dominio independiente, servicios de edición/proyección/validación, persistencia SQLite transaccional, intercambio JSON/XLSX/CSV y escena semántica derivada con proyecciones gráficas según propósito. No duplicar geometría como estado de render ni cambiar autoridad de Ground/PW o datos nativos. Dependencia de imágenes respecto a revisión de asset/plantilla/fuente visual, según WF-40/P42. P59/P60 pendientes, sin selección tecnológica definitiva ni alteración de WF-19.

## Adenda v1.48 — tecnología ratificada y cierre de prototipo
P59 aprueba Python + PySide6/Qt Widgets, SQLite, openpyxl y render independiente según [flujo §§18–19](prototipo/FLUJO_WF20.md). P60 acepta suficiencia de especificación sin v0.5. Modelo conceptual WF-19 permanece vigente, no DDL ni cambios de contrato. Revisión de asset, escena semántica, plantilla y fuentes visuales separadas; corpus PNG de referencia no equivale a geometría, malla ni fuente de datos maestra. Calibración inicial documentada, microcomposición y biblioteca SVG quedan para diseño/implementación. WF-20 cerrado.


### Propuesta WF-04 v1.49 — nomenclatura (no ratificada)
Ver [ronda P61–P65](tickets/WF-04.md). ID permanente neutral AS-secuencia, código descriptivo mutable generado desde atributos, título público en inglés, perfil(es) y alias separados, referencia externa de publicación independiente. Colisión descriptiva no implica identidad ni equivalencia. No cambiar contrato conceptual WF-19 ni crear DDL.

## Adenda v1.50 — ratificación parcial de nomenclatura
P61–P63: AIN marca única, ID AS-000001 secuencial neutral y permanente, código descriptivo derivado/mutable con alias y control de colisiones. No usar código como PK ni deduplicar por coincidencia. Perfiles como relaciones explícitas, propuesta `PE+US` como proyección legible pendiente P64; no usar SHARED aislado. P65 pendiente W condicional en título, W físico sigue en datos y representaciones acordadas. Ver [WF-04 ronda 2](tickets/WF-04.md). No DDL ni alteración de contrato WF-19.

## Adenda v1.51 — identidad definitiva
[P61–P65 ratificadas](tickets/WF-04.md): ID AS secuencial global inmutable, código mutable con alias y control de colisiones, identidad independiente de marca, región, ancho y revisión. Conjunto regional explícito ordenado con `+` en proyecciones legibles, derivado de relaciones acreditadas. No usar SHARED aislado ni inferir EU. Título público inglés con W físico condicional; W en datos, código e imágenes de redes según P33. Coincidencia de código no implica identidad; equivalencia WF-10. Sin DDL ni cambio retroactivo del contrato WF-19.


## Adenda v1.52 — economía y ruido, propuesta de precisión WF-18 (no DDL)
[Informe WF-18 §§2–5](nativo/INVESTIGACION_WF18.md). Economy: magnitud por prefab donante y sección/nivel objetivo, no por lane; clase AI y clase declarante si conocida, nombre de campo, valor bruto/tipo/unidad, estado por magnitud (cero observado distinto de ausente/error/no aplica), origen/version/build/DLC/mods, evidencia, valor objetivo separado, método/donantes/dominio/revisión e incertidumbre. Separar valor de Asset Editor y UI de juego (unidad, contexto, precisión, factor de conversión acreditado), nunca rellenar el bruto a partir de UI. Compartir observación únicamente por identidad del prefab origen; no heredar coste/ruido por nivel ni por clase. Magnitudes de ruido independientes, sin dB, y speed nominal por lane según WF-16; no truncar economía o radio por regla P13. Cambio de geometría/AI/nivel marca adecuación del valor como pendiente de revisión, no borra evidencia ni recalcula automáticamente. Ficha final no presenta desconocidos como valores listos; exportación diagnóstica explícita y criterio final en WF-11. Propuesta conceptual pendiente de evidencia; ningún esquema físico ni dato maestro creado.

## Adenda v1.53 — evidencia AI recibida (WF-18, sin DDL)
[Cotejo](nativo/COTEJO_AI_WF18.md): unir por PrefabName exacto y referencia de corpus, no por LoadedIndex. Conservar observación de campo y getter por separado: getter cero con campo ausente no equivale a cero observado del campo. Tipos Int32 para construcción, mantenimiento y acumulación, Single para radio en campos presentes. Los datos fuente son del entorno exportado, metadata pendiente. No aprobar conversión UI ni extrapolación global. Mantener método, dominio y revisión por magnitud; sin cambios P21–P26.

## Adenda v1.54 — resolución WF-18 (sin DDL)
[Cotejo §7](nativo/COTEJO_AI_WF18.md) y [resolución](tickets/WF-18.md): procedencia completada con distinción entre datos de máquina y declaraciones del usuario. Mantener evidencia original externa, hash, build, entorno, DLC declarado y mods declarados; no equiparar alcance declarado a inventario verificado. Adoptar valores brutos observados de donante equivalente; registrar adaptación/interpolación por magnitud y dominio, y pendiente explícito si insuficiente. Valor UI desconocido/provisional separado, sin conversión ratificada ni exportación de hipótesis como dato listo. Sin cambios P21–P26 ni esquema físico.

## Adenda de investigación WF-38 v1.55 (no ratificada)
[Informe §§3–4](nativo/INVESTIGACION_WF38.md): soporte reutilizable y asignación por red/nivel/rol nativo/campo, fuente y estado; referencia BuildingInfo separada de tipo físico, bounds locales de mesh separados de huella a cota y envolvente de colisión, ancho/alto/profundidad de columna/cabezal, separación transversal, gálibos, offset/orientación, colocación nodo/segmento y distancia longitudinal observada. Middle Pillar no implica mediana; Double Length no es dos tableros. Doubledecker: ancho, rasante/intradós/canto y conexiones por tablero/red, relación común o independiente, modo, soporte, huella y evidencia visual/funcional, no sumar anchos ni asumir segundo nivel funcional. Sin cambio del contrato WF-19 ni DDL; pendientes dimensiones y referencias nativas.

## Adenda WF-38 v1.56 — investigación suficiente, sin DDL
[Cotejo](nativo/COTEJO_PIERS_WF38.md): referencias de soporte por prefab/nivel/campo/índice de array, rol y estado; referencia nula no equivale a Empty Pillar, ni ausencia de coincidencia a ausencia de apoyo. Bounds min/max locales y derivados separados de m_size, m_collisionHeight, huella, colisión, gálibo y separación efectiva. No inferir forma/selección por nombre, ni aplicar offsets como gálibos. Doble tablero mantiene geometría y conexiones propias por tablero; opciones pendientes. No altera P21–P26 ni ratifica esquemas.

## Adenda WF-39 v1.57 — entradas y transiciones
[Informe](nativo/INVESTIGACION_WF39.md) §5: candidatos de campos, no DDL: rol de portal/trinchera, sección C/PW/W, ancho/altura libres y huella/espesor, rasantes/pendiente/longitud horizontal/retranqueo, marco de coordenadas, flags, nodo/segmento/prop/red independiente y compatibilidad de extremos. Separar campos nativos m_maxHeight, m_terrainStartOffset, m_maxSlope, m_segmentLength de magnitudes de diseño; conservar observados vs pendientes. C autoritativa Ground, PW local simétrico, paradas solo Ground con huella, monorail sin S/T y demás reglas intactas. Soporte Doubledecker básico opcional para redes superpuestas mediante mods, no doble carretera funcional vanilla. No alterar contrato WF-19.

## Actualización v1.58 — WF-06 en curso
[WF-06 propuesta](secciones/PROPUESTA_WF06.md): separar composición funcional, módulo físico, jerarquía y variantes laterales. Ejercicios C/PW/W candidatos; no cambios de contrato, DDL, IDs ni ratificación N/S/W.

## Actualización v1.59 — WF-06 ratificado
[Resolución](tickets/WF-06.md): conservar distinción jerarquía funcional, composición y W; clasificaciones superponibles sin duplicar por etiqueta. W8 con bici o parking unilateral candidato condicionado, simetría PW total sin exigir simetría de reparto interno, parking C. No cambiar DDL, IDs, contrato de datos ni ratificar N/S/W; selección de catálogo en WF-10.

## Actualización v1.60 — propuesta WF-07
[Propuesta](secciones/PROPUESTA_WF07.md) mantiene contrato vigente; distinguir acceso/función, división, sentido, mediana neta y bandas, arcenes, calzada independiente y conexión contextual. Ningún nuevo campo ni esquema ratificado.

## Actualización v1.61 — WF-07 ratificado
[Resolución](tickets/WF-07.md): mantener separación entre composición asimétrica, barrera física integrada, espacio de sección y personalización opcional posterior mediante IMT. La variante sin barrera integrada no implica ausencia de mediana, arcén ni reserva. No convertir IMT en requisito ni confundir un añadido gráfico con comportamiento nativo. No se aprueba campo nuevo, DDL, identificador, perfil N/S/W ni dimensiones definitivas; contrato WF-19 intacto.

## Actualización v1.62 — WF-09 en curso
[Propuesta WF-09](secciones/PROPUESTA_WF09.md): separación de envolvente W/C/PW, ancho útil, estructura, huella, gálibo, materiales y transición por extremos; no campos nuevos ratificados ni DDL. Contrato WF-19 intacto.

## Actualización v1.63 — WF-09 ratificado
[Resolución](tickets/WF-09.md): distinguir PW geométrico local y superficie predeterminada (Map Theme pavement E/B/S, grava de autopista solo G), C heredada, trinchera Slope con muros laterales, tipologías estructurales y dimensiones independientes, aplicabilidad y continuidad por nivel. No imponer cinco niveles ni equiparar geometría válida con compatibilidad nativa. Sin DDL ni nuevos campos ratificados; contrato WF-19 intacto.

## Actualización v1.64 — WF-12 en curso
[Propuesta](secciones/PROPUESTA_WF12.md): N/S/W como relación contextual diseño/regla según WF-19, W físico independiente, anchos por posición y modo, no promedio ni PK. Etiqueta pública si aplicable y no ambigua; propuesta pendiente P87–P94, sin nuevos campos/DDL ni modificaciones de contrato.

## Actualización v1.65 — política N/S/W y ancho vehicular uniforme
[WF-12](tickets/WF-12.md) cerrado. N/S/W contextual por diseño/regla/región, W físico separado; no PK ni duplicación por etiqueta. El ancho nominal de diseño de todos los carriles vehiculares de cada carretera debe coincidir, incluidos bus/trolebús/tranvía integrados y auxiliares; incompatibilidad excluye el candidato, sin ampliar solo un carril. Distinguir dato nativo crudo y dimensión fuente por posición (pueden ser diferentes) de diseño AIN uniforme; no normalizar evidencia ni promediar. Validación lógica de igualdad y compatibilidad en diseño/promoción, no restricción universal de cada registro crudo Lane ni de componentes no vehiculares/overlays. Anchos propios para modos exclusivos según requisitos. Conservar diagnóstico, motivo de exclusión/adaptación y fuente conforme a WF-19, sin introducir columnas/DDL ni cambiar el contrato físico. WF-10 aplica D/E/G/F/V y selecciona catálogo.


## Actualización v1.66 — insumo WF-10
Propuesta pendiente en `catalogo/PROPUESTA_WF10.md` §§5–6: evaluación D/E/G/F/V, membresías N:M y donantes por función/nivel, sin cambiar contrato ni crear IDs/DDL. Las reglas ratificadas WF-19/04/12 siguen vigentes.

## Adenda v1.67 — DLC y catálogo
P95–P100 y P102 ratificadas, sin DDL. Identificar explícitamente cada DLC requerido por asset, distinguiendo dependencia final, autoría, donante, servicio y recursos, con evidencia y estado conocido/desconocido/no aplica; None del volcado no acredita Base Game. P101 pendiente, no asignar compatibilidad automática.

## Adenda v1.68 — Alcance funcional ratificado
Aplicar [P101](catalogo/RESOLUCION_P101.md) por comportamiento y candidato; distinguir sí/no/visual/condicionado/mod/edificio, evidencia del usuario frente a prueba en juego, y dependencias DLC/mod/edificio concretas de uso frente a autoría. No traducir ausencia de dato en compatibilidad. PW positivo; ciclovía sin serpenteo intrasegmento; validar ancho uniforme y restricciones anteriores. No DDL ni nuevas columnas físicas.


## Adenda v1.69 — referencias visuales
[WF-03 §6](nativo/INVESTIGACION_WF03.md) lista conceptual para documentar referencias por nivel y pieza, malla/material/shader, flags, entorno, cota física frente a offsets nativos, máscara/UV y marca, lane prop, revisión/fuente/evidencia y estado. No confundir datos brutos con decisiones AIN ni equivalencia V por nombre de material. Mantener contrato WF-19 sin nuevos campos físicos/DDL; faltantes explícitos.

## Adenda v1.70 — evidencia de Slope
Ver [anexo geométrico](nativo/ANEXO_SLOPE_MODELO.md): distinguir geometría estructural y calzada, perfil longitudinal de muros y tramo cubierto; referencias y medidas de malla no equivalen a W/HW/PW, pendiente de rodadura o gálibo efectivo. Sin cambios al contrato conceptual WF-19.

## Aclaración v1.71 — Slope AAH
Modelo personalizado AAH (W8/HW4), Bézier de referencia 64 m × 12 m, transición Slope automática de un único segmento sin nodos intermedios según el autor; conservar registros de nodo de donantes y distinguirlos de nodos físicos internos. No universalizar cotas ni inferir PW/C de la malla. Ver anexo v1.71.
Sin reapertura de tickets ni modificación del contrato conceptual WF-19; 39/40 cerrados, WF-11 disponible.

## Insumo v1.72 — WF-11 pendiente
[Propuesta de entrega](entrega/PROPUESTA_WF11.md) define criterios lógicos candidatos de promoción, alcance de ficha y manifiesto, registro de compatibilidad/revisión y obsolescencia selectiva; no DDL ni modificación de contrato WF-19. P103–P110 pendientes, conservar seis estados. No exigir valores inexistentes ni confundir publicación con evidencia de juego; política de publicación P109 pendiente.

## Adenda v1.73 — WF-11 ratificado
[Resolución P103–P110](tickets/WF-11.md) vinculante: registrar estado de producción con confirmación manual, evidencia y revisión; diagnósticos por criterio/ámbito, compatibilidad por comportamiento/nivel/revisión, dependencias específicas, referencias visuales/plantilla y obsolescencia selectiva. Exportaciones con manifiesto, revisión y diagnóstico; preservar historial y publicación independiente. Publicación pública exige validación real de la revisión en CS1. Se mantiene contrato conceptual WF-19, no DDL ni columnas físicas nuevas aprobadas. Datos desconocidos no equivalen a cero, ninguno o no aplicable.
