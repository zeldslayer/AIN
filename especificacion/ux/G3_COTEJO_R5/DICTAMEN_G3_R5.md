# RI-11/G3 — Cotejo semántico R5 (22/12/2026, Lima)

**Cotejo realizado: 60/60 ratificaciones y 14/14 reservas; propuesta sin ratificar: levantar 10 D para planificación y mantener 4 D.** Estado vigente no cambia: 97/129 levantadas, 32 D vigentes (14 G3 y 18 restantes). Si se ratifica el dictamen, 107/129 (82,95 %), 22 D vigentes (4 G3 + 18 restantes). Ninguna aceptación funcional.

## Base y alcance

Checkpoint AIN_RI11_G3_01_CHECKPOINT.zip; registro semántico retrospectivo 60, respuestas recuperadas (no autenticadas/preselladas), resolución explícita RI11-G3-01, matriz histórica de 14 D, SPEC-001 v1.1 candidata (sección 16, S16-05/P136/P143/P147/P148/P164) y tracker original. R5: nueve TSV de ejecución completa más script aportado. Metadata declara CS1 1.21.2-f5, Unity 5.6.7f1, partida cargada, todos DLC, ModTools y 2 assets de prueba. No se conoce identidad de esos dos assets: universo cargado ≠ censo vanilla exclusivamente. El script aportado conserva placeholders de metadata mientras el TSV registra valores declarados: no afirmar identidad exacta del texto compilado. Build es declaración, no certificación independiente.

## Mediciones reproducidas

- 976098 filas (corrige total anterior 975598); 771/771 slots, 4087 partes, 12261 asociaciones, 5233 materiales, 62796 propiedades, 1707 mallas, 821462 vértices, 71850 campos, 15 metadata, 3 incidencias.
- 1704 legibles, 3 inaccesibles: pipes-dummy 514, pipes-heating 1028, supportcables 102; no rellenar atributos. 1044 con color32 presente y 660 vacío, 3 no legibles. Índices continuos por malla legible; ninguna referencia huérfana ni duplicados de filas.
- 16 diferencias shader Main_native vs LOD (4 segmentos, 12 nodos), corroborando inventario histórico. 4087/4087 Main_native vs Main_alias comparten malla y shader, pero material_id distinto: no fusionar material ni suponer equivalencia de sus propiedades. Material_id es de sesión.
- 540 materiales Electricity: _MainTex null; _ACIMap/_APRMap/_ARPMap/_XYSMap y otros mapas candidatos no expuestos; _Color efectivo. No exponer ≠ incompatibilidad de mapa fuente.
- Fence: 14 partes de segmento, ninguna de nodo; no se ensayó conformación.
- Power Line 135:segment:0, meshes 110614 (Main), 110476 (LOD): U aproximadamente ±1, V ±2, G=0, B=255, R 0–192, A=255. Tram Wire 273:segment:1, 273:node:1/2 y equivalentes en 276: U ±0,01, V ±1; G=0, A=255, B variable hasta 64 en 150530; R=0 en los ejemplos. No se deduce efecto por variación observacional. La UV ±1 se mantiene como regla ejemplificada de autoría, no invariancia de donantes. No se exportaron triángulos ni se verificó topología, uniformidad por cara o interpolación.
- 322691 vértices magenta RGB en el universo completo; no demuestra efecto de UV stretching. 
- Dimensiones efectivas de texturas: 8665 asociaciones Main_native–propiedad de textura, máx. 2048×2048; 9813 LOD–propiedad, máx. 256×256; ninguna supera los máximos declarados. 153 asociaciones LOD–propiedad rectangulares (no 153 texturas únicas). Ej. RoadBridge 256×128, 64×128, 128×256. No demostrar formato de importación por textura runtime.
- 12 propiedades candidatas/material; no inventario exhaustivo. 43726 not_exposed, 11539 effective_texture, 5233 effective, 2298 effective_null. assignment_origin unknown en todas. _APRMap y _XYSMap observados; _ACIMap no expuesto. No equiparar nombre de propiedad a mapa fuente ni reconstruir canales internos.
- No se realizaron pruebas visuales/funcionales, capturas ni importaciones AIN. Ningún resultado equivale a validación de producto.

## Matrices

G3_COTEJO_60.csv conserva cada contrato del registro ratificado y lo clasifica: O = observación parcial compatible (16); R = ratificación sin prueba directa (35); I = incógnita interna (5); D = discrepancia o delimitación material (4). Una fila O no certifica la totalidad de la regla. G3_DISPOSICION_14.csv reproduce todas las condiciones originales, titular, estado vigente y propuesta con obligación residual.

## Resolución recomendada (no ratificada)

10 propuestas de levantamiento documental según RI11-G3-01, conservando pruebas de aceptación de los propietarios AIN-08D, 19D, 19E, 19G y 22A: RC-065, 071, 079, 063, 074, 081, 085, 088, 073, 083. No se elimina ninguna obligación. En RC-079 corregir de “mapa/canal RGB” a canales **Vertex Paint** R/G/B/A Wire; no editar texto histórico. En RC-071, UV de autoría diferenciada del dato observado y resto desconocido.

Mantener RC-078 y RC-075: origen/default nativo no acreditado; no confundir mapa no expuesto, nulo efectivo, textura efectiva y origen. Los defaults de autoría ratificados no son evidencia de defaults efectivos del motor.
Mantener RC-068 y RC-086: discrepancias de autoría vs runtime y límites importables no demostrados. No repetir las 60 preguntas. Proponer una única precisión al propietario: U±1 para receta Wire de referencia y aceptar UV nativas distintas cuando se documente el donante; cuadratura LOD y máximos 2048/512 son reglas de autoría AIN y advertencias, no invariantes universales del runtime; conservar perfiles Main/LOD independientes (G3-03,43,58). No rebajar una obligación hasta ratificación formal.
ACI/XYS desconocidos no bloquean exportación según RI11-G3-01; evitar exigir píxeles, ingeniería inversa o reconstrucción; mantener origen desconocido sin inferencias.

## Continuidad

No modificar SPEC-001, tracker, grafo, boletos, fuentes ni registro vigente de reservas. No cerrar RI-11, no iniciar RI-13 ni implementación. Tras aprobación expresa de disposiciones, materializar registro vigente y corrección RC-079, conservar pruebas funcionales en tickets y ejecutar PQA de la actualización. Cotejo actual es documento adicional de evidencia/propuesta, no revisión normativa. No se requiere repetir ModTools en este momento. Para RC-078/075 solo si identificar procedencia efectiva es necesario, usar evidencia controlada ausente/explícita, sin alterar assets originales.
