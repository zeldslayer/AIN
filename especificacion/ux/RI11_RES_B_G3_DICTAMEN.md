# RI-11 — opción B / G3: revisión individual de 14 reservas D

Estado: RI-11 ABIERTO; no cierre, RI-13 ni implementación. C01 RI11-RES-01 aprobado explícitamente. S1.8 permanece auditada, no ratificada.

## Resultado

14/14 D de G3 contrastadas individualmente; 14/33 D y 14/129 reservas revisadas en fase B (10,85 %). 0 reservas D levantadas; quedan 19 D y 96 P pendientes de examen B. Se revisaron fuentes sin juego ni ejecución de producto. Todas las obligaciones y propietarios quedan vigentes; ninguna nueva decisión normativa.

## Evidencia común

- addons.zip del proyecto coincide SHA-256 con fuente interna: 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7. Segmentos 1.676, nodos 2.333, 11 y 9 shaders Main respectivamente. Diferencias Main/LOD: 4 segmentos, 12 nodos; detalle raw y localizadores en RI11_RES_B_G3_EVIDENCIA.json.
- Medium Road Tram (273, RoadAI) mezcla Road/Electricity/TrainBridge; Medium Road Bridge Tram (276, RoadBridgeAI) mezcla RoadBridge/TrainBridge/Electricity. No universalizar por elevación, familia ni nombre.
- PropertiesC.txt líneas 107 y 123 enumera Basic, Bridge, Rail, Wire, Fence; línea 14 describe Pavement. No prueba matriz de canales.
- CSBlankRoadBuilder-main.zip: lectura estática de AssetModelUtil.cs, AssetTextureUtil.cs y MeshUtil.cs; evidencia referencial de tercero de 2023, no prueba nativa ni adopción de código. El cargador contiene una discrepancia literal _ARPMap/_APRMap (158–160); no corregida, no inferir comportamiento.
- Ratificaciones originales P147/P164 y corrección 05490 prevalecen. No hay prueba de juego, captura material, dump de textura/canal o Vertex Paint, límites por shader ni artefacto de salida. La versión efectiva de extracción no está certificada en los TSV.

## Dictamen individual

### RC-065 — AIN-08D
- Condición vigente: Comparar dos perfiles de shader versionados manteniendo familia/AI y raw, registrar campos efectivamente disponibles y cambios observados; no inferir efecto de nombre.
- Evidencia: addons, segmentos 519–521 y 528–531; nodos 628,632,653,665,677,690: varios shaders por prefab y diferencias Main/LOD.
- Dictamen: Perfiles Road y RoadBridge de familia Tram identificados, pero no propiedades/efectos comparados ni build de extracción.
- Evidencia faltante: Exportar dos perfiles versionados con campos raw y comparación de efecto, controlar AI/level y Main/LOD.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-071 — AIN-08D
- Condición vigente: Donante Wire, shader/versión, campos y valores raw, captura y observación contextual; campos no confirmados se muestran desconocidos.
- Evidencia: addons, segmento 520 y 531, nodos 553–554 y 569–570: TramWire, Custom/Net/Electricity. Referencia de tercero AssetModelUtil 20–31 coincide en nombre.
- Dictamen: Donantes concretos identificados; no captura, versión de origen ni propiedades de material/efectos.
- Evidencia faltante: Registrar build, prefab, índice, material, valores efectivos, captura contextual y fuente de cada campo.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-078 — AIN-08D
- Condición vigente: Mapa de textura ausente frente a explícito, shader/perfil y evidencia de valor efectivo/default; no convertir unset en supuesto ni universalizar default.
- Evidencia: AssetTextureUtil 25–62 y 84–94 distingue archivo existente/ausente y genera recursos; addons no exporta mapas.
- Dictamen: Comportamiento del cargador de tercero únicamente; no defecto/default efectivo del shader nativo.
- Evidencia faltante: Cotejar material nativo con mapa ausente frente a explícito, valor efectivo y resultado en mismo perfil.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-079 — AIN-08D
- Condición vigente: Wire: mapa/canal R,G,B, shader y variación controlada por canal, evidencia de interpretación y efecto; no extrapolar a otro perfil ni combinación.
- Evidencia: Donante Wire segmento 520 y nodos 553–554 identificado; no hay R/G/B de mapa en TSV.
- Dictamen: No acreditado el significado de ningún canal RGB de Wire.
- Evidencia faltante: Comparar R, G y B individualmente en mismo recurso/perfil con registro raw y observación; no extrapolar.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-063 — AIN-19D
- Condición vigente: Combinación nivel/modelo/textura, shader/perfil concreto y evidencia reproducible de compatibilidad; identificar casos sin evidencia y no extrapolar.
- Evidencia: Segmentos 519–521 y 528–531 identifican mesh y shader en Ground/Bridge; datos Main/LOD separados.
- Dictamen: Asociación observada no equivale a compatibilidad de combinación con texturas ni prueba positiva.
- Evidencia faltante: Inventariar mapas y formatos asociados a cada mesh/level y aportar evidencia contextual de compatibilidad.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-068 — AIN-19D
- Condición vigente: Regla de validación por shader/canal y recurso, fuente y prueba contextual positiva/negativa; distinguir compatible, incompatible acreditado y desconocido, no bloquear hipótesis.
- Evidencia: Diferencias Main/LOD (4 segmentos, 12 nodos); P164 conserva desconocidos; no hay resultados positivo/negativo en fuentes.
- Dictamen: Suficiencia de una regla de validación por shader/canal no acreditada.
- Evidencia faltante: Para cada regla, fuente explícita y casos positivo y negativo; no bloquear hipótesis ni convertir desconocido en error.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-074 — AIN-19D
- Condición vigente: Tipo Networks frente a Props/Buildings, shader y mapa/canal con obligación acreditada; ausencia _c/_i Networks sin diagnóstico; no inferir obligatoriedad en otros tipos.
- Evidencia: Ratificación original AIN_transcripcion_bloques.txt líneas 9791–9815, bloques 05490–05502: _c/_i excluidos en meshes Networks.
- Dictamen: Regla normativa de alcance ya acreditada; no matriz de otros mapas/canales ni de Props/Buildings. D se conserva.
- Evidencia faltante: Separar inventario por tipo y shader; no pedir ni diagnosticar ausencia de _c/_i en Networks; comprobar otros tipos por separado.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-075 — AIN-19D
- Condición vigente: Mapa ausente, valor explícito y supuesto default por shader, raw y efecto observado; mantener estados distintos y default únicamente acreditado.
- Evidencia: AssetTextureUtil 50–61,84–94 y AssetModelUtil 164–187 muestran tratamiento de null en tercero; addons no contiene mapa ni default.
- Dictamen: No se acredita valor efectivo ni equivalencia ausente/explícito/default nativo.
- Evidencia faltante: Registrar los tres estados por shader/mapa y resultado contextual sin rellenar valores ausentes.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-086 — AIN-19D
- Condición vigente: Textura identificada, resolución medida y shader/perfil; fuente o ensayo de límite aplicable antes de aplicar máximo; medir no demuestra umbral.
- Evidencia: AssetTextureUtil 65–81 obtiene tamaño de primera imagen válida; no umbral por shader. TSV solo tiene extents de mesh.
- Dictamen: No hay resolución de textura nativa medida ni límite acreditado.
- Evidencia faltante: Extraer ancho/alto de mapa identificado, contrastar límite contextual mediante fuente/ensayo autorizado.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-081 — AIN-19E
- Condición vigente: P147: shader/version, Main/LOD aplicable, datos Vertex Paint y prueba/contexto de canal; validar reglas acreditadas, no convertir desconocidos en error.
- Evidencia: P147 (transcripción línea 9747); addons lista mesh/shader Main/LOD, no colores de vértices.
- Dictamen: Contrato de perfil específico ratificado, valores e interpretación Vertex Paint desconocidos.
- Evidencia faltante: Extraer atributos Vertex Paint por mesh, rol y build; documentar interpretación de cada canal con evidencia.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-085 — AIN-19E
- Condición vigente: P147: interpretación por canal RGBA y perfil, variaciones documentadas y efecto; no inferir semántica universal ni intercambiar canales.
- Evidencia: P147 y P164 (9747,9764); exportación sin RGBA de vértices. AssetTextureUtil 55 se refiere a textura, no Vertex Paint.
- Dictamen: No se acredita semántica R/G/B/A por perfil.
- Evidencia faltante: Evidencia de variación individual RGBA por shader y rol, sin mezclar textura y color de vértice.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-088 — AIN-19G
- Condición vigente: Inventario por variante y salida/revisión, fuente que acredita obligatorio/opcional/autogenerado, presencia real y resultado; desconocido no prueba obligación ni autogeneración.
- Evidencia: addons inventaría asociaciones mesh/material por variante, no paquetes de salida. AssetModelUtil 30 omite importación LOD para Wire en tercero; registros nativos sí enumeran LODMeshName/LODShader.
- Dictamen: Inventario parcial; omisión de importación de tercero no prueba autogeneración ni obligación nativa.
- Evidencia faltante: Manifiesto de recursos por variante/revisión con procedencia, obligatoriedad, presencia y salida real.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-073 — AIN-22A
- Condición vigente: Alpha en dos perfiles concretos, mapa y contexto, interpretación/efecto documentados o desconocidos; no interpretar universalmente por disponibilidad de capa.
- Evidencia: AssetTextureUtil 12–17,50–61 muestra formatos de textura en tercero; perfiles Road y Electricity identificados en segmento 519–520.
- Dictamen: No consta mapa Alpha, interpretación o efecto de dos perfiles nativos.
- Evidencia faltante: Aportar dos perfiles versionados y mapa/canal Alpha concreto, comparativas y resultado.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

### RC-083 — AIN-22A
- Condición vigente: Perfil/canal Alpha, recurso y evidencia de significado; representación gráfica comparada con fuente acreditada, sin simular efectos desconocidos.
- Evidencia: No hay imágenes de canal Alpha nativo ni comparación gráfica en el export; P164 exige diferir las reglas sin evidencia.
- Dictamen: No se autoriza representar como efecto demostrado lo que solo es un canal conocido por nombre.
- Evidencia faltante: Vincular mapa/canal a perfil y muestra visual contrastada; representar desconocido sin simulación engañosa.
- Disposición: mantener D; no modificar SPEC, tracker o grafo.

## Continuidad

Siguiente: G1 (4 D), G5 (4 D), G2 (6 D), G4 (2 D), G6 (2 D), G7 (1 D); después 96 P individualmente. Orden operativo, no dependencia nueva. Para evidencia adicional priorizar un export versionado de materiales/shaders con propiedades y mapas, Main/LOD, colores de vértices y muestras contextualizadas. No ejecutar juego ni implementar sin autorización independiente.
