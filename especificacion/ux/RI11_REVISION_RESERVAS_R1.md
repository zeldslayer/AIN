# RI-11 — revisión exploratoria de reservas (sin ratificación)

Referencia: ZIP S1.8 ecccffd9aa9faaefe95a2db1e3969839488177d2be16cfba61b56676846c6993. Respuesta C01: cierre diferido explícitamente. No se ejecutó producto, no se modifica SPEC, grafo, tracker, 80 obligaciones ni 129 reservas. Agrupación analítica propuesta, no nuevos IDs normativos.

## Balance y prioridad

96 P: 30 remisiones totales, 53 parciales y 13 independientes; 33 D: 29 técnicas vinculadas y cuatro independientes. Las 80 obligaciones (76 condiciones + 4 técnicas) se solapan con las 129 reservas y no se suman. R8 137 candidatas sin autorización; R7-C1–C5 no ejecutados; AIN-03 Windows 30/30 y control manual pendientes. DO 85 expresas + 30 contextuales no autenticadas.

## 33 D por materia (clasificación de revisión, no cambio normativo)

### G1 — Superficies, Map Theme y colisión funcional (4)

Inventario raw y contexto; comprobar efecto con/sin tema y compatibilidad real. No inferir incompatibilidad de geometría.

| ID | Propietario | Condición vigente |
|---|---|---|
| RC-062 | AIN-S02 | Donante/prefab, Map Theme identificado y superficie, configuración comparable con/sin tema, resultado observado; dependencia solo si acreditada, no equiparar disponibilidad con efecto. |
| RC-066 | AIN-S04 | Par de superficies y combinación concreta, regla/fuente nativa, entorno y resultado compatible/incompatible; caso no probado permanece hipótesis, no lista universal. |
| RC-076 | AIN-S04 | Mismas geometrías coincidentes, dos superficies con función y regla identificadas, evidencia del efecto funcional; coincidencia sola no prueba incompatibilidad ni autoriza autocorrección. |
| RC-061 | AIN-08D | Propiedad de superficie, valor raw, AI/elevación, captura o fuente y efecto observado; acreditar campo separadamente del comportamiento; desconocido explícito. |

### G2 — Carriles, paradas, DLC y acceso (6)

Inventario de prefab/lane, dependencia DLC y observaciones contextualizadas. No universalizar la regla de permiso.

| ID | Propietario | Condición vigente |
|---|---|---|
| RC-055 | AIN-08A | Combinación de lane, sentido principal/excepción y usuarios, prefab/AI y observación de soporte nativo; distinguir permiso documentado de representación, no invertir mesh. |
| US-048 | AIN-10 | Medium Road Tram: identificar prefab y lane, captura de Stop Offset/Center Platform y raw si disponible; cotejar 2/3 0/true y 10 0/false como antecedentes candidatos, no generalizar ni heredar paradas. |
| P101.02 | AIN-15 | Regla condicionada Plazas & Promenades; evidencia futura identificar DLC, política de distrito/variante y observar permiso emergencia frente a coche general; sin prueba no certificar caso concreto. |
| P101.18 | AIN-14 | Bus+bici condicionado; evidencia por prefab/lane, categoría de usuarios, entorno y comportamiento observado; condiciones exactas desconocidas, no prometer permiso. |
| P101.23 | AIN-15 | Parada taxi especializada es edificio DLC, no carretera; evidencia de edificio identificado, DLC y asignación correspondiente antes de declarar dependencia; DLC exacto pendiente. |
| P101.26 | AIN-15 | Acceso por puertas al lado de plataforma BRT; acreditar modelo concreto de vehículo, orientación y lado de puerta/acceso; no inferir compatibilidad de todos. |

### G3 — Shaders, textura, Vertex Paint y recursos (14)

Prioridad alta: perfiles efectivos por shader, Main/LOD, mapas, canales, defaults y obligatoriedad; evitar falsos bloqueos.

| ID | Propietario | Condición vigente |
|---|---|---|
| RC-065 | AIN-08D | Comparar dos perfiles de shader versionados manteniendo familia/AI y raw, registrar campos efectivamente disponibles y cambios observados; no inferir efecto de nombre. |
| RC-071 | AIN-08D | Donante Wire, shader/versión, campos y valores raw, captura y observación contextual; campos no confirmados se muestran desconocidos. |
| RC-078 | AIN-08D | Mapa de textura ausente frente a explícito, shader/perfil y evidencia de valor efectivo/default; no convertir unset en supuesto ni universalizar default. |
| RC-079 | AIN-08D | Wire: mapa/canal R,G,B, shader y variación controlada por canal, evidencia de interpretación y efecto; no extrapolar a otro perfil ni combinación. |
| RC-063 | AIN-19D | Combinación nivel/modelo/textura, shader/perfil concreto y evidencia reproducible de compatibilidad; identificar casos sin evidencia y no extrapolar. |
| RC-068 | AIN-19D | Regla de validación por shader/canal y recurso, fuente y prueba contextual positiva/negativa; distinguir compatible, incompatible acreditado y desconocido, no bloquear hipótesis. |
| RC-074 | AIN-19D | Tipo Networks frente a Props/Buildings, shader y mapa/canal con obligación acreditada; ausencia _c/_i Networks sin diagnóstico; no inferir obligatoriedad en otros tipos. |
| RC-075 | AIN-19D | Mapa ausente, valor explícito y supuesto default por shader, raw y efecto observado; mantener estados distintos y default únicamente acreditado. |
| RC-086 | AIN-19D | Textura identificada, resolución medida y shader/perfil; fuente o ensayo de límite aplicable antes de aplicar máximo; medir no demuestra umbral. |
| RC-081 | AIN-19E | P147: shader/version, Main/LOD aplicable, datos Vertex Paint y prueba/contexto de canal; validar reglas acreditadas, no convertir desconocidos en error. |
| RC-085 | AIN-19E | P147: interpretación por canal RGBA y perfil, variaciones documentadas y efecto; no inferir semántica universal ni intercambiar canales. |
| RC-088 | AIN-19G | Inventario por variante y salida/revisión, fuente que acredita obligatorio/opcional/autogenerado, presencia real y resultado; desconocido no prueba obligación ni autogeneración. |
| RC-073 | AIN-22A | Alpha en dos perfiles concretos, mapa y contexto, interpretación/efecto documentados o desconocidos; no interpretar universalmente por disponibilidad de capa. |
| RC-083 | AIN-22A | Perfil/canal Alpha, recurso y evidencia de significado; representación gráfica comparada con fuente acreditada, sin simular efectos desconocidos. |

### G4 — Elevaciones y estructuras (2)

Donantes, dimensiones y materiales/rodadura; Double Decker separado de Double Length, sin segunda red automática.

| ID | Propietario | Condición vigente |
|---|---|---|
| US-038 | AIN-10 | Donante por elevación E/B o excepcional S/T, material, estructura y superficie de rodadura, fuente y resultado; madera candidata sin extrapolar autorización por aspecto. |
| US-043 | AIN-12C | P151: donante/configuración de apoyo Double Decker, dimensiones y dependencia mod acreditadas, contraste AT-10; distinguir Double Length; sin crear segunda red automáticamente. |

### G5 — Redes auxiliares independientes (4)

Donantes y geometría por familia, parejas gráficas y efectos nativos; raw no equivale a función.

| ID | Propietario | Condición vigente |
|---|---|---|
| Capacidad sin ID 07E | AIN-07E | Donante Fence identificado, AI y clase, dimensiones y unidades de fuente, propiedades/efectos observados; sin extrapolar Road/Quay/Flood Wall, desconocido no cero. |
| Capacidad sin ID 25B | AIN-25B | P34–37/P45/P50/P118: donante Flood Wall, Land/Water Side, perfil propio y pareja gráfica nativa; fuente de representación/colisión/bloqueo agua separada, no inferir efecto por dibujo. |
| Capacidad sin ID 25C | AIN-25C | P39–52/P118: donante Canal (Medium Canal si pertinente), perfil y extensión longitudinal, pareja nativa; fuente de agua/depresión/bloqueo y Ferry, sin inventar envolventes o permisos. |
| Capacidad sin ID 25D | AIN-25D | P54–56/P118: referencia Fence acreditada, dimensiones/material y apariencia, pareja nativa; si falta fuente mostrar pendiente, no fabricar datos. |

### G6 — Legibilidad gráfica (2)

Prototipos reales a tamaño nativo 109×100 y 492×147; no fijar paleta definitiva sin prueba.

| ID | Propietario | Condición vigente |
|---|---|---|
| CV-11 | AIN-23 | P132: thumbnail real 109×100 a tamaño nativo de revisión identificada; inspeccionar reconocimiento de elementos/distintivos y registrar conflictos, sin umbral nuevo. |
| CV-12 | AIN-24 | P132: tooltip real 492×147 a tamaño nativo de revisión identificada, casos densos; registrar atributos legibles y fallos, sin densidad máxima inventada. |

### G7 — Unidades y economía (1)

Contrastar raw con UI/unidades; raw/100 y raw×0.0016 son hipótesis y no conversiones aprobadas.

| ID | Propietario | Condición vigente |
|---|---|---|
| US-071 | AIN-16 | Propiedad exacta, prefab, raw, captura UI y unidades en pares de datos comparables; raw/100 y raw×0.0016 hipótesis hasta cotejo; no aplicar conversiones no probadas. |

## Evidencia disponible en addons.zip — sondeo de fuente, no validación

SHA-256: 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7. Siete exportaciones TSV/TXT. Se conservan nombres y valores raw; no se incorporan archivos de fuente a la SPEC.

| PrefabName | AIType | TotalWidth | m_halfWidth | m_pavementWidth | m_blockWater | m_canCollide |
|---|---|---|---|---|---|---|
| Suburban Fence | DecorationWallAI | 0.3 | 0.15 | 1 | False | True |
| Flood Wall | FloodWallAI | 40 | 20 | 11 | True | True |
| Canal | CanalAI | 48 | 24 | 16 | True | True |
| Canal Wide | CanalAI | 80 | 40 | 16 | True | True |
| Medium Road Tram | RoadAI | 32 | 16 | 4.8 | False | True |

Fuente: NetInfo_Master_v2.tsv. No extrapolar fórmulas Roads a auxiliares ni inferir dimensiones físicas de raw sin interpretación.

| Prefab/lane | LaneType | VehicleType | StopType | VerticalOffset |
|---|---|---|---|---|
| Medium Road Tram / 2 | Pedestrian | None | Tram | 0 |
| Medium Road Tram / 3 | Pedestrian | None | Tram | 0 |
| Medium Road Tram / 10 | Vehicle | Tram | None | -0.3 |

NetInfo_Lanes no contiene Stop Offset ni Center Platform. VerticalOffset no equivale a Stop Offset. No acredita US-048. NetInfo_Segments: 1676 filas, 11 valores Shader distintos; inventario de nombres, no perfiles de Vertex Paint ni interpretación de canales/mapas/defaults. También hay campos de flags, geometría y mallas, pero no prueba efectos.

## Recomendación de revisión

Prioridad pre-cierre G3/G1/G5 (contratos nativos y falsos bloqueos), G2 (alcance funcional), G7 (conversiones), G4 y G6 (evidencia de diseño y pruebas concretas). G6 no puede certificarse sin prototipos; G4 requiere donantes/evidencia aplicable. P132 enlaza CV-11/12; P147 RC-081/85; P151 US-043; P164 RC-068/74/75 y demás perfiles/contexto. No fusionar. No promover precedencias R8 ni ejecutar R7.1 antes de autorización.

Las 96 P no están funcionalmente aprobadas: confirmar redacción y propietario de 53 parciales y 13 independientes si hay discrepancia normativa, sin repetir ratificaciones. Las 30 remisiones no demuestran equivalencia de todo el criterio. La incertidumbre nativa debe conservarse como desconocida hasta evidencia. No añadir criterios, relajar gates o crear un hito sin decisión expresa.
