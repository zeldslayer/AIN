# AIN — Atlas Infrastructure Network · Vanilla Edition

> **Estado vigente:** WF-UX-08 cerrado exclusivamente en planificación por WF-UX-08-CIERRE. RI-14 y RI-11/13 cerrados documentalmente; RI-06/07 con reservas históricas ratificadas; M04 preservada. SPEC-001 v1.1 definitiva para planificación. 129 obligaciones funcionales vigentes, 0 aceptaciones funcionales de esas obligaciones. 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones intactos. AIN-01/02 cerrados, AIN-03 protegido; ninguna nueva ejecución autorizada. Consultar `INICIO_SIGUIENTE_CHAT.md` (desde raíz). Los estados de fase anteriores son históricos; las obligaciones no sustituidas permanecen vigentes.

> RI-14: cerrado documentalmente por RI14-CIERRE; estado operativo en `INICIO_SIGUIENTE_CHAT.md` (desde raíz). RI-11 y RI-13 cerrados; las cláusulas de estado de fase anteriores son históricas. Sin cambios de criterios funcionales ni autorización.

> Estado operativo único: `INICIO_SIGUIENTE_CHAT.md` (G6, RI-11 cerrado documentalmente). Aplicar [propagación final](ux/RI11_PROPAGACION_FINAL_G2_G6.md) y [registro vigente G6](ux/RI11_G6_01_VIGENTE.json). Las cláusulas históricas incompatibles quedan subordinadas exclusivamente a las sustituciones expresas.
## Especificación de producto v1.1 — consolidación normativa definitiva para planificación (SPEC-001)

**Consolidación documental RI-11 ratificada; WF-UX-08 cerrado documentalmente.** Las decisiones ratificadas son vinculantes; los criterios analíticos se distinguen expresamente. No iniciar implementación.

Fecha: 2026-12-05 · Base: ARN_Traspaso_v1.73 · CS1 · Windows, uso personal offline.
Estado: consolidación documental RI-11 ratificada; implementación no autorizada en esta sesión. Tracker Markdown local. No es un catálogo de assets aprobados.

## 1. Problem Statement — problema
El autor de assets de CS1 necesita diseñar secciones transversales realistas, coherentes entre sí y con el juego, sin mantener varias fuentes divergentes de geometría, parámetros nativos, fichas e imágenes. Debe combinar perfiles regionales, restricciones del motor, utilidad real, DLC y componentes reutilizables sin multiplicar assets redundantes ni atribuir al juego funciones no acreditadas. El diseño debe servir al trabajo manual del Asset Editor y a la publicación curada en Workshop; no sustituirlos. La geometría correcta no acredita comportamiento en juego.

## 2. Solution — solución y resultado observable
Aplicación local Windows de escritorio, Python + PySide6/Qt Widgets, SQLite (sqlite3) maestro, openpyxl, render semántico independiente. Catálogo editable con biblioteca, referencias, editor transversal frontal/planta, inspector, ficha manual CS1, diagnóstico, imágenes de identificación y exportaciones. JSON versionado para intercambio/respaldo; XLSX/CSV derivados, importación Excel explícita y controlada desde el MVP; PNG/SVG de vistas; PNG nativos de identificación. Uso personal, offline, sin servidor. Una sola edición Vanilla Edition, con DLC concretos y mods no obligatorios para el núcleo. Publicación mediante colecciones y registro manual por revisión; no automatizar Workshop ni crear CRP.

Flujo: consultar/filtrar catálogo → crear candidato o revisar existente → editar Ground y niveles aplicables → consultar diagnóstico, datos pendientes y evidencia → confirmar revisión → generar vistas/ficha/imágenes → exportar alcance elegido → registrar creación manual, comprobación real y publicación cuando ocurran.

### Autoridad y lectura
CONTEXTO.md v1.73 y sus adendas tardías gobiernan. Las resoluciones WF y P101 prevalecen sobre propuestas históricas incompatibles. Este documento consolida esas decisiones, no las sustituye por nuevas dimensiones. Las matrices ratificadas y anexos citados forman parte del contrato; las filas de ejemplo, donantes y perfiles regionales siguen siendo candidatos/evidencia, no activos aprobados. Los 40 WF permanecen cerrados. Las palabras «pendiente» en documentos antiguos no reabren su decisión si una resolución posterior la cierra.

# Precedencia normativa — SPEC-001 v1.1

1. Las respuestas literales y correcciones expresas del usuario gobiernan sobre síntesis y propuestas incompatibles. Una decisión posterior solo sustituye la anterior en el ámbito explícitamente modificado.
2. SPEC v1.0 y resoluciones WF históricas siguen vigentes en lo no modificado. P01–P195 de WF-UX son un espacio de IDs distinto de P históricas y P101.01–36 del catálogo.
3. Los contratos de familia delimitan aplicabilidad; no trasladar fórmulas viales ni semántica nativa entre AI sin evidencia.
4. RAT-01 gobierna el grafo, no autoriza ejecución. AIN-01/02 cerrados y AIN-03 protegido; P195 exige autorización expresa por nueva unidad.
5. US/AT históricos conservan identidad. Las ampliaciones analíticas, RC y casos CV/CP propuestos no adquieren autoridad por inclusión. C significa respaldo conceptual, P detalle pendiente, D evidencia nativa pendiente.
6. Ante conflicto no resuelto, preservar ambas fuentes y suspender únicamente la obligación afectada; desconocido no equivale a cero ni a prohibición.

## 3. User Stories — historias con criterios de aceptación
Cada historia tiene identificador US estable para futura trazabilidad. Los criterios (CA) describen resultados observables de la aplicación, no pasos de implementación ni ensayos nuevos del Asset Editor. «Autor» = usuario diseñador; «curador» = mismo usuario en rol de catálogo/publicación; «operador» = usuario de intercambio/respaldo. Los ejemplos de prueba son sintéticos, salvo observaciones expresamente documentadas. Las reglas de §4 complementan los criterios; un CA no reduce una regla del anexo vinculante.

### Catálogo, identidad y curaduría
Origen: WF-04/10/12/17.

1. **US-001.** Como curador, quiero consultar y filtrar el catálogo único por división, familia, región, variante, estado, DLC y colección, para localizar diseños sin replicarlos. **CA:** Un asset con dos membresías conserva un solo AS; los filtros devuelven la misma revisión.
2. **US-002.** Como curador, quiero crear candidatos en las cuatro divisiones Roads, Auxiliary Networks, Props, Decals, para cubrir el alcance ratificado. **CA:** Las 36 filas de la matriz WF-10 son evaluables; piezas BuildingInfo no se fuerzan a PropInfo.
3. **US-003.** Como curador, quiero asignar un ID AS global permanente, para mantener identidad a lo largo del tiempo. **CA:** Cambiar nombre, W, región o código no cambia AS; no reutilizar IDs retirados.
4. **US-004.** Como curador, quiero generar y editar código descriptivo y alias, para reconocer configuraciones sin usar nombres como clave. **CA:** Colisiones se detectan, alias conservados; no deduplicar por código.
5. **US-005.** Como curador, quiero nombrar en inglés títulos y descripciones Workshop, para publicar contenido reconocible. **CA:** AIN y regiones ordenadas con +; W físico condicional en título, siempre en código/ficha/imágenes de roads; no renombrar publicación automáticamente.
6. **US-006.** Como curador, quiero asociar regiones acreditadas y colecciones N:M, para reutilizar contenido compatible. **CA:** PE+US explícito, EU solo documentado; SHARED ambiguo no permitido; colección no crea otro asset.
7. **US-007.** Como curador, quiero comparar D/E/G/F/V y ficha técnica, para evitar duplicados y falsas equivalencias. **CA:** Cada eje indica igual/diferente/no acreditado/no aplica; W igual no implica G igual.
8. **US-008.** Como curador, quiero reutilizar una revisión geométrica sin copiar todo el asset, para evitar redundancia. **CA:** G igual permite referencia; diferencias F/V relevantes se conservan; edición no cambia otro AS sin adopción expresa.
9. **US-009.** Como curador, quiero priorizar Standard y variantes N/W útiles, para evitar producto cartesiano. **CA:** N/S/W contextual con evidencia, no por W total o número de carriles; no tripleta obligatoria.
10. **US-010.** Como curador, quiero seleccionar donantes por función, AI, nivel y magnitud, para usar referencias adecuadas. **CA:** Nombre exacto, nivel, alcance, diferencia y evidencia visibles; None del dump no acredita base game.
11. **US-011.** Como curador, quiero distinguir DLC de autoría, servicio, recurso y ejecución, para publicar requisitos correctos. **CA:** DLC específicos por asset y edificio; desconocido distinto de ninguno; filtro base game solo acreditado.
12. **US-012.** Como curador, quiero registrar candidatos, descartes y diferimientos, para conservar decisiones sin inflar catálogo. **CA:** Motivo visible; catálogo histórico 112 no se importa como aprobado; réplicas exactas JP y nuevas corsie IT diferidas.
13. **US-013.** Como curador, quiero distinguir jerarquía real, clase constructiva y categoría UI, para clasificar sin confundir función y apariencia. **CA:** Avenue no equivale automáticamente a arterial; gravel no es tipo de lane.

### Geometría y edición
Origen: WF-01/06/07/09/12/14/15/23/20.

14. **US-014.** Como autor, quiero editar numéricamente franjas con inserción por zona y orden físico, para construir secciones coherentes. **CA:** Añadir, borrar, mover, modificar desde tabla/vista; frontal y planta sincronizados; no usar píxeles como autoridad.
15. **US-015.** Como autor, quiero consultar W/HW/PW/C y X exactos, para obtener medidas para Asset Editor. **CA:** En Roads donde corresponda: W=2HW=C+2PW; bordes ±HW; límites PW simétricos; centro de cada componente derivado de orden y ancho.
16. **US-016.** Como autor, quiero conservar precisión original y adaptar nominales, para no perder evidencia. **CA:** 3.75→3.7 m, 2×1.25→2×1.2=2.4 si se elige truncamiento; no redondear X, HW, PW calculado ni sumas; no afirmar conformidad IT.
17. **US-017.** Como autor, quiero diseñar Ground zonable bilateral modular, para ajustar a cuadrícula CS1. **CA:** W8–64 múltiplo de 8; W8 condicionado, W16–40 principales, W48–64 justificados; gravel 10/12 es excepción acreditada.
18. **US-018.** Como autor, quiero separar W físico de ancho efectivo de zoning gravel, para representar su caso particular. **CA:** W10/HW5/zoning12; otros módulos gravel no se extrapolan sin evidencia.
19. **US-019.** Como autor, quiero diseñar carreteras no zonables por función, para usar anchos libres coherentes. **CA:** W8–64 no exige múltiplo de 8; no crear duplicado urbano solo por quitar zoning; unilateral opcional/mod.
20. **US-020.** Como autor, quiero ver W objetivo y propuestas de ajuste, para resolver sobrantes deliberadamente. **CA:** Aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último; nunca ajustar carril automáticamente; aplicar explícitamente.
21. **US-021.** Como autor, quiero editar contenido asimétrico dentro de límites simétricos, para diseñar carriles y laterales distintos. **CA:** PW izquierdo/derecho de igual ancho, contenido diferente permitido; X=0 no tiene que ser eje de tráfico.
22. **US-022.** Como autor, quiero ubicar arcenes y parking paralelo en C, para respetar estándar AIN. **CA:** Lane y franja de parking íntegros en C; arcén pertenece a C; TWLTL no añade lane de circulación.
23. **US-023.** Como autor, quiero distinguir ancho físico, útil, resguardo y marca, para evitar doble conteo. **CA:** Partición física sin solape; pieza cruzando zona desglosada; bordillo integrado y marcas lineales sin ancho propio.
24. **US-024.** Como autor, quiero aplicar ancho vehicular nominal uniforme, para mantener configuración coherente. **CA:** Todos los carriles vehiculares incluidos auxiliares y bus/trolley/tram integrados iguales o candidato incompatible; fuentes mixtas intactas.
25. **US-025.** Como autor, quiero crear asimetrías, calzadas independientes y rampas, para cubrir redes útiles. **CA:** Hasta 4 carriles por sentido habitual, 6 especial, superiores justificados; sin cambiar ancho por número de lanes; barrera en rampas asimétricas evaluable.
26. **US-026.** Como autor, quiero configurar W8 excepcional, para aprovechar calles estrechas útiles. **CA:** Bici o sentido único con parking unilateral evaluables; sin relajar PW ni cabida; si no cabe, diagnosticar y sugerir W16.
27. **US-027.** Como autor, quiero seleccionar tipología con bordillo, autopista, gravel o pavimentada sin bordillo, para separar sección y superficie. **CA:** Material y tipología independientes de zoning/familia; PW fijo autopista solo donde aplica.
28. **US-028.** Como autor, quiero ver bordillos y alturas físicas, para entender el desnivel real. **CA:** h ordinaria fija 0.15; acera/mediana elevada Z0, calzada/parking/mediana pintada −0.15; bici Z0; no convertir a VerticalOffset nativo.
29. **US-029.** Como autor, quiero distinguir superficie sin bordillo y gravel, para mantener representación correcta. **CA:** Autopista y pavimentada sin bordillo base Z0; gravel superficie completa Z0, dos carriles ordinarios; >2 documentado.
30. **US-030.** Como autor, quiero usar separadores ciclistas y medianas físicas o pintadas, para representar su función real. **CA:** Separador físico ocupa ancho; mediana pintada no lane; marca lineal no aumenta W.

### Niveles, estructura y continuidad
Origen: WF-09/20/38/39/03, P101.

31. **US-031.** Como autor, quiero editar C exclusivamente en Ground, para mantener coherencia por elevación. **CA:** En Roads aplicables, cambio de C se proyecta automáticamente a niveles existentes del mismo asset; C bloqueada allí; no crear niveles nuevos.
32. **US-032.** Como autor, quiero ajustar PW local simétrico y previsualizar adaptación, para preservar diferencias por nivel. **CA:** En Roads aplicables, PW>0 en todos; G/S≥1.5, autopista G/S=1.5; E/B/T sin mínimo numérico adicional; W=C+2PW recalculado.
33. **US-033.** Como autor, quiero conservar parámetros compartidos por rol explícito, para evitar copias erróneas. **CA:** No emparejar por índice; campos consultados WF-05 compartidos; offsets, AI, speed, flags y props no se heredan por esa sola regla.
34. **US-034.** Como autor, quiero adaptar vegetación al pasar a derivados, para evitar componentes incompatibles. **CA:** Sin césped/árboles dentro de sección E/B/S/T; reemplazo duro compatible conserva huella; terreno exterior no afectado; diagnóstico si falta solución.
35. **US-035.** Como autor, quiero eliminar función de parada en derivados, para mantener regla Ground-only. **CA:** Conservar huella de andén/isla/bahía, retirar stop y props exclusivos; no borrar transporte ni convertir bahía automáticamente en lane.
36. **US-036.** Como autor, quiero conservar funciones de circulación compatibles E/B/S/T, para diseñar continuidad útil. **CA:** Parking C, peatón y bici admisibles según candidato; si falta espacio/protección, diagnóstico o no habilitar nivel.
37. **US-037.** Como autor, quiero elegir superficies laterales por nivel, para usar estética Map Theme. **CA:** Autopista Ground grava, E/B/S pavement predeterminado; T según diseño; no material de hormigón fijo por defecto.
38. **US-038.** Como autor, quiero adaptar gravel en niveles permitidos, para no copiar superficie de Ground. **CA:** Madera E/B candidata, hormigón/asfalto justificados; S/T excepcionales con evidencia; estructura no equivale a rodadura.
39. **US-039.** Como autor, quiero modelar Slope como trinchera de muros laterales, para representar la transición automática de túnel. **CA:** Un único segmento automático sin nodos físicos internos; conservar recursos de nodo de donantes; portal simple/doble/separado condicionado.
40. **US-040.** Como autor, quiero referenciar perfiles longitudinales y ejemplos Slope, para no universalizar un modelo. **CA:** Perfil longitudinal YZ; AAH W8, Bézier 64×12 m como referencia, no regla de pendiente/longitud/gálibo ni PW deducido.
41. **US-041.** Como autor, quiero seleccionar soporte E/B por espacio y contexto, para diseñar puentes y viaductos. **CA:** Central, pareado, pórtico, cabezal y estribo; bounds no prueban huella, colisión ni gálibo; cables/arcos según contexto sin umbral inventado.
42. **US-042.** Como autor, quiero colocar monorraíl integrado centrado, para resolver soportes sin invadir otros modos. **CA:** Eje X0, central si cabe o pórtico lateral; conflicto si falta espacio; Ground/E/B, sin S/T.
43. **US-043.** Como autor, quiero considerar pilar Doubledecker básico opcional, para facilitar redes superpuestas con mods. **CA:** No generar segunda red automática; distinguir Double Length de Doubledecker; dimensiones pendientes.
44. **US-044.** Como autor, quiero registrar paredes, techo, pasillo técnico y gálibo Tunnel, para no confundir datos estructurales y tránsito. **CA:** Pasillo técnico no equivale a acera funcional; campos crudos separados; dato faltante visible.
45. **US-045.** Como autor, quiero documentar extremos y compatibilidad de nivel, para evitar prometer nodos funcionales. **CA:** Matriz por familia/nivel existente, W/PW/continuidad/barreras/apoyos; C igual no prueba conexión.

### Función nativa y alcance
Origen: WF-05/08/10, P101.01–36.

46. **US-046.** Como autor, quiero separar franjas físicas, lanes y overlays, para representar transporte compartido. **CA:** Tram+vehículo pueden superponerse con evidencia sin sumar ancho; capas y roles visibles.
47. **US-047.** Como autor, quiero editar parámetros de lane y categorías, para generar ficha manual exacta. **CA:** Tipo, vehículos, dirección, X, width, VerticalOffset, speed, selectores y Allow Connect cuando documentados; Mixed no inferido.
48. **US-048.** Como autor, quiero registrar stop type, offset y plataforma central, para conservar evidencia nativa de andenes. **CA:** Registrar Stop Offset y Center Platform únicamente cuando estén acreditados para el prefab/lane; conservar observación histórica 2/3: 0/true y 10: 0/false como referencia pendiente de contraste, no como regla universal. No heredar stops a derivados.
49. **US-049.** Como autor, quiero usar carriles ordinarios sin Car Both único, para evitar configuración excluida. **CA:** P101.01 no permitido; caso Pit Lane fuente intacta; 2+1 alternancia longitudinal no reversibilidad temporal.
50. **US-050.** Como autor, quiero diseñar ciclovías bilaterales/centrales/contraflujo, para cubrir configuraciones admisibles. **CA:** Dos lanes unidireccionales para doble sentido; Bicycle Both excluido; mediana sin serpentear dentro del segmento recto o curvo.
51. **US-051.** Como autor, quiero representar coche+bici o bus+bici condicionado, para no ocultar conflictos de velocidad. **CA:** Preferir lane bici separado en franja compartida; bus+bici condiciones no inferidas; no prometer eliminar atascos.
52. **US-052.** Como autor, quiero distinguir marcas ciclistas no funcionales, para evitar falsas prioridades. **CA:** Schutzstreifen funcional y bike box funcional excluidos; parada sobre bici visual con clipping; isla con desvío posterior excluida.
53. **US-053.** Como autor, quiero crear BRT con plataforma central y sobrepaso separado, para representar configuraciones útiles. **CA:** Acceso peatonal y puertas compatibles; bahía y carril adyacente; no sobrepaso dinámico en mismo lane; COSAC genérico no réplica. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.
54. **US-054.** Como autor, quiero representar bus/tram/trolley/taxi según permisos, para evitar atribuciones nativas falsas. **CA:** Bus-only nativo, plataforma bus/tram admitida; taxi-only, bus+taxi exclusivo y trolley-only fuera depósito requieren TM:PE.
55. **US-055.** Como autor, quiero registrar acceso peatonal restringido y emergencias, para documentar condiciones DLC. **CA:** Plazas & Promenades con políticas de distrito y variantes de transporte específicas; fuera de zona especial restricciones mediante TM:PE.
56. **US-056.** Como autor, quiero documentar manejos de conexiones y prioridad, para separar geometría y control de tráfico. **CA:** Managed lanes, incorporación selectiva, auxiliar en nodo TM:PE; bus-priority con giro requiere mod+nodos; bahía emergencia funcional no admitida.
57. **US-057.** Como autor, quiero registrar LHT/RHT como alcance, para no duplicar ni espejar sin evidencia. **CA:** Inversión por mapa, no segmento; no garantizar props/marcas correctos; espejo explícito y comprobable.
58. **US-058.** Como autor, quiero distinguir red y edificio requerido, para no anunciar servicio inexistente. **CA:** Peaje funcional y parada taxi especializada requieren edificio; DLC específico pendiente si no se conoce.
59. **US-059.** Como autor, quiero clasificar función de barreras/muros, para no atribuir física autónoma. **CA:** Ruido parametrizado en network; muro independiente no excava; no certificar efecto de malla.

### Biblioteca, ficha y economía
Origen: WF-03/05/08/16/18/38/39.

60. **US-060.** Como autor, quiero reutilizar definiciones de componentes y sus colocaciones, para editar sin duplicar biblioteca. **CA:** Separar tipo, subtipo, definición/revisión, instancia, fuente y anfitrión.
61. **US-061.** Como autor, quiero colocar barreras centrales, laterales o peatonales desde editor, para usar perfiles documentados. **CA:** Ancho/alto/longitud/huella/resguardo por perfil; si desconocidos, pendiente; no ancho universal.
62. **US-062.** Como autor, quiero diseñar redes auxiliares de barreras, vallas, muros o pantallas, para publicar complementos independientes. **CA:** Un nivel, W<8 admisible, PW y modularidad vial no aplican; sin rangos nuevos inventados.
63. **US-063.** Como autor, quiero añadir lane auxiliar de props bajo demanda, para representar mobiliario real. **CA:** No sumar ancho; múltiples props, X/Y/Z, giro, repetición, flags, lane anfitrión; huella preserva paso útil.
64. **US-064.** Como autor, quiero resolver huérfanos tras cambios Ground, para no perder configuraciones locales. **CA:** Conservar pendiente de reasignación/eliminación explícita; impedir ficha final afectada hasta resolver.
65. **US-065.** Como autor, quiero distinguir árbol dinámico y prop fijo, para mantener núcleo vanilla. **CA:** Solo árboles sustitución dinámica nativa; otros props requieren mod; variante fija si justificada.
66. **US-066.** Como autor, quiero diseñar marcas y recursos visuales coherentes, para separar representación y mecánica. **CA:** Decals puntuales, marcas longitudinales integradas o IMT voluntario; registrar material, shader, máscaras, UV/tiling, mallas y flags por pieza/nivel.
67. **US-067.** Como autor, quiero consultar ficha transversal y ficha manual separadas, para preparar trabajo del editor. **CA:** Ficha incluye medidas por nivel, AI/donante, lanes, props, estructuras, valores y evidencia según tipo; sin fabricar parámetros desconocidos.
68. **US-068.** Como autor, quiero registrar speed por lane y velocidad real por separado, para no confundir unidades. **CA:** 50 km/h→1.0 nominal; guardar unidad original y conversión exacta; no inferir límite legal de diseño.
69. **US-069.** Como autor, quiero consultar coste construcción, mantenimiento, Noise Accumulation y Radius, para preparar ficha económica. **CA:** Raw AI por nivel/magnitud y donante, método y objetivo separados; no confundir radio con dB.
70. **US-070.** Como autor, quiero estimar mediante donante equivalente o interpolación justificada, para evitar fórmulas arbitrarias. **CA:** Diferencias observadas y dominio explícitos; si evidencia insuficiente dejar pendiente; no sumar recargos de niveles ni inferir cero.
71. **US-071.** Como autor, quiero distinguir valor AI bruto de UI, para no introducir valores erróneos. **CA:** Hipótesis raw/100 y raw×0.0016 no aplicadas como regla; correspondencia exacta controles editor pendiente.

### Editor y render
Origen: WF-20/40/03.

72. **US-072.** Como autor, quiero seleccionar componentes desde tabla y vistas sincronizadas, para editar de manera intuitiva. **CA:** Inspector contextual, inserción ordenada, cotas y nivel visibles; cambios coherentes en vistas.
73. **US-073.** Como autor, quiero ver flechas grandes y siluetas reconocibles, para identificar funciones y modos. **CA:** Peatón, árbol, bus, coche, tram, trolley, monorail reconocibles sin cajas genéricas; apilar representación tram+vehículo compartida.
74. **US-074.** Como autor, quiero activar/desactivar personas, cotas y overlays de edición, para inspeccionar sin contaminar imágenes. **CA:** Capas de editor no aparecen en PNG CS1; props ordinarios excluidos, distintivos conservados.
75. **US-075.** Como autor, quiero generar thumbnail axonométrico vanilla-compatible, para identificar asset en juego. **CA:** PNG 109×100 transparente, sin deformación; semántica común con tooltip.
76. **US-076.** Como autor, quiero generar tooltip frontal y planta corta alineada, para reconocer sección y dirección. **CA:** PNG 492×147; orden/anchos relativos, separadores físicos y marcas sin duplicar ancho; dos composiciones independientes.
77. **US-077.** Como autor, quiero reconocer ancho, región, N/S/W y función en ambas imágenes, para distinguir configuraciones. **CA:** W físico, región/edición y N/S/W ratificada si aplica; sin velocidad o nivel; preservar cantidad/dirección/asimetría y rasgos distintivos. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
78. **US-078.** Como autor, quiero representar secciones densas, para no excluir vías por tamaño gráfico. **CA:** 6+6 y pares difíciles legibles, agrupación solo contiguos homogéneos con conteo/dirección; detectar conflicto en vez de ocultar atributos.
79. **US-079.** Como autor, quiero generar imágenes de auxiliares con plantilla propia, para mostrar silueta funcional. **CA:** Axonometría + lateral/longitudinal y perfil si pertinente; no carriles o PW ficticios.
80. **US-080.** Como autor, quiero generar imágenes de props y decals desde referencias, para mantener apariencia real. **CA:** Imagen/malla/material/patrón/silueta fiable o entrada manual; desconocido no inventado; pareja por asset publicable.
81. **US-081.** Como autor, quiero usar preset Blender externo opcional, para encuadrar objetos largos sin alterar origen. **CA:** Encuadre por extremos proyectados visibles y proporción de salida; poste, brazo y cabezales completos; origen/escala/transform intactos.
82. **US-082.** Como autor, quiero previsualizar y regenerar imágenes individuales o por lotes, para mantener salidas vigentes. **CA:** Preview a tamaño nativo, revisión de plantilla/fuente/asset, aviso de obsolescencia y override excepcional trazable.
83. **US-083.** Como autor, quiero exportar snapshot mínimo y vistas técnicas separadas, para ahorrar espacio sin confundir formatos. **CA:** Snapshot 1×1 admitido, no preview Workshop; frontal XZ/planta XY PNG/SVG independientes de zoom/DPI.

### Persistencia, intercambio y validación
Origen: WF-19/20/11.

84. **US-084.** Como operador, quiero guardar todo el catálogo en SQLite local, para mantener una autoridad única. **CA:** Reapertura conserva AS/revisión, geometría, referencias y estados; Excel no es segundo maestro.
85. **US-085.** Como operador, quiero exportar JSON versionado, para intercambiar y respaldar datos. **CA:** Versiones de esquema, catálogo y entidades separadas; importación valida referencias y preserva faltantes.
86. **US-086.** Como operador, quiero exportar XLSX y CSV derivados, para consultar catálogo fuera de la app. **CA:** Hojas por entidad y vistas aplanadas identificadas; datos derivados no autoridad; revisión de origen incluida.
87. **US-087.** Como operador, quiero importar Excel de plantilla controlada, para editar por lote con seguridad. **CA:** ID/revisión y campos autorizados; diff altas/cambios/conflictos; rechazo de obsoletos/errores y transacción atómica; no fórmulas derivadas como autoridad.
88. **US-088.** Como operador, quiero respaldar antes de migración, para evitar pérdida de datos. **CA:** Copia previa y migración explícita; histórico y referencias publicadas preservados; sin exigir Git/nube.
89. **US-089.** Como autor, quiero distinguir dato conocido, desconocido, no aplicable y pendiente, para no fabricar valores. **CA:** Cero/false/None nativo conocido separado de null con motivo; original y adaptación independientes.
90. **US-090.** Como autor, quiero guardar borrador inválido con diagnóstico, para seguir trabajando sin maquillar errores. **CA:** Error vinculante o faltante imprescindible bloquea solo salida/promoción afectada; borrador exportable identificado.
91. **US-091.** Como autor, quiero consultar evidencia y adaptaciones, para entender alcance de conformidad. **CA:** Fuente, edición, página/tabla, ámbito/fecha/unidad, valor original/exacto/AIN y motivo; submínimos declarados no conformidad exacta.
92. **US-092.** Como curador, quiero registrar compatibilidad por revisión y nivel, para no propagar observaciones sin prueba. **CA:** Criterio, fuente, entorno, resultado, límites, DLC/mod/edificio; diseño válido no equivale a juego validado.
93. **US-093.** Como curador, quiero promover manualmente entre seis estados, para registrar producción real. **CA:** Requisitos por tipo y revisión; editar/exportar/importar no asciende automáticamente; evidencia de archivo real para Asset creado.
94. **US-094.** Como curador, quiero registrar comprobación real en CS1, para identificar revisión verificada. **CA:** Versión, condiciones, DLC/mods, resultado y evidencia; no validar por cálculo, donante o render.
95. **US-095.** Como curador, quiero registrar publicación por colecciones, para conservar historial y alcance. **CA:** Publicado requiere validación real de esa revisión, referencia real, fecha, versión y dependencias; sin subir desde app.
96. **US-096.** Como curador, quiero exportar asset, selección o colección, para producir entregas reproducibles. **CA:** Manifiesto con ID/revisión, fecha, versión de plantilla, salida, estado, advertencias y archivos relativos; no CRP.
97. **US-097.** Como curador, quiero revisar un diseño o metadata sin borrar historial, para preservar publicación anterior. **CA:** Obsolescencia selectiva de evidencia e imágenes; nueva revisión no certificada por la antigua; no invalidar por cambio irrelevante.

## 4. Implementation Decisions — contrato técnico y funcional

### 4.1 Arquitectura y límites de módulos
La arquitectura modular local del flujo WF-20 §18.3, ratificada en la planificación histórica (P59 de esa etapa, no P59 de WF-UX), se conserva. Se proponen las siguientes interfaces conceptuales (no API física ni nombres obligatorios):

| Módulo | Responsabilidad y contrato observable |
|---|---|
| Dominio dimensional y catálogo | Recibe definición/revisión, operación explícita y evidencia; calcula partición, X/W/HW/PW/C, proyección, reglas, diferencias y diagnóstico. No depende de GUI, SQLite ni render. No confunde geometría con compatibilidad. |
| Casos de uso | Crear/editar/revisar, adoptar geometría, previsualizar/confirmar PW y lotes, validar, promover, generar y exportar; cada operación de escritura es coherente y no modifica otros assets por accidente. |
| Persistencia | SQLite local, relaciones y transacciones; revisiones, referencias, evidencia e historial. Migración explícita con copia previa. |
| Intercambio | JSON versionado, openpyxl con plantilla controlada, CSV, manifiesto. Consume revisiones consistentes, no escribe por fuera de los casos de uso. |
| Escena semántica y render | Lee revisión y perfil de vista/plantilla/fuentes; deriva capas para frontal/planta/editor y pareja CS1; produce recursos y diagnóstico de legibilidad. No redefine geometría. |
| GUI | Qt Widgets, catálogo, editor híbrido, inspector, ficha, diagnóstico, imágenes, intercambio. QGraphicsScene/View y QPainter/QImage/QSvgRenderer son opciones técnicas del diseño, no API exigida. |

El modelo de dominio y los casos de uso son la frontera principal de prueba. Las fronteras secundarias solo para persistencia/intercambio y render como salidas observables, más comprobación del flujo UI representativo. No introducir un servicio por familia o un modelo duplicado para Excel, vistas o regiones. No fijar DDL, estructura de carpetas de código, versiones exactas ni formato físico de imágenes ahora. Decisiones de concreción de esta sesión: agrupación de módulos, IDs de historias/CA y organización del documento; no nuevas decisiones HITL.

### 4.2 Contrato lógico, medidas y revisiones
Usar WF-19 §9 y adendas, MODELO_DATOS con autoridad posterior. Entidades: Source/Evidence y RegionalProfile/DimensionRule; PieceDefinition y revisión; Asset, AssetLevel, Geometry/GeometryRevision y ComponentPlacement; LaneRole/LaneInstance; Presentation/Placement; LocalTreatment/NetworkRelation; Donor/NativeObservation; Dependency; Economy/CompatibilityRecord; Collection/Membership; revisiones de asset/plantilla y publicación. Son responsabilidades lógicas, no tablas impuestas. Un asset tiene niveles aplicables, no un asset por prefab; auxiliar independiente un solo nivel (etiqueta conceptual Single, no enum nativo), prop/decal sin campos viales forzados; BuildingInfo cuando aplica. Geometría reutilizable por revisión explícita. N/S/W relación contextual, no clave primaria. Registro visual conserva revisión de asset/plantilla/fuente y overrides; archivos o BLOB no decididos. Versionado separado de esquema, catálogo, entidad, plantilla y publicación; no histórico de cada pulsación.

Magnitudes: unidad original, valor exacto convertido, semántica (ancho neto/agregado/útil/huella/resguardo/entre-ejes/cota longitudinal o vertical), nominal AIN, motivo/evidencia y contexto. Para anchos nominales positivos truncar hacia abajo a 0.1 m después de conversión exacta; no truncar sumas, X, HW, PW calculado, alturas ni fuentes. Mostrar hasta 3 decimales en derivados cuando necesario, sin modificar precisión interna. Usar aritmética decimal exacta (representación física por decidir). Datos crudos y derivados separados; coherencia recalculada. Cuatro estados de dato: conocido (incluye cero/false/None nativo), desconocido con motivo, no aplicable con motivo, candidato pendiente. Evidencia y resultado de validación independientes. Fuente no implica conformidad; datos de donante no sujetos a normalización AIN.

### 4.3 Reglas de geometría vinculantes
- Exclusivamente Roads donde corresponda: W = 2×HW = C + 2×PW; X=0 eje del asset, bordes ±HW, límites C ±(HW−PW). PW simétrico, 0<PW<HW. W 8–64 m en niveles viales; HW 4–32. 64 es límite de diseño indicado, no probado del motor. Ground zonable bilateral W=8n, n=1..8; excepción gravel física 10/efectiva 12 (−1 por lado, sin generalizar); derivados W exacto, no requisito modular. No zonable por función W libre dentro de rango. Auxiliares un nivel y ancho propio, sin PW vial.
- PW≥1.5 exclusivamente G/S; autopista G/S fijo 1.5 por lado. PW no significa acera, material ni clear zone; E/B/T positivo sin mínimo adicional. Arcén y parking paralelo dentro de C, mediana y separadores físicos con ancho; marcas lineales y bordillo integrado no añaden ancho. Partición física disjunta; desglose de pieza que atraviesa límite, overlays y prop lanes no suman ancho. Ancho útil de acera y lane peatonal coinciden; huella y resguardo diferenciados.
- Uniformidad de ancho vehicular nominal por carretera, incluso auxiliares y transporte integrado; si requisito especializado incompatible, excluir configuración, no cambiar solo su lane ni suprimir función. Redes exclusivas y componentes no vehiculares con condiciones propias. N/S/W según familia/clase/velocidad/región; S primero, N/W si útil, sin incrementos universales ni tripletas. Adaptar perfiles mixtos (p.ej. RQ36/RQ31.5) justificadamente o excluir, no promedio automático. Asimetría de cantidad/orden admitida; máximo habitual 4 por sentido, 6 especial, >6 justificado.
- C autoritativa Ground: edición proyecta automáticamente ancho, orden y geometría/función de C a niveles existentes del mismo asset, con transformación compatible local y diagnóstico, no edición independiente de C derivada. PW editable por nivel, adaptación sugerida con diff y aceptación; no copiar props, offsets, paradas, ni crear niveles o propagar a otros assets. Mantener roles explícitos y huérfanos pendientes. Conservar huellas y anchos; si adaptación incompatible, no habilitar nivel ni ocultar conflicto.
- Z local: bordillo ordinario h=0.15 m fijo, acera y mediana elevada Z0, calzada urbana con bordillo, parking integrado y mediana pintada Z−0.15. Ciclovía Z0 en C o PW. Autopista sin bordillo Z0 en niveles aplicables, gravel superficie completa Z0; pavimentada sin bordillo no autopista Z0. Andén/bordillo especial con perfil documentado. Cota física, desnivel, elevación global y VerticalOffset nativo separados; no copiar offset vanilla −0.3 como regla física.

### 4.4 Matriz de familias y evidencia regional
Anexos vinculantes en alcance: WF-06 §§1–6 y P66–71; WF-07 §§1–6 y P72–78; WF-09 y P79–86; WF-12 §6 y P87–94; WF-10 §3 (36 filas) y §§5–6, P95–102 con P101. Incluir familias urbanas, industriales/rurales, autopistas y rampas, transporte integrado/exclusivo, caminata/bici, zonas peatonales, peajes y aeropuertos separados; auxiliares y props/decals. Prioridades A/B/C son curaduría flexible, no estados ni orden obligatorio. Se evalúan US/ES/DE/IT/AU/JP/PE, EU agregado solo documentado. Selección por utilidad, no combinación automática. Conservar exclusiones JP réplicas NEXCO/Shuto exactas, IT nuevas corsie; rampas JP genéricas y pistas convencionales IT admisibles. PE COSAC genérico y ciclovías preexistentes documentadas; isla de embarque con desvío ciclista posterior excluida funcionalmente. Los refinamientos por país y síntesis §22 son evidencia, no aprobación masiva. W físico igual no prueba equivalencia.

D/E/G/F/V: D dimensión y significado; E envolvente por nivel y zoning; G orden físico transversal X y cotas verticales Z, anchos útiles y separadores; F roles/lanes/sentido/permisos/AI/speed/stops/niveles/DLC; V material/marca/prop/malla/flag/lado de circulación. Comparar también economía/ficha/dependencias. Estado igual/diferente/no acreditado/no aplica por eje. G igual permite reutilizar revisión geométrica; solo equivalencia completa acreditada permite un AS con múltiples regiones/colecciones. Diferencia cosmética no obliga variante; espejo solo explícito y acreditado. Código no firma de equivalencia. DLC específico por asset, recurso y edificio, uso vs autoría; None no demuestra ausencia. Mod esencial excluye función completa del núcleo; mod opcional se declara por función. No catálogo histórico aprobado ni cuota fija.

### 4.5 Compatibilidad por nivel y comportamiento
G/S/E/B/T existentes según matriz; no exigir cinco. G única con paradas: derivadas mantienen huella física y modos compatibles, eliminan stop/props exclusivos, convierten plataforma/isla en dura no parada y bahía en zona neutral o función compatible documentada. No árboles/césped dentro de sección derivada; terreno exterior no afectado. PW autopista Ground grava por defecto, E/B/S pavement (Map Theme), T según diseño; no mínimo nuevo E/B/T. Gravel Ground grava, E/B madera candidata, hormigón/asfalto justificados, S/T excepcional. Parking C, peatón y bici admisibles E/B/S/T según diseño; C igual no demuestra conexión. Monorraíl X0 G/E/B, sin S/T, soporte central/pórtico por espacio. E/B soporte central, pareado, pórtico, cabezal, estribo; considerar luz, ancho, espacio, arcos/cables sin umbral universal. Doubledecker básico opcional, red superpuesta con mods; no Double Length. Slope trinchera de muros, transición automática de túnel de segmento único sin nodos físicos internos, recursos de nodo de donante preservados; AAH W8 Bézier 64×12 solo ejemplo. Tunnel: paredes/techo/gálibos/pasillo técnico, no confundir acera funcional. Matriz de extremos y relaciones por nivel, evidencia y límites; no inferir automatismo de todas las transiciones.

P101.01–36 completo es contrato de alcance en el anexo RESOLUCION_P101.md; se incorpora íntegro, no una muestra. Reglas posteriores prevalecen: ciclovía central en segmento recto o curvo sin serpenteo; PW positivo todos niveles. Para lanes, conservar ambos selectores, enums y máscaras verificadas, parámetros consultados compartidos por rol WF-05 salvo stops; geometría/flags/props/speed/AI independientes por evidencia. Registro nativo por PrefabName/nivel/LaneIndex; no asumir capacidad por etiqueta. Los resultados de P101 son decisiones de alcance, no verificaciones de assets. La tabla se aplicará a cada candidato pertinente. La semántica nativo/DLC/condicionado/visual/mod/edificio/no admitido debe quedar disponible para consulta y exportación.

### 4.6 Ficha nativa y visual, economía
Ficha manual distinta de diseño transversal: W/HW/PW, zoning, AI/categoría, nivel/donantes, datos de lane y props con flags, marcas, offsets y referencias. Roles compartidos y auxiliares no suman W; TWLTL visual sin lane vehicular. Piezas, mallas segmento/nodo, materiales/shaders/máscaras/UV/tiling y flags por dominio, Map Theme asfalto/pavement según diseño. Anexo WF-03 §6 mínimo suficiente: distinguir valores crudos, decisiones, recursos exactos pendientes y verificación. Huella/bounds/resguardo/colisión distintos; barreras integradas o independientes; reutilizar definiciones y colocación con anfitrión, referencia de posición, orientación y repetición. Solo sustitución dinámica nativa de árboles; props fijos otros requieren mod si sustitución dinámica. Marcas puntuales decal; longitudinales integradas en _d o IMT opcional. No exigir producción de mallas, texturas o LOD.

Economía WF-18: construcción, mantenimiento, Noise Accumulation y Noise Radius por magnitud/nivel/prefab, raw, objetivo, método y evidencia; donante comparable o adaptación/interpolación justificada, nunca coeficiente universal. Speed nominal por lane km/h÷50, separado de señal original/velocidad legal/de diseño. Contexto declarado extracción CS1 1.21.2-f5, Unity 5.6.7f1, partida normal, todos los assets, sin mod modificador declarado; no pureza certificada. 761 registros, 601 completos, 374 campos ausentes, cero errores reportados. No rellenar ausente con getter cero. Hipótesis UI raw/100 y raw×0.0016 no aplicadas. Parámetro objetivo imprescindible sin evidencia o conversión requerida bloquea solo ficha definitiva afectada; no bloquear diseño por falta de economía.

### 4.7 Imágenes y vistas
Una pareja por asset publicable/revisión (no por nivel), PNG 109×100 thumbnail axonométrico transparente, 492×147 tooltip frontal ilustrado + franja inferior planta corta alineada; snapshot mínimo 1×1 permitido. Ambas composiciones independientes con semántica común, W físico (red), región/edición, N/S/W si ratificada y aplicable; sin velocidad/elevación. Conservar función, orden, número, dirección, asimetría, marcas y rasgos distintivos. En carretera excluir props ordinarios (señales, mobiliario, luminarias), lanes auxiliares y overlays editor; conservar arbolado/barrera/transporte distintivo. Agrupar contiguos homogéneos solo con conteo/dirección, no ocultar separadores. Auxiliares plantilla propia lateral/longitudinal + perfil pertinente, sin W/PW viales ficticios. Prop/decal pareja basada en fuente visual real, silueta fiable o entrada manual. Blender externo opcional: orientar/encuadrar por extensión visible proyectada, independiente de origen funcional; preservar escala y transforms. No fabricar mallas o apariencia desconocida. Preview nativa, regeneración individual/lote, obsolescencia selectiva, override excepcional versionado; conflicto de legibilidad bloquea definitivos afectados. Vistas técnicas PNG/SVG separadas. Paleta, cámara, tipografía, código compacto, biblioteca SVG y algoritmo exacto no ratificados: calibrar contra referencia vanilla durante diseño/implementación sin cambiar geometría. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.

### 4.8 Diagnóstico, intercambio y producción
Diagnóstico por regla, ámbito, revisión, resultado, motivo y evidencia: error vinculante; faltante imprescindible para salida/estado; advertencia por dato no esencial o desviación documentada; no aplica. Borrador inválido permitido con etiqueta; bloqueo selectivo de promoción/definitivos afectados. JSON intercambio/respaldo versionado, Excel plantilla derivada con ID/revisión, diff, validación de lote, aplicación atómica o rechazo de obsoletos/errores, campos autorizados sin fórmulas/derivados como autoridad. Exportación de asset/selección/colección con manifiesto legible de revisiones/estado/diagnósticos/fecha/plantilla/archivos relativos. No CRP, no publicación automática.

| Estado de producción (manual) | Requisitos mínimos por tipo y revisión |
|---|---|
| Propuesto | Identidad/familia/configuración y motivo o procedencia; faltantes permitidos. |
| Diseño transversal definido | Geometría pertinente válida, niveles, roles, cotas, materiales, referencias/adaptaciones. |
| Parámetros editor definidos | Ficha manual aplicable completa, AI, economía/speed/ruido, dependencias concretas, referencias visuales y límites; sin faltantes imprescindibles. |
| Asset creado | Archivo real y referencia verificable o declarada, revisión y recursos correspondientes. |
| Validado en juego | Comprobación real de la revisión, versión CS1, condiciones, DLC/mods, resultados y límites. |
| Publicado | Validación real previa de esa misma revisión; referencia real, fecha, versión, colecciones y alcance/dependencias. |

Sin promoción automática por edición/importación/exportación. Compatibilidad, diagnóstico, evidencia y estado de render no son estados de producción. Nuevas revisiones conservan historia, obsolescencia selectiva, otros assets sin cambio hasta adopción, publicación anterior independiente. Mostrar criterios vigentes y pendientes; no afirmar nueva validación por antigua. Exportación diagnóstica no exige CRP ni pareja definitiva; paquete publicable exige requisitos gráficos y de publicación según WF-11. Copia previa a migración. Sin fase específica de pruebas del Asset Editor.

## 5. Testing Decisions — aceptación verificable de la aplicación
Pruebas del comportamiento de la aplicación local, no una nueva fase de ensayos del Asset Editor. Preferir frontera pública de casos de uso, resultados/revisiones/diagnóstico antes que métodos privados, layout pixel-perfect o estructura de tablas. Casos de dominio repetibles sin iniciar GUI ni CS1; pruebas integradas donde la persistencia o formato sea comportamiento observable. Evidencia previa: ejemplos aritméticos WF-06/07/12, casos de consistencia WF-19 §7, escenarios de prototipo WF-20 (histórico, no tests existentes), nueve pares WF-40 (no golden final). Existe código histórico v1.100 preservado; no se modifica ni se ejecuta en esta revisión. No se han ejecutado pruebas de software en esta sesión.

| ID | Frontera y escenario | Resultado exigido |
|---|---|---|
| AT-01 | Dominio: nominal 3.75, dos 1.25, posición resultante | 3.7 y 2×1.2=2.4 si se trunca; original intacto; X exacta, adaptación no conformidad. |
| AT-02 | Roads: Ground W16 zonable, PW1.5, C13, asimetría | HW8, límites C±6.5; partición exacta, parking íntegro C. W15 zonable ordinario error. |
| AT-03 | Gravel W10/zoning12 y otra pareja no acreditada | Caso 10/12 admitido, otro sin evidencia no definitivo; auxiliar W0.8 ilustrativo no error vial. |
| AT-04 | Roads: PW E/B/T=0 y PW E/B/T positivo inferior a 1.5 | Cero error; positivo no error por mínimo de G/S, sin afirmar conexión. |
| AT-05 | Ancho mixto car 3.0 y bus/tram 3.5 integrados | Error uniformidad, sin corrección automática; donante crudo conservado. |
| AT-06 | Cambio C Ground con E/B existentes, PW local diferente | C y X coherentes; W local recalculado; no crear S/T ni tocar otro AS; diff PW explícito. |
| AT-07 | Ground con árboles, césped, andén y bahía a E/B/S/T | Huellas conservadas, adaptación dura, stop retirado, no crear lane; conflicto si sin transformación. |
| AT-08 | Lane de props y overlay tram+car | Sin aumento W, huella y anfitrión; huérfano retenido y bloquea ficha afectada. |
| AT-09 | Tabla P101 parametrizada (36 filas) | Estado/condición exactos, exclusiones y mod no nativo; caso ciclovía curva sin serpentear permitido y Bicycle Both excluido. |
| AT-10 | Slope AAH y soporte Doubledecker como referencia | Sin imponer 64×12 universal, sin nodos físicos internos; Double Length no dos tableros; no prueba juego. |
| AT-11 | D/E/G/F/V iguales solo en G, distinto prop fijo | Compartir GeometryRevision, evaluar AS distinto; desconocido no igual; cambio no propaga. |
| AT-12 | Identidad/código y regiones | AS inmutable, alias/colisión, PE+US explícito, no publicación renombrada automáticamente. |
| AT-13 | Donante con None nativo y campo ausente, AI cero | Estados distintos; DLC no inferido; escala UI hipotética no aplicada. |
| AT-14 | Transacciones y reinicio SQLite | Datos e historial íntegros; operación fallida no aplica parcialmente; copia previa a migración. |
| AT-15 | JSON ida/vuelta y esquema no soportado | Conserva precisión, revisiones, relaciones/faltantes; versión incompatible diagnosticada sin destruir maestro. |
| AT-16 | XLSX autorizado y lote con revisión antigua o campo prohibido | Diff previo, lote válido atómico; conflicto obsoleto/derivado no autoridad, no modificación parcial. |
| AT-17 | Salidas de lote de dos revisiones | Manifiesto coherente, archivos relativos, formato real y diagnóstico; PNG/SVG técnico, XLSX/CSV/JSON; sin CRP. |
| AT-18 | Render misma revisión con zoom/selección distintos | Misma semántica, tamaño nativo 109×100/492×147, transparencia thumbnail, sin overlays/velocidad/nivel; snapshot válido 1×1.  **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta. |
| AT-19 | Comparar 2+3/3+2, césped/árbol, tram compartido/reservado, 6+6 | Función, orden, dirección y distintivos reconocibles; conflicto reportado si no cabe; no modificar medidas. |
| AT-20 | Auxiliar, señal/decal, brazo largo de semáforo | Plantilla pertinente, fuente conocida o pendiente, encuadre sin recorte/deformación/origen alterado; no W vial inventado. |
| AT-21 | Editar título sin efecto geométrico y cambiar geometría/plantilla | Invalidar solo salidas/criterios afectados, conservar revisión publicada y overrides trazables. |
| AT-22 | Borrador con geometría errónea, economía pendiente o dato no aplicable | Guardable/export diagnóstico; promoción afectada bloqueada; no aplica no error; geometría válida no certificar CS1. |
| AT-23 | Promoción a Asset creado/Validado/Publicado sin evidencia | Rechazada según requisitos; evidencia real de revisión exacta permite registro manual, sin subida automática. |
| AT-24 | Flujo GUI Windows de catálogo a exportación | Edición numérica y sincronía frontal/planta, flechas/modos/inspector, diff PW/Excel, selección/lote, reapertura sin servidor. |

Para render: comprobar atributos semánticos y dimensiones de archivo, inspección a resolución nativa y pares difíciles; no fijar golden estético antes de calibración. Para lógica de promoción usar registros sintéticos claramente identificados en pruebas, jamás convertirlos en evidencia real del catálogo. Criterio de entrega del producto: historias aplicables y AT satisfechos, diagnóstico y trazabilidad reproducibles; el catálogo concreto se promueve candidato a candidato, no por completar software. Comprobación real CS1 exigida solo conforme publicación ratificada, sin inventar fases adicionales.

## 6. Out of Scope
Implementación en esta sesión; CRP generado por aplicación; scripts procedurales in-game; automatización de Asset Editor/Workshop; fase nueva de pruebas del editor; núcleo con mods obligatorios; CS2; optimización texturas/LOD; modelos 3D completos como requisito de diseño transversal; app web, servidor, colaboración multiusuario, macOS/Linux obligatorios; Excel segundo maestro o importación arbitraria; reconstrucción de fuentes ausentes; catálogo final por producto cartesiano; ratificación masiva de medidas regionales; fórmulas económicas no acreditadas; exactitud JP NEXCO/Shuto y nuevas corsie IT diferidas. No reactivar HTML v0.4 como base de producción ni producir v0.5.

## 7. Further Notes — dependencias y puntos de concreción
- Especificación suficiente para descomponer en tickets. No hay repositorio configurado; tracker local documentado. No publicar issue externo ni ejecutar implementación. Etiqueta ready-for-agent describe preparación de spec, no permiso de empezar.
- La selección exacta de assets, donantes, medidas, perfiles de barreras, apoyos, portales, cota estructural, permisos/flags, DLC, recursos visuales, estimaciones AI y compatibilidad permanece por candidato. Ausencia imprescindible bloquea solo su salida. No existe fórmula UI verificada. No se necesita otro volcado general por el mero cierre de WF-18/38/39.
- Fuentes externas: addons.zip disponible en esta sesión, SHA256 coincide con WF-10; no se reextrajo el corpus porque el contrato no requiere nueva auditoría. TSV AI/pilares, originales regionales, Slope.zip, Thumbnails_Vanilla.zip (109 PNG inspeccionados históricamente), Referenciasmovilidad y HTML v0.4 no incluidos en traspaso. Solicitar originales concretos si necesarios para una historia/ticket; no reconstruir ni afirmar inspección actual. El Excel de 112 carreteras histórico no está disponible; si reaparece, conciliar fila a fila.
- Decisiones técnicas a concretar durante tickets: DDL/migraciones, representación decimal, formato exacto JSON/manifiesto y plantilla Excel, vocabulario completo de códigos, empaquetado/licencias/versiones compatibles, bibliotecas gráficas, algoritmo de escena/cámara/paleta, política física de archivos. No cambian alcance ratificado. No hay métricas de rendimiento ni cantidades finales aprobadas; no inventarlas.
- Dependencias de trabajo para /to-tickets (propuesta de orden, no tickets aún): núcleo dominio+persistencia y evidencia → flujo de edición/proyección → ficha/compatibilidad y curaduría; escena semántica consume revisiones válidas; intercambio usa contrato y revisión; diagnóstico/promociones y exportación integran resultados. Permitir tracer bullets verticales en vez de grandes capas aisladas. Pruebas de aplicación dentro de cada ticket, no fase específica de editor.
- Siguiente acción: /to-tickets sobre SPEC-001, preparar tickets con historias, CA, bloqueos y criterios de entrega, sin iniciar código hasta autorización expresa.



## 8. Decisiones UX vigentes por ámbito
P01–P22: ver registro literal incluido al final; las disposiciones sustituidas no son vigentes. Las siguientes decisiones se expresan una sola vez como registro normativo de contraste; cuando la disposición indica una corrección, prevalece esta sobre el enunciado histórico.
- P23: Reservar Asymmetric Road para la distribución desigual de carriles de circulación por sentido. **Precisión:** Conforme: reservar Asymmetric Road a carriles de circulación.
- P24: Utilizar descriptores específicos para estacionamientos, aceras, ciclovías, medianas y otros componentes asimétricos. **Precisión:** Ampliar síntesis: otros componentes requieren descriptores específicos, no definición Asymmetric Road.
- P25: Mantener independientes Design Region, Signage Style, Marking Style, Driving Side y Measurement System, con las definiciones anteriores. **Precisión:** Ampliar: cinco dimensiones independientes, no solo región y estilos.
- P26: Clasificar los recursos auxiliares tanto por su función como por su tipo nativo, incluyendo Props y Trees. **Precisión:** Añadir clasificación dual función/tipo nativo, incluidos Props y Trees.
- P27: Definir la geometría y producción de Embedded Buildings independientemente de su posterior asignación a Networks. **Precisión:** Añadir independencia de diseño/producción de Embedded Buildings y asignación.
- P28: Mantener las Markings como elementos de diseño, especificando su integración en _d para Vanilla Edition y excluyendo IMT como dependencia. **Precisión:** Conforme; P146 precisa marcas longitudinales.
- P29: ¿Incorporar Quays como familia independiente de AIN? **Precisión:** Conforme: familia independiente.
- P30: Corrección expresa 03599: Flood Walls AI propia y Canals; no Quays terrestres como categoría equivalente.
- P31: ¿Separar perfil geométrico, función y equipamiento? **Precisión:** Añadir separación perfil, función y equipamiento.
- P32: ¿Contemplar circulación peatonal y ciclista integrada? **Precisión:** Añadir circulación peatonal/ciclista condicionada a evidencia Vanilla.
- P33: ¿Contemplar Quays industriales con equipamiento portuario? **Precisión:** Añadir Quays industriales con equipamiento portuario.
- P34: ¿Mantener Flood Walls como familia diferenciada de Quays? **Precisión:** Conforme: Flood Walls independiente.
- P35: ¿Definir parámetros dimensionales específicos, sin heredar las restricciones de Roads? **Precisión:** Conforme: dimensiones específicas.
- P36: ¿Mantener Land Side y Water Side como referencias de orientación? **Precisión:** Añadir Land Side / Water Side.
- P37: ¿Investigar la compatibilidad nativa con terreno y agua antes de fijar dimensiones y variantes? **Precisión:** Conforme: investigación nativa previa.
- P38: ¿Asignar provisionalmente la familia a AIN-18, sin modificar AIN-03? **Precisión:** Asignación histórica provisional AIN-18; P183 separa contrato temprano y curaduría; no ampliar AIN-03.
- P39: Mantener Quays, Flood Walls y Canals como familias con contratos geométricos específicos. **Precisión:** Conforme: contratos geométricos específicos.
- P40: Clasificar Canals por perfil geométrico, función y acabado. **Precisión:** Añadir clasificación Canals por perfil, función y acabado.
- P41: Incorporar Terrain & Water Compatibility como categoría transversal de validación. **Precisión:** Añadir Terrain & Water Compatibility transversal.
- P42: Diferir la investigación detallada de las tres familias sin bloquear AIN-03. **Precisión:** Conforme: diferir detalle sin bloquear AIN-03.
- P43: Interpretar las propiedades nativas según la AI de cada Network. **Precisión:** Conforme: interpretación contextual AI.
- P44: Separar ancho nominal, ancho físico del Mesh y ancho funcional. **Precisión:** Añadir distinción ancho nominal, físico y funcional.
- P45: Interpretar Half Width como Corner Radius en Quays y como semiancho en Flood Walls y Canals. **Precisión:** Precisar Half Width: Corner Radius Quays; semiancho Flood Walls y Canals según decisión ratificada, sin generalizar W/HW/PW/C.
- P46: Conservar Pavement Width sin utilizarlo en cálculos de estas tres familias, salvo nueva evidencia. **Precisión:** Precisar PW conservado sin cálculo en las tres familias salvo evidencia nueva.
- P47: Mantener independientes Min Height, Water Block Offset y profundidad física del Mesh. **Precisión:** Añadir independencia Min Height, Water Block Offset y profundidad mesh.
- P48: Utilizar la igualdad entre Min Height y Water Block Offset como configuración sugerida de Canals, no como restricción obligatoria. **Precisión:** Añadir igualdad sugerida, no obligatoria, en Canals.
- P49: Utilizar Medium Canal como referencia de las transiciones nativas verificadas. **Precisión:** Añadir Medium Canal como referencia de transiciones observadas, no certificación nueva.
- P50: Adoptar Bridge Shader para Quays y Canals, y Basic Shader para Flood Walls, como perfiles de producción de referencia. **Precisión:** Conforme: perfiles shader de referencia, no exclusividad universal.
- P51: Incorporar Lanes de tipo Ferry en el modelo funcional de Canals. **Precisión:** Añadir Ferry Lanes en Canals.
- P52: Representar terreno, depresión y bloqueo de agua sin implementar simulación hidráulica. **Precisión:** Añadir representación de terreno, depresión y bloqueo agua; no simulación hidráulica.
- P53: Conservar SPEC-001 como base y ampliarla mediante revisión trazable, sin sustituirla.
- P54: Restringir las fórmulas W/HW/PW/C de US-015 al dominio vial correspondiente. **Precisión:** Conservar restricción W/HW/PW/C original además de corrección expresa: cinco editores con cálculos/lógica propios, evitar condicionales dispersos.
- P55: Mantener las cuatro divisiones existentes e incorporar Quays, Flood Walls y Canals como familias de Auxiliary Networks. **Precisión:** Conservar cuatro divisiones; Quays/Flood Walls/Canals en Auxiliary Networks; Fences según P54.
- P56: Definir los contratos comunes de familia y AI antes de implementar geometría y biblioteca no vial.
- P57: Conservar las 104 propuestas históricas, consolidándolas en requisitos sin duplicidades.
- P58: Mantener WF-04 como autoridad de identidad y nomenclatura, incorporando asistencia de nombres sin sustituir su gramática.
- P59: Mantener los 32 tickets como base y permitir subdivisiones justificadas tras consolidar los contratos.
- P60: Asignar un propietario explícito a las capacidades transversales de interfaz, edición y preferencias.
- P61: Aprobar la delimitación de AIN-03 indicada en §9.
- P62: Mantener la producción manual en CS1, sin convertir AIN en generador de CRP, modelador 3D o editor de texturas.
- P63: Conservar las 97 historias y los 24 AT originales como base trazable, ampliando o refinando los necesarios sin renumerarlos arbitrariamente.
- P64: No reabrir AIN-01 ni AIN-02 salvo que se identifique una incompatibilidad concreta que lo justifique.
- P65: Una ventana principal con navegación por familia y editores especializados.
- P66: Paneles redimensionables y ocultables, con contexto permanente del candidato.
- P67: Compartir servicios y controles mediante composición, manteniendo cálculos independientes.
- P68: Diccionario centralizado utilizado por inspector, diagnósticos, ayudas y fichas.
- P69: Diferenciar estado del valor, aplicabilidad y evidencia.
- P70: Capas gráficas configurables según familia y contexto.
- P71: Zoom, desplazamiento, encuadre y exageración vertical sin alterar los datos.
- P72: Mantener independientes reflexión física e inversión funcional.
- P73: Diferenciar Undo/Redo del historial de revisiones persistidas.
- P74: Free Width y Fixed Width con ajustes explícitamente autorizados.
- P75: Comparación de elevaciones preservando las reglas de proyección existentes.
- P76: Diagnósticos navegables con gravedad y alcance de bloqueo.
- P77: Biblioteca con definiciones, presets, instancias y procedencia diferenciados.
- P78: Catálogo común con filtros específicos de familia.
- P79: Recuperación de borradores sin sobrescribir revisiones confirmadas.
- P80: Preferencias diferenciadas por ámbito.
- P81: Panel de preparación manual para Asset Editor con copia de parámetros.
- P82: Mantener los contratos existentes de thumbnails y tooltips hasta WF-UX-05.
- P83: Introducir las capacidades transversalmente según sus dependencias, sin esperar hasta AIN-32.
- P84: Mantener protegido el alcance de AIN-03 conforme a §13.
- P85: Conservar literalmente las descripciones nativas en inglés.
- P86: Separar descripción nativa, traducción, interpretación y comportamiento observado.
- P87: Identificar cada propiedad por entidad y nombre.
- P88: Diferenciar ausencia de tooltip, comportamiento desconocido y ausencia de efecto observado.
- P89: Conservar valores de donantes para propiedades insuficientemente verificadas.
- P90: Mantener enumeraciones nativas con agrupaciones visuales propias de AIN.
- P91: Separar Native Network Tags de Catalog Tags.
- P92: No convertir hipótesis no verificadas en validaciones bloqueantes.
- P93: Utilizar un diccionario común con interpretaciones específicas por AI, familia y elevación.
- P94: Conservar las fuentes originales y su historial de correcciones.
- P95: Incorporar un registro independiente de Native Flags con sus descripciones y evidencia.
- P96: Conservar las opciones nativas duplicadas o ambiguas hasta verificar su identidad interna.
- P97: Diferenciar disponibilidad de una propiedad, aplicabilidad y comportamiento efectivo.
- P98: Mantener Double Length y Double Decker como conceptos independientes.
- P99: Introducir progresivamente el diccionario según las necesidades de cada etapa, sin ampliar innecesariamente AIN-03.
- P100: Diferenciar representación técnica, funcional, de producción y de presentación.
- P101: Compartir componentes gráficos sin compartir obligatoriamente los motores geométricos.
- P102: Propuesta original sustituida por respuesta 05166 y P122: X transversal, Y longitudinal, Z vertical.
- P103: Identificar explícitamente los orígenes y referencias de coordenadas.
- P104: Disponer de vistas especializadas según cada familia.
- P105: Diferenciar geometría física, funcional, mesh y envolventes de comportamiento.
- P106: Incorporar las 16 capas gráficas propuestas según su aplicabilidad.
- P107: Organizar las cotas en cuatro niveles de detalle.
- P108: Permitir configurar la precisión visual sin alterar la precisión interna.
- P109: Mantener sincronizada la selección entre vistas, tabla e inspector.
- P110: Incorporar zoom, pan, encuadre, cuadrícula e indicador de escala.
- P111: Permitir exageración vertical identificada explícitamente.
- P112: Utilizar una paleta semántica adaptable a los temas de interfaz. **Precisión:** Respuesta 05166 añade mejorar paleta con colores de calzadas; P123–132 desarrollan; no HEX aprobados.
- P113: Utilizar símbolos vectoriales reconocibles en lugar de cajas genéricas.
- P114: No depender exclusivamente del color para comunicar estados.
- P115: Representar las diferencias entre elevaciones mediante estados visuales.
- P116: Mantener los formatos de thumbnail y tooltip previamente establecidos.
- P117: Utilizar composiciones independientes para vistas técnicas, thumbnails y tooltips.
- P118: Diseñar plantillas visuales específicas para las cinco familias.
- P119: Vincular los recursos visuales a la revisión de origen del candidato.
- P120: Adoptar los criterios CV-01–CV-14 como base de aceptación visual.
- P121: Mantener protegido el alcance de AIN-03 según §11.
- P122: Adoptar definitivamente X transversal, Y longitudinal y Z vertical.
- P123: Separar las paletas de materiales, funciones, representación técnica e interfaz.
- P124: Utilizar colores representativos de materiales reales y superficies Vanilla como referencia.
- P125: Permitir variaciones cromáticas según los perfiles regionales.
- P126: Utilizar Material Symbols como biblioteca preferente de iconos generales.
- P127: Permitir bibliotecas externas complementarias cuando aporten símbolos adecuados.
- P128: Crear símbolos propios para elementos especializados de AIN.
- P129: Diferenciar iconos de interfaz, símbolos técnicos, siluetas físicas y símbolos de presentación.
- P130: Utilizar SVG como formato preferente y distribuir los recursos localmente.
- P131: Registrar procedencia, licencia y versión de los recursos gráficos.
- P132: Evaluar la paleta definitiva y la legibilidad mediante prototipos gráficos reales.
- P133: Separar diseño, definición técnica, producción de recursos, configuración, verificación y publicación.
- P134: Mantener la producción manual en Blender y Asset Editor.
- P135: Diferenciar Network Candidate, Candidate Revision, Network Variant y Production Record.
- P136: Mantener independientes Network Family, Network AI y Shader.
- P137: Proporcionar tablas de coordenadas y geometría de referencia para producción.
- P138: No convertir AIN en un modelador automático de meshes tridimensionales.
- P139: Permitir múltiples Segment Definitions por variante.
- P140: Permitir múltiples Node Definitions por variante.
- P141: Conservar las condiciones nativas de segmentos y nodos.
- P142: Diferenciar reflexión física, inversión funcional, reflexión de mesh y orientación nativa.
- P143: Incorporar Shader Profiles versionados.
- P144: Registrar mapas de textura y sus canales según el shader aplicable. **Precisión:** Corrección 05490: no exigir _c/_i para meshes Networks; no extrapolar a otros recursos.
- P145: No incorporar un editor de UV Maps o texturas.
- P146: Mantener las marcas longitudinales integradas en _d, sin dependencia de IMT.
- P147: Incorporar Vertex Paint Profiles específicos por shader.
- P148: Registrar Main Mesh, LOD Mesh y sus texturas como recursos relacionados.
- P149: Registrar indicadores de complejidad sin imponer presupuestos universales no verificados.
- P150: Diferenciar estructuras físicas de las propiedades nativas Pillar y Middle Pillar.
- P151: Mantener Double Decker como configuración estructural independiente.
- P152: Diferenciar Prop Resource, Prop Placement, Prop Condition y Prop Preset.
- P153: Reutilizar el diccionario Native Flags para las condiciones de producción.
- P154: Identificar los recursos independientemente de sus nombres de archivo.
- P155: Permitir recursos compartidos con referencias a versiones concretas.
- P156: Diferenciar biblioteca reutilizable y paquete de producción.
- P157: Incorporar comprobaciones de integridad y disponibilidad de archivos. **Precisión:** Corrección 05490: ausencia _c/_i no es diagnóstico para meshes Networks.
- P158: Incorporar un panel de preparación manual para Asset Editor.
- P159: Diferenciar preparación del diseño, disponibilidad de recursos y verificación.
- P160: Vincular las verificaciones a revisiones concretas.
- P161: Detectar verificaciones potencialmente desactualizadas tras modificaciones.
- P162: Adoptar CP-01–CP-18 como base de aceptación de producción.
- P163: Mantener la independencia de los cinco editores especializados durante la producción.
- P164: Diferir las reglas técnicas de shaders, canales y Vertex Paint que carezcan de evidencia suficiente.
- P165: Mantener protegido el alcance de AIN-03.
- P166: Conservar los 32 tickets originales como unidades de trazabilidad.
- P167: Mantener AIN-01 y AIN-02 cerrados salvo incompatibilidad demostrada.
- P168: Completar y aceptar AIN-03 antes de iniciar nuevas capacidades de implementación.
- P169: Organizar la implementación en seis bloques de responsabilidad.
- P170: Incorporar los seis tickets transversales AIN-S01–S06.
- P171: Implementar los servicios compartidos progresivamente, evitando abstracciones prematuras.
- P172: Subdividir AIN-07 en biblioteca y cuatro editores auxiliares.
- P173: Subdividir AIN-08 en lanes, overlays, props e inspector.
- P174: Subdividir AIN-12 en apoyos, monorail y configuraciones estructurales especiales.
- P175: Subdividir AIN-19 en siete unidades de producción.
- P176: Subdividir AIN-21 en fichas técnicas y preparación Asset Editor.
- P177: Subdividir AIN-22 en vistas viales, auxiliares y exportación gráfica.
- P178: Subdividir AIN-25 por familia y recursos de objetos.
- P179: Subdividir AIN-26 en revisiones, obsolescencia y regeneración.
- P180: Subdividir AIN-30 en preparación, verificación y autorización de entrega.
- P181: Adoptar provisionalmente las 64 unidades ejecutables propuestas. **Precisión:** 64 unidades provisionales, no aprobación de cada arista.
- P182: Definir dependencias por capacidad necesaria, no únicamente por ticket padre.
- P183: Separar el contrato temprano de familias de la curaduría de AIN-18.
- P184: Mantener el catálogo común para los cinco editores.
- P185: Utilizar Quays como primer editor auxiliar de referencia, sujeto a evidencia.
- P186: Adoptar las nueve etapas de entrega E0–E8 como planificación inicial. **Precisión:** Nueve etapas iniciales, no autorización de ejecución.
- P187: Mantener TDD por fronteras y pruebas de regresión existentes.
- P188: Adoptar el contrato de trazabilidad de tickets del apartado 17.
- P189: Preservar los identificadores de las historias US y criterios AT originales.
- P190: Incorporar los criterios CV y CP a la aceptación correspondiente.
- P191: Materializar los contratos ratificados en documentación persistente.
- P192: Recuperar la trazabilidad individual de las 104 propuestas históricas antes del cierre documental.
- P193: Verificar formalmente el grafo de dependencias antes de publicar los tickets revisados.
- P194: Adoptar los criterios RI-01–RI-15 para cerrar WF-UX-07.
- P195: Exigir autorización expresa antes de iniciar cada nueva unidad de implementación.

Detalle de capas: Physical Geometry, Functional Geometry, Mesh Geometry, Dimensions, Coordinates, Direction, Props & Trees, Markings, Terrain, Water, Collision Envelope, Water Blocking, Structures, Reference, Diagnostics, Selection. Cotas D1 general, D2 componentes, D3 funcional, D4 producción.

## 9. Registro de disposiciones US/AT
Consultar BLOQUE_A_US_AT.md y los cotejos originales. Las propuestas separadas no son criterios adicionales ratificados.

## 10. Registro complementario RC (propuestas, no nuevas US)
# Requisitos complementarios RC-001–104 y aceptación individual

Propuesta documental: un identificador estable por obligación UX, no una nueva US ni ticket. AC conserva agrupación por propietario. Referencias US/AT heredadas son candidatas, no equivalencia certificada. Los detalles de casos son propuestas analíticas; no amplían ratificación. Para D, usar evidencia nativa versionada; sin ella registrar desconocido, no bloquear por hipótesis. Para P, ratificar detalles materiales antes de ejecutar.

## RC-001 — Diccionario central de nomenclatura
- Origen: UX-01, bloque 01723, UI-01; P68, P85, P87; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Diccionario central de nomenclatura.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar dos propiedades equivalentes», entonces ambas remiten a la misma entrada canónica.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-002 — Generador asistido de nombres
- Origen: UX-02, bloque 01723, UI-02; P58; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Generador asistido de nombres.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear un candidato con datos completos», entonces se propone un nombre derivado sin cambiar su ID.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-003 — Nombres semánticos de componentes
- Origen: UX-03, bloque 01723, UI-02; P58, P68; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Nombres semánticos de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar dos componentes de funciones distintas», entonces los nombres distinguen sus funciones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-004 — Espacio de trabajo con paneles redimensionables
- Origen: UX-04, bloque 01723, UI-03; P65, P66; -.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Espacio de trabajo con paneles redimensionables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «redimensionar un panel», entonces los demás siguen accesibles sin alterar el candidato.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-005 — Capas gráficas independientes
- Origen: UX-05, bloque 01723, UI-04; P70, P106; CV07.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Capas gráficas independientes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «alternar una capa», entonces las otras conservan su visibilidad y datos.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-006 — Vértices, cotas y coordenadas consultables
- Origen: UX-06, bloque 01723, UI-04; P103, P107, P108, P137; CV01,CV03.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Vértices, cotas y coordenadas consultables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar un vértice y una cota», entonces se muestran coordenadas X/Y/Z y dimensión correspondiente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-007 — Inspector contextual por entidad
- Origen: UX-07, bloque 01723, UI-05; P68, P69, P109; CV06.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector contextual por entidad.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar dos tipos de entidad», entonces el inspector cambia a sus propiedades aplicables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-008 — Zoom, desplazamiento y ajuste a selección
- Origen: UX-08, bloque 01723, UI-04; P71, P110; CV02.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Zoom, desplazamiento y ajuste a selección.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «hacer zoom y ajustar a selección», entonces la selección queda visible sin modificar geometría.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-009 — Escala vertical configurable
- Origen: UX-09, bloque 01723, UI-04; P71, P111; CV09.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Escala vertical configurable.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar escala vertical», entonces la representación cambia y las cotas reales permanecen.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-010 — Duplicación, reflexión y edición múltiple
- Origen: UX-10, bloque 01723, UI-06; P72, P73, P142; CP03.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Duplicación, reflexión y edición múltiple.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar varios componentes y duplicar o reflejar», entonces se conservan originales y se distingue inversión funcional.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-011 — Deshacer y rehacer
- Origen: UX-11, bloque 01723, UI-06; P73; -.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Deshacer y rehacer.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar un valor, deshacer y rehacer», entonces se recuperan exactamente los estados anterior y posterior.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-012 — Modos Free Width y Fixed Width
- Origen: UX-12, bloque 01723, UI-07; P74; CV01.
- Propietario propuesto: AIN-05; grupo AC-07; US candidatas: US-019, US-020, US-024, US-025; AT candidatos: —.
- Obligación: Modos Free Width y Fixed Width.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar ancho en ambos modos», entonces Free Width permite cambio total y Fixed Width conserva el ancho fijado o rechaza operación incompatible.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-013 — Comparación visual entre elevaciones
- Origen: UX-13, bloque 01723, UI-08; P75, P115; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Comparación visual entre elevaciones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar dos elevaciones», entonces se muestran diferencias sin sobrescribir excepciones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-014 — Diagnósticos navegables
- Origen: UX-14, bloque 01723, UI-09; P76, P114; CV10.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Diagnósticos navegables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «activar un diagnóstico asociado a entidad», entonces se localiza la entidad y su motivo.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-015 — Biblioteca de componentes con miniaturas
- Origen: UX-15, bloque 01723, UI-10; P77, P113; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Biblioteca de componentes con miniaturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir biblioteca», entonces cada componente con miniatura disponible muestra su referencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-016 — Favoritos y componentes utilizados recientemente
- Origen: UX-16, bloque 01723, UI-10; P77, P80; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Favoritos y componentes utilizados recientemente.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «marcar favorito y usar un componente», entonces se recupera en favoritos y recientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-017 — Búsqueda y filtros de propiedades
- Origen: UX-17, bloque 01723, UI-11; P78; -.
- Propietario propuesto: AIN-18; grupo AC-11; US candidatas: US-002, US-009, US-012, US-013; AT candidatos: —.
- Obligación: Búsqueda y filtros de propiedades.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «buscar una propiedad y aplicar filtro», entonces solo aparecen coincidencias aplicables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-018 — Comparación visual entre revisiones
- Origen: UX-18, bloque 01723, UI-12; P119, P135; CV13.
- Propietario propuesto: AIN-26A; grupo AC-12; US candidatas: US-097, US-082; AT candidatos: —.
- Obligación: Comparación visual entre revisiones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar dos revisiones», entonces se distinguen cambios sin modificar ninguna.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-019 — Atajos de teclado y menús contextuales
- Origen: UX-19, bloque 01723, UI-13; P80; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Atajos de teclado y menús contextuales.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «invocar acción mediante menú y atajo documentado», entonces ambos ejecutan la misma acción permitida.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-020 — Temas claro y oscuro
- Origen: UX-20, bloque 01723, UI-13; P80, P112; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Temas claro y oscuro.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «alternar tema claro y oscuro», entonces se conserva contenido y legibilidad.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-021 — Persistencia de preferencias de interfaz
- Origen: UX-21, bloque 01723, UI-13; P80; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Persistencia de preferencias de interfaz.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar preferencia y reabrir interfaz», entonces se recupera el valor guardado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-022 — Copia directa de parámetros al Asset Editor
- Origen: UX-22, bloque 01723, UI-14; P81, P158; CP13.
- Propietario propuesto: AIN-21B; grupo AC-14; US candidatas: US-067; AT candidatos: —.
- Obligación: Copia directa de parámetros al Asset Editor.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «copiar un parámetro aplicable», entonces se obtiene valor y unidad para transferencia manual.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-023 — Indicadores de procedencia de datos
- Origen: UX-23, bloque 01723, UI-05; P69, P86, P88; CP12.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Indicadores de procedencia de datos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar un dato derivado y otro introducido», entonces se distingue su procedencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-024 — Accesibilidad y escalado DPI
- Origen: UX-24, bloque 01723, UI-03; P66, P114; CV10.
- Propietario propuesto: AIN-S05; grupo AC-03; US candidatas: US-073, US-074; AT candidatos: —.
- Obligación: Accesibilidad y escalado DPI.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar escala DPI», entonces controles y textos siguen utilizables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-025 — Ayuda contextual y glosario
- Origen: UX-25, bloque 01723, UI-09; P68, P85, P86; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Ayuda contextual y glosario.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar ayuda de una propiedad», entonces se muestra definición vinculada al glosario.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-026 — Indicador de cambios sin confirmar
- Origen: UX-26, bloque 01723, UI-12; P73, P79; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Indicador de cambios sin confirmar.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar sin confirmar y luego confirmar», entonces el indicador distingue ambos estados.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-027 — Recuperación de borradores ante cierre inesperado
- Origen: UX-27, bloque 01723, UI-12; P79; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Recuperación de borradores ante cierre inesperado.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «reabrir tras cierre inesperado con borrador disponible», entonces se ofrece recuperación sin sustituir silenciosamente revisión confirmada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-028 — Paleta de componentes
- Origen: UX-28, bloque 01856, UI-10; P77, P113; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Paleta de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir paleta y seleccionar componente», entonces se identifica el componente antes de insertarlo.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-029 — Compositor visual
- Origen: UX-29, bloque 01856, UI-10; P70, P77, P105; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Compositor visual.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «componer dos componentes compatibles», entonces se representa su disposición sin alterar otros elementos.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-030 — Presets de Markings
- Origen: UX-30, bloque 01856, UI-15; P28, P77, P146; CP16.
- Propietario propuesto: AIN-19F; grupo AC-16; US candidatas: US-065, US-066; AT candidatos: —.
- Obligación: Presets de Markings.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «aplicar preset de Markings», entonces se conservan sus parámetros y procedencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-031 — Presets de Props
- Origen: UX-31, bloque 01856, UI-15; P77, P152; -.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Presets de Props.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «aplicar preset de Props», entonces se distinguen recurso y colocación.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-032 — Configuración global y excepciones
- Origen: UX-32, bloque 01856, UI-08; P75, P93; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Configuración global y excepciones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar configuración global con excepción local», entonces la excepción se conserva.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-033 — Thumbnails derivados del modelo
- Origen: UX-33, bloque 01856, UI-16; P116, P117, P119; CV11,CV13.
- Propietario propuesto: AIN-23; grupo AC-18; US candidatas: US-075, US-077; AT candidatos: —.
- Obligación: Thumbnails derivados del modelo.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «solicitar thumbnail de revisión», entonces la representación corresponde al modelo de esa revisión.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-034 — Panel de transferencia al Asset Editor
- Origen: UX-34, bloque 01856, UI-14; P81, P158; CP13.
- Propietario propuesto: AIN-21B; grupo AC-14; US candidatas: US-067; AT candidatos: —.
- Obligación: Panel de transferencia al Asset Editor.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir transferencia manual», entonces se muestran parámetros y recursos aplicables sin generar CRP.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-035 — Clasificación semántica de componentes
- Origen: UX-35, bloque 02034, UI-10; P26, P77; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Clasificación semántica de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «clasificar dos componentes distintos», entonces se distinguen función y tipo aplicable.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-036 — Identificación explícita de usuarios de Shared Lanes
- Origen: UX-36, bloque 02034, UI-02; P58, P105; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Identificación explícita de usuarios de Shared Lanes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar Shared Lane», entonces se identifican explícitamente usuarios permitidos.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-037 — Configuraciones iniciales con procedencia
- Origen: UX-37, bloque 02034, UI-10; P69, P77, P89; CP12.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Configuraciones iniciales con procedencia.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear desde configuración inicial», entonces se registra origen sin confundirlo con dato verificado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-038 — Diccionario de parámetros nativos y derivados
- Origen: UX-38, bloque 02034, UI-01; P68, P85, P87; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Diccionario de parámetros nativos y derivados.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar parámetro nativo y derivado», entonces se distinguen definición, unidad y procedencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-039 — Anclajes relativos y absolutos para Markings
- Origen: UX-39, bloque 02034, UI-15; P28, P103, P146; CP02.
- Propietario propuesto: AIN-19F; grupo AC-16; US candidatas: US-065, US-066; AT candidatos: —.
- Obligación: Anclajes relativos y absolutos para Markings.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar geometría con anclajes relativos y absolutos», entonces cada anclaje conserva su semántica.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-040 — Coordenadas locales y globales de Props
- Origen: UX-40, bloque 02034, UI-15; P103, P122, P152; CP02.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Coordenadas locales y globales de Props.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar posición de Prop», entonces se distinguen coordenadas locales y globales.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-041 — Indicadores Vanilla/DLC/Mod/No verificado
- Origen: UX-41, bloque 02034, UI-09; P69, P92, P97; CP12.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Indicadores Vanilla/DLC/Mod/No verificado.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar recursos con estados distintos», entonces se muestran Vanilla/DLC/Mod/No verificado según evidencia.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-042 — Distribución controlada del espacio disponible
- Origen: UX-42, bloque 02034, UI-07; P74; CV01.
- Propietario propuesto: AIN-05; grupo AC-07; US candidatas: US-019, US-020, US-024, US-025; AT candidatos: —.
- Obligación: Distribución controlada del espacio disponible.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «redistribuir espacio disponible», entonces se respetan restricciones o se informa incompatibilidad.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-043 — Selección de elevaciones aplicables
- Origen: UX-43, bloque 02034, UI-08; P75, P97; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Selección de elevaciones aplicables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar elevaciones aplicables», entonces no se crean configuraciones en niveles no aplicables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-044 — Exportación de configuraciones reutilizables
- Origen: UX-44, bloque 02034, UI-14; P135, P156; CP10.
- Propietario propuesto: AIN-27; grupo AC-19; US candidatas: US-085; AT candidatos: —.
- Obligación: Exportación de configuraciones reutilizables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «exportar configuración reutilizable», entonces se conserva identidad y versión de origen.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-045 — Reordenamiento visual con validación previa
- Origen: UX-45, bloque 02034, UI-06; P73, P74, P76; -.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Reordenamiento visual con validación previa.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «intentar reordenamiento incompatible», entonces se informa antes de confirmar y no se altera estado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-046 — Previsualización de consecuencias antes de aplicar cambios
- Origen: UX-46, bloque 02034, UI-09; P74, P76; CV10.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Previsualización de consecuencias antes de aplicar cambios.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «previsualizar cambio», entonces se muestran consecuencias antes de confirmación.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-047 — Etiquetas automáticas derivadas del candidato
- Origen: UX-47, bloque 02237, UI-11; P58, P78; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Etiquetas automáticas derivadas del candidato.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «modificar dato del candidato», entonces las etiquetas derivadas reflejan el dato vigente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-048 — Separar nombre, dirección y posición de componentes
- Origen: UX-48, bloque 02237, UI-02; P58, P72; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Separar nombre, dirección y posición de componentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar posición sin cambiar nombre», entonces nombre, dirección y posición permanecen independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-049 — Distinguir Surface Elevation de Lane Vertical Offset
- Origen: UX-49, bloque 02237, UI-04; P87, P103, P105; CV03.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Distinguir Surface Elevation de Lane Vertical Offset.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar superficie y carril», entonces se distinguen Surface Elevation y Lane Vertical Offset.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-050 — Representar entidades funcionales superpuestas
- Origen: UX-50, bloque 02237, UI-04; P105, P106; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Representar entidades funcionales superpuestas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «mostrar entidades coincidentes», entonces ambas son identificables sin fusionarlas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-051 — Distinguir ancho predeterminado y personalizado
- Origen: UX-51, bloque 02237, UI-05; P69, P89; CP12.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Distinguir ancho predeterminado y personalizado.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar ancho inicial y editado», entonces se distingue predeterminado de personalizado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-052 — Identidad independiente de anclajes coincidentes
- Origen: UX-52, bloque 02237, UI-15; P103, P152, P154; CP02.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Identidad independiente de anclajes coincidentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear dos anclajes coincidentes», entonces mantienen identidades independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-053 — Inspector especializado por categoría de Prop
- Origen: UX-53, bloque 02237, UI-15; P87, P152; -.
- Propietario propuesto: AIN-08C; grupo AC-17; US candidatas: US-063; AT candidatos: —.
- Obligación: Inspector especializado por categoría de Prop.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Props de categorías distintas», entonces se muestran propiedades aplicables a cada categoría.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-054 — Conversión visible km/h ↔ Speed Limit
- Origen: UX-54, bloque 02237, UI-05; P68, P87; CP13.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Conversión visible km/h ↔ Speed Limit.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «introducir 50 km/h», entonces se muestra Speed Limit 1.0 según convención ratificada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-055 — Dirección principal y excepciones funcionales
- Origen: UX-55, bloque 02237, UI-02; P72, P105; CV04.
- Propietario propuesto: AIN-08A; grupo AC-15; US candidatas: US-047, US-068, US-046; AT candidatos: —.
- Obligación: Dirección principal y excepciones funcionales.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «configurar dirección principal y excepción», entonces se distinguen sin perder la excepción.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-056 — Comparación de dimensiones entre elevaciones
- Origen: UX-56, bloque 02237, UI-08; P75, P115; CV01.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Comparación de dimensiones entre elevaciones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar cotas de dos elevaciones», entonces se muestran diferencias con unidades comunes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-057 — Configuraciones serializadas y versionadas
- Origen: UX-57, bloque 02237, UI-14; P135, P155; CP10.
- Propietario propuesto: AIN-27; grupo AC-19; US candidatas: US-085; AT candidatos: —.
- Obligación: Configuraciones serializadas y versionadas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «serializar y recuperar configuración», entonces se conserva versión y valores.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-058 — Diferenciar recursos nativos y dependientes de mods
- Origen: UX-58, bloque 02237, UI-09; P92, P97, P164; CP16.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Diferenciar recursos nativos y dependientes de mods.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar recurso nativo y dependiente de mod», entonces se distingue dependencia acreditada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-059 — Separar geometría, apariencia y máscaras
- Origen: UX-59, bloque 02567, UI-04; P100, P105, P106; CV04,CV05.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Separar geometría, apariencia y máscaras.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «alternar geometría, apariencia y máscaras», entonces cada representación puede consultarse por separado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-060 — Visualización independiente de máscaras
- Origen: UX-60, bloque 02567, UI-04; P106, P144; CV07.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Visualización independiente de máscaras.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «activar una máscara disponible», entonces se muestra sin alterar geometría ni textura original.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-061 — Inspector de propiedades nativas de superficies
- Origen: UX-61, bloque 02567, UI-05; P87, P93; CP13.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector de propiedades nativas de superficies.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar superficie», entonces se muestran propiedades nativas acreditadas y desconocidas diferenciadas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-062 — Identificación de superficies dependientes del Map Theme
- Origen: UX-62, bloque 02567, UI-01; P69, P93; CP12.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Identificación de superficies dependientes del Map Theme.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar superficie con dependencia Map Theme acreditada», entonces se identifica dependencia y no se presume en otras.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-063 — Matriz de compatibilidad de texturas por nivel y modelo
- Origen: UX-63, bloque 02567, UI-09; P143, P144, P164; CP05,CP06.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Matriz de compatibilidad de texturas por nivel y modelo.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar combinación nivel/modelo/textura», entonces se muestra compatibilidad acreditada o desconocida.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-064 — Selector de shader por Mesh
- Origen: UX-64, bloque 02688, UI-05; P136, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Selector de shader por Mesh.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Mesh y shader», entonces la asociación pertenece al Mesh y no fuerza elevación.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-065 — Inspector dinámico según shader
- Origen: UX-65, bloque 02688, UI-05; P93, P143, P144; CP05.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector dinámico según shader.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar shader», entonces el inspector refleja propiedades acreditadas del perfil seleccionado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-066 — Exclusión mutua de efectos de superficie
- Origen: UX-66, bloque 02688, UI-09; P92, P164; CP12.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Exclusión mutua de efectos de superficie.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar efectos con exclusión acreditada», entonces se informa incompatibilidad sin inventar exclusiones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-067 — Jerarquía de Meshes con diferentes shaders
- Origen: UX-67, bloque 02688, UI-04; P136, P139, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Jerarquía de Meshes con diferentes shaders.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar dos Meshes con shaders distintos», entonces se conserva jerarquía y asociación individual.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-068 — Validación de compatibilidad de texturas
- Origen: UX-68, bloque 02688, UI-09; P144, P157, P164; CP06,CP11.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Validación de compatibilidad de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «validar textura frente a perfil», entonces se distingue compatible, incompatible acreditado y desconocido.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-069 — Diferenciar barreras integradas y Fence Networks
- Origen: UX-69, bloque 02688, UI-10; P55, P56, P105; CV14.
- Propietario propuesto: AIN-07E; grupo AC-21; US candidatas: US-062; AT candidatos: —.
- Obligación: Diferenciar barreras integradas y Fence Networks.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar barrera integrada y Fence Network», entonces se distinguen recurso integrado y familia independiente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-070 — Separar Shader de Elevation
- Origen: UX-70, bloque 02748, UI-05; P136, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Separar Shader de Elevation.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar elevación», entonces el shader no cambia por inferencia automática.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-071 — Inspector especializado para Wire
- Origen: UX-71, bloque 02748, UI-05; P93, P143, P164; CP05.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector especializado para Wire.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Wire», entonces se muestran únicamente propiedades acreditadas y desconocidas diferenciadas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-072 — Especificación de Vertex Paint
- Origen: UX-72, bloque 02748, UI-14; P147, P164; CP07.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Especificación de Vertex Paint.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar Vertex Paint de Mesh», entonces se identifica perfil y canales acreditados.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-073 — Interpretación contextual de Alpha
- Origen: UX-73, bloque 02748, UI-04; P106, P144, P164; CV07.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Interpretación contextual de Alpha.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar Alpha en dos contextos», entonces se distingue interpretación acreditada o desconocida.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-074 — Diferenciar texturas obligatorias y opcionales
- Origen: UX-74, bloque 02748, UI-09; P144, P157; CP06,CP11.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Diferenciar texturas obligatorias y opcionales.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar texturas de perfil», entonces se distinguen obligatorias y opcionales acreditadas, sin exigir _c ni _i en Networks.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-075 — Distinguir texturas ausentes y valores explícitos
- Origen: UX-75, bloque 02748, UI-09; P69, P144, P157; CP06,CP12.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Distinguir texturas ausentes y valores explícitos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar textura ausente con valor explícito», entonces se distinguen ambos estados sin inventar valores.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-076 — Advertencias de superficies coincidentes
- Origen: UX-76, bloque 02748, UI-09; P92, P105, P164; CV10.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Advertencias de superficies coincidentes.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar superficies coincidentes», entonces se advierte coincidencia según regla acreditada sin corregir automáticamente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-077 — Composición multishader independiente del nivel
- Origen: UX-77, bloque 02748, UI-04; P136, P139, P143; CP05.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Composición multishader independiente del nivel.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «componer Meshes con shaders distintos», entonces la composición no depende exclusivamente del nivel.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-078 — Visualización de valores predeterminados de texturas
- Origen: UX-78, bloque 02905, UI-05; P69, P89, P144; CP12.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Visualización de valores predeterminados de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar textura sin valor explícito», entonces se muestra predeterminado solo si acreditado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-079 — Inspector RGB especializado para Wire
- Origen: UX-79, bloque 02905, UI-05; P93, P143, P164; CP05.
- Propietario propuesto: AIN-08D; grupo AC-05; US candidatas: —; AT candidatos: —.
- Obligación: Inspector RGB especializado para Wire.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar Wire con canales RGB», entonces se muestra significado acreditado o desconocido por canal.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-080 — Clasificación Mesh, Prop y Embedded Building
- Origen: UX-80, bloque 02905, UI-10; P26, P27, P148, P152; CP01.
- Propietario propuesto: AIN-19A; grupo AC-23; US candidatas: —; AT candidatos: —.
- Obligación: Clasificación Mesh, Prop y Embedded Building.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «clasificar tres recursos», entonces se distinguen Mesh, Prop y Embedded Building.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-081 — Validación de canales de Vertex Paint
- Origen: UX-81, bloque 02905, UI-09; P147, P164; CP07.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Validación de canales de Vertex Paint.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «validar canal Vertex Paint», entonces se aplica solo regla acreditada del perfil.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-082 — Configuración independiente de Segment, Node y LOD
- Origen: UX-82, bloque 02905, UI-14; P139, P140, P148; CP04,CP08.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Configuración independiente de Segment, Node y LOD.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «editar Segment, Node y LOD», entonces cada definición conserva identidad y configuración independiente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-083 — Representación contextual de máscaras Alpha
- Origen: UX-83, bloque 02905, UI-04; P106, P144, P164; CV07.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Representación contextual de máscaras Alpha.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar máscara Alpha», entonces se representa según contexto acreditado o se marca desconocido.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-084 — Configuración de superficies por elevación
- Origen: UX-84, bloque 03020, UI-08; P75, P93, P136; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Configuración de superficies por elevación.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «configurar superficie en una elevación», entonces se conserva configuración de otras elevaciones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-085 — Inspector de Vertex Paint RGBA
- Origen: UX-85, bloque 03020, UI-05; P147, P164; CP07.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Inspector de Vertex Paint RGBA.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar RGBA de Vertex Paint», entonces se distinguen canales y significado acreditado por perfil.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-086 — Validación de resolución de texturas
- Origen: UX-86, bloque 03020, UI-09; P144, P149, P164; CP06.
- Propietario propuesto: AIN-19D; grupo AC-20; US candidatas: —; AT candidatos: —.
- Obligación: Validación de resolución de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar resolución de textura», entonces se muestra dimensión y solo se valida límite acreditado.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-087 — Estimación de presupuesto de texturas
- Origen: UX-87, bloque 03020, UI-14; P149; CP12.
- Propietario propuesto: AIN-19E; grupo AC-22; US candidatas: —; AT candidatos: —.
- Obligación: Estimación de presupuesto de texturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar conjunto de texturas», entonces se informa estimación sin imponer presupuesto universal.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-088 — Diferenciar recursos obligatorios, opcionales y autogenerados
- Origen: UX-88, bloque 03020, UI-09; P144, P157, P159; CP11.
- Propietario propuesto: AIN-19G; grupo AC-24; US candidatas: —; AT candidatos: —.
- Obligación: Diferenciar recursos obligatorios, opcionales y autogenerados.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar inventario», entonces se distinguen recursos obligatorios, opcionales y autogenerados acreditados.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: D; regla nativa pendiente de evidencia; caso condicionado.

## RC-089 — Separar región normativa y estilo visual
- Origen: UX-89, bloque 03123, UI-02; P25, P58; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Separar región normativa y estilo visual.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar Design Region», entonces Signage Style y Marking Style permanecen independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-090 — Separar inversión física y funcional
- Origen: UX-90, bloque 03123, UI-06; P72, P142; CP03.
- Propietario propuesto: AIN-S03; grupo AC-06; US candidatas: —; AT candidatos: —.
- Obligación: Separar inversión física y funcional.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «reflejar geometría sin invertir función», entonces la dirección funcional permanece salvo acción explícita.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-091 — Paleta de componentes con iconos y nombres
- Origen: UX-91, bloque 03123, UI-10; P77, P113, P126, P128; -.
- Propietario propuesto: AIN-07A; grupo AC-10; US candidatas: US-059, US-060, US-061; AT candidatos: —.
- Obligación: Paleta de componentes con iconos y nombres.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir paleta», entonces icono y nombre identifican el mismo componente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-092 — Incrementos dimensionales configurables
- Origen: UX-92, bloque 03123, UI-07; P74, P108; CV01.
- Propietario propuesto: AIN-05; grupo AC-07; US candidatas: US-019, US-020, US-024, US-025; AT candidatos: —.
- Obligación: Incrementos dimensionales configurables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar incremento dimensional», entonces se conserva precisión del dato original.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-093 — Preferencias organizadas por ámbito
- Origen: UX-93, bloque 03123, UI-13; P80; -.
- Propietario propuesto: AIN-S06; grupo AC-13; US candidatas: —; AT candidatos: —.
- Obligación: Preferencias organizadas por ámbito.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar preferencia en un ámbito», entonces no se modifica otro ámbito sin acción explícita.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-094 — Perfiles de representación de miniaturas
- Origen: UX-94, bloque 03123, UI-16; P116, P117, P118; CV11.
- Propietario propuesto: AIN-23; grupo AC-18; US candidatas: US-075, US-077; AT candidatos: —.
- Obligación: Perfiles de representación de miniaturas.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar perfil de thumbnail», entonces se distingue perfil de modelo y revisión.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-095 — Vista previa simultánea de recursos gráficos
- Origen: UX-95, bloque 03123, UI-16; P117, P119; CV11,CV12.
- Propietario propuesto: AIN-25E; grupo AC-25; US candidatas: US-080, US-081; AT candidatos: —.
- Obligación: Vista previa simultánea de recursos gráficos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir vistas previas de recursos», entonces se identifican simultáneamente sus referencias.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-096 — Unidades métricas y unidades del juego
- Origen: UX-96, bloque 03123, UI-01; P25, P68, P87; CP13.
- Propietario propuesto: AIN-S02; grupo AC-01; US candidatas: US-063, US-089; AT candidatos: —.
- Obligación: Unidades métricas y unidades del juego.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar valor métrico y nativo», entonces se muestran unidades y conversión acreditada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-097 — Identidad gráfica configurable por proyecto
- Origen: UX-97, bloque 03123, UI-16; P123, P125, P129; CV11.
- Propietario propuesto: AIN-23; grupo AC-18; US candidatas: US-075, US-077; AT candidatos: —.
- Obligación: Identidad gráfica configurable por proyecto.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar identidad gráfica del proyecto», entonces no se modifica geometría ni semántica del candidato.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-098 — Regeneración selectiva de recursos
- Origen: UX-98, bloque 03123, UI-12; P119, P161; CP15.
- Propietario propuesto: AIN-26C; grupo AC-26; US candidatas: US-082, US-097; AT candidatos: —.
- Obligación: Regeneración selectiva de recursos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «modificar recurso dependiente», entonces se identifica qué regenerar sin invalidar recursos independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-099 — Diferenciar simetría geométrica y funcional
- Origen: UX-99, bloque 03170, UI-04; P72, P105; CV04.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Diferenciar simetría geométrica y funcional.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar simetría física y funcional», entonces se muestran como propiedades distintas.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-100 — Mostrar el límite entre sentidos independientemente del eje geométrico
- Origen: UX-100, bloque 03170, UI-04; P105, P106; CV04.
- Propietario propuesto: AIN-22A; grupo AC-04; US candidatas: —; AT candidatos: —.
- Obligación: Mostrar el límite entre sentidos independientemente del eje geométrico.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar sección asimétrica», entonces el límite entre sentidos se distingue del eje geométrico.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-101 — Generar indicadores de distribución 1B1F, 1B2F, etc.
- Origen: UX-101, bloque 03170, UI-02; P23, P24, P58; -.
- Propietario propuesto: AIN-17; grupo AC-02; US candidatas: US-001, US-004, US-005, US-006; AT candidatos: —.
- Obligación: Generar indicadores de distribución 1B1F, 1B2F, etc..
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar distribución 1B2F», entonces el indicador refleja carriles por sentido sin confundir otros componentes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

## RC-102 — Diferenciar creación de candidato y edición de candidato existente
- Origen: UX-102, bloque 03170, UI-06; P73, P79, P135; CP01.
- Propietario propuesto: AIN-26A; grupo AC-12; US candidatas: US-097, US-082; AT candidatos: —.
- Obligación: Diferenciar creación de candidato y edición de candidato existente.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «crear candidato y editar existente», entonces se distingue nueva identidad de revisión de identidad existente.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-103 — Inventario de recursos esperados por elevación
- Origen: UX-103, bloque 03170, UI-14; P135, P148, P157; CP01,CP11.
- Propietario propuesto: AIN-19A; grupo AC-23; US candidatas: —; AT candidatos: —.
- Obligación: Inventario de recursos esperados por elevación.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar inventario por elevación», entonces se muestran recursos esperados y estado de disponibilidad.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

## RC-104 — Diferenciar dependencias detectadas y dependencias obligatorias
- Origen: UX-104, bloque 03170, UI-09; P69, P97, P159; CP12.
- Propietario propuesto: AIN-S04; grupo AC-09; US candidatas: US-090; AT candidatos: —.
- Obligación: Diferenciar dependencias detectadas y dependencias obligatorias.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «consultar dependencia detectada y obligatoria», entonces se distingue detección de obligatoriedad acreditada.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.


## 11. Criterios de producto y reorganización
# Cotejo individual CV/CP/RI — incorporación documental

Fuente literal: CRITERIOS_ORIGINALES.md; decisiones: COTEJO_P01_P22.md y COTEJO_P23_P195.md; contratos visual, producción, dominio y UI/UX. Los casos y propietarios son propuestas de aceptación, no pruebas ejecutadas. Dependencias son las directas existentes del propietario principal, no nuevas aristas. US/AT se enlazan por coincidencia de decisiones en sus cotejos, no equivalencia certificada. RC se enlaza por referencia explícita heredada. Los criterios sin RC explícito siguen siendo obligaciones independientes.

## CV-01
- Original: Las cotas coinciden con el modelo de datos. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P107, P108; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-006, RC-012, RC-042, RC-056, RC-092; US/AT candidatos por decisión: AT-01.
- Caso verificable: Comparar cotas mostradas con valores del modelo antes y después de cambiar precisión visual; los datos internos permanecen idénticos.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-02
- Original: La escala proporcional se conserva en vistas técnicas. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P110, P111; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-008; US/AT candidatos por decisión: US-074.
- Caso verificable: Medir dos distancias conocidas en vista técnica a escala normal; su razón coincide con el modelo. Identificar explícitamente cualquier exageración vertical.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-03
- Original: Las coordenadas identifican correctamente su referencia. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P103, P122; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B, AIN-08D.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-006, RC-049; US/AT candidatos por decisión: US-028, US-029, US-040, US-063, US-083, AT-08.
- Caso verificable: Consultar un punto conocido en sección XZ, planta XY y perfil YZ; mostrar origen, referencia y unidades sin reinterpretar offsets nativos.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-04
- Original: Los límites físicos y funcionales son distinguibles. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P105, P106; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B, AIN-08B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-029, RC-036, RC-050, RC-055, RC-059, RC-099, RC-100; US/AT candidatos por decisión: US-046, US-074, AT-08, AT-18, AT-19.
- Caso verificable: Mostrar límites físicos y funcionales no coincidentes; distinguirlos y permitir consultar ambos sin confundir sus coordenadas.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-05
- Original: No aparecen elementos de mesh sin geometría definida. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P105, P138; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-059; US/AT candidatos por decisión: US-046, US-074, US-081, AT-08, AT-19.
- Caso verificable: Abrir candidato sin mesh definido; no dibujar mesh supuesto; conservar geometría de referencia identificada como tal.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-06
- Original: La selección se sincroniza entre vistas. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P109; P190.
- Propietario principal propuesto: AIN-S05; colaboradores: AIN-08D, AIN-22A, AIN-22B.
- Dependencias actuales del principal: AIN-S01, AIN-S03, AIN-S04.
- RC explícitos: RC-007; US/AT candidatos por decisión: US-072.
- Caso verificable: Seleccionar una entidad en vista, tabla e inspector sucesivamente; conservar la misma identidad en las representaciones aplicables.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-07
- Original: Las capas no aplicables no generan geometría ficticia. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P106, P144, P164; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-005, RC-060, RC-073, RC-083; US/AT candidatos por decisión: US-046, US-048, US-066, US-074, AT-09, AT-18, AT-19.
- Caso verificable: Activar capa no aplicable o máscara sin evidencia; no generar geometría ficticia ni atribuir significado no acreditado.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-08
- Original: Los valores desconocidos no se representan como cero. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P108, P164; P190.
- Propietario principal propuesto: AIN-S05; colaboradores: AIN-08D, AIN-22A, AIN-22B.
- Dependencias actuales del principal: AIN-S01, AIN-S03, AIN-S04.
- RC explícitos: sin enlace explícito; US/AT candidatos por decisión: US-048, US-066, AT-01, AT-09.
- Caso verificable: Comparar valor desconocido con cero explícito; mostrar estados distintos en vistas e inspector.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-09
- Original: La exageración vertical no modifica los datos. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P111; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-009; US/AT candidatos por decisión: US-074.
- Caso verificable: Cambiar exageración vertical y volver a escala normal; indicar factor y comprobar que cotas y modelo no cambian.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-10
- Original: Las advertencias son identificables sin depender del color. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P114; P190.
- Propietario principal propuesto: AIN-S04; colaboradores: AIN-S05.
- Dependencias actuales del principal: AIN-S02.
- RC explícitos: RC-014, RC-024, RC-046, RC-076; US/AT candidatos por decisión: US-090, AT-22.
- Caso verificable: Mostrar advertencia con color desactivado; identificar estado por texto o símbolo sin depender del color.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-11
- Original: Los thumbnails son legibles a resolución nativa. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P116, P117, P118, P132; P190.
- Propietario principal propuesto: AIN-23; colaboradores: AIN-25A, AIN-25B, AIN-25C, AIN-25D, AIN-25E.
- Dependencias actuales del principal: AIN-22A, AIN-19F, AIN-17.
- RC explícitos: RC-033, RC-094, RC-095, RC-097; US/AT candidatos por decisión: US-075, AT-18, AT-20.
- Caso verificable: Inspeccionar thumbnail 109×100 a tamaño nativo; comprobar reconocimiento de elementos semánticos mediante prototipo, sin fijar umbral no ratificado.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-12
- Original: Los tooltips son legibles a resolución nativa. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P116, P117, P118, P132; P190.
- Propietario principal propuesto: AIN-24; colaboradores: AIN-25A, AIN-25B, AIN-25C, AIN-25D, AIN-25E.
- Dependencias actuales del principal: AIN-23.
- RC explícitos: RC-095; US/AT candidatos por decisión: US-075, AT-18, AT-20.
- Caso verificable: Inspeccionar tooltip 492×147 a tamaño nativo; comprobar legibilidad de información requerida mediante prototipo.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-13
- Original: Los recursos visuales identifican su revisión de origen. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P119, P161; P190.
- Propietario principal propuesto: AIN-26A; colaboradores: AIN-22C, AIN-26C.
- Dependencias actuales del principal: AIN-S03, AIN-S06, AIN-19A.
- RC explícitos: RC-018, RC-033; US/AT candidatos por decisión: US-082, US-094, US-097, AT-18, AT-20, AT-21, AT-23.
- Caso verificable: Generar recurso visual de revisión A y editar a B; conservar identificación de A y distinguir recurso desactualizado.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CV-14
- Original: Las cinco familias conservan sus particularidades geométricas. (bloque 05144)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P104, P118, P54; P190.
- Propietario principal propuesto: AIN-22B; colaboradores: AIN-22A, AIN-07B, AIN-07C, AIN-07D, AIN-07E.
- Dependencias actuales del principal: AIN-S05, AIN-07B, AIN-07C, AIN-07D, AIN-07E.
- RC explícitos: RC-013, RC-032, RC-043, RC-069, RC-084; US/AT candidatos por decisión: US-001, US-002, US-015, US-017, US-027, US-031, US-032, US-062, US-079, AT-02, AT-03, AT-04, AT-20, AT-24.
- Caso verificable: Comparar vistas de las cinco familias; cada una conserva sus parámetros y geometría propios sin imponer fórmulas viales.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-01
- Original: Cada revisión identifica sus recursos de producción. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P135, P148, P154; P190.
- Propietario principal propuesto: AIN-19A; colaboradores: AIN-26A.
- Dependencias actuales del principal: AIN-S01, AIN-S02.
- RC explícitos: RC-080, RC-102, RC-103; US/AT candidatos por decisión: US-003, US-008, US-060, US-066, US-084, US-085, US-096, US-097, AT-11, AT-15, AT-17, AT-21.
- Caso verificable: Consultar dos revisiones con inventarios diferentes; cada una identifica recursos y versiones propios.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-02
- Original: Las coordenadas indican su sistema de referencia. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P103, P122, P137; P190.
- Propietario principal propuesto: AIN-21A; colaboradores: AIN-22A, AIN-22B, AIN-08C.
- Dependencias actuales del principal: AIN-S01, AIN-S02, AIN-16, AIN-08D.
- RC explícitos: RC-039, RC-040, RC-052; US/AT candidatos por decisión: US-028, US-029, US-040, US-063, US-083, AT-08.
- Caso verificable: Exportar tabla de coordenadas de referencia; identificar ejes, origen, unidades y referencia nativa cuando aplique.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-03
- Original: La geometría física y funcional permanecen diferenciadas. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P105, P137, P142; P190.
- Propietario principal propuesto: AIN-22A; colaboradores: AIN-22B, AIN-08A.
- Dependencias actuales del principal: AIN-S05, AIN-08B, AIN-06.
- RC explícitos: RC-010, RC-090; US/AT candidatos por decisión: US-021, US-025, US-046, US-057, US-074, US-083, AT-08, AT-19.
- Caso verificable: Comparar geometría física y funcional no coincidente; mantener registros y representación diferenciados.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-04
- Original: Segment y Node conservan sus condiciones nativas. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P139, P140, P141, P153; P190.
- Propietario principal propuesto: AIN-19B; colaboradores: AIN-19C.
- Dependencias actuales del principal: AIN-19A, AIN-S02.
- RC explícitos: RC-082; US/AT candidatos por decisión: US-045, US-063.
- Caso verificable: Registrar múltiples definiciones Segment y Node con condiciones distintas; conservar condiciones nativas y asociación por variante.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-05
- Original: Los shaders se registran por recurso aplicable. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P136, P143, P164; P190.
- Propietario principal propuesto: AIN-19D; colaboradores: —.
- Dependencias actuales del principal: AIN-19A, AIN-S02.
- RC explícitos: RC-063, RC-064, RC-065, RC-067, RC-070, RC-071, RC-077, RC-079; US/AT candidatos por decisión: US-010, US-048, US-066, AT-09.
- Caso verificable: Asignar perfiles shader distintos a recursos de una variante; conservar asociación por recurso sin inferir AI o elevación.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-06
- Original: Los mapas de textura identifican su tipo y procedencia. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P144, P157, P164; P190.
- Propietario principal propuesto: AIN-19D; colaboradores: —.
- Dependencias actuales del principal: AIN-19A, AIN-S02.
- RC explícitos: RC-063, RC-068, RC-074, RC-075, RC-086; US/AT candidatos por decisión: US-048, US-066, US-096, AT-09, AT-17.
- Caso verificable: Consultar mapas con tipo y procedencia; distinguir ausencia y valor explícito. No exigir _c ni _i para meshes Networks; compatibilidad solo acreditada.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-07
- Original: Vertex Paint conserva su interpretación específica por shader. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P147, P164; P190.
- Propietario principal propuesto: AIN-19E; colaboradores: —.
- Dependencias actuales del principal: AIN-19D.
- RC explícitos: RC-072, RC-081, RC-085; US/AT candidatos por decisión: US-048, US-066, AT-09.
- Caso verificable: Comparar perfiles Vertex Paint de shaders distintos; conservar interpretación por perfil y marcar canales sin evidencia como desconocidos.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-08
- Original: Los recursos LOD se relacionan con su recurso principal. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P148, P154; P190.
- Propietario principal propuesto: AIN-19E; colaboradores: AIN-19A.
- Dependencias actuales del principal: AIN-19D.
- RC explícitos: RC-082; US/AT candidatos por decisión: US-003, US-060, US-066, US-085, US-096, AT-11, AT-15, AT-17.
- Caso verificable: Registrar Main Mesh y LOD Mesh relacionados; consultar vínculo y versiones sin confundir identidades.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-09
- Original: Double Length y Double Decker permanecen independientes. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P150, P151; P190.
- Propietario principal propuesto: AIN-12C; colaboradores: —.
- Dependencias actuales del principal: AIN-12A, AIN-S02.
- RC explícitos: sin enlace explícito; US/AT candidatos por decisión: US-041, US-043, AT-10.
- Caso verificable: Registrar Double Length y Double Decker por separado; cambiar uno sin modificar automáticamente el otro.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-10
- Original: Los recursos compartidos conservan versiones identificables. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P154, P155, P156; P190.
- Propietario principal propuesto: AIN-19A; colaboradores: AIN-26A.
- Dependencias actuales del principal: AIN-S01, AIN-S02.
- RC explícitos: RC-044, RC-057; US/AT candidatos por decisión: US-003, US-008, US-060, US-085, US-096, AT-11, AT-15.
- Caso verificable: Compartir versión A entre revisiones; publicar versión B sin cambiar referencias existentes silenciosamente.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-11
- Original: Los archivos faltantes se detectan antes de preparar un paquete completo. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P144, P157, P159; P190.
- Propietario principal propuesto: AIN-19G; colaboradores: —.
- Dependencias actuales del principal: AIN-19B, AIN-19C, AIN-19D, AIN-19E, AIN-19F.
- RC explícitos: RC-068, RC-074, RC-088, RC-103; US/AT candidatos por decisión: US-066, US-090, US-092, US-093, US-096, AT-17, AT-22.
- Caso verificable: Retirar archivo obligatorio acreditado; detectar faltante antes de paquete completo. Ausencia _c/_i en Networks no genera diagnóstico.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-12
- Original: Los valores desconocidos no se sustituyen por valores inventados. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P149, P164, P92; P190.
- Propietario principal propuesto: AIN-S02; colaboradores: AIN-S04, AIN-19D, AIN-19E.
- Dependencias actuales del principal: AIN-S01.
- RC explícitos: RC-023, RC-037, RC-041, RC-051, RC-062, RC-066, RC-075, RC-078, RC-087, RC-104; US/AT candidatos por decisión: US-048, US-066, AT-09, AT-22.
- Caso verificable: Consultar propiedad sin evidencia y otra con cero explícito; distinguir desconocido y no imponer límite técnico inventado.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-13
- Original: El panel de producción conserva los nombres nativos. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P158, P85, P87; P190.
- Propietario principal propuesto: AIN-21B; colaboradores: AIN-S02.
- Dependencias actuales del principal: AIN-21A, AIN-19G, AIN-S04.
- RC explícitos: RC-001, RC-022, RC-025, RC-034, RC-038, RC-054, RC-061, RC-096; US/AT candidatos por decisión: US-047, US-063, US-067, US-068, US-089, AT-13, AT-23.
- Caso verificable: Consultar panel manual y diccionario; nombres nativos coinciden con fuente aplicable, traducción o ayuda no sustituye identidad.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-14
- Original: Los resultados de verificación identifican la revisión comprobada. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P160; P190.
- Propietario principal propuesto: AIN-30B; colaboradores: AIN-26A.
- Dependencias actuales del principal: AIN-30A.
- RC explícitos: sin enlace explícito; US/AT candidatos por decisión: US-092, US-094, US-097, AT-21.
- Caso verificable: Registrar verificación de revisión A; resultado identifica revisión comprobada, no se atribuye a B.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-15
- Original: Las modificaciones posteriores permiten detectar verificaciones desactualizadas. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P161; P190.
- Propietario principal propuesto: AIN-26B; colaboradores: AIN-26C.
- Dependencias actuales del principal: AIN-26A, AIN-S04.
- RC explícitos: RC-098; US/AT candidatos por decisión: US-082, US-094, US-097, AT-21, AT-23.
- Caso verificable: Modificar recurso relacionado con verificación previa; identificar potencial obsolescencia sin invalidar indiscriminadamente recursos independientes.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-16
- Original: La producción permanece compatible con Vanilla Edition. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P134, P146, P164; P190.
- Propietario principal propuesto: AIN-30C; colaboradores: AIN-S04.
- Dependencias actuales del principal: AIN-30B, AIN-26C.
- RC explícitos: RC-030, RC-058; US/AT candidatos por decisión: US-048, US-066, US-081, AT-09, AT-23.
- Caso verificable: Preparar flujo Vanilla; distinguir DLC y mods opcionales y no exigir IMT ni mod obligatorio.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-17
- Original: Los cinco editores conservan sus particularidades. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P163, P54; P190.
- Propietario principal propuesto: AIN-21B; colaboradores: AIN-21A, AIN-07B, AIN-07C, AIN-07D, AIN-07E.
- Dependencias actuales del principal: AIN-21A, AIN-19G, AIN-S04.
- RC explícitos: sin enlace explícito; US/AT candidatos por decisión: US-001, US-002, US-015, US-017, US-027, US-031, US-032, US-062, US-067, US-079, AT-02, AT-03, AT-04, AT-20, AT-24.
- Caso verificable: Preparar fichas de cinco familias; mostrar campos aplicables propios y no exigir parámetros viales a auxiliares.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## CP-18
- Original: AIN no depende de la generación automática de archivos CRP. (bloque 05464)
- Vigencia: conservar; incorporar caso de aceptación propuesto. Decisiones: P134, P138, P145; P190.
- Propietario principal propuesto: AIN-21B; colaboradores: AIN-30C.
- Dependencias actuales del principal: AIN-21A, AIN-19G, AIN-S04.
- RC explícitos: sin enlace explícito; US/AT candidatos por decisión: US-066, US-081, AT-23.
- Caso verificable: Completar preparación manual de recursos y configuración sin requerir generación automática CRP ni editor UV.
- Estado: incorporado en contrato por referencia; aceptación del producto no ejecutada; integración en tickets pendiente.

## RI-01
- Original: Conservar los 32 identificadores originales. | Propuesto (bloque 05753)
- Decisiones: P166; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: 32 IDs originales presentes.
- Evidencia / control de cierre: Verificar AIN-01–32 en grafo; no equivale a ratificación de detalle.

## RI-02
- Original: Preservar AIN-01 y AIN-02 cerrados. | Propuesto (bloque 05753)
- Decisiones: P167; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Estados preservados.
- Evidencia / control de cierre: AIN-01/02 closed en grafo; no reabrir sin incompatibilidad demostrada.

## RI-03
- Original: Proteger el alcance de AIN-03. | Propuesto (bloque 05753)
- Decisiones: P168, P195; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Protección documental.
- Evidencia / control de cierre: AIN-03 in-progress; código intacto; aceptación Windows pendiente.

## RI-04
- Original: Asignar propietarios a las capacidades transversales. | Propuesto (bloque 05753)
- Decisiones: P170; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Asignación propuesta.
- Evidencia / control de cierre: S01–S06 presentes; auditar criterios y dependencias.

## RI-05
- Original: Separar los cinco editores especializados. | Propuesto (bloque 05753)
- Decisiones: P172, P184, P185; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Parcial.
- Evidencia / control de cierre: Cuatro auxiliares separados y Roads en unidades viales; falta auditoría de fronteras.

## RI-06
- Original: Eliminar dependencias innecesarias. | Propuesto (bloque 05753)
- Decisiones: P182; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Pendiente.
- Evidencia / control de cierre: Aciclicidad no prueba necesidad de aristas; justificar cada dependencia.

## RI-07
- Original: Mantener las 97 US y los 24 AT trazables. | Pendiente de auditoría detallada (bloque 05753)
- Decisiones: P188, P189; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Parcial.
- Evidencia / control de cierre: 97 US y 24 AT con propietarios y cotejos; equivalencia RC/tickets pendiente.

## RI-08
- Original: Incorporar CV-01–CV-14. | Pendiente (bloque 05753)
- Decisiones: P120, P190; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Incorporado documentalmente.
- Evidencia / control de cierre: 14 CV con casos y propietarios propuestos; integración de tickets pendiente.

## RI-09
- Original: Incorporar CP-01–CP-18. | Pendiente (bloque 05753)
- Decisiones: P162, P190; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Incorporado documentalmente.
- Evidencia / control de cierre: 18 CP con casos y propietarios propuestos; integración de tickets pendiente.

## RI-10
- Original: Recuperar las 104 propuestas históricas. | Pendiente (bloque 05753)
- Decisiones: P192; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Recuperación documental.
- Evidencia / control de cierre: 104 originales y matriz/RC presentes; auditoría semántica pendiente.

## RI-11
- Original: Consolidar las decisiones ratificadas. | Pendiente (bloque 05753)
- Decisiones: P191; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Parcial.
- Evidencia / control de cierre: 195 cotejos presentes; SPEC definitiva y discrepancias pendientes.

## RI-12
- Original: Verificar que el grafo de dependencias no contiene ciclos. | Pendiente (bloque 05753)
- Decisiones: P193; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Verificado estructuralmente.
- Evidencia / control de cierre: Comprobar grafo ejecutable sin ciclos ni referencias inexistentes.

## RI-13
- Original: Publicar el tracker Markdown revisado. | Pendiente (bloque 05753)
- Decisiones: P193; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Publicado como propuesta.
- Evidencia / control de cierre: Tracker local presente; publicación definitiva pendiente de auditoría y ratificación.

## RI-14
- Original: Actualizar los archivos de continuidad. | Pendiente (bloque 05753)
- Decisiones: P191; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Actualizado en este paquete.
- Evidencia / control de cierre: Manifiesto, mapa, ticket e instrucciones actualizados; conservar originales.

## RI-15
- Original: Mantener la autorización explícita de implementación. | Vigente (bloque 05753)
- Decisiones: P195; P194.
- Responsable documental: WF-UX-08; sin nueva unidad ejecutable. Dependencia: auditoría de planificación y evidencia indicada.
- Disposición: Vigente.
- Evidencia / control de cierre: No autorizar ni ejecutar nuevas unidades; AIN-03 protegido.


## 12. Alcance histórico P101
# Resolución P101.01–36 — v1.68

Fuente: respuestas directas del usuario en la sesión de cierre de WF-10, 2026-12-05. Decisiones de alcance, no nuevas pruebas de CS1. Las respuestas condicionadas conservan incertidumbres por asset.

| ID | Estado | Regla / límite |
|---|---|---|
| P101.01 | No | Carril único Car Both ordinario excluido. |
| P101.02 | Condicionado | Plazas & Promenades; emergencias pueden circular. No inferir acceso general de coches. |
| P101.03 | TM:PE | Acceso restringido fuera de zona peatonal especial. |
| P101.04 | TM:PE | Restricciones por categoría vehicular. |
| P101.05 | Condicionado | Inversión universal del mapa; no selección por tramo o zona. No inferir inversión correcta de cada prop o marca. |
| P101.06 | Sí | Alternancia longitudinal 2+1 / 1+2; no reversibilidad temporal. |
| P101.07 | TM:PE | Conexiones de incorporación selectivas con barrera; geometría admisible sin prometer control nativo. |
| P101.08 | TM:PE | Conexiones funcionales de carriles auxiliares en nodos. |
| P101.09 | TM:PE | Managed lanes y conexiones selectivas. |
| P101.10 | No | Bahía de emergencia funcional no admitida. |
| P101.11 | Sí | Dos lanes ciclistas unidireccionales contiguos en un lateral. |
| P101.12 | No | Bicycle Both excluido por clipping; emplear dos lanes. |
| P101.13 | Sí | Ciclovía en mediana: sin serpenteo dentro de un segmento, sea recto o curvo. Sustituye interpretación anterior de solo segmentos rectos. |
| P101.14 | Sí | Contraflujo ciclista segregado. |
| P101.15 | Condicionado | Autos y bicicletas pueden compartir lane, con riesgo de atascos por diferencia de velocidad. Preferir lane ciclista propio, desplazado lateralmente en la franja compartida; contraflujo con lane propio. No prometer eliminación del atasco. |
| P101.16 | Condicionado | Carril mixto coche+bici; considerar limitación de 15, sin inferir condiciones adicionales. |
| P101.17 | No | Schutzstreifen funcional no admitido; motos consideradas vehículos. |
| P101.18 | Condicionado | Bus+bici; condiciones exactas no especificadas, no certificar permisos ni comportamiento por asset. |
| P101.19 | No | Bike box funcional no admitido; marca no implica prioridad. |
| P101.20 | Visual | Parada sobre ciclovía con clipping bicicletas/peatones; no anunciar prioridad funcional. |
| P101.21 | TM:PE | Taxi-only. |
| P101.22 | TM:PE | Bus+taxi exclusivo requiere TM:PE; bus-only nativo. |
| P101.23 | Condicionado | Parada taxi especializada es edificio con DLC, no carretera. Identificar DLC exacto cuando se seleccione edificio; no afirmar dependencia no confirmada. |
| P101.24 | Mod + nodos | Bus-priority con giro de coches requiere manejo de nodos y mod; no dar por resuelto automáticamente. |
| P101.25 | Sí | BRT con plataforma central y acceso peatonal. |
| P101.26 | Sí | Acceso por puertas al lado de plataforma BRT; verificar vehículo concreto si corresponde.  **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico. |
| P101.27 | Condicionado | Carril/bahía de parada y carril adyacente de sobrepaso; no adelantamiento dinámico en mismo lane ni detección automática de bus detenido. |
| P101.28 | Sí | Plataforma compartida bus/tranvía, incluida parada. |
| P101.29 | TM:PE | Trolebús exclusivo fuera de depósito. |
| P101.30 | Sí | Monorraíl integrado E/B con continuidad Ground; sin S/T según regla previa. |
| P101.31 | Condicionado | Plazas & Promenades: reglas fijas mediante políticas de distrito; buses y tranvías solo en variantes específicas con Bus Lanes o Tram Tracks, sin líneas de bus en calle peatonal simple. Workshop + TM:PE permite control granular según configuración; no prometer en vanilla. Mantener separación entre servicio, emergencia y transporte. |
| P101.32 | Edificio requerido | Peaje funcional necesita edificio; network sola no cobra. |
| P101.33 | Sí | Parking paralelo funcional E/B/S/T; no cambia prohibición de paradas de transporte fuera de Ground. |
| P101.34 | Sí | Peatones y bicicletas funcionales E/B/S/T según compatibilidad del diseño. |
| P101.35 | No | PW=0 no admitido E/B/T. Respuesta a pregunta compuesta: no acredita transición con W/PW diferentes; mantener variación local aprobada P79–86 y compatibilidad de nodos por candidato, sin afirmar que toda transición funciona. |
| P101.36 | No | No atribuir a barreras/muros independientes o integrados funciones físicas autónomas. Si carretera tiene noise barrier, editar parámetros acústicos en network. No inferir reducción cuantificada por malla ni excavación por muro independiente. |

## Política de inclusión
El núcleo Vanilla Edition no exige mods. Diseños utilizables nativamente cuya función especial requiere TM:PE pueden ser candidatos con esa limitación explícita; no promocionar la función como nativa. Si la función esencial depende del mod, no clasificar como funcionalmente completo en el núcleo. Representaciones visuales se identifican como tales; no generar por defecto las excluidas. Los casos condicionados requieren condiciones y evidencia por candidato, no inferir compatibilidad universal. P100: indicar DLC específicos por asset, incluidos los de edificios requeridos, distinguiendo autoría y uso; desconocido no equivale a ninguno. No asignar DLC faltante por conjetura. P101.13: la trayectoria mantiene su offset transversal sin serpentear dentro de segmento recto o curvo. P101.35: PW debe ser positivo en todos los niveles; no fijar mínimo numérico nuevo E/B/T. P101.36: ruido como parámetro de la network. Esta resolución prevalece sobre incertidumbres y formulaciones previas de los mismos comportamientos; conservar documentación original como histórica.

No se certifican assets concretos ni conexiones, DLC finales, geometría definitiva o parámetros de AI. Sin nueva fase de pruebas del editor.


## 13. Planificación ratificada
# WF-UX-08-RAT-01 — Ratificación del grafo

Fecha de conversación: 2026-12-19. Fuente: respuesta literal del usuario a las cinco propuestas del documento CAMBIOS_PENDIENTES_RATIFICACION.md y mensaje de resolución del grafo.

> **R1–R5: Sí. Continúa.**

R1: S03→04/05 y S04→06 pasan a integración obligatoria, no bloqueo de inicio. S04→04/05 se conserva.
R2: 13/15→18 pasan a integración obligatoria; catalogar no equivale a validar.
R3: dos hitos internos de AIN-23; infraestructura común y thumbnail vial. Se conservan los seis bloqueos existentes hasta definir y ratificar un hito independiente verificable.
R4: contratos comunes de coordenadas y producción; ninguna arista nueva.
R5: aceptación AIN-32 exige evidencia de las siete unidades del gate y de las cinco integraciones diferidas. No se modifica autorización de ninguna unidad.

159 bloqueos de inicio, cinco relaciones de integración, 64 ejecutables, nueve agregadores. Se conservan las 47 aristas transitivas revisadas. Ratificación del grafo no certifica equivalencia semántica de requisitos ni aceptación del producto.


## 14. Fuente literal P01–P22 y trazabilidad
# Cotejo semántico — primera ronda de auditoría

P01–P22: preguntas y respuestas localizadas; las precisiones posteriores se conservan. No equivale a cobertura integral de tickets. P23–P195 siguen pendientes de cotejo individual.

## P01
Fuente: bloques 03245–03247; respuesta literal en bloque 03284.

[03245] P01. Jerarquía de autoridad
[03246] ¿Aceptas que SPEC-001 continúe siendo la especificación principal y que los tres contratos desarrollen sus requisitos especializados?
[03247] Recomendación: sí. Los contratos no deben modificar implícitamente el alcance aprobado. Cualquier contradicción debe resolverse expresamente antes de actualizar SPEC-001.

**Disposición documental:** SPEC autoridad; contradicciones expresas.

## P02
Fuente: bloques 03248–03250; respuesta literal en bloque 03284.

[03248] P02. Consolidación de las 104 propuestas
[03249] ¿Aceptas mantener UX-01 a UX-104 como identificadores históricos de trazabilidad, pero generar un conjunto menor de requisitos consolidados?
[03250] Recomendación: sí. Así podremos fusionar propuestas sin perder su origen ni las decisiones que las motivaron.

**Disposición documental:** 104 IDs históricos; consolidar sin perder origen.

## P03
Fuente: bloques 03251–03255; respuesta literal en bloque 03284.

[03251] P03. Separación del modelo de dominio
[03252] ¿Aceptas diferenciar conceptualmente las siguientes entidades?
[03253] Entidad | Responsabilidad
Candidate | Definición de una Network candidata.
Elevation | Variante Ground, Elevated, Bridge, Slope o Tunnel.
Strip | Componente de distribución física transversal.
Lane | Componente funcional del juego.
Mesh | Geometría destinada a producción.
Surface | Superficie física o visual.
Marking | Marca vial.
Prop | Elemento auxiliar.
Embedded Building | Pilar, torre eléctrica u otro recurso incrustado.
Texture | Recurso de representación de un Mesh.
Visual Resource | Miniatura, Tooltip Image o vista técnica.
[03254] Recomendación: sí. Una misma superficie física puede contener varias Lanes funcionales, y una misma elevación puede contener varios Meshes con diferentes shaders.
[03255] Esta separación evita duplicar anchos y confundir la geometría con el comportamiento del juego.

**Disposición documental:** Separación de entidades físicas, funcionales y producción.

## P04
Fuente: bloques 03256–03259; respuesta literal en bloque 03284.

[03256] P04. Alcance de producción
[03257] ¿Aceptas que AIN pueda especificar, inventariar y validar recursos de producción, pero no sustituya a Blender ni al Asset Editor?
[03258] Capacidad | Alcance recomendado
Especificar dimensiones y coordenadas | Incluida
Definir requisitos de Meshes | Incluida
Documentar shaders y máscaras | Incluida
Validar dimensiones de texturas | Incluida
Especificar Vertex Paint | Incluida
Generar vistas técnicas y miniaturas | Incluida
Preparar parámetros para Asset Editor | Incluida
Modelado 3D completo | Excluido
Edición de UV | Excluida
Pintura de texturas | Excluida
Edición directa de Vertex Paint | Excluida
Simulación de shaders | Excluida
Generación automática de CRP | Excluida
[03259] Recomendación: sí. Ampliar AIN hasta convertirlo en una herramienta de modelado o generación automática de assets multiplicaría considerablemente su complejidad.

**Disposición documental:** Producción manual; no modelador ni CRP automático.

## P05
Fuente: bloques 03260–03262; respuesta literal en bloque 03284.

[03260] P05. Autoridad de las dimensiones
[03261] ¿Aceptas mantener los datos geométricos exactos como fuente de autoridad, aunque posteriormente se permita editar mediante interacción gráfica?
[03262] Recomendación: sí. Arrastrar, reflejar, insertar o modificar componentes gráficamente debe traducirse en operaciones dimensionales verificables. Los píxeles de la representación nunca deben constituir la geometría original.

**Disposición documental:** Dimensiones exactas, no píxeles.

## P06
Fuente: bloques 03263–03265; respuesta literal en bloque 03284.

[03263] P06. Compatibilidad Vanilla
[03264] ¿Aceptas utilizar Road Builder y Thumbnail Maker como referencias de diseño e interacción, sin adoptar automáticamente sus mecanismos dependientes de mods?
[03265] Recomendación: sí. Mantener Vanilla Edition como restricción fundamental, admitiendo únicamente los DLC contemplados y diferenciando las capacidades no verificadas.

**Disposición documental:** BRB/TM solo referencia; consultar dudas thumbnails/tooltips.

## P07
Fuente: bloques 03266–03269; respuesta literal en bloque 03284.

[03266] P07. Clasificación de la evidencia
[03267] ¿Aceptas registrar explícitamente la procedencia de cada requisito?
[03268] Código | Procedencia
E-NATIVE | Asset Editor y evidencia nativa de CS1.
E-USER | Conocimiento técnico aportado por ti.
E-SOURCE | Código fuente inspeccionado.
E-OBS | Capturas y observación directa.
E-REG | Normativa regional.
E-TEST | Pruebas reproducibles.
E-DESIGN | Decisión de diseño de AIN.
E-PENDING | Evidencia pendiente.
[03269] Recomendación: sí. Una regla ratificada por diseño no debe confundirse con una capacidad experimentalmente verificada del juego.

**Disposición documental:** Clasificar evidencia E-NATIVE a E-PENDING.

## P08
Fuente: bloques 03270–03272; respuesta literal en bloque 03284.

[03270] P08. Protección de la línea base
[03271] ¿Aceptas conservar íntegramente v1.100 durante esta consolidación, generando únicamente documentos de planificación hasta la ratificación final?
[03272] Recomendación: sí. No cambiar código, SPEC-001, criterios de aceptación vigentes ni estados de implementación.

**Disposición documental:** Preservar v1.100 y estados.

## P09
Fuente: bloques 03273–03275; respuesta literal en bloque 03284.

[03273] P09. Evidencia pendiente de Thumbnail Maker
[03274] ¿Aceptas que la ausencia del XML original no bloquee la consolidación?
[03275] Recomendación: sí. Registrar la limitación y analizar el XML posteriormente si está disponible. No necesitamos reproducir su formato interno ni sus algoritmos para desarrollar AIN.

**Disposición documental:** XML TM no bloqueante.

## P10
Fuente: bloques 03276–03279; respuesta literal en bloque 03284.

[03276] P10. Alcance preliminar de AIN-03
[03277] ¿Aceptas mantener AIN-03 limitado a los siguientes refinamientos?
[03278] Requisito | Incluir
REV-10 — Distribución y tamaño de controles | Sí
REV-11 — Validación contextual y tooltips | Sí
REV-12 — Nomenclatura nativa | Sí
Total Width, Half Width, Pavement Width y Central Width | Sí
Coordenadas X exactas de límites físicos | Sí
Eje geométrico discreto | Sí
Diferenciación física y funcional cuando existan datos suficientes | Sí
Sincronización de vistas e inspector | Sí
Persistencia y reapertura | Sí
Coordenadas Y definitivas | No
Biblioteca completa de componentes | No
Capas funcionales completas | No
Shaders y texturas | No
Vertex Paint | No
Miniaturas definitivas | No
Undo/Redo general | No
[03279] Recomendación: sí. El alcance definitivo se ratificará nuevamente después de contrastarlo con los tres contratos y los tickets.

**Disposición documental:** Alcance protegido; REV10–12 pendientes, no ampliar.

## P11
Fuente: bloques 03315–03317; respuesta literal en bloque 03375.

[03315] P11. Idioma y nomenclatura
[03316] ¿Aceptas utilizar los términos técnicos ingleses del Asset Editor como denominaciones canónicas, acompañados de explicaciones y tooltips en español?
[03317] Recomendación: sí. Evitar traducciones que dificulten localizar el parámetro equivalente dentro del juego. La interfaz general podrá localizarse posteriormente.

**Disposición documental:** Términos ingleses nativos y explicación española.

## P12
Fuente: bloques 03318–03320; respuesta literal en bloque 03375.

[03318] P12. Sistema de coordenadas
[03319] ¿Aceptas establecer X como transversal, Y como vertical y Z como longitudinal, con origen transversal en el eje geométrico de la Network?
[03320] Recomendación: sí. Mantener la convención de signos existente y documentar por separado cualquier transformación necesaria para Blender o el Asset Editor.

**Disposición documental:** Sustituida por P122: X transversal, Y longitudinal, Z vertical.

## P13
Fuente: bloques 03321–03325; respuesta literal en bloque 03375.

[03321] P13. Límites físicos y vértices
[03322] ¿Aceptas distinguir los siguientes conceptos?
[03323] Término | Significado
Strip Boundary | Límite transversal de un componente físico
Mesh Vertex | Vértice geométrico del modelo
Lane Boundary | Límite funcional de un carril
Lane Centerline | Eje funcional del carril
Geometric Centerline | Eje geométrico de la Network
Traffic Direction Boundary | Separación entre sentidos
[03324] Recomendación: sí. Un Strip Boundary no implica necesariamente que exista un vértice real en el Mesh final.
[03325] En AIN-03 solo se mostrarán los límites que el modelo actual pueda determinar.

**Disposición documental:** Distinguir límites, vértices y ejes.

## P14
Fuente: bloques 03326–03329; respuesta literal en bloque 03375.

[03326] P14. Superficie física y material gráfico
[03327] ¿Aceptas separar la superficie diseñada del mecanismo utilizado para representarla en CS1?
[03328] Concepto | Ejemplo
Physical Surface | Acera
Surface Material | Pavement
Surface Source | Map Theme
Shader | Bridge
Texture Channel | _p
Surface Effect | Create Pavement
[03329] Recomendación: sí. Esto permite describir una acera de concreto como intención de diseño sin inventar un efecto nativo denominado Concrete.

**Disposición documental:** Separar superficie, material y representación.

## P15
Fuente: bloques 03330–03333; respuesta literal en bloque 03375.

[03330] P15. Componentes funcionales superpuestos
[03331] ¿Aceptas que varias Lanes funcionales puedan ocupar total o parcialmente el mismo espacio físico, siempre que exista una configuración nativa compatible?
[03332] Recomendación: sí. No sumar automáticamente los anchos de las Lanes para calcular W.
[03333] Por ejemplo, una superficie compartida entre autobuses y tranvías no debe contabilizarse dos veces.

**Disposición documental:** Superposición funcional compatible; no duplicar W.

## P16
Fuente: bloques 03334–03337; respuesta literal en bloque 03375.

[03334] P16. Clasificación de simetría
[03335] ¿Aceptas evaluar independientemente estas propiedades?
[03336] Clasificación | Evalúa
Geometric Symmetry | Geometría y dimensiones
Component Symmetry | Distribución de componentes
Functional Symmetry | Funciones y sentidos
Visual Symmetry | Recursos y representación
[03337] Recomendación: sí. Evitar una única propiedad Symmetrical que no permita identificar qué aspecto es realmente simétrico.

**Disposición documental:** Simetrías independientes; precisión posterior P23–24.

## P17
Fuente: bloques 03338–03345; respuesta literal en bloque 03375.

[03338] P17. Región y circulación
[03339] ¿Aceptas separar las siguientes propiedades?
[03340] Design Region.
[03341] Signage Style.
[03342] Marking Style.
[03343] Driving Side.
[03344] Measurement System.
[03345] Recomendación: sí. Los perfiles regionales podrán sugerir configuraciones compatibles, pero no deberán modificar silenciosamente la geometría ni la dirección de los carriles.

**Disposición documental:** Separar región, estilos, circulación y unidades; definir cada uno.

## P18
Fuente: bloques 03346–03349; respuesta literal en bloque 03375.

[03346] P18. Estados de las propiedades
[03347] ¿Aceptas que el inspector diferencie los siguientes estados?
[03348] Estado | Significado
Explicit | Valor introducido expresamente
Default | Valor predeterminado
Derived | Calculado a partir de otros datos
Inherited | Heredado de otra configuración
Adapted | Transformado mediante una regla
Unknown | Desconocido
Not Applicable | No aplicable
[03349] Recomendación: sí. Registrar por separado la procedencia de la evidencia. Un valor explícito no es necesariamente un valor verificado.

**Disposición documental:** Estados del valor separados de evidencia.

## P19
Fuente: bloques 03350–03353; respuesta literal en bloque 03375.

[03350] P19. Identidad del candidato
[03351] ¿Aceptas mantener la identidad estable del candidato separada de sus nombres y representaciones?
[03352] Propiedad | Comportamiento
Asset ID | Inmutable
Technical Code | Derivado y actualizable
Display Name | Conforme a WF-04
Short Name | Identificación compacta
Description | Descripción informativa
Tags | Clasificación y búsqueda
File Name | Según reglas de exportación
[03353] Recomendación: sí, preservando las decisiones de WF-04. Cambiar el ancho o la distribución no debe crear automáticamente una nueva identidad ni renombrar archivos CRP existentes.

**Disposición documental:** AS estable; WF-04 autoridad.

## P20
Fuente: bloques 03354–03357; respuesta literal en bloque 03375.

[03354] P20. Recursos de producción
[03355] ¿Aceptas la siguiente clasificación?
[03356] Recurso | Subtipos
Mesh | Segment, Node
LOD Mesh | Segment LOD, Node LOD
Texture | Diffuse, Alpha, Normal, Specular, Road, Surface Mask
Vertex Paint | Datos por vértice
Prop | Alumbrado, señales, postes de catenaria
Embedded Building | Pilares y torres eléctricas
Marking | Marcas viales
Visual Resource | Technical View, Thumbnail, Tooltip
[03357] Recomendación: sí. Las relaciones y restricciones específicas de cada recurso se desarrollarán en el contrato de producción.

**Disposición documental:** Ampliar props; embedded buildings independientes; marcas _d o IMT según precisión posterior P28.

## P21
Fuente: bloques 03358–03360; respuesta literal en bloque 03375.

[03358] P21. Estado de las elevaciones
[03359] ¿Aceptas distinguir entre una elevación habilitada, una deshabilitada intencionalmente y una todavía no diseñada?
[03360] Recomendación: sí. No confundir una variante pendiente de diseño con una variante que deliberadamente no debe existir.

**Disposición documental:** Habilitada, deshabilitada, no diseñada.

## P22
Fuente: bloques 03361–03363; respuesta literal en bloque 03375.

[03361] P22. Unidades
[03362] ¿Aceptas mantener el sistema métrico como representación técnica principal y proporcionar unidades del juego como información complementaria cuando corresponda?
[03363] Recomendación: sí. Por ejemplo, mostrar velocidades en km/h junto con su valor nativo del Asset Editor, sin perder precisión durante las conversiones.

**Disposición documental:** Métrico principal; unidades nativas complementarias.

## Respuestas originales
P01. Si P02. Si P03. Si P04. Si P05. Si P06. Solo como referencia, si hay dudas de la manera de crear thumbnails y tooltips preguntar P07. Si P08. Si P09. Si P10. Si, el resto que quede como pendiente en las etapas correspondientes

P11. Si P12. Si P13. Si P14. Si P15. Si P16. Si, pero tener cuidado al asignar nombres, que el termino "asimetrico" se suele referir a las lanes, investigar en el resto de componentes P17. Especificar que es cada uno P18. Si P19. Si P20. Agregar a props los semaforos, arboles, bolardos, y otros props compatibles. Recordar que los embedded building primero se crea ese edificio y luego se importa a los network por lo que tambien hay definir sus formas. Las markings mencionados en road builder se crean con IMT, la otra manera es integrarlo en _d. P21. Si P22. Si

## Corrección de coordenadas (P122)
ID | Decisión propuesta | Recomiendo
P122 | Adoptar definitivamente X transversal, Y longitudinal y Z vertical. | Sí
P123 | Separar las paletas de materiales, funciones, representación técnica e interfaz. | Sí
P124 | Utilizar colores representativos de materiales reales y superficies Vanilla como referencia. | Sí
P125 | Permitir variaciones cromáticas según los perfiles regionales. | Sí
P126 | Utilizar Material Symbols como biblioteca preferente de iconos generales. | Sí
P127 | Permitir bibliotecas externas complementarias cuando aporten símbolos adecuados. | Sí
P128 | Crear símbolos propios para elementos especializados de AIN. | Sí
P129 | Diferenciar iconos de interfaz, símbolos técnicos, siluetas físicas y símbolos de presentación. | Sí
P130 | Utilizar SVG como formato preferente y distribuir los recursos localmente. | Sí
P131 | Registrar procedencia, licencia y versión de los recursos gráficos. | Sí
P132 | Evaluar la paleta definitiva y la legibilidad mediante prototipos gráficos reales. | Sí


## 15. Contratos de apoyo y evidencia
Los contratos especializados, diccionario nativo, matriz de cobertura y fuentes originales se conservan en este paquete. Sus síntesis históricas no prevalecen sobre las correcciones de esta revisión. Los casos propuestos no se consideran ejecutados.

## Resolución complementaria — bloque B
Consultar `ux/BLOQUE_B_RC034.md` para los 34 RC P. RAT-02 ratifica las ocho resoluciones comunicadas; las restantes son candidatas, no obligaciones nuevas. Prevalecen las decisiones originales y sus límites. RC-095 requiere decisión de responsabilidad transversal.

## Actualización histórica — RAT-03
WF-UX-08-RAT-03: «Apruebo las 26 resoluciones restantes y R6. Continúa con el bloque C». Ratifica las disposiciones comunicadas, no detalles adicionales no presentados ni ejecución. R6: AIN-26A propietario principal RC-095; S05 soporte UI; 25E integración Props/Decals; 23 y auxiliares proveedores. Sin aristas nuevas.
Las indicaciones anteriores de ratificación pendiente son históricas. Los 34 RC P tienen resolución aprobada en el alcance comunicado; evidencia nativa sigue condicionada.


## Actualización semántica histórica
Las precisiones de familia P29–56 y producción P81/P158 se incorporan por referencia normativa a ux/AUDITORIA_SEMANTICA_FRONTERAS.md. Los criterios de comprobación allí propuestos no son pruebas ejecutadas.

## Actualización residual — checkpoint R2
RI-06: registro de 159 bloqueos y cinco integraciones en `especificacion/ux/RI06_REGISTRO_RESIDUAL.md`; 47 contratos transitivos particularizados. Necesidad de bloqueo completo aún no demostrada; R3 se conserva. RI-07: 293/293 IDs presentes en propietario, rutas de matriz corregidas, equivalencia semántica aún parcial. RI-11: precedencia y R1–R6 conservadas; SPEC candidata. RI-05: cinco editores separados documentalmente, sin certificación integral de fronteras. RI-13: tracker publicado y ratificado, cierre integral pendiente. No nueva decisión material identificada que requiera ratificación inmediata. No implementación.


## Checkpoint R3-A/B — avance histórico

R2 local comprobado: 368 hashes y CRC. R3-A compatible con R2 (tickets y grafo idénticos al consolidado utilizado en R3-A). Se incorporan los informes `especificacion/ux/AIN_WF-UX-08_R3A_Contraste_Transversal.md` y `especificacion/ux/AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md` y precisiones en 22 tickets no protegidos. R3-A: 31 primarios (8 E, 20 P, 3 D) y capacidad S01; R3-B: 116 primarios (71 E, 32 P, 13 D). Total 147/293 criterios primarios; 79 E, 52 P, 16 D. Los P tienen casos precisados candidatos; D requiere evidencia por contexto. No se certifica producto. RI-06: 84/159 bloqueos con entrega mínima contrastada, cinco de cinco integraciones analizadas. No se demuestra cierre íntegro de proveedores; R7 candidata S06→26A sin ratificación ni cambio de grafo. RI-05/07/11/13 siguen parciales. P122 eje Z vertical prevalece sin migración de código; P101 rutas corrigidas en núcleo vial. US-048 evidencia contextual pendiente. RI-15 sin nueva autorización.

Siguiente: R3-C inventario/biblioteca/recursos/catálogo/fichas y auxiliares (AIN-07A–E,16,17,18,19A–G,20,21A–B); después R3-D vistas, revisión, render, intercambio, producción y cierre. Cotejar propietarios e interfaces aún no revisadas, no repetir R3-A/B. AIN-01/02/03 protegidos: contraste externo final sin editar ni ejecutar. No cerrar WF-UX-08 ni SPEC candidata sin auditoría residual y aprobación.


## R4.2 — R7 y R7.1 ratificadas
Contrato vinculante: `especificacion/ux/RATIFICACION_R7_R7_1.md`. AIN-S06 → AIN-26A conserva la arista, pero su condición de inicio es la satisfacción verificable de R7-C1–C5, no el cierre completo de S06. S03 y 19A conservan bloqueo completo; S06 → AIN-32 conserva exigencia completa. No se añade unidad ni se autoriza ejecución. La evidencia de satisfacción es futura, no ejecutada.
Base R3ABCD recuperada y fusionada en R4.3: 293/293 criterios, 159/159 bloqueos y 5/5 integraciones contrastados. WF-UX-08 abierto; ver evaluación R4.3.


## R4.3 — estado histórico
R3ABCD recuperado y fusionado con R7/R7.1. Consultar `especificacion/ux/R4_REEVALUACION_RI.md` y `especificacion/ux/R4_4_INDICE_COMPLETO.md`. WF-UX-08 abierto, SPEC candidata. Las reservas anteriores sobre ausencia de R3-D son históricas. No iniciar implementación.


## 16. Consolidación vigente RI-11/S1.7

Candidata v1.1, no ratificada integralmente: S1.8 pendiente; RI-11 y WF-UX-08 abiertos, RI-13 e implementación no iniciados. SPEC v1.0 permanece íntegra y vigente en lo no sustituido. Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

S1.1 concilia 129 identidades y 80 obligaciones sin sumar coincidencias; S1.2–4 incorporan 76 condiciones y delimitan cuatro reservas técnicas; S1.5 dispone 129 registros conservando identidades; S1.6 establece ocho sustituciones. Se integran físicamente aquí y en el tracker ratificado (no el tracker histórico). [Conciliación S1.1](ux/RI11_S1_1_CONCILIACION_SEMANTICA.md) · [R8](ux/RATIFICACION_R8.md) · [R9](ux/RATIFICACION_R9.md) · [Precedencia](PRECEDENCIA_NORMATIVA.md).

### 16.1 Ocho sustituciones normativas

- **S16-01 (P12/P102 → P122, 05166)** — X transversal, Y longitudinal, Z vertical; XZ sección, XY planta, YZ perfil. En referencias geométricas históricas Y0 significa Z0; conservar magnitudes, no convertir offsets nativos, raw XYZ, ejes OBJ ni código. No acreditar aceptación geométrica. Localizadores del antecedente S1.5/S1.6: 68, 84, 185, 345, 365, 1312.
- **S16-02 (P30 → 03599 y P34–39)** — Flood Walls y Canals son familias independientes de Quays, no Quays terrestres. HW conserva semántica P45 donde aplique; no inferir PW ni evidencia AI. Fences sigue quinto editor por P54. Localizadores del antecedente S1.5/S1.6: 273, 277, 282, 288, 298.
- **S16-03 (US-015/031/032 → P54, P35–46)** — W/HW/PW/C, W=2HW=C+2PW y proyección vial se aplican solo a Roads donde corresponda. Los auxiliares tienen contratos propios; preservar CA histórico, AIN-03 protegido y referencias sin extender alcance. Localizadores del antecedente S1.5/S1.6: 55, 75, 76, 297.
- **S16-04 (P38 → P183 y RAT-01)** — Contrato temprano de familia/AI en S01; curaduría posterior en AIN-18. S02/S05 dependen de S01; 07B/C/D/E de S02/S05. No reasignar CA, no agregar aristas ni ejecutar. Localizadores del antecedente S1.5/S1.6: 281, 426.
- **S16-05 (P144/P157 → 05490)** — En meshes Networks no exigir _c ni _i ni emitir diagnóstico por su ausencia. No extrapolar a Props/Buildings; conservar inventarios contextuales y reservas P164 por shader/canales y Vertex Paint. Localizadores del antecedente S1.5/S1.6: 387, 400, 1038, 1465, 1510.
- **S16-06 (P101.13 histórica)** — Ciclovía central en mediana: segmento recto o curvo sin serpenteo, conservando offset. La antigua limitación solo rectas no es gate; no acreditar nodos, conexiones ni motor. Localizadores del antecedente S1.5/S1.6: 98, 195, 232, 1701.
- **S16-07 (164 → RAT-01 R1–R5, R7/R7.1 y R8)** — Grafo vigente: 159 bloqueos, cinco integraciones obligatorias y siete unidades gate. 164 es histórico. Preservar 137 candidatos R8, evidencia de suficiencia y C1–C5 pendientes; no cambiar grafo ni iniciar ejecución. Localizadores del antecedente S1.5/S1.6: 1745.
- **S16-08 (US-048 → P164 y cotejo contextual)** — Center Platform: lanes 2/3 0/true (confirmación textual CS08) y lane 10 0/false (captura CS07) son observaciones contextuales; no nueva captura ni prueba. Export WF05 sin campo; ausencia ≠ false. Sin universalizar soporte, sin heredar paradas; Ground activo según regla previa y cotejo por prefab/lane pendiente. Localizadores del antecedente S1.5/S1.6: 96.

### 16.2 Ochenta obligaciones: condiciones de aceptación y responsables

- **P058 (S1.2; AIN-17: RC-002 (R4_4_INDICE_COMPLETO.md:176), RC-003 (R4_4_INDICE_COMPLETO.md:177).)** — Asistir nombre y título a partir del candidato conforme a la gramática vigente WF-04; comprobar un nombre conforme y una propuesta incompatible, que no puede modificar gramática, identidad AS, alias histórico ni publicación. Distinguir funciones según WF-04, no imponer gramática propia. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p058).
- **P065 (S1.2; AIN-S05: RC-004 (R4_4_INDICE_COMPLETO.md:25).)** — Desde una única ventana principal navegar Roads, Quays, Flood Walls, Canals y Fences y acceder al editor especializado correspondiente; cambiar familia no uniformiza cálculos ni obliga a abrir otra ventana principal. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p065).
- **P066 (S1.2; AIN-S05: RC-004 (R4_4_INDICE_COMPLETO.md:25).)** — Redimensionar, ocultar y restaurar paneles dentro del workspace; en cada transición mantener visible contexto del candidato activo y familia, sin mutar candidato ni revisión. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p066).
- **P067 (S1.2; AIN-22B: CV-14 (R4_4_INDICE_COMPLETO.md:255).; AIN-21B: CP-17 (R4_4_INDICE_COMPLETO.md:225).; AIN-S01: Scope existente (L9–10; colaboración de alcance).; AIN-S05: Scope existente (L9–10; colaboración de alcance).)** — Comparar dos familias con el mismo control/servicio compuesto: reutilizar infraestructura, mantener reglas y resultados de cálculo propios del editor; no aplicar fórmulas W/HW/PW/C de Roads a auxiliares. Verificar el contrato de cinco familias sin imponer motor único. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p067).
- **P068 (S1.2; AIN-S02: RC-001 (R4_4_INDICE_COMPLETO.md:7), RC-025 (R4_4_INDICE_COMPLETO.md:8).)** — Consultar la misma propiedad contextual desde inspector, diagnóstico, ayuda y ficha; las cuatro superficies consumen el diccionario central con la misma definición y procedencia, sin duplicar o contradecir registros. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p068).
- **P069 (S1.2; AIN-S02: CP-12 (R4_4_INDICE_COMPLETO.md:12).; AIN-S04: RC-041 (R4_4_INDICE_COMPLETO.md:18).; AIN-S05: CV-08 (R4_4_INDICE_COMPLETO.md:31).)** — Para una propiedad, comprobar separadamente estado del valor (incluido cero explícito/desconocido), aplicabilidad y evidencia; ninguno implica otro. Inspector, vistas y diagnóstico conservan los tres significados sin convertir desconocido o no aplicable en cero, ni presencia en verificación. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p069).
- **P070 (S1.2; AIN-S05: RC-005 (R4_4_INDICE_COMPLETO.md:26).; AIN-22A: CV-07 (R4_4_INDICE_COMPLETO.md:252).)** — En cada familia y contexto aplicable activar, ocultar y combinar capas configurables; las no aplicables no crean gráficos y las desconocidas no simulan datos; ninguna operación modifica datos. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p070).
- **P071 (S1.2; AIN-S05: RC-008 (R4_4_INDICE_COMPLETO.md:27), RC-009 (R4_4_INDICE_COMPLETO.md:28).; AIN-22A: CV-09 (R4_4_INDICE_COMPLETO.md:253).)** — Ejecutar zoom, pan, encuadre y exageración vertical y regresar a escala normal; dimensiones, coordenadas, identidad y geometría almacenadas permanecen idénticas antes/después. Transformaciones exclusivamente visuales. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p071).
- **P072 (S1.2; AIN-S03: RC-090 (R4_4_INDICE_COMPLETO.md:16).; AIN-22A: RC-099 (R4_4_INDICE_COMPLETO.md:245).)** — Reflejar físicamente sin invertir función; en caso independiente invertir función sin reflejar físicamente. Mostrar estados distintos para simetría física y funcional; ninguna operación deduce reflexión mesh u orientación nativa. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p072).
- **P073 (S1.2; AIN-S03: RC-011 (R4_4_INDICE_COMPLETO.md:14).; AIN-26A: Scope existente (L9–10; colaboración de alcance).)** — Editar un borrador, Undo y Redo, confirmar según contrato; historial de edición y revisiones persistidas son independientes; Undo/Redo no reescribe automáticamente una revisión confirmada/publicada ni promueve un borrador. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p073).
- **P074 (S1.2; AIN-05: RC-012 (R4_4_INDICE_COMPLETO.md:49), RC-042 (R4_4_INDICE_COMPLETO.md:50), US-019 (R4_4_INDICE_COMPLETO.md:44), US-020 (R4_4_INDICE_COMPLETO.md:45).)** — Editar dimensiones en Free Width y Fixed Width distinguiendo variación de ancho total y restricción fija; ante incompatibilidad en Fixed mostrar propuesta de ajustes con prioridad vigente US-020 (aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último, sin ordenar estrictamente los preferidos) o rechazar, y aplicar solo tras autorización expresa; cancelar conserva dimensiones. Sin redistribución automática. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p074).
- **P075 (S1.2; AIN-09: RC-013 (R4_4_INDICE_COMPLETO.md:87), RC-056 (R4_4_INDICE_COMPLETO.md:90), US-033 (R4_4_INDICE_COMPLETO.md:83), RC-032 (R4_4_INDICE_COMPLETO.md:88).)** — Comparar Ground, Elevated, Bridge, Slope y Tunnel existentes con C compartido cuando corresponde, PW local, referencias, correspondencia explícita de roles (no por índices) y excepciones explícitas; diferenciar cambios proyectados y locales. La comparación no edita, elimina huérfanos ni sobrescribe excepciones; toda adaptación sigue reglas de proyección y confirmación vigentes, sin extender excepciones a otra familia. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p075).
- **P076 (S1.2; AIN-S04: RC-014 (R4_4_INDICE_COMPLETO.md:17).)** — Navegar desde diagnóstico hasta entidad/regla/revisión afectada, distinguiendo gravedad y alcance exacto de bloqueo; un error impide únicamente la salida afectada y la advertencia/hipótesis sin evidencia no bloquea por sí sola. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p076).
- **P077 (S1.2; AIN-07A: RC-015 (R4_4_INDICE_COMPLETO.md:157), RC-037 (R4_4_INDICE_COMPLETO.md:161).; AIN-08C: RC-031 (R4_4_INDICE_COMPLETO.md:67).; AIN-19A: Scope existente (L9–10; colaboración de alcance).)** — Consultar definición versionada y procedencia; crear dos instancias desde un preset y editar una colocación: definición, preset, instancia y procedencia permanecen distinguibles y la otra instancia intacta. No convertir preset en dato verificado ni inventar miniatura. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p077).
- **P079 (S1.2; AIN-S06: RC-026 (R4_4_INDICE_COMPLETO.md:35), RC-027 (R4_4_INDICE_COMPLETO.md:36).)** — Aplicar los cinco casos completos R7-C1–C5 (R7.1): borrador distinguible, recuperación ofrecida sin sustituir A, identidad y revisión base conservadas, confirmar/cancelar sin alterar historial y ausencia de borrador sin inventarlo. El contrato mínimo S06→26A y el gate completo S06→32 no cambian. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p079).
- **P080 (S1.2; AIN-S06: RC-021 (R4_4_INDICE_COMPLETO.md:34), RC-093 (R4_4_INDICE_COMPLETO.md:37).)** — Cambiar preferencia en ámbito A, cerrar/reabrir; A restaura su valor, B conserva el suyo y las revisiones del candidato quedan intactas. Sin propagación automática entre ámbitos. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p080).
- **P081 (S1.2; AIN-21B: RC-022 (R4_4_INDICE_COMPLETO.md:222), RC-034 (R4_4_INDICE_COMPLETO.md:223), CP-13 (R4_4_INDICE_COMPLETO.md:224).)** — Desde panel manual de familia y revisión, consultar y copiar parámetros aplicables con nombre nativo, valor/unidad y origen; falta de dato diferenciada de cero; operación no crea/importa assets, CRP ni declara verificación. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p081).
- **P085 (S1.2; AIN-S02: RC-025 (R4_4_INDICE_COMPLETO.md:8).; AIN-21B: CP-13 (R4_4_INDICE_COMPLETO.md:224).)** — Comparar descripción inglesa mostrada con fuente nativa y conservarla literalmente, incluidas grafías; traducción/interpretación separadas. Si no existe tooltip, indicarlo sin reconstruirlo; panel manual conserva nombre nativo. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p085).
- **P086 (S1.2; AIN-S02: RC-025 (R4_4_INDICE_COMPLETO.md:8).)** — Consultar propiedad con descripción nativa, traducción, interpretación técnica y comportamiento observado como cuatro campos distinguibles y con evidencia correspondiente; una hipótesis o descripción no se presenta como observación; ausencia no se rellena. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p086).
- **P087 (S1.2; AIN-S02: RC-001 (R4_4_INDICE_COMPLETO.md:7).)** — Consultar propiedades homónimas de dos entidades; identificarlas por entidad y nombre nativo, conservar registros independientes, y resolver la misma entrada contextual en los consumidores. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p087).
- **P092 (S1.2; AIN-S02: CP-12 (R4_4_INDICE_COMPLETO.md:12).; AIN-S04: RC-014 (R4_4_INDICE_COMPLETO.md:17).)** — Registrar hipótesis no verificada como tal; consultar diagnóstico e intentar salida: la hipótesis por sí sola no la bloquea. Impedir únicamente salidas con incumplimiento acreditado de regla aplicable, sin inventar umbrales ni validar comportamiento por presencia. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p092).
- **P097 (S1.2; AIN-S02: CP-12 (R4_4_INDICE_COMPLETO.md:12).; AIN-S04: RC-041 (R4_4_INDICE_COMPLETO.md:18).)** — Comparar propiedad disponible pero no aplicable, disponible aplicable con efecto desconocido y efecto observado contextualizado; registrar disponibilidad, aplicabilidad y comportamiento efectivo independientemente. No generalizar por AI, familia, elevación ni dependencia. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p097).
- **P100 (S1.2; AIN-22A: CV-04 (R4_4_INDICE_COMPLETO.md:250), CP-03 (R4_4_INDICE_COMPLETO.md:254), RC-059 (R4_4_INDICE_COMPLETO.md:241).)** — Consultar desde el mismo candidato representaciones técnica, funcional, de producción y de presentación como modos distinguibles; compartir datos no implica equivalencia de geometría ni composición gráfica. Ningún modo altera los datos ni fabrica mesh. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p100).
- **P101 (S1.2; AIN-22B: CV-14 (R4_4_INDICE_COMPLETO.md:255).; AIN-21B: CP-17 (R4_4_INDICE_COMPLETO.md:225).; AIN-S01: Scope existente (L9–10; colaboración de alcance).; AIN-S05: Scope existente (L9–10; colaboración de alcance).)** — Reutilizar componentes gráficos comunes entre las cinco familias donde proceda, comprobando que cada una mantiene su motor/reglas geométricas específicos y no se exige un motor común; un cambio de vista de familia no traslada fórmulas viales. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p101).
- **P103 (S1.2; AIN-22A: CV-03 (R4_4_INDICE_COMPLETO.md:249).; AIN-21A: CP-02 (R4_4_INDICE_COMPLETO.md:221).; AIN-22B: Scope existente (L9–10; colaboración de alcance).; AIN-08C: RC-040 (R4_4_INDICE_COMPLETO.md:68).; AIN-19F: RC-039 (R4_4_INDICE_COMPLETO.md:214).)** — En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p103).
- **P104 (S1.2; AIN-22B: CV-14 (R4_4_INDICE_COMPLETO.md:255).; AIN-22A: Scope existente (L9–10; colaboración de alcance).)** — Comparar vistas especializadas Roads, Quays, Flood Walls, Canals y Fences según contrato de familia; sólo representar parámetros y capas aplicables. Fence y otros datos sin evidencia permanecen desconocidos, no se extrapolan vistas viales. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p104).
- **P105 (S1.2; AIN-22A: CV-04 (R4_4_INDICE_COMPLETO.md:250), CV-05 (R4_4_INDICE_COMPLETO.md:251), CP-03 (R4_4_INDICE_COMPLETO.md:254), RC-059 (R4_4_INDICE_COMPLETO.md:241).)** — En un candidato con límites no coincidentes, distinguir geometría física, funcional, mesh y envolventes de comportamiento, cada una con significado y evidencia propios; ausencia de mesh/envolvente acreditada no produce geometría ficticia ni inferencia de efecto. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p105).
- **P106 (S1.2; AIN-S05: RC-005 (R4_4_INDICE_COMPLETO.md:26).; AIN-22A: CV-07 (R4_4_INDICE_COMPLETO.md:252), RC-059 (R4_4_INDICE_COMPLETO.md:241).)** — Contrastar las 16 capas aprobadas: Physical Geometry, Functional Geometry, Mesh Geometry, Dimensions, Coordinates, Direction, Props & Trees, Markings, Terrain, Water, Collision Envelope, Water Blocking, Structures, Reference, Diagnostics, Selection. Cada una tiene aplicabilidad por familia/contexto; ausencia o desconocido no genera datos, ni activa regla técnica sin evidencia. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p106).
- **P107 (S1.2; AIN-22A: CV-01 (R4_4_INDICE_COMPLETO.md:247), RC-006 (R4_4_INDICE_COMPLETO.md:240).)** — Cambiar entre D1 general, D2 componentes, D3 funcional y D4 producción; verificar nivel de detalle y cotas conforme al contrato visual, sin alterar valores del modelo ni forzar datos no aplicables. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p107).
- **P108 (S1.2; AIN-22A: CV-01 (R4_4_INDICE_COMPLETO.md:247), RC-006 (R4_4_INDICE_COMPLETO.md:240).)** — Cambiar precisión visual de cotas y comparar datos almacenados y resultados internos antes/después: idénticos; redondeo de presentación no cambia incremento ni precisión del cálculo. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p108).
- **P109 (S1.2; AIN-S05: CV-06 (R4_4_INDICE_COMPLETO.md:30).)** — Seleccionar recíprocamente elemento en cada vista gráfica, tabla e inspector aplicables: misma identidad activa en todas; cambio de selección no modifica datos y no se deduce identidad de píxeles. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p109).
- **P110 (S1.2; AIN-S05: RC-008 (R4_4_INDICE_COMPLETO.md:27).; AIN-22A: CV-02 (R4_4_INDICE_COMPLETO.md:248).)** — Ejecutar zoom, pan, encuadre, mostrar cuadrícula e indicador de escala; a escala normal comprobar proporcionalidad y relación indicada con distancias conocidas, operaciones sin mutación geométrica ni cambio de identidad. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p110).
- **P111 (S1.2; AIN-S05: RC-009 (R4_4_INDICE_COMPLETO.md:28).; AIN-22A: CV-09 (R4_4_INDICE_COMPLETO.md:253), CV-02 (R4_4_INDICE_COMPLETO.md:248).)** — Activar exageración vertical, identificar explícitamente que está activa (factor cuando corresponda), restaurar proporcionalidad; cotas, geometría interna y referencias permanecen sin cambio. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p111).
- **P113 (S1.2; AIN-07A: RC-091 (R4_4_INDICE_COMPLETO.md:162).; AIN-S05: Scope existente (L9–10; colaboración de alcance).)** — En representaciones físicas y funcionales aplicables usar símbolos vectoriales reconocibles en vez de cajas genéricas; selección por símbolo y nombre remite a misma definición. No presentar una silueta desconocida como acreditada ni fijar paleta o biblioteca nueva. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p113).
- **P114 (S1.2; AIN-S04: CV-10 (R4_4_INDICE_COMPLETO.md:24).; AIN-S05: RC-024 (R4_4_INDICE_COMPLETO.md:29).)** — Sin distinguir colores, comprobar que estados, advertencias y diferencias funcionales se reconocen mediante texto, símbolo u otra señal no cromática, tanto en diagnóstico como en vistas aplicables; no certificar accesibilidad integral ni imponer umbrales no aprobados. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p114).
- **P116 (S1.2; AIN-23: CV-11 (R4_4_INDICE_COMPLETO.md:262).; AIN-24: CV-12 (R4_4_INDICE_COMPLETO.md:267).)** — Conservar composiciones y tamaños nativos 109×100 thumbnail y 492×147 tooltip; variar zoom/ajustes de vista técnica sin alterar formato/composición propia. La legibilidad a resolución nativa sigue exigiendo prototipo y no se declara probada. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p116).
- **P118 (S1.2; AIN-22B: CV-14 (R4_4_INDICE_COMPLETO.md:255).; AIN-23: Scope existente (L9–10; colaboración de alcance).; AIN-24: Scope existente (L9–10; colaboración de alcance).; AIN-25A: Scope existente (L9–10; colaboración de alcance).; AIN-25B: Scope existente (L9–10; colaboración de alcance).; AIN-25C: Scope existente (L9–10; colaboración de alcance).; AIN-25D: Scope existente (L9–10; colaboración de alcance).)** — Comprobar plantillas específicas Roads, Quays, Flood Walls, Canals y Fences, incluidas composiciones pertinentes de thumbnail/tooltip según contratos respectivos; no aplicar W/PW/C Roads a auxiliares ni inventar agua/aspecto Fence. Verificación de representación y evidencia nativa pendientes. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p118).
- **P122 (S1.2; AIN-22A: CV-03 (R4_4_INDICE_COMPLETO.md:249).; AIN-21A: CP-02 (R4_4_INDICE_COMPLETO.md:221).; AIN-06: US-028 (R4_4_INDICE_COMPLETO.md:53), US-029 (R4_4_INDICE_COMPLETO.md:54).; AIN-08C: RC-040 (R4_4_INDICE_COMPLETO.md:68).; AIN-08D: RC-049 (R4_4_INDICE_COMPLETO.md:73).; AIN-11: US-040 (R4_4_INDICE_COMPLETO.md:100).; AIN-22C: US-083 (R4_4_INDICE_COMPLETO.md:256).; AIN-19F: RC-039 (R4_4_INDICE_COMPLETO.md:214).)** — Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p122).
- **P137 (S1.2; AIN-21A: CP-02 (R4_4_INDICE_COMPLETO.md:221).; AIN-22A: Scope existente (L9–10; colaboración de alcance).)** — Con la revisión de origen, entregar tabla de coordenadas y geometría de referencia para producción, con marco, origen, unidades y ejes P122. Conservar parámetros raw CS1 separados; no equiparar referencia a mesh ni generar mesh automático. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p137).
- **P139 (S1.2; AIN-19B: CP-04 (R4_4_INDICE_COMPLETO.md:192).; AIN-19E: RC-082 (R4_4_INDICE_COMPLETO.md:206).)** — Registrar al menos dos Segment Definitions de una misma Network Variant sin fusionarlas: condiciones nativas y orientación distinguibles; editar una no altera la otra ni Node/LOD por implicación; sin simular conexión. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p139).
- **P140 (S1.2; AIN-19B: CP-04 (R4_4_INDICE_COMPLETO.md:192).; AIN-19C: Scope existente (L9–10; colaboración de alcance).; AIN-19E: RC-082 (R4_4_INDICE_COMPLETO.md:206).)** — Registrar al menos dos Node Definitions de una misma Network Variant con identidad y condiciones nativas diferenciadas; edición de una no modifica otra ni Segment/LOD por implicación; no inferir conexión real del dibujo. 19B conserva CP-04 y 19C su colaboración. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p140).
- **P142 (S1.2; AIN-S03: RC-090 (R4_4_INDICE_COMPLETO.md:16).; AIN-05: US-025 (R4_4_INDICE_COMPLETO.md:47).; AIN-19B: CP-04 (R4_4_INDICE_COMPLETO.md:192).; AIN-19C: Scope existente (L9–10; colaboración de alcance).)** — Ejercitar por separado reflexión física, inversión funcional, reflexión de mesh y orientación nativa: una no desencadena implícitamente las demás. Registrar valores/condiciones nativas acreditadas, no inferirlas por geometría ni efecto de mesh. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p142).
- **P143 (S1.2; AIN-19D: CP-05 (R4_4_INDICE_COMPLETO.md:202), RC-064 (R4_4_INDICE_COMPLETO.md:194).)** — Asociar Shader Profiles versionados a recursos; consultar dos perfiles/revisiones distintas, conservar referencia a versión concreta y separar propiedades verificadas de pendientes. Cambiar un perfil no modifica otro ni AI/familia/elevación automáticamente. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p143).
- **P148 (S1.2; AIN-19E: CP-08 (R4_4_INDICE_COMPLETO.md:210).; AIN-19D: CP-06 (R4_4_INDICE_COMPLETO.md:203).; AIN-19A: RC-103 (R4_4_INDICE_COMPLETO.md:189).)** — Registrar y consultar Main Mesh, LOD Mesh y sus texturas relacionadas con identidad y versión individuales; modificar relación de uno sin fusionar IDs ni atribuir a otro. Registrar origen y disponibilidad, mapas/canales sólo acreditados; ausencia _c/_i en Networks no es diagnóstico. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p148).
- **P158 (S1.2; AIN-21B: RC-034 (R4_4_INDICE_COMPLETO.md:223), CP-13 (R4_4_INDICE_COMPLETO.md:224), RC-022 (R4_4_INDICE_COMPLETO.md:222).)** — Abrir panel manual para Asset Editor por familia/revisión y consultar valores, nombres nativos y recursos aplicables, con copia conforme P081 y estados de evidencia; sin automatizar importación, creación CRP o verificación real. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p158).
- **P159 (S1.2; AIN-19G: CP-11 (R4_4_INDICE_COMPLETO.md:216).; AIN-30B: CP-14 (R4_4_INDICE_COMPLETO.md:292).; AIN-30A: US-090 (R4_4_INDICE_COMPLETO.md:288), US-093 (R4_4_INDICE_COMPLETO.md:289).; AIN-30C: US-092 (R4_4_INDICE_COMPLETO.md:293).)** — Registrar preparación del diseño/documental, disponibilidad de recursos y verificación efectiva como dimensiones independientes; comparar diseño preparado con archivo faltante y archivo disponible sin prueba real. Conservar seis estados SPEC §4.8, revisión de evidencia y bloqueo solo de salida afectada; no promover a verificado por preparar/exportar. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p159).
- **P163 (S1.2; AIN-21B: CP-17 (R4_4_INDICE_COMPLETO.md:225).; AIN-S01: Scope existente (L9–10; colaboración de alcance).; AIN-07B: Scope existente (L9–10; colaboración de alcance).; AIN-07C: Scope existente (L9–10; colaboración de alcance).; AIN-07D: Scope existente (L9–10; colaboración de alcance).; AIN-07E: Scope existente (L9–10; colaboración de alcance).)** — Recorrer producción de las cinco familias (Roads, Quays, Flood Walls, Canals, Fences) con contratos, lógica y parámetros propios en cada etapa aplicable; componentes/servicios comunes no imponen reglas incompatibles ni fórmulas Road a auxiliares. Preservar datos desconocidos, gates de familia/AI y producción manual. [Fuente y ratificación](ux/RI11_S1_2_CRITERIOS.md#p163).
- **P078 (S1.3; AIN-17: Scope/Acceptance Tests existentes)** — Consultar catálogo común de las cinco familias con filtros específicos de propiedades aplicables; no imponer parámetros Roads a auxiliares. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p078).
- **P088 (S1.3; AIN-S02: Scope/Acceptance Tests existentes)** — Consultar tres casos: tooltip ausente, comportamiento desconocido y ausencia de efecto observado; distinguirlos sin inferir falta de función. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p088).
- **P089 (S1.3; AIN-S02: Scope/Acceptance Tests existentes; AIN-16: Scope/Acceptance Tests existentes)** — Ante propiedad insuficientemente verificada, conservar valor original del donante y su procedencia; no sustituirlo por valor arbitrario. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p089).
- **P090 (S1.3; AIN-S02: Scope/Acceptance Tests existentes)** — Agrupar visualmente opciones sin alterar enumeración nativa, valores ni significado. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p090).
- **P091 (S1.3; AIN-S02: Scope/Acceptance Tests existentes)** — Consultar Native Network Tags y Catalog Tags como clasificaciones independientes, sin fusionarlas. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p091).
- **P093 (S1.3; AIN-S02: Scope/Acceptance Tests existentes; AIN-21A: Scope/Acceptance Tests existentes)** — Consultar una propiedad desde diccionario común y ficha contextual; distinguir interpretación según AI, familia y elevación sin atribuir efectos no acreditados. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p093).
- **P094 (S1.3; AIN-S02: Scope/Acceptance Tests existentes)** — Corregir una entrada conservando fuente original e historial de correcciones, sin sobrescribir evidencia histórica. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p094).
- **P095 (S1.3; AIN-S02: Scope/Acceptance Tests existentes)** — Consultar registro independiente Native Flags con descripción y evidencia disponible; no inventar valores binarios. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p095).
- **P096 (S1.3; AIN-S02: Scope/Acceptance Tests existentes)** — Conservar opciones duplicadas o ambiguas como entradas diferenciadas hasta verificar identidad interna; no fusionar por nombre. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p096).
- **P115 (S1.3; AIN-22A: Scope/Acceptance Tests existentes; AIN-09: Scope/Acceptance Tests existentes)** — Comparar elevaciones mostrando diferencias mediante estados visuales según aplicabilidad; conservar proyección y datos originales. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p115).
- **P117 (S1.3; AIN-22A: Scope/Acceptance Tests existentes; AIN-22C: Scope/Acceptance Tests existentes; AIN-23: Scope/Acceptance Tests existentes; AIN-24: Scope/Acceptance Tests existentes)** — Verificar composiciones independientes de vista técnica, thumbnail y tooltip; preservar formatos y contratos respectivos, sin derivar obligatoriamente una composición de otra. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p117).
- **P123 (S1.3; AIN-S05: Scope/Acceptance Tests existentes)** — Distinguir paletas de materiales, funciones, representación técnica e interfaz; cambiar tema sin alterar significado de material o función. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p123).
- **P124 (S1.3; AIN-S05: Scope/Acceptance Tests existentes)** — Usar referencias de materiales reales y superficies Vanilla para colores representativos; no exigir equivalencia fotométrica ni HEX definitivos. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p124).
- **P125 (S1.3; AIN-S05: Scope/Acceptance Tests existentes)** — Aplicar variación cromática regional sin modificar geometría ni propiedades funcionales. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p125).
- **P126 (S1.3; AIN-S05: Scope/Acceptance Tests existentes)** — Usar Material Symbols como preferencia para iconos generales, no como exclusividad. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p126).
- **P127 (S1.3; AIN-S05: Scope/Acceptance Tests existentes)** — Admitir bibliotecas complementarias si aportan símbolos adecuados y cumplen licencia y procedencia P131. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p127).
- **P128 (S1.3; AIN-S05: Scope/Acceptance Tests existentes)** — Cuando no exista símbolo adecuado para elemento especializado, utilizar símbolo propio de AIN. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p128).
- **P129 (S1.3; AIN-S05: Scope/Acceptance Tests existentes)** — Distinguir iconos UI, símbolos técnicos, siluetas físicas y símbolos de presentación. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p129).
- **P130 (S1.3; AIN-S05: Scope/Acceptance Tests existentes; AIN-22C: Scope/Acceptance Tests existentes)** — Preferir SVG para recursos vectoriales y distribuirlos localmente; preservar PNG nativo de thumbnail y tooltip. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p130).
- **P135 (S1.3; AIN-26A: Scope/Acceptance Tests existentes)** — Distinguir Network Candidate, Candidate Revision, Network Variant y Production Record, preservando relaciones y trazabilidad. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p135).
- **P136 (S1.3; AIN-S01: Scope/Acceptance Tests existentes; AIN-19D: Scope/Acceptance Tests existentes)** — Registrar Family, AI y Shader independientemente; no deducir automáticamente una propiedad de otra. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p136).
- **P146 (S1.3; AIN-19F: Scope/Acceptance Tests existentes)** — Registrar marcas longitudinales integradas en _d sin exigir IMT; conservar IMT opcional. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p146).
- **P149 (S1.3; AIN-19E: Scope/Acceptance Tests existentes)** — Mostrar indicadores de complejidad sin imponer límites universales bloqueantes carentes de evidencia. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p149).
- **P150 (S1.3; AIN-12A: Scope/Acceptance Tests existentes; AIN-12B: Scope/Acceptance Tests existentes; AIN-12C: Scope/Acceptance Tests existentes)** — Distinguir estructuras físicas de soporte y referencias nativas Pillar/Middle Pillar; no asumir equivalencia automática. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p150).
- **P152 (S1.3; AIN-08C: Scope/Acceptance Tests existentes; AIN-19F: Scope/Acceptance Tests existentes)** — Distinguir Prop Resource, Prop Placement, Prop Condition y Prop Preset, sin confundir recursos, definiciones y colocaciones. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p152).
- **P153 (S1.3; AIN-08C: Scope/Acceptance Tests existentes; AIN-S02: Scope/Acceptance Tests existentes)** — Consultar condiciones de producción mediante el diccionario central Native Flags; no mantener definiciones paralelas contradictorias. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p153).
- **P154 (S1.3; AIN-19A: Scope/Acceptance Tests existentes; AIN-19G: Scope/Acceptance Tests existentes)** — Cambiar nombre de archivo sin implicar necesariamente cambio de identidad del recurso; conservar ID y referencias según versión. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p154).
- **P156 (S1.3; AIN-19A: Scope/Acceptance Tests existentes; AIN-19G: Scope/Acceptance Tests existentes)** — Distinguir biblioteca reutilizable y conjunto seleccionado para producción concreta; no confundir disponibilidad en biblioteca con inclusión en paquete. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p156).
- **P184 (S1.3; AIN-17: Scope/Acceptance Tests existentes)** — Mantener catálogo común accesible para los cinco editores, conservando filtros y aplicabilidad por familia conforme a P078. [Fuente y ratificación](ux/RI11_S1_3_CRITERIOS.md#p184).
- **P132 (S1.4; AIN-S05: Scope; AIN-23: CV-11; AIN-24: CV-12, AT-18/19.)** — Evaluar prototipos reales de interfaz y representación según contexto; comprobar pareja gráfica a tamaño nativo 109×100/492×147, semántica y casos densos según AT existentes. No fijar paleta definitiva sin evaluación. **Evidencia pendiente / fallo:** Prototipos identificados por revisión y contexto, resultados de legibilidad y conflictos documentados; no declarar validación visual sin evidencia. [Fuente y ratificación](ux/RI11_S1_4_RESERVAS_TECNICAS.md#p132).
- **P147 (S1.4; AIN-19E: CP-07, RC-072, RC-081; AIN-19D: Scope proveedor.)** — Asociar perfil al shader aplicable; separar comportamiento acreditado de desconocido. No extrapolar canales o valores entre shaders. **Evidencia pendiente / fallo:** Donante o ensayo contextual identificado, shader, Main/LOD cuando aplique, valores observados y resultado; sin evidencia mantener desconocido y no certificar perfil técnico. [Fuente y ratificación](ux/RI11_S1_4_RESERVAS_TECNICAS.md#p147).
- **P151 (S1.4; AIN-12C: CP-09, US-043, AT-10.)** — Distinguir Double Length nativo de soporte Double Decker básico opcional; no generar segunda red automática ni exigir mods. Mantener dimensiones pendientes hasta evidencia aplicable. **Evidencia pendiente / fallo:** Documentación/observación de donante y configuración, dimensiones aplicables y contraste AT-10; no presentar prueba de juego como ejecutada ni certificar configuración sin evidencia. [Fuente y ratificación](ux/RI11_S1_4_RESERVAS_TECNICAS.md#p151).
- **P164 (S1.4; AIN-19D: Scope existente; AIN-19E: Scope existente)** — Registrar reglas por shader/canal/Vertex Paint solo con evidencia contextual; conservar desconocidos y diferir reglas no acreditadas. Corrección 05490: no exigir _c/_i ni diagnosticar su ausencia en meshes Networks; no extrapolar a Props/Buildings. **Evidencia pendiente / fallo:** Matriz contextual con fuente, aplicabilidad, resultado y desconocidos; verificar que reglas no acreditadas no se convierten en validaciones bloqueantes. Evidencia compartible con P147 sin fusionar obligaciones. [Fuente y ratificación](ux/RI11_S1_4_RESERVAS_TECNICAS.md#p164).

### 16.3 Disposición de las 129 reservas R9 (96 P / 33 D)

- **Capacidad sin ID S01 — AIN-S01; R9 P, Parcial.** P54–56/P136: conservar cuatro divisiones y cinco editores, contratos familia/AI antes de geometría auxiliar; mantener AI y shader independientes. Comprobar que seleccionar otra familia no reutiliza sus cálculos ni modifica recursos ajenos. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#capacidad-sin-id-s01).
- **RC-001 — AIN-S02; R9 P, Total.** Consumidores y clave entidad+nombre son justamente las dos carencias; ambas condiciones incorporadas. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-001).
- **RC-025 — AIN-S02; R9 P, Total.** Literal inglés y separación de cuatro clases cubren la carencia. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-025).
- **RC-038 — AIN-S02; R9 P, Parcial.** P85–96: conservar raw del donante, literal y procedencia; consultar flags y opciones duplicadas conservando ambas hasta acreditar identidad. No inferir distintos valores internos por duplicación del nombre. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-038).
- **RC-062 — AIN-S02; R9 D, Técnica.** Donante/prefab, Map Theme identificado y superficie, configuración comparable con/sin tema, resultado observado; dependencia solo si acreditada, no equiparar disponibilidad con efecto. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-062).
- **RC-096 — AIN-S02; R9 P, Parcial.** RAT-03: mostrar valor y unidades duales con factor y fuente acreditados; sin factor, conversión desconocida y raw intacto. No confundir incremento/precisión ni imponer redondeo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-096).
- **RC-010 — AIN-S03; R9 P, Parcial.** RAT-02: duplicación conserva original; edición múltiple afecta solo selección; reflexión e inversión son operaciones distintas. Comprobar original y elementos no seleccionados intactos; no imponer gesto o transacción interna. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-010).
- **RC-011 — AIN-S03; R9 P, Total.** Separación de historial confirmado y edición. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-011).
- **RC-045 — AIN-S03; R9 P, Parcial.** RAT-03: prevalidar incompatibilidad de reordenamiento, informar efecto y ajuste antes de confirmar; sin autorización o al cancelar, conservar original. No imponer algoritmo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-045).
- **RC-090 — AIN-S03; R9 P, Total.** Ambas operaciones y distinción mesh/orientación cubiertas conjuntamente. No exigir todas las operaciones en todas las familias. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-090).
- **RC-014 — AIN-S04; R9 P, Total.** Regla, gravedad, revisión y alcance más hipótesis no bloqueantes. R4.5-B: revisión/nivel universal por diagnóstico son detalles candidatos; no imponerlos. P160 rige verificación por revisión. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-014).
- **RC-041 — AIN-S04; R9 P, Parcial.** Clasificar Vanilla/DLC/Mod independientemente de evidencia; registrar desconocido/no verificado, sin deducir dependencia obligatoria por mera presencia. P160 aplica a verificaciones de revisión concreta. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-041).
- **RC-046 — AIN-S04; R9 P, Parcial.** RAT-03: antes de confirmar mostrar consecuencias conocidas (dimensiones, diagnósticos) y las desconocidas; cancelar sin mutación. Diff es candidato, no formato obligatorio. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-046).
- **RC-066 — AIN-S04; R9 D, Técnica.** Par de superficies y combinación concreta, regla/fuente nativa, entorno y resultado compatible/incompatible; caso no probado permanece hipótesis, no lista universal. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-066).
- **RC-076 — AIN-S04; R9 D, Técnica.** Mismas geometrías coincidentes, dos superficies con función y regla identificadas, evidencia del efecto funcional; coincidencia sola no prueba incompatibilidad ni autoriza autocorrección. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-076).
- **RC-104 — AIN-S04; R9 P, Parcial.** RAT-03: indicar procedencia y distinguir detectado, obligatorio acreditado y desconocido; falta solo bloquea salida afectada si requisito acreditado. No deducir DLC/mod. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-104).
- **RC-004 — AIN-S05; R9 P, Total.** Ventana y paneles con contexto, ocultar/restaurar. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-004).
- **RC-005 — AIN-S05; R9 P, Total.** Aplicabilidad de capas y ausencia de contenido ficticio. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-005).
- **RC-008 — AIN-S05; R9 P, Total.** Desplazamiento, cuadrícula, escala y ausencia de mutación. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-008).
- **RC-009 — AIN-S05; R9 P, Total.** Exageración explícita y no modifica dimensiones. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-009).
- **RC-024 — AIN-S05; R9 P, Parcial.** RAT-03: comprobar cambio DPI con controles/textos utilizables y señales no solo cromáticas; no fijar matriz DPI, umbral ni certificar accesibilidad integral. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-024).
- **RC-020 — AIN-S06; R9 P, Parcial.** RAT-02: alternar claro/oscuro sin cambiar candidato; comprobar texto y advertencias distinguibles; no fijar HEX ni diseño de paleta. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-020).
- **RC-021 — AIN-S06; R9 P, Total.** Aislamiento por ámbito respecto al candidato/restauración. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-021).
- **RC-026 — AIN-S06; R9 P, Total.** R7-C1–C5 explícitos; ejecución de gate no acreditada. R7.1 vinculante solo C1–C5; gate no ejecutado. No promover otros detalles del caso. **Estado:** Remisión documental; prueba futura del criterio existente. R7.1 vinculante solo C1–C5; resto candidato. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-026).
- **US-019 — AIN-05; R9 P, Total.** Conservar Free/Fixed diferenciados y ajustes autorizados; no cambia reglas históricas de zoning. Conservar restricciones históricas zoning y alcance Road. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-019).
- **US-025 — AIN-05; R9 P, Total.** Las cuatro operaciones quedan diferenciadas; las condiciones históricas de asimetría siguen. No garantizar espejo nativo, barrera universal ni ancho automático. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-025).
- **RC-042 — AIN-05; R9 P, Total.** Consentimiento y orden de preferencia US-020 quedan explícitos, sin imponer orden entre preferidos. No imponer orden estricto entre elementos preferidos ni ajuste automático de carril. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-042).
- **RC-092 — AIN-05; R9 P, Parcial.** RAT-03: cambiar incremento de edición configurable sin alterar dimensiones hasta edición efectiva; separar redondeo de visualización; no fijar incremento ni fórmula. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-092).
- **US-028 — AIN-06; R9 P, Total.** Ejes sustituidos y altura física distinta de VerticalOffset. P122 prevalece; no migrar raw ni reinterpretar VerticalOffset. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-028).
- **US-029 — AIN-06; R9 P, Total.** Ejes y plano vigente, sin migrar raw. P122 prevalece; no universalizar número de lanes. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-029).
- **US-047 — AIN-08A; R9 P, Parcial.** En inspector lane conservar campos y selectores documentados con literal, interpretación, traducción, evidencia contextual y desconocidos diferenciados; P088 cubre ausencia de tooltip. No inferir Mixed ni campos no acreditados. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-047).
- **RC-029 — AIN-08A; R9 P, Parcial.** RAT-03: compositor admite composición compatible preservando elementos ajenos; distinguir geometrías física/funcional; no imponer drag/drop ni equiparar geometría y render. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-029).
- **RC-036 — AIN-08A; R9 P, Independiente.** RAT-03/R4.5-C: etiquetar usuarios acreditados y distinguir permitido, prohibido y desconocido; evidencia contextual por combinación, no deducir acceso de geometría. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-036).
- **RC-055 — AIN-08A; R9 D, Técnica.** Combinación de lane, sentido principal/excepción y usuarios, prefab/AI y observación de soporte nativo; distinguir permiso documentado de representación, no invertir mesh. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-055).
- **US-074 — AIN-08B; R9 P, Parcial.** Exportar PNG CS1 sin overlays ni efectos de zoom/exageración/precisión; conservar distintivos y exclusión de props ordinarios según CA. Comparar misma revisión con ajustes visuales distintos sin exigir píxel idéntico. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-074).
- **US-063 — AIN-08C; R9 P, Parcial.** P152/153 y P122: diferenciar recurso, colocación, condición, preset, marco y referencia. Conservar lane auxiliar sin sumar ancho y reglas históricas de giro/repetición/flags/paso útil; no inferir huella ni compatibilidad. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-063).
- **RC-031 — AIN-08C; R9 P, Parcial.** P77/P152: consultar definición de preset, recurso, colocación, condición e instancia por separado, conservando procedencia; edición no fusiona entidades. No imponer cardinalidad ni almacenamiento. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-031).
- **RC-040 — AIN-08C; R9 P, Total.** Marco local/global, origen, unidades y offset literal. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-040).
- **RC-053 — AIN-08C; R9 P, Parcial.** RAT-03/P87/P152: mostrar campos aplicables por categoría y contexto; correspondencia nativa exige fuente, desconocido explícito. No certificar propiedad por categoría. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-053).
- **RC-023 — AIN-08D; R9 P, Parcial.** Inspector distingue valor introducido, derivado y donante con origen; preservar raw y desconocido por P89; no cerrar taxonomía ni transformar falta en cero. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-023).
- **RC-049 — AIN-08D; R9 P, Total.** Eje vigente, diferencia Surface Elevation/VerticalOffset y edición independiente explícitas. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-049).
- **RC-051 — AIN-08D; R9 P, Parcial.** RAT-03: distinguir default acreditado contextual, personalizado y desconocido; conservar raw y fuente; no asignar predeterminado universal. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-051).
- **RC-054 — AIN-08D; R9 P, Independiente.** RAT-03/R4.5-C y US-068: conversión visible bidireccional, 1.0 nominal = 50 km/h; conservar nombre/unidad; no deducir velocidad legal ni imponer precisión. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-054).
- **RC-061 — AIN-08D; R9 D, Técnica.** Propiedad de superficie, valor raw, AI/elevación, captura o fuente y efecto observado; acreditar campo separadamente del comportamiento; desconocido explícito. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-061).
- **RC-065 — AIN-08D; R9 D, Técnica.** Comparar dos perfiles de shader versionados manteniendo familia/AI y raw, registrar campos efectivamente disponibles y cambios observados; no inferir efecto de nombre. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-065).
- **RC-071 — AIN-08D; R9 D, Técnica.** Donante Wire, shader/versión, campos y valores raw, captura y observación contextual; campos no confirmados se muestran desconocidos. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-071).
- **RC-078 — AIN-08D; R9 D, Técnica.** Mapa de textura ausente frente a explícito, shader/perfil y evidencia de valor efectivo/default; no convertir unset en supuesto ni universalizar default. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-078).
- **RC-079 — AIN-08D; R9 D, Técnica.** Wire: mapa/canal R,G,B, shader y variación controlada por canal, evidencia de interpretación y efecto; no extrapolar a otro perfil ni combinación. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-079).
- **US-033 — AIN-09; R9 P, Total.** Roles, excepciones y comparación sin edición explícitos en P075; P115 conserva obligación visual adicional. P115 complementa visualización; preservar excepciones y roles; no algoritmo obligatorio. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-033).
- **RC-032 — AIN-09; R9 P, Total.** Excepciones locales y reglas de proyección, sin trasladar a otra familia. Excepción aplicable, no override universal. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-032).
- **RC-056 — AIN-09; R9 P, Total.** C/PW/referencia local y comparación no mutante. No extender C/PW/W a auxiliares. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-056).
- **RC-084 — AIN-09; R9 P, Parcial.** RAT-03: editar superficie local aplicable preservando otros niveles salvo proyección exigida; mostrar referencia/exceptuación por rol; no garantizar independencia universal. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-084).
- **US-038 — AIN-10; R9 D, Técnica.** Donante por elevación E/B o excepcional S/T, material, estructura y superficie de rodadura, fuente y resultado; madera candidata sin extrapolar autorización por aspecto. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-038).
- **US-048 — AIN-10; R9 D, Técnica.** Medium Road Tram: identificar prefab y lane, captura de Stop Offset/Center Platform y raw si disponible; cotejar 2/3 0/true y 10 0/false como antecedentes candidatos, no generalizar ni heredar paradas. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-048).
- **US-040 — AIN-11; R9 P, Total.** YZ y orígenes explícitos; ejemplo 64×12 histórico no norma. 64×12 ejemplo, no regla universal de pendiente/longitud/gálibo. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-040).
- **US-041 — AIN-12A; R9 P, Parcial.** P150 incorporada: separar geometría de soporte físico y Pillar/Middle Pillar nativos; conservar configuraciones CA; bounds no certifican huella/colisión/gálibo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-041).
- **US-043 — AIN-12C; R9 D, Técnica.** P151: donante/configuración de apoyo Double Decker, dimensiones y dependencia mod acreditadas, contraste AT-10; distinguir Double Length; sin crear segunda red automáticamente. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-043).
- **US-045 — AIN-13; R9 P, Parcial.** P139–141/P153: relacionar Segment/Node Definitions múltiples y condiciones Native Flags con familia/nivel y matriz de transición; comparar W/PW/continuidad/barrera/apoyo; C igual no demuestra conexión. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-045).
- **US-051 — AIN-14; R9 P, Independiente.** P101.15/16/18: preferir lane ciclista propio, riesgo de atasco mixto; conservar referencia literal a limitación del caso 15 sin inventar magnitud ni unidad; bus+bici condicionado. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-051).
- **US-057 — AIN-14; R9 P, Parcial.** P25/P101.05: Driving Side del mapa independiente de las cuatro operaciones P142; conservar espejo explícito; no afirmar inversión de props/marcas ni selección por tramo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-057).
- **US-055 — AIN-15; R9 P, Independiente.** P101.02/31: separar política distrital, calle simple y variantes Bus Lanes/Tram Tracks; servicio/emergencia/transporte distintos; no generalizar acceso ni control granular vanilla. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-055).
- **US-058 — AIN-15; R9 P, Independiente.** P27/P101.23/32: edificio requerido para peaje funcional y parada taxi especializada; diseño/producción del Embedded Building independiente de asignación a red; DLC específico solo acreditado. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-058).
- **P101.02 — AIN-15; R9 D, Independiente.** Regla condicionada Plazas & Promenades; evidencia futura identificar DLC, política de distrito/variante y observar permiso emergencia frente a coche general; sin prueba no certificar caso concreto. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10102).
- **P101.16 — AIN-14; R9 P, Independiente.** Conservar literalmente «considerar limitación de 15» y remitir a caso 15 coche+bici; riesgo atasco y preferencia lane propio; no convertir 15 en umbral ni inventar unidad. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10116).
- **P101.17 — AIN-14; R9 P, Independiente.** Schutzstreifen funcional excluido; motos consideradas vehículos. No atribuir prioridad a una marca ni deducir función nativa de representación. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10117).
- **P101.18 — AIN-14; R9 D, Independiente.** Bus+bici condicionado; evidencia por prefab/lane, categoría de usuarios, entorno y comportamiento observado; condiciones exactas desconocidas, no prometer permiso. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10118).
- **P101.23 — AIN-15; R9 D, Independiente.** Parada taxi especializada es edificio DLC, no carretera; evidencia de edificio identificado, DLC y asignación correspondiente antes de declarar dependencia; DLC exacto pendiente. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10123).
- **P101.26 — AIN-15; R9 D, Independiente.** Acceso por puertas al lado de plataforma BRT; acreditar modelo concreto de vehículo, orientación y lado de puerta/acceso; no inferir compatibilidad de todos. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10126). **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.
- **P101.31 — AIN-15; R9 P, Independiente.** Reglas fijas de distrito y variantes Bus Lanes/Tram Tracks; sin bus en calle peatonal simple; Workshop + TM:PE solo control granular según configuración, no vanilla; separar servicio/emergencia/transporte. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10131).
- **US-060 — AIN-07A; R9 P, Parcial.** P152/154/156: distinguir recurso/colocación/condición/preset, identidad y revisión, definición/instancia y anfitrión; no confundir disponibilidad de biblioteca con inclusión en paquete. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-060).
- **RC-035 — AIN-07A; R9 P, Independiente.** P26: función y tipo nativo en clasificación dual, incluidos Props/Trees; comprobar ambos ejes y no forzar taxonomía exhaustiva ni deducir tipo del símbolo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-035).
- **US-062 — AIN-07B; R9 P, Parcial.** P29–33/P39/P43–46/P50/P54: Quay independiente; perfil/función/equipamiento (industrial incluido), peatón/bici condicionado; HW Corner Radius, PW raw sin cálculo salvo evidencia, Bridge referencia no exclusiva. No universalizar restricción W o nivel. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-062).
- **Capacidad sin ID 07E — AIN-07E; R9 D, Técnica.** Donante Fence identificado, AI y clase, dimensiones y unidades de fuente, propiedades/efectos observados; sin extrapolar Road/Quay/Flood Wall, desconocido no cero. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#capacidad-sin-id-07e).
- **US-010 — AIN-16; R9 P, Parcial.** P43/P136: elegir donante por función, AI, nivel y magnitud con nombre exacto y evidencia; shader/familia independientes; None no acredita juego base ni shader determina donante. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-010).
- **US-071 — AIN-16; R9 D, Técnica.** Propiedad exacta, prefab, raw, captura UI y unidades en pares de datos comparables; raw/100 y raw×0.0016 hipótesis hasta cotejo; no aplicar conversiones no probadas. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-071).
- **US-001 — AIN-17; R9 P, Parcial.** P078/P184/P54–55: filtro específico por familia en catálogo único mantiene AS y revisión con dos membresías según CA; cuatro divisiones, cinco editores, no duplicar catálogo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-001).
- **US-004 — AIN-17; R9 P, Parcial.** P23–24/P58: gramática WF-04; Asymmetric Road solo circulación desigual, otras asimetrías con descriptores; alias/colisión no fusionan AS. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-004).
- **US-005 — AIN-17; R9 P, Parcial.** P44/P58/WF-04: título en inglés y regiones ordenadas +; W físico condicional en título Road, obligatorio código/ficha/imágenes pertinentes; evitar renombre automático de publicación o extrapolación a auxiliares. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-005).
- **US-006 — AIN-17; R9 P, Independiente.** P25: Design Region, Signage Style, Marking Style, Driving Side y Measurement System independientes; cambiar uno no implica los demás; PE+US y EU según CA, SHARED ambiguo no permitido. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-006).
- **AT-12 — AIN-17; R9 P, Parcial.** Conservar AT original AS inmutable, alias/colisión, PE+US y publicación; P23–25: contrastar circulación desigual frente a otras asimetrías y cinco dimensiones independientes sin sustituir AT. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-12).
- **RC-047 — AIN-17; R9 P, Parcial.** RAT-03: derivación explícita de etiqueta conforme WF-04 sin mutar AS ni publicación; conservar alias; no fijar algoritmo o momento de actualización. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-047).
- **RC-048 — AIN-17; R9 P, Parcial.** RAT-03/P72: mover elemento sin modificar nombre ni dirección semántica; reflexión e inversión no son movimiento; permitir edición explícita independiente. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-048).
- **US-002 — AIN-18; R9 P, Parcial.** P54–56: conservar cuatro divisiones, 36 filas WF-10 y contrato familia/AI previo a implementación; BuildingInfo no forzado a PropInfo; no exigir módulos Road a auxiliares. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-002).
- **US-013 — AIN-18; R9 P, Parcial.** P31/P40/P55: mantener jerarquía nativa clase/AI/UI; separar perfil, función y equipamiento Quay, perfil, función y acabado Canal; Avenue no implica arterial, gravel no es lane. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-013).
- **RC-080 — AIN-19A; R9 P, Parcial.** P26–27: clasificación de recurso por tipo nativo y función, incluidos Props/Trees; Embedded Building se diseña/produce independientemente de asignación a Network; no inferir formato. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-080).
- **RC-103 — AIN-19A; R9 P, Parcial.** P135/P148/P157: inventario esperado por elevación/variante existente con Main/LOD relacionados, fuente y disponibilidad; desconocido no equivale a faltante obligatorio; no crear elevaciones ni exigir LOD universal. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-103).
- **CP-04 — AIN-19B; R9 P, Parcial.** P139–142/P153: registrar condiciones nativas por Segment/Node Definition con diccionario Native Flags; multiplicidad permitida no cardinalidad obligatoria; 19B propietario, 19C colaborador; no inferir compatibilidad. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cp-04).
- **RC-063 — AIN-19D; R9 D, Técnica.** Combinación nivel/modelo/textura, shader/perfil concreto y evidencia reproducible de compatibilidad; identificar casos sin evidencia y no extrapolar. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-063).
- **RC-068 — AIN-19D; R9 D, Técnica.** Regla de validación por shader/canal y recurso, fuente y prueba contextual positiva/negativa; distinguir compatible, incompatible acreditado y desconocido, no bloquear hipótesis. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-068).
- **RC-074 — AIN-19D; R9 D, Técnica.** Tipo Networks frente a Props/Buildings, shader y mapa/canal con obligación acreditada; ausencia _c/_i Networks sin diagnóstico; no inferir obligatoriedad en otros tipos. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-074).
- **RC-075 — AIN-19D; R9 D, Técnica.** Mapa ausente, valor explícito y supuesto default por shader, raw y efecto observado; mantener estados distintos y default únicamente acreditado. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-075).
- **RC-086 — AIN-19D; R9 D, Técnica.** Textura identificada, resolución medida y shader/perfil; fuente o ensayo de límite aplicable antes de aplicar máximo; medir no demuestra umbral. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-086).
- **CP-06 — AIN-19D; R9 P, Parcial.** P144/P157/05490: mapas por tipo y procedencia, estado y canales por shader acreditado; _c/_i ausentes en Networks sin diagnóstico, no extrapolar Props/Buildings ni exigir editor UV. Inventario técnico pendiente de evidencia. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cp-06).
- **RC-081 — AIN-19E; R9 D, Técnica.** P147: shader/version, Main/LOD aplicable, datos Vertex Paint y prueba/contexto de canal; validar reglas acreditadas, no convertir desconocidos en error. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-081).
- **RC-085 — AIN-19E; R9 D, Técnica.** P147: interpretación por canal RGBA y perfil, variaciones documentadas y efecto; no inferir semántica universal ni intercambiar canales. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-085).
- **RC-087 — AIN-19E; R9 P, Parcial.** P149 incorporada: informar complejidad como estimación; origen/método/unidad cuando existan, no hacer obligatoria fórmula, presupuesto o límite universal. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-087).
- **US-066 — AIN-19F; R9 P, Parcial.** P146/P147/P148/P164: longitudinales en _d, IMT no dependencia, Main/LOD y material/UV/tiling/máscaras/flags según perfil; Vertex Paint contextual, registrar UV sin editar; reglas no acreditadas diferidas. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-066).
- **RC-039 — AIN-19F; R9 P, Total.** Marco y origen relativos/absolutos explícitos, sin reinterpretar raw. No inventar API o transformación nativa. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-039).
- **RC-088 — AIN-19G; R9 D, Técnica.** Inventario por variante y salida/revisión, fuente que acredita obligatorio/opcional/autogenerado, presencia real y resultado; desconocido no prueba obligación ni autogeneración. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-088).
- **CP-11 — AIN-19G; R9 P, Parcial.** P157/P159/05490: comprobar integridad y disponibilidad de archivos obligatorios acreditados antes de paquete completo; distinguir borrador, ausencia y desconocido; no diagnosticar _c/_i Networks ni imponer hash como algoritmo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cp-11).
- **US-067 — AIN-21A; R9 P, Parcial.** Ficha 21A por tipo/revisión con medidas, AI/donante, lanes, props, estructuras y evidencia aplicables; distinguir panel manual 21B P158; desconocidos explícitos, no importación automática ni certificación. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-067).
- **US-015 — AIN-03; R9 P, Independiente.** P54: aclaración externa W/HW/PW/C solo Roads correspondiente; AIN-03 inalterado, v1.100 Windows 30/30 y control manual pendientes; no añadir CA ni extender fórmulas. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Aclaración externa; AIN-03 protegido. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-015).
- **RC-006 — AIN-22A; R9 P, Total.** Origen, marco, cuatro niveles y precisión incorporados; referencia de producción P137. D1–D4 y ejes según pertinencia; no imponer exportación universal. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-006).
- **RC-059 — AIN-22A; R9 P, Total.** Tipos y capas según aplicabilidad en lugar de alternar apariencia. Conservar condiciones originales y límites del contraste R4.5. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-059).
- **RC-073 — AIN-22A; R9 D, Técnica.** Alpha en dos perfiles concretos, mapa y contexto, interpretación/efecto documentados o desconocidos; no interpretar universalmente por disponibilidad de capa. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-073).
- **RC-083 — AIN-22A; R9 D, Técnica.** Perfil/canal Alpha, recurso y evidencia de significado; representación gráfica comparada con fuente acreditada, sin simular efectos desconocidos. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-083).
- **CV-14 — AIN-22B; R9 P, Total.** Cinco familias identificadas con casos y contratantes; evidencia nativa sigue exigida. No extrapolar fórmulas Roads; evidencia nativa sigue pendiente. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cv-14).
- **US-083 — AIN-22C; R9 P, Parcial.** P117/P122/P137: frontal XZ y planta XY PNG/SVG independientes del zoom/DPI, composición técnica independiente de thumbnail/tooltip; snapshot mínimo 1×1 distinto de preview Workshop; perfil YZ solo pertinente. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-083).
- **US-077 — AIN-23; R9 P, Parcial.** P25/P58/P112/P125: imágenes con W físico aplicable, región/edición, N/S/W solo ratificada y aplicable, función/cantidad/dirección/asimetría/distintivos; sin velocidad/nivel; variar región y estilo cromático independientemente. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-077). **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
- **RC-097 — AIN-23; R9 P, Parcial.** P123–132/RAT-03: paletas material/función/técnica/interfaz, variación regional y referencia de materiales con licencia/procedencia/versión; no cambiar geometría, función o título al variar color; HEX definitivos y prototipo pendientes. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-097).
- **CV-11 — AIN-23; R9 D, Técnica.** P132: thumbnail real 109×100 a tamaño nativo de revisión identificada; inspeccionar reconocimiento de elementos/distintivos y registrar conflictos, sin umbral nuevo. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cv-11).
- **AT-18 — AIN-24; R9 P, Parcial.** P116–119/P132: misma revisión con zoom/selección distintos, semántica igual; 109×100 transparente y 492×147 sin overlay/velocidad/nivel; snapshot 1×1 válido, composiciones independientes. Prototipo real y legibilidad no ejecutados. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-18). **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
- **AT-19 — AIN-24; R9 P, Total.** Simetría física/funcional, límites y capas distinguibles; conservar test original. Conservar parejas originales y prueba real pendiente. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-19).
- **CV-12 — AIN-24; R9 D, Técnica.** P132: tooltip real 492×147 a tamaño nativo de revisión identificada, casos densos; registrar atributos legibles y fallos, sin densidad máxima inventada. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#cv-12).
- **US-079 — AIN-25A; R9 P, Parcial.** P39/P45/46/P54/P118/P163: plantilla Quay independiente (axonometría, lateral/longitudinal y perfil pertinente), equipamiento acreditado; HW Corner Radius, PW raw sin cálculo; sin carriles ni cotas ficticias; agua/terreno no acreditados por aspecto. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-079).
- **Capacidad sin ID 25B — AIN-25B; R9 D, Técnica.** P34–37/P45/P50/P118: donante Flood Wall, Land/Water Side, perfil propio y pareja gráfica nativa; fuente de representación/colisión/bloqueo agua separada, no inferir efecto por dibujo. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#capacidad-sin-id-25b).
- **Capacidad sin ID 25C — AIN-25C; R9 D, Técnica.** P39–52/P118: donante Canal (Medium Canal si pertinente), perfil y extensión longitudinal, pareja nativa; fuente de agua/depresión/bloqueo y Ferry, sin inventar envolventes o permisos. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#capacidad-sin-id-25c).
- **Capacidad sin ID 25D — AIN-25D; R9 D, Técnica.** P54–56/P118: referencia Fence acreditada, dimensiones/material y apariencia, pareja nativa; si falta fuente mostrar pendiente, no fabricar datos. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#capacidad-sin-id-25d).
- **AT-20 — AIN-25E; R9 P, Parcial.** Conservar AT original auxiliar, señal/decal y brazo largo; plantilla aplicable, fuente conocida/pendiente y encuadre sin recorte/deformación/origen alterado; no inventar W vial ni convertir integración en certificación de familias. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-20).
- **US-097 — AIN-26A; R9 P, Parcial.** P119/P135/P160–161: registrar revisión y dependencias conservando publicación anterior; 26A registra, 26B evalúa obsolescencia selectiva, 26C regenera; nueva revisión no hereda certificación ni invalida recursos ajenos. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-097).
- **RC-095 — AIN-26A; R9 P, Independiente.** R6: dueño único 26A contrato común de preview simultánea, fuentes/revisiones; S05 presentación, 25E integración Props/Decals, 23/auxiliares proveedores; no nuevas aristas ni regeneración automática al abrir. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. R6 dueño 26A; resto candidato. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-095).
- **US-082 — AIN-26C; R9 P, Independiente.** P119/P161: regeneración individual/lote de dependientes exclusivamente; preservar referencias no afectadas y override excepcional versionado/trazable; preview no es regeneración y no imponer algoritmo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-082).
- **US-085 — AIN-27; R9 P, Parcial.** P135/P154–156: JSON intercambio/respaldo con versiones esquema/catálogo/entidad separadas y referencias a versiones concretas (P155); preservar faltantes/raw, biblioteca no paquete; no fijar serializador ni restauración automática. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-085).
- **US-090 — AIN-30A; R9 P, Total.** Bloqueo concreto, no hipótesis, señales no cromáticas y dimensiones independientes. No bloquear guardado/exportación de borrador identificado por hipótesis. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-090).
- **US-093 — AIN-30A; R9 P, Total.** Seis estados preservados y tres dimensiones separadas. Seis estados originales; no crear nuevos ni promover automáticamente. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-093).
- **US-092 — AIN-30C; R9 P, Total.** Preparación, recurso y verificación independientes; P160 conserva revisión concreta. P160 conserva revisión concreta; no transferir verificación. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-092).
- **US-096 — AIN-31; R9 P, Parcial.** P154–157: exportar asset/selección/colección con manifiesto ID/revisión, fecha, plantilla, salida/estado, advertencias y archivos relativos; integridad/disponibilidad y biblioteca separada; no CRP ni hash obligatorio. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-096).
- **AT-17 — AIN-31; R9 P, Parcial.** Conservar lote de dos revisiones con manifiesto coherente, archivos relativos, formatos reales PNG/SVG técnico y XLSX/CSV/JSON, diagnóstico por revisión; no CRP ni exigir todos los formatos en cada exportación ordinaria. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-17).
- **AT-24 — AIN-32; R9 P, Parcial.** Conservar flujo GUI Windows local catálogo→exportación y reapertura sin servidor; edición numérica, frontal/planta sincronizadas, flechas/modos/inspector, diff PW/Excel y selección/lote; P54/P163/P184 cinco editores y catálogo común; gates globales intactos, no certificar sin prueba. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-24).

### 16.4 Dependencias y autorización

Grafo ratificado sin alteraciones: 73 registros, 64 unidades, 9 agregadores, 159 bloqueos, 5 integraciones obligatorias, gate R5 de 7 unidades. AIN-01/02 cerrados, AIN-03 en curso protegido, otras 61 no iniciadas; ninguna autorización nueva. C1–C5 y 137 candidatos R8 no ejecutados, Windows v1.100 30/30 y control manual pendientes. No se reasigna ninguna responsabilidad ni se retira una reserva. S1.8 requiere autorización expresa. [Tracker vigente](../.scratch/ain-vanilla-edition/revision_ux/INDICE.md).

Nota de conteo S1.7: 164 como cantidad de bloqueos es historico; 159 bloqueos + 5 integraciones = 164 relaciones totales vigentes, sin modificar aristas.


## Actualización ratificada RI11-G7-01

US-071: reserva D levantada para planificación por RI11-G7-01; obligación y aceptación funcional pendientes de implementación se conservan. Valores nativos editables, cálculo delegado al motor, sin extrapolación entre familias; pruebas cuantitativas omitidas no condicionan cierre de planificación. No afirmar unidades acústicas ni fórmula presupuestaria no verificadas.


## Actualización ratificada RI11-G3-02 (prevalece únicamente en las disposiciones G3 indicadas)

RI11-G3-02 A–D ratificada y materializada. 96 P + 11 D levantadas para planificación (107/129, 82,95 %); 22 D vigentes: cuatro G3 (RC-078, RC-075, RC-068, RC-086) y 18 restantes. Las 129 obligaciones, sus propietarios, criterios y pruebas de aceptación se conservan. Ninguna aceptación funcional. RI-11 abierto; S1.8 no ratificada; RI-13 e implementación no iniciados.

- A: RC-065, RC-071, RC-079, RC-063, RC-074, RC-081, RC-085, RC-088, RC-073, RC-083. Levantamiento documental; conservar condiciones y pruebas funcionales de los propietarios.
- B: RC-078, RC-068, RC-075, RC-086. Mantener D vigente.
- C — RC-079: Wire: canales RGBA de Vertex Paint (no mapa de textura), shader/perfil y rol Main/LOD; R fase, G=0, B magnitud de oscilación, A ignorado y 255 de autoría según G3-07/13. Registrar variación controlada por canal, interpretación y efecto contextual como aceptación futura; no extrapolar a otro perfil ni combinación. La antigua mención a mapa/canal queda sustituida solo en el ámbito de RC-079.
- D: Separar receta de autoría y observación runtime: U ±1 es referencia Wire (V ±H/2); conservar UV nativas distintas de donante documentado (Tram Wire U ±0,01 y V ±1 observados). LOD cuadrado y máximos Main 2048×2048 / LOD 512×512 son política de autoría y advertencia, no prueba de límite del motor; no rechazar donantes nativos por esos supuestos. Conservar perfiles, mallas y materiales Main/LOD por rol; no fusionar Main_native y Main_alias por coincidencia de malla/shader. Desconocidos explícitos, sin diagnóstico bloqueante por hipótesis.

[Resolución y obligaciones residuales](ux/RI11_G3_02_RESOLUCION.md) · [Registro individual vigente](ux/RI11_G3_02_VIGENTE.json). No modifica la SPEC v1.0 ni otros requisitos.


## RI11-G3-03 — complemento operativo ratificado

RI11-G3-03 A–D materializada: 96 P + 15 D = 111/129 levantadas para planificación (86,05 %); G3 14/14, 18 D restantes. 129 obligaciones y aceptación funcional pendiente preservadas. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13 e implementación no iniciados. Registro histórico de ese checkpoint: especificacion/ux/RI11_G3_03_VIGENTE.json. Próximo grupo G1, no iniciado.

### RI11-G3-03/A — RC-078
Procedencia: explícito, ausente, automático (proceso conocido), predeterminado (acreditado), desconocido. AIN conoce la procedencia de recursos que administra; origen nativo desconocido permitido. No inferir por nombre, contenido, apariencia o slot.

Se conserva íntegra la condición original y la prueba funcional del ticket propietario.

### RI11-G3-03/B — RC-075
Preservar ausencia de mapas opcionales; no generar sustitutos automáticamente. _d sin sustituto, advertencia si falta excepto Wire; _a blanco, _n RGB 128/128/255, _s/_p/_r negro como referencias de autoría/visualización, no defaults nativos; _c no utilizado. Conservar recursos explícitos y desconocidos sin inferencia.

Se conserva íntegra la condición original y la prueba funcional del ticket propietario.

### RI11-G3-03/C — RC-068
Matriz literal G3-17 (orden _d,_a,_n,_s,_p,_r,_c): Basic S S P N S S N; Bridge, Rail y Fence S S S S S S N; Wire N N N N N N N. S compatible, P parcial, N no utilizado. Advertencias contextuales, no bloqueos por desconocidos; Main/LOD independientes; donantes nativos no rechazados por divergencia de receta. Pruebas positivas y negativas preservadas.

Se conserva íntegra la condición original y la prueba funcional del ticket propietario.

### RI11-G3-03/D — RC-086
Main máximo 2048×2048; LOD 512×512; potencia de dos; Main rectangular permitido, LOD rectangular advertencia y cuadrado recomendado. Orientativas Main 512/1024/2048, LOD 64/128/256. Excesos generan advertencias, no bloqueos por supuestos límites del motor. Conservar dimensiones originales de donantes nativos.

Se conserva íntegra la condición original y la prueba funcional del ticket propietario.

No se acredita comportamiento interno nuevo ni aceptación funcional. C01 retrospectivo, sin presellado independiente. Antecedentes G3-02 conservados como históricos.


## RI11-G1-01 — complemento ratificado (prevalece solo en los cuatro casos G1)

RI11-G1-01 A–D ratificada y materializada: 96 P + 19 D = 115/129 levantadas para planificación (89,15 %); G1 4/4, G3 14/14, G7 1/1; 14 D pendientes (G2: 6, G4: 2, G5: 4, G6: 2). Las 129 obligaciones, propietarios, criterios y pruebas de aceptación funcional permanecen vigentes; 0 aceptaciones funcionales. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13, G2 e implementación no iniciados. 64 unidades ejecutables, 159 bloqueos, 5 integraciones y tickets protegidos sin cambio. Registro histórico de ese checkpoint: `especificacion/ux/RI11_G1_01_VIGENTE.json`. Los anteriores apuntadores de estado quedan como antecedentes históricos; no invalidar las disposiciones previas ratificadas.

### RI11-G1-01/A — RC-062 — Map Themes y representación neutral

Propietario: AIN-S02. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

El Map Theme modifica la apariencia de las texturas de las superficies dependientes del tema (Asphalt, Pavement, Gravel, Ruining y Grass) sin modificar el asset original. Distinguir estas regiones de las texturas personalizadas: el mapa _d personalizado no se sustituye directamente por un cambio de tema. Pueden coexistir en una Network regiones dependientes y personalizadas mediante máscaras. Vista técnica de AIN con paleta neutral; no prometer reproducción visual del Map Theme ni inferir dependencia específica por disponibilidad de flags. El tiling no es ajustable nativamente desde Asset Editor; el propietario confirma que puede hacerse con scripts junto a ModTools, fuera del alcance Vanilla Edition.

**Condición original de aceptación (íntegra):** Donante/prefab, Map Theme identificado y superficie, configuración comparable con/sin tema, resultado observado; dependencia solo si acreditada, no equiparar disponibilidad con efecto.

**Evidencia funcional residual (íntegra):** Dos configuraciones comparables del mismo prefab y shader, con Map Theme identificado, mapa _r/_p, estado de dependencia y resultado observado; incluir caso sin evidencia.

No se declara realizada la prueba ni verificado el efecto del motor.

### RI11-G1-01/B — RC-066 — Exclusividad de autoría y preservación de donantes

Propietario: AIN-S04. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

En la autoría de superficies del editor vanilla, Create Pavement, Create Gravel y Create Ruining son mutuamente excluyentes según el propietario. No confundir la regla de edición con una restricción universal de valores raw: el inventario histórico registra 17/761 con dos flags activos (12 Gravel+Ruining y 5 Pavement+Ruining), todos fuera de los AIType exactos RoadAI/RoadBridgeAI/RoadTunnelAI. Preservar los valores del donante importado, informar mediante advertencia contextual, sin autocorrección ni bloqueo por coexistencia raw. La ausencia de los tres flags no implica invisibilidad: distinguir la malla y el shader. Mantener la configuración independiente por elevación e interpretar cada malla por su shader; no establecer por inferencia qué resultado produce cualquier combinación.

**Condición original de aceptación (íntegra):** Par de superficies y combinación concreta, regla/fuente nativa, entorno y resultado compatible/incompatible; caso no probado permanece hipótesis, no lista universal.

**Evidencia funcional residual (íntegra):** Comprobar por AI/level, build y shader la regla y efecto de par concreto; documentar interfaz, mapas y resultado de ambos flags; distinguir importado raw, edición y diagnóstico.

No se declara realizada la prueba ni verificado el efecto del motor.

### RI11-G1-01/C — RC-076 — Exclusividad de máscaras y coincidencias geométricas

Propietario: AIN-S04. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

En autoría, _p (acera) y _r (calzada) deben mantener regiones positivas mutuamente excluyentes: coincidencia positiva es ambigua; advertir contextualizadamente, sin prioridad universal ni inferir resultado fuera del shader y nivel. Distinguir solapamiento de píxeles de coincidencia de geometrías. La coincidencia horizontal a distinta altura es posible; permitir superposición intencional (por ejemplo, rails) si se evita z-fighting. Una coincidencia tridimensional puede dar lugar a z-fighting, no lo demuestra. La representación de sección transversal puede advertir posible coincidencia, no demostrar conflicto efectivo; no autocorregir ni bloquear por mera hipótesis de incompatibilidad.

**Condición original de aceptación (íntegra):** Mismas geometrías coincidentes, dos superficies con función y regla identificadas, evidencia del efecto funcional; coincidencia sola no prueba incompatibilidad ni autoriza autocorrección.

**Evidencia funcional residual (íntegra):** Comparar misma geometría y posición de dos superficies, máscaras y función identificadas, descartar coincidencia nominal, justificar regla por efecto observado.

No se declara realizada la prueba ni verificado el efecto del motor.

### RI11-G1-01/D — RC-061 — Propiedades del terreno y advertencias contextuales

Propietario: AIN-08D. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

Preservar los valores raw editables y tratarlos independientemente por elevación; representación esquemática, no simulación del terreno ni deducción automática de la apariencia. Las definiciones aportadas por el propietario se usan como contrato documental, no como medición del motor:
- Surface Level: altura de referencia para desplazamiento de vehículos y ciudadanos; el propietario aclara que en la práctica suele usarse el Vertical Offset de carril. Mantener ambos campos; no imponer una precedencia de runtime no probada.
- Flatten Terrain: aplanar terreno alrededor de la Network; área afectada determinada por Half Width.
- Follow Terrain: ubicar nodos según terreno al construir; recomendable desactivar en Elevated/Bridge para evitar que sigan ondulaciones cuando se busca rasante independiente.
- Flat Junctions: forzar plana el área alrededor de nodos; el centro de intersección ya es plano por defecto según el conocimiento aportado.
- Lower Terrain: llevar terreno a la altura de la base de la malla, principalmente en Elevated para evitar que el terreno la atraviese.
- Clip Terrain: crear un agujero debajo de la red, útil especialmente a nivel de suelo o ligeramente hundida. Efectividad ligada a Half Width, potencialmente poco fiable en redes estrechas.
El editor permite marcar Flatten Terrain, Lower Terrain y Clip Terrain simultáneamente; advertir riesgo contextual por efectos contrapuestos o solapados. Combinaciones a advertir: Flatten+Lower, Flatten+Follow, Lower+Clip, Follow+Flat Junctions y la triple Flatten+Lower+Clip. No convertir estas cinco advertencias en prohibiciones universales ni considerar probada la compatibilidad de combinaciones no mencionadas. Conservar propiedades seleccionadas sin autocorrección ni bloqueo por hipótesis; mantener desconocidos explícitos y separar disponibilidad, aplicabilidad y comportamiento observado.

**Condición original de aceptación (íntegra):** Propiedad de superficie, valor raw, AI/elevación, captura o fuente y efecto observado; acreditar campo separadamente del comportamiento; desconocido explícito.

**Evidencia funcional residual (íntegra):** Para propiedad concreta obtener captura/tooltip, build, contexto AI, level y shader, valor raw y variación de resultado; separar evidencia de disponibilidad, aplicabilidad y efecto.

No se declara realizada la prueba ni verificado el efecto del motor.

[Resolución y límites](ux/RI11_G1_01_RESOLUCION.md) · [Registro histórico](ux/RI11_G1_01_VIGENTE.json).


## RI-11 — estado operativo único (G6)

129/129 reservas levantadas exclusivamente para planificación; 129 obligaciones y cero aceptaciones funcionales. Todos los conteos y próximos grupos anteriores son históricos. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13 e implementación no iniciados. [Registro vigente G6](ux/RI11_G6_01_VIGENTE.json) · [Propagación final](ux/RI11_PROPAGACION_FINAL_G2_G6.md). La propagación alcanza exactamente los 14 casos ratificados G2/G4/G5/G6, sin cambio de estados de ejecución, grafo ni aceptación.

RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.

RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.

## HISTÓRICO — Estado S1.8 R2
M04 aceptada; consultar `especificacion/ux/RI11_S18_R2_DICTAMEN.md`. RI-11 abierto hasta ratificación RI11-S18-CIERRE-R2. Sin cambios de alcance ni estados de ejecución.

## Estado operativo definitivo RI11-S18-CIERRE-R2
RI-11/S1.8 cerrado exclusivamente en lo documental por RI11-S18-CIERRE-R2. M04 aceptada como limitación histórica; 129/129 reservas levantadas para planificación, 129 obligaciones vigentes, cero aceptaciones funcionales. WF-UX-08 abierto; RI-13 e implementación no iniciados ni autorizados. 64 unidades ejecutables, 159 bloqueos, 5 integraciones y tickets protegidos sin cambios. No repetir ratificaciones. Todo estado de fase anterior es histórico.


## RI-13 — estado operativo
RI-13 cerrado documentalmente por RI13-CIERRE. Tracker Markdown publicado definitivamente en .scratch/ain-vanilla-edition/revision_ux/INDICE.md (publicación local). P193 validado: 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones preservados. RI-11 cerrado; WF-UX-08 abierto; sin implementación ni cambios de grafo, tickets propietarios o estados de ejecución. Los estados de fase anteriores son históricos. 129 obligaciones funcionales vigentes; cero aceptaciones funcionales.
