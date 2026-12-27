# AIN — Atlas Infrastructure Network · Vanilla Edition
## Especificación de producto v1.1 — revisión documental parcial (SPEC-001)

**Borrador no ratificado integralmente.** v1.0 preservada; las correcciones explícitas X/Y/Z y _c/_i y los contratos sintetizados se documentan aquí. No iniciar implementación.

Fecha: 2026-12-05 · Base: ARN_Traspaso_v1.73 · CS1 · Windows, uso personal offline.
Estado: especificación consolidada, lista para descomposición en tickets; implementación no autorizada en esta sesión. Tracker Markdown local. No es un catálogo de assets aprobados.

## 1. Problem Statement — problema
El autor de assets de CS1 necesita diseñar secciones transversales realistas, coherentes entre sí y con el juego, sin mantener varias fuentes divergentes de geometría, parámetros nativos, fichas e imágenes. Debe combinar perfiles regionales, restricciones del motor, utilidad real, DLC y componentes reutilizables sin multiplicar assets redundantes ni atribuir al juego funciones no acreditadas. El diseño debe servir al trabajo manual del Asset Editor y a la publicación curada en Workshop; no sustituirlos. La geometría correcta no acredita comportamiento en juego.

## 2. Solution — solución y resultado observable
Aplicación local Windows de escritorio, Python + PySide6/Qt Widgets, SQLite (sqlite3) maestro, openpyxl, render semántico independiente. Catálogo editable con biblioteca, referencias, editor transversal frontal/planta, inspector, ficha manual CS1, diagnóstico, imágenes de identificación y exportaciones. JSON versionado para intercambio/respaldo; XLSX/CSV derivados, importación Excel explícita y controlada desde el MVP; PNG/SVG de vistas; PNG nativos de identificación. Uso personal, offline, sin servidor. Una sola edición Vanilla Edition, con DLC concretos y mods no obligatorios para el núcleo. Publicación mediante colecciones y registro manual por revisión; no automatizar Workshop ni crear CRP.

Flujo: consultar/filtrar catálogo → crear candidato o revisar existente → editar Ground y niveles aplicables → consultar diagnóstico, datos pendientes y evidencia → confirmar revisión → generar vistas/ficha/imágenes → exportar alcance elegido → registrar creación manual, comprobación real y publicación cuando ocurran.

### Autoridad y lectura
CONTEXTO.md v1.73 y sus adendas tardías gobiernan. Las resoluciones WF y P101 prevalecen sobre propuestas históricas incompatibles. Este documento consolida esas decisiones, no las sustituye por nuevas dimensiones. Las matrices ratificadas y anexos citados forman parte del contrato; las filas de ejemplo, donantes y perfiles regionales siguen siendo candidatos/evidencia, no activos aprobados. Los 40 WF permanecen cerrados. Las palabras «pendiente» en documentos antiguos no reabren su decisión si una resolución posterior la cierra.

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

31. **US-031.** Como autor, quiero editar C exclusivamente en Ground, para mantener coherencia por elevación. **CA:** Cambio de C se proyecta automáticamente a niveles existentes del mismo asset; C bloqueada allí; no crear niveles nuevos.
32. **US-032.** Como autor, quiero ajustar PW local simétrico y previsualizar adaptación, para preservar diferencias por nivel. **CA:** PW>0 en todos; G/S≥1.5, autopista G/S=1.5; E/B/T sin mínimo numérico adicional; W=C+2PW recalculado.
33. **US-033.** Como autor, quiero conservar parámetros compartidos por rol explícito, para evitar copias erróneas. **CA:** No emparejar por índice; campos consultados WF-05 compartidos; offsets, AI, speed, flags y props no se heredan por esa sola regla.
34. **US-034.** Como autor, quiero adaptar vegetación al pasar a derivados, para evitar componentes incompatibles. **CA:** Sin césped/árboles dentro de sección E/B/S/T; reemplazo duro compatible conserva huella; terreno exterior no afectado; diagnóstico si falta solución.
35. **US-035.** Como autor, quiero eliminar función de parada en derivados, para mantener regla Ground-only. **CA:** Conservar huella de andén/isla/bahía, retirar stop y props exclusivos; no borrar transporte ni convertir bahía automáticamente en lane.
36. **US-036.** Como autor, quiero conservar funciones de circulación compatibles E/B/S/T, para diseñar continuidad útil. **CA:** Parking C, peatón y bici admisibles según candidato; si falta espacio/protección, diagnóstico o no habilitar nivel.
37. **US-037.** Como autor, quiero elegir superficies laterales por nivel, para usar estética Map Theme. **CA:** Autopista Ground grava, E/B/S pavement predeterminado; T según diseño; no material de hormigón fijo por defecto.
38. **US-038.** Como autor, quiero adaptar gravel en niveles permitidos, para no copiar superficie de Ground. **CA:** Madera E/B candidata, hormigón/asfalto justificados; S/T excepcionales con evidencia; estructura no equivale a rodadura.
39. **US-039.** Como autor, quiero modelar Slope como trinchera de muros laterales, para representar la transición automática de túnel. **CA:** Un único segmento automático sin nodos físicos internos; conservar recursos de nodo de donantes; portal simple/doble/separado condicionado.
40. **US-040.** Como autor, quiero referenciar perfiles longitudinales y ejemplos Slope, para no universalizar un modelo. **CA:** AAH W8, Bézier 64×12 m como referencia, no regla de pendiente/longitud/gálibo ni PW deducido.
41. **US-041.** Como autor, quiero seleccionar soporte E/B por espacio y contexto, para diseñar puentes y viaductos. **CA:** Central, pareado, pórtico, cabezal y estribo; bounds no prueban huella, colisión ni gálibo; cables/arcos según contexto sin umbral inventado.
42. **US-042.** Como autor, quiero colocar monorraíl integrado centrado, para resolver soportes sin invadir otros modos. **CA:** Eje X0, central si cabe o pórtico lateral; conflicto si falta espacio; Ground/E/B, sin S/T.
43. **US-043.** Como autor, quiero considerar pilar Doubledecker básico opcional, para facilitar redes superpuestas con mods. **CA:** No generar segunda red automática; distinguir Double Length de Doubledecker; dimensiones pendientes.
44. **US-044.** Como autor, quiero registrar paredes, techo, pasillo técnico y gálibo Tunnel, para no confundir datos estructurales y tránsito. **CA:** Pasillo técnico no equivale a acera funcional; campos crudos separados; dato faltante visible.
45. **US-045.** Como autor, quiero documentar extremos y compatibilidad de nivel, para evitar prometer nodos funcionales. **CA:** Matriz por familia/nivel existente, W/PW/continuidad/barreras/apoyos; C igual no prueba conexión.

### Función nativa y alcance
Origen: WF-05/08/10, P101.01–36.

46. **US-046.** Como autor, quiero separar franjas físicas, lanes y overlays, para representar transporte compartido. **CA:** Tram+vehículo pueden superponerse con evidencia sin sumar ancho; capas y roles visibles.
47. **US-047.** Como autor, quiero editar parámetros de lane y categorías, para generar ficha manual exacta. **CA:** Tipo, vehículos, dirección, X, width, VerticalOffset, speed, selectores y Allow Connect cuando documentados; Mixed no inferido.
48. **US-048.** Como autor, quiero registrar stop type, offset y plataforma central, para conservar evidencia nativa de andenes. **CA:** Medium Road Tram peatones 2/3: 0/true; lane 10: 0/false; no inferir por otros assets ni heredar stops a derivados.
49. **US-049.** Como autor, quiero usar carriles ordinarios sin Car Both único, para evitar configuración excluida. **CA:** P101.01 no permitido; caso Pit Lane fuente intacta; 2+1 alternancia longitudinal no reversibilidad temporal.
50. **US-050.** Como autor, quiero diseñar ciclovías bilaterales/centrales/contraflujo, para cubrir configuraciones admisibles. **CA:** Dos lanes unidireccionales para doble sentido; Bicycle Both excluido; mediana sin serpentear dentro del segmento recto o curvo.
51. **US-051.** Como autor, quiero representar coche+bici o bus+bici condicionado, para no ocultar conflictos de velocidad. **CA:** Preferir lane bici separado en franja compartida; bus+bici condiciones no inferidas; no prometer eliminar atascos.
52. **US-052.** Como autor, quiero distinguir marcas ciclistas no funcionales, para evitar falsas prioridades. **CA:** Schutzstreifen funcional y bike box funcional excluidos; parada sobre bici visual con clipping; isla con desvío posterior excluida.
53. **US-053.** Como autor, quiero crear BRT con plataforma central y sobrepaso separado, para representar configuraciones útiles. **CA:** Acceso peatonal y puertas compatibles; bahía y carril adyacente; no sobrepaso dinámico en mismo lane; COSAC genérico no réplica.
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
66. **US-066.** Como autor, quiero diseñar marcas y recursos visuales coherentes, para separar representación y mecánica. **CA:** Decals puntuales, marcas longitudinales integradas en _d o IMT voluntario; registrar material, shader, máscaras, UV/tiling, mallas y flags por pieza/nivel.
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
77. **US-077.** Como autor, quiero reconocer ancho, región, N/S/W y función en ambas imágenes, para distinguir configuraciones. **CA:** W físico, región/edición y N/S/W ratificada si aplica; sin velocidad o nivel; preservar cantidad/dirección/asimetría y rasgos distintivos.
78. **US-078.** Como autor, quiero representar secciones densas, para no excluir vías por tamaño gráfico. **CA:** 6+6 y pares difíciles legibles, agrupación solo contiguos homogéneos con conteo/dirección; detectar conflicto en vez de ocultar atributos.
79. **US-079.** Como autor, quiero generar imágenes de auxiliares con plantilla propia, para mostrar silueta funcional. **CA:** Axonometría + lateral/longitudinal y perfil si pertinente; no carriles o PW ficticios.
80. **US-080.** Como autor, quiero generar imágenes de props y decals desde referencias, para mantener apariencia real. **CA:** Imagen/malla/material/patrón/silueta fiable o entrada manual; desconocido no inventado; pareja por asset publicable.
81. **US-081.** Como autor, quiero usar preset Blender externo opcional, para encuadrar objetos largos sin alterar origen. **CA:** Encuadre por extremos proyectados visibles y proporción de salida; poste, brazo y cabezales completos; origen/escala/transform intactos.
82. **US-082.** Como autor, quiero previsualizar y regenerar imágenes individuales o por lotes, para mantener salidas vigentes. **CA:** Preview a tamaño nativo, revisión de plantilla/fuente/asset, aviso de obsolescencia y override excepcional trazable.
83. **US-083.** Como autor, quiero exportar snapshot mínimo y vistas técnicas separadas, para ahorrar espacio sin confundir formatos. **CA:** Snapshot 1×1 admitido, no preview Workshop; frontal/planta PNG/SVG independientes de zoom/DPI.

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
La arquitectura modular local del flujo WF-20 §18.3, ratificada con P59, se conserva. Se proponen las siguientes interfaces conceptuales (no API física ni nombres obligatorios):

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

D/E/G/F/V: D dimensión y significado; E envolvente por nivel y zoning; G orden físico X/Y, anchos útiles y separadores; F roles/lanes/sentido/permisos/AI/speed/stops/niveles/DLC; V material/marca/prop/malla/flag/lado de circulación. Comparar también economía/ficha/dependencias. Estado igual/diferente/no acreditado/no aplica por eje. G igual permite reutilizar revisión geométrica; solo equivalencia completa acreditada permite un AS con múltiples regiones/colecciones. Diferencia cosmética no obliga variante; espejo solo explícito y acreditado. Código no firma de equivalencia. DLC específico por asset, recurso y edificio, uso vs autoría; None no demuestra ausencia. Mod esencial excluye función completa del núcleo; mod opcional se declara por función. No catálogo histórico aprobado ni cuota fija.

### 4.5 Compatibilidad por nivel y comportamiento
G/S/E/B/T existentes según matriz; no exigir cinco. G única con paradas: derivadas mantienen huella física y modos compatibles, eliminan stop/props exclusivos, convierten plataforma/isla en dura no parada y bahía en zona neutral o función compatible documentada. No árboles/césped dentro de sección derivada; terreno exterior no afectado. PW autopista Ground grava por defecto, E/B/S pavement (Map Theme), T según diseño; no mínimo nuevo E/B/T. Gravel Ground grava, E/B madera candidata, hormigón/asfalto justificados, S/T excepcional. Parking C, peatón y bici admisibles E/B/S/T según diseño; C igual no demuestra conexión. Monorraíl X0 G/E/B, sin S/T, soporte central/pórtico por espacio. E/B soporte central, pareado, pórtico, cabezal, estribo; considerar luz, ancho, espacio, arcos/cables sin umbral universal. Doubledecker básico opcional, red superpuesta con mods; no Double Length. Slope trinchera de muros, transición automática de túnel de segmento único sin nodos físicos internos, recursos de nodo de donante preservados; AAH W8 Bézier 64×12 solo ejemplo. Tunnel: paredes/techo/gálibos/pasillo técnico, no confundir acera funcional. Matriz de extremos y relaciones por nivel, evidencia y límites; no inferir automatismo de todas las transiciones.

P101.01–36 completo es contrato de alcance en el anexo RESOLUCION_P101.md; se incorpora íntegro, no una muestra. Reglas posteriores prevalecen: ciclovía central en segmento recto o curvo sin serpenteo; PW positivo todos niveles. Para lanes, conservar ambos selectores, enums y máscaras verificadas, parámetros consultados compartidos por rol WF-05 salvo stops; geometría/flags/props/speed/AI independientes por evidencia. Registro nativo por PrefabName/nivel/LaneIndex; no asumir capacidad por etiqueta. Los resultados de P101 son decisiones de alcance, no verificaciones de assets. La tabla se aplicará a cada candidato pertinente. La semántica nativo/DLC/condicionado/visual/mod/edificio/no admitido debe quedar disponible para consulta y exportación.

### 4.6 Ficha nativa y visual, economía
Ficha manual distinta de diseño transversal: W/HW/PW, zoning, AI/categoría, nivel/donantes, datos de lane y props con flags, marcas, offsets y referencias. Roles compartidos y auxiliares no suman W; TWLTL visual sin lane vehicular. Piezas, mallas segmento/nodo, materiales/shaders/máscaras/UV/tiling y flags por dominio, Map Theme asfalto/pavement según diseño. Anexo WF-03 §6 mínimo suficiente: distinguir valores crudos, decisiones, recursos exactos pendientes y verificación. Huella/bounds/resguardo/colisión distintos; barreras integradas o independientes; reutilizar definiciones y colocación con anfitrión, referencia de posición, orientación y repetición. Solo sustitución dinámica nativa de árboles; props fijos otros requieren mod si sustitución dinámica. Marcas puntuales decal; longitudinales integradas en _d o IMT opcional. No exigir producción de mallas, texturas o LOD.

Economía WF-18: construcción, mantenimiento, Noise Accumulation y Noise Radius por magnitud/nivel/prefab, raw, objetivo, método y evidencia; donante comparable o adaptación/interpolación justificada, nunca coeficiente universal. Speed nominal por lane km/h÷50, separado de señal original/velocidad legal/de diseño. Contexto declarado extracción CS1 1.21.2-f5, Unity 5.6.7f1, partida normal, todos los assets, sin mod modificador declarado; no pureza certificada. 761 registros, 601 completos, 374 campos ausentes, cero errores reportados. No rellenar ausente con getter cero. Hipótesis UI raw/100 y raw×0.0016 no aplicadas. Parámetro objetivo imprescindible sin evidencia o conversión requerida bloquea solo ficha definitiva afectada; no bloquear diseño por falta de economía.

### 4.7 Imágenes y vistas
Una pareja por asset publicable/revisión (no por nivel), PNG 109×100 thumbnail axonométrico transparente, 492×147 tooltip frontal ilustrado + franja inferior planta corta alineada; snapshot mínimo 1×1 permitido. Ambas composiciones independientes con semántica común, W físico (red), región/edición, N/S/W si ratificada y aplicable; sin velocidad/elevación. Conservar función, orden, número, dirección, asimetría, marcas y rasgos distintivos. En carretera excluir props ordinarios (señales, mobiliario, luminarias), lanes auxiliares y overlays editor; conservar arbolado/barrera/transporte distintivo. Agrupar contiguos homogéneos solo con conteo/dirección, no ocultar separadores. Auxiliares plantilla propia lateral/longitudinal + perfil pertinente, sin W/PW viales ficticios. Prop/decal pareja basada en fuente visual real, silueta fiable o entrada manual. Blender externo opcional: orientar/encuadrar por extensión visible proyectada, independiente de origen funcional; preservar escala y transforms. No fabricar mallas o apariencia desconocida. Preview nativa, regeneración individual/lote, obsolescencia selectiva, override excepcional versionado; conflicto de legibilidad bloquea definitivos afectados. Vistas técnicas PNG/SVG separadas. Paleta, cámara, tipografía, código compacto, biblioteca SVG y algoritmo exacto no ratificados: calibrar contra referencia vanilla durante diseño/implementación sin cambiar geometría.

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
Pruebas del comportamiento de la aplicación local, no una nueva fase de ensayos del Asset Editor. Preferir frontera pública de casos de uso, resultados/revisiones/diagnóstico antes que métodos privados, layout pixel-perfect o estructura de tablas. Casos de dominio repetibles sin iniciar GUI ni CS1; pruebas integradas donde la persistencia o formato sea comportamiento observable. Evidencia previa: ejemplos aritméticos WF-06/07/12, casos de consistencia WF-19 §7, escenarios de prototipo WF-20 (histórico, no tests existentes), nueve pares WF-40 (no golden final). No hay repo ni suite de producción disponible. No se han ejecutado pruebas de software en esta sesión.

| ID | Frontera y escenario | Resultado exigido |
|---|---|---|
| AT-01 | Dominio: nominal 3.75, dos 1.25, posición resultante | 3.7 y 2×1.2=2.4 si se trunca; original intacto; X exacta, adaptación no conformidad. |
| AT-02 | Ground W16 zonable, PW1.5, C13, asimetría | HW8, límites C±6.5; partición exacta, parking íntegro C. W15 zonable ordinario error. |
| AT-03 | Gravel W10/zoning12 y otra pareja no acreditada | Caso 10/12 admitido, otro sin evidencia no definitivo; auxiliar W0.8 ilustrativo no error vial. |
| AT-04 | PW E/B/T=0 y PW E/B/T positivo inferior a 1.5 | Cero error; positivo no error por mínimo de G/S, sin afirmar conexión. |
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
| AT-18 | Render misma revisión con zoom/selección distintos | Misma semántica, tamaño nativo 109×100/492×147, transparencia thumbnail, sin overlays/velocidad/nivel; snapshot válido 1×1. |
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


## 8. Adenda UX — consolidación parcial

Cinco editores especializados (Roads, Quays, Flood Walls, Canals, Fences) con servicios comunes incrementales; cuatro divisiones de catálogo no cambian. Family, AI y Shader independientes. X transversal, Y longitudinal, Z vertical. _c y _i no se exigen en meshes de Networks. No alterar referencias de coordenadas nativas por sustitución mecánica. Conservar seis estados originales. Para campos nuevos sin evidencia, mantener desconocido y no crear regla vinculante.

- [CONTRATO_MODELO_DOMINIO.md](ux/CONTRATO_MODELO_DOMINIO.md)
- [CONTRATO_UI_UX.md](ux/CONTRATO_UI_UX.md)
- [DICCIONARIO_NATIVO.md](ux/DICCIONARIO_NATIVO.md)
- [CONTRATO_VISUAL.md](ux/CONTRATO_VISUAL.md)
- [CONTRATO_PRODUCCION_CS1.md](ux/CONTRATO_PRODUCCION_CS1.md)
- [PLAN_IMPLEMENTACION.md](ux/PLAN_IMPLEMENTACION.md)
- [Registro de decisiones](ux/REGISTRO_DECISIONES_UX.md)
- [Auditoría 97 US/24 AT](ux/TRAZABILIDAD_IMPLEMENTACION.md)

US-048 conserva la observación histórica; verificar disponibilidad y valor de Center Platform por tipo de lane con capturas y conversación original antes de usarla como regla. RI-07/10/11 abiertos. No se declara cobertura completa de 104 propuestas ni literalidad de CV/CP.
