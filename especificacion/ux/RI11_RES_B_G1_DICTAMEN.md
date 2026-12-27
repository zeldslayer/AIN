# RI-11 — opción B / G1: revisión individual de cuatro reservas D

RI-11 ABIERTO; no cierre ni RI-13 o implementación. C01 RI11-RES-01 conserva aprobación expresa de opción B. Base G3 sellada, SHA-256 286ee34ff5d596b3c90b5ba6f1452df4172236e6bc40b13eb26c834e49ed2fab.

## Resultado

4/4 G1 contrastadas individualmente (18/33 D, 18/129 reservas en opción B, 13,95 %). 0 D levantadas. Quedan 15 D y 96 P pendientes de revisión individual B; las 33 D y las 96 P permanecen vigentes.

## Evidencia y discrepancia de alcance

- addons.zip idéntico al adjunto del proyecto: 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7. Master_v2: 761 filas, 1.676 segmentos. Datos raw, no prueba de efecto ni inventario de controles de UI.
- Flags en orden Pavement/Gravel/Ruining: 502 T/F/F, 159 F/F/F, 58 F/T/F, 25 F/F/T, 12 F/T/T y 5 T/F/T. Ningún caso de Pavement+Gravel ni tres True en esta muestra. 17 casos multiactivos, todos fuera de AIType exactos RoadAI/RoadBridgeAI/RoadTunnelAI (477 registros conjuntos). No universalizar al resto de AIs ni inferir compatibilidad o incompatibilidad.
- La respuesta original P02 en el bloque 02576 se refiere a activación en Asset Editor; la coexistencia raw puede pertenecer a otro contexto. La regla de edición ratificada no se modifica ni se relaja; los valores importados se conservan. Ninguna conclusión sobre efectos simultáneos.
- P35 bloque 02926 sitúa los efectos globalmente por nivel. Ejemplo Highway y variantes: cambia el flag entre Ground y Elevated/Bridge; el Tunnel presenta todos False. No se deriva efecto del nombre.
- Fuentes precisas: AIN_transcripcion_bloques.txt, anclas 02502 L4178, 02529 L4210, 02576 L4285, 02745 L4521, 02746 L4536, 02926 L4796; PropertiesC.txt L13–20; R4.4 RC-062/066/076/061; RI11_S1_2_CRITERIOS.md P092/P097/P105 y P164 en S1.4. Datos completos e índices TSV (encabezado línea 1) en RI11_RES_B_G1_EVIDENCIA.json.

## Dictamen individual

### RC-062 — AIN-S02
- Condición vigente: Donante/prefab, Map Theme identificado y superficie, configuración comparable con/sin tema, resultado observado; dependencia solo si acreditada, no equiparar disponibilidad con efecto.
- Evidencia: Fuente original bloque 02502, 02576 (líneas 4178, 4285; anclas por bloque), 02529 y P10: máscaras _r/_p y acabado contextual; paleta técnica neutral. Master_v2 líneas 3,5,7,8 con Basic Road, Gravel Road, Highway y Highway Elevated; segmentos líneas 3–5,9,13–14 identifican shader.
- Dictamen: Conocimiento práctico de dependencia general aportado por propietario, no evidencia de dependencia específica de donante/tema. No hay ID de tema ni comparativa de resultado.
- Evidencia faltante: Dos configuraciones comparables del mismo prefab y shader, con Map Theme identificado, mapa _r/_p, estado de dependencia y resultado observado; incluir caso sin evidencia.
- Recomendación: No etiquetar dependencia obligatoria o efecto por mera disponibilidad de flags; representar acabado como aproximación.
- Disposición: conservar D y propietario; no modificar SPEC/tracker/grafo.

### RC-066 — AIN-S04
- Condición vigente: Par de superficies y combinación concreta, regla/fuente nativa, entorno y resultado compatible/incompatible; caso no probado permanece hipótesis, no lista universal.
- Evidencia: Bloque 02576 P02: selector exclusivo según experiencia de Asset Editor; 02926 P35: configuración por nivel. Master_v2: 17 de 761 registros tienen dos flags True (12 Gravel+Ruining, 5 Pavement+Ruining); ninguno en AIType exactos RoadAI/RoadBridgeAI/RoadTunnelAI (477 filas). Ejemplos Dam línea 147, Flood Wall 224, Amusement Park Path 01 465, Propless 470.
- Dictamen: Tensión de alcance: exclusividad del selector no equivale a exclusividad universal de datos raw. Dos flags True no acreditan efectos simultáneos ni que la UI los permita editar. No contradicción funcional demostrada.
- Evidencia faltante: Comprobar por AI/level, build y shader la regla y efecto de par concreto; documentar interfaz, mapas y resultado de ambos flags; distinguir importado raw, edición y diagnóstico.
- Recomendación: Conservar selector y restricciones ratificadas dentro de alcance, sin extrapolar a todas las Networks ni corregir raw. P092 impide bloquear por hipótesis.
- Disposición: conservar D y propietario; no modificar SPEC/tracker/grafo.

### RC-076 — AIN-S04
- Condición vigente: Mismas geometrías coincidentes, dos superficies con función y regla identificadas, evidencia del efecto funcional; coincidencia sola no prueba incompatibilidad ni autoriza autocorrección.
- Evidencia: Transcripción bloques 02745–02746: SHD-13 propuesta advertencia de coincidencia y límite de sección transversal; P105 ratificado distingue geometrías. Segmentos 1042 y 1046: mismo nombre de mesh AmusementParkPath01Segment y shader Custom/Net/Road, con flags distintos (master líneas 465,470).
- Dictamen: Mismo nombre de mesh no acredita identidad geométrica ni regiones coincidentes; flags del prefab no prueban solapamiento ni incompatibilidad funcional. No hay máscaras ni geometría detallada ni prueba funcional.
- Evidencia faltante: Comparar misma geometría y posición de dos superficies, máscaras y función identificadas, descartar coincidencia nominal, justificar regla por efecto observado.
- Recomendación: No atribuir z-fighting, colisión física o daño funcional; advertencia condicionada sin autocorrección.
- Disposición: conservar D y propietario; no modificar SPEC/tracker/grafo.

### RC-061 — AIN-08D
- Condición vigente: Propiedad de superficie, valor raw, AI/elevación, captura o fuente y efecto observado; acreditar campo separadamente del comportamiento; desconocido explícito.
- Evidencia: PropertiesC.txt líneas 13–20 describe Surface Level, Create Pavement/Gravel/Ruining y terreno; 02576 y 02926 aportan contexto del propietario. Master_v2 compara Basic Road (línea 3), Elevated (15), Bridge (9), Slope (36), Tunnel (35), Highway (7,8,16,45,46); segmentos 3,14,15,24,69–71.
- Dictamen: Acreditación de nombres/valores raw y asociación con AI/variante; p.ej. RoadAI Highway Gravel=True, Elevated Pavement=True/LowerTerrain=True, Tunnel ambos False. Efecto final, aplicabilidad y presencia de control editable no demostrados.
- Evidencia faltante: Para propiedad concreta obtener captura/tooltip, build, contexto AI, level y shader, valor raw y variación de resultado; separar evidencia de disponibilidad, aplicabilidad y efecto.
- Recomendación: No inferir superficie visible, efecto de terreno, regla de colisión ni default por flag o nombre; mantener desconocido según P097.
- Disposición: conservar D y propietario; no modificar SPEC/tracker/grafo.

## Nota acumulativa sobre G3

Durante el contraste de P35 se localizaron en el mismo bloque literal 02926 las respuestas P31 (Alpha Vertex Paint Wire=255) y P34 (Main hasta 2048×2048, LOD hasta 512×512, ideal 256×256), conocimiento práctico aportado por el propietario. Complementan RC-081/085 y RC-086 del dictamen G3: sí existe una referencia histórica declarada de valor/límite, aunque no constituye prueba por perfil/versión ni medición de los donantes. Se corrige así el alcance de la evidencia descrito en G3 sin modificar su checkpoint ni levantar D.

## Continuidad

Siguiente G5 (4 D), después G2 (6 D), G4 (2 D), G6 (2 D), G7 (1 D), luego 96 P. Orden operativo, no dependencia normativa. Sin pruebas de juego o implementación sin autorización separada; cierre RI-11 diferido.
