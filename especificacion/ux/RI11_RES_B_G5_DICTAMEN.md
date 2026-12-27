# RI-11 — opción B / G5: redes auxiliares independientes

RI-11 ABIERTO; C01 RI11-RES-01 aprobado; no cierre, RI-13, juego ni implementación. Base G3/G1 d27febc6253c9e23453bae598643206fc261088830fbcd62c9d1bfb5df8ffd9c.

## Resultado

G5 4/4 contrastadas; 22/33 D y 22/129 reservas revisadas individualmente (17,05 %). 0 D levantadas; quedan 11 D y 96 P pendientes de revisión B. Preservar las 33 D y 96 P.

## Evidencia comprobada

- addons.zip idéntico al adjunto del proyecto SHA-256 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7. Universo Master_v2 761 prefabs; selección nominal de 11 Fence, 1 FloodWallAI y 6 CanalAI. Se cotejó recuento de segmentos, nodos y lanes contra master para los 18; unión por índice y nombre (lanes por nombre único).
- 11 Fence nominales: 12 segmentos (Park Fence contiene un extremo), 11 segmentos shader Fence de 10 prefabs y 1 segmento shader Road de ROJ. Todos 0 nodes/lanes; esto no demuestra regla universal ni origen Vanilla del donante ROJ. Fuente no certifica build de extracción.
- Flood Wall 20 m HW y 40 m nominal por interpretación ratificada; Min/Max 0/12 y Water Block Offset histórico +12,5 m no son altura física del muro. PropertiesC L6–7 y 29 describe colisión/bloqueo, no prueba de envolvente efectiva; mantener contexto y diferencia de fuentes.
- Canals: seis donantes (tres anchos nominales 48 y tres 80); 12 lanes Ferry raw. Ancho funcional nominal de ambas lanes contiguas 32 en coordenadas de carril, no anchura de navegación certificada. Se confirma el dato raw de segunda lane para Medium/Deep que el bloque 03919 dejaba pendiente. No se resuelve comportamiento.
- MeshX/Y/Z no se convierten a dimensiones físicas: no consta significado exacto, unidad ni transformación de esas columnas. No hay columna Water Block Offset. P102 corregida y P122: Z vertical interna; Water Block Offset descrito como Y vertical nativa en 03903, sin renombrar raw.
- DOCX: 30 archivos media inventariados por hash, tamaño y contexto XML; no hay una pareja identificada para esos donantes a tamaños nativos 109×100/492×147. Esto delimita evidencia disponible, no prueba inexistencia. No se reproduce ni se crea representación gráfica.
- Localizadores fuente original: 03599 L6095, 03730 L6388, 03898 L6829, 03903 L6834, 03914 L6867, 03918 L6877, 03961 L6980, 03967 L7008, 04278 L7425, 04288 L7440, 05064 L8723, 05067 L8733, 05070 L8745, 05071 L8754, 05166 L9008. P34–37 aprobadas 03599, P39–52 aprobadas 03967, P54–56 04278, P118 05166; P164 conserva incertidumbre.

## Dictamen individual

### Capacidad sin ID 07E — AIN-07E
- Condición vigente: Donante Fence identificado, AI y clase, dimensiones y unidades de fuente, propiedades/efectos observados; sin extrapolar Road/Quay/Flood Wall, desconocido no cero.
- Evidencia: Master_v2: 11 prefabs con Fence en nombre, todos DecorationWallAI/NetAI, 0 nodes/lanes. Suburban Fence (L143, index 141): HW 0,15, TotalWidth 0,3, Min/Max 0/3; Park Fence 01 (L459, 457): 0,4/0,8 y 0/3; ROJ Concrete Railway Fence (L762, 760): 0,5/1 y 0/12. Segmentos L264,1035–1036,1677: shaders Fence y Road. PropertiesC L3–7 (HW y segment length m, Min/Max colisión); 04278/04288 y 05070–05071 precisan independencia y evidencia pendiente.
- Dictamen: Donantes, clase AI/base y dimensiones nominales raw acreditadas; no altura/espesor físico, separación de postes, continuidad funcional ni efectos por AI. Selección nominal no equivale a taxonomía completa.
- Evidencia faltante: Export versionado con definición y unidad específica por propiedad Fence, geometría real y recursos/transformaciones; medición de altura, espesor, postes y extremos, contexto de terreno y colisión; contraste de los dos perfiles de shader.
- Recomendación: Mantener editor independiente. No imponer W/PW/C vial, convertir MaxHeight en altura física, ni inferir shader obligatorio a partir de nombre.
- Disposición: mantener D y propietario; sin nueva decisión normativa.

### Capacidad sin ID 25B — AIN-25B
- Condición vigente: P34–37/P45/P50/P118: donante Flood Wall, Land/Water Side, perfil propio y pareja gráfica nativa; fuente de representación/colisión/bloqueo agua separada, no inferir efecto por dibujo.
- Evidencia: Flood Wall L224 (222), FloodWallAI/PlayerNetAI, HW20, TotalWidth40, PW11, Min/Max0/12, BlockWater=True, CanCollide=True. Segmento L412 y nodo L485: wall-segment Custom/Net/Road. Bloques 03599,03898,03914,03961/03967: perfil propio, offset histórico +12,5 m, referencia Basic; P118 05166 y P116 pareja gráfica.
- Dictamen: Corroboración de valores y shader; Water Block Offset ausente en TSV, valor histórico no es prueba nueva. Land/Water Side exigida por condición existente, no orientación deducible de dibujo o nombre. 40 m nominales no equivalen a espesor. No pareja gráfica nativa identificada en fuente.
- Evidencia faltante: Donante y revisión, perfil físico acotado/orientado, captura de colisión y bloqueo de agua con Water Block Offset explícito, conversión de coordenada vertical nativa a Z interna documentada y pareja thumbnail/tooltip vinculada.
- Recomendación: No inventar espesor ni envolvente de agua ni usar MaxHeight+0,5 como fórmula general. Mantener Water Block Offset, colisión y representación como capas distintas.
- Disposición: mantener D y propietario; sin nueva decisión normativa.

### Capacidad sin ID 25C — AIN-25C
- Condición vigente: P39–52/P118: donante Canal (Medium Canal si pertinente), perfil y extensión longitudinal, pareja nativa; fuente de agua/depresión/bloqueo y Ferry, sin inventar envolventes o permisos.
- Evidencia: CanalAI: 6 prefabs, Canal/Canal2/Canal3 (L220–222, 218–220), Canal Wide/Wide2/Wide3 L348–350. HW24/40, nominal48/80; MinHeight −20/−35/−50 en cada familia; MaxHeight −1,1 y BuildHeight −1. Segmentos L405–410, nodos L476–483: Main/LOD RoadBridge; Medium no canal-transition, Shallow/Deep sí. Lanes L1058–1063 y casos Wide: ambas Ferry posición ±8, ancho16, sentidos Backward/Forward, StopType None. 03898,03918,03961/03967 aportan depresión, transiciones y Water Block Offset históricos.
- Dictamen: Inventario y las dos lanes raw acreditados para las seis referencias, incluyendo segunda lane antes pendiente en Medium/Deep. No se acredita construcción, circulación efectiva, permiso universal, profundidad física o agua dinámica. Igualdad MinHeight/WaterBlockOffset histórica no se impone. Sin pareja nativa identificada.
- Evidencia faltante: Export de Water Block Offset por donante, perfil y sección/longitud física con orientación y escala, fuente de terreno/agua y transición efectiva, evidencia de operación Ferry contextual y pareja gráfica nativa.
- Recomendación: Distinguir ancho nominal, de carriles, físico y envolvente; canal-slope como nombre de recurso no prueba variante de elevación. No simular hidráulica ni inferir permisos de flags.
- Disposición: mantener D y propietario; sin nueva decisión normativa.

### Capacidad sin ID 25D — AIN-25D
- Condición vigente: P54–56/P118: referencia Fence acreditada, dimensiones/material y apariencia, pareja nativa; si falta fuente mostrar pendiente, no fabricar datos.
- Evidencia: Donantes Fence identificados y vinculados a segmentos/material y shaders Main/LOD. Suburban Fence L264; Park Fence L1035–1036 (recurso de extremo); ROJ L1677 con Road. 04278 y 05070/05071; P118 ratificada 05166. Inventario DOCX: 30 medios, ninguno de 109×100 ni 492×147 px; no se identifica pareja nativa atribuible a Fence.
- Dictamen: Acreditación de inventario nominal y referencias, no material visual efectivo, forma ni apariencia real. Nombre del material y mesh no bastan. Ausencia de pareja en inventario no prueba inexistencia externa.
- Evidencia faltante: Pareja nativa thumbnail 109×100 y tooltip 492×147 con nombre/revisión, capturas y geometría acotada de paneles, postes y extremos, procedencia de material/colores; separar Main/LOD y vistas.
- Recomendación: Mantener estado pendiente donde falte evidencia; no fabricar apariencia, inferir altura por colisión ni reutilizar vistas viales.
- Disposición: mantener D y propietario; sin nueva decisión normativa.

## Continuidad

Siguiente G2 (6 D), luego G4 (2 D), G6 (2 D), G7 (1 D) y 96 P. Orden operativo, no dependencia normativa. No iniciar juego/implementación; RI-11 y WF-UX-08 abiertos.
