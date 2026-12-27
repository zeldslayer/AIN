# RI-11 — Adenda de consolidación de decisiones ratificadas

Estado: consolidación documental parcial, no SPEC definitiva. No modifica obligaciones ni concede autorización de implementación. Las transcripciones de abajo son reproducciones de documentos del checkpoint, no nuevas ratificaciones. Ante conflicto prevalece la fuente original y la corrección expresa posterior, en su ámbito.

## Referencias operativas

- SPEC: `../AIN_SPEC_v1.1.md`, candidata e intacta.
- Precedencia: `../PRECEDENCIA_NORMATIVA.md`.
- P01–P195: `RI11_CONTRASTE_P195.md` (195 anclajes individuales); 135 detalles pendientes de cobertura operativa.
- Reservas: `RI07_DISPOSICION_INTEGRAL.md` (129), `RI06_SUFICIENCIA.md` (137 candidatos).
- RI-06 y RI-07 cerrados con reserva; RI-11 abierto; RI-13 no iniciado.
- Los encabezados históricos de los documentos reproducidos no sustituyen este estado.


---

## Reproducción documental: COTEJO_P01_P22.md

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


---

## Reproducción documental: COTEJO_P23_P195.md

# Cotejo P23–P195: enunciados, ratificaciones y contraste de síntesis

Fuente: `../../fuentes_ux/AIN_transcripcion_bloques.txt`. Los bloques se citan por ID. El contraste es a nivel de contrato, no auditoría de criterios de cada ticket. Las adiciones son restituciones de decisiones históricas, no nuevas ratificaciones.

## P23–P28 — CONTRATO_MODELO_DOMINIO.md
Propuestas: bloque 03496. Respuesta literal (03967):

Ratifico P23–P28 y P39–P52

| ID | Enunciado original | Disposición documental |
|---|---|---|
| P23 | Reservar Asymmetric Road para la distribución desigual de carriles de circulación por sentido. | Conforme: reservar Asymmetric Road a carriles de circulación. |
| P24 | Utilizar descriptores específicos para estacionamientos, aceras, ciclovías, medianas y otros componentes asimétricos. | Ampliar síntesis: otros componentes requieren descriptores específicos, no definición Asymmetric Road. |
| P25 | Mantener independientes Design Region, Signage Style, Marking Style, Driving Side y Measurement System, con las definiciones anteriores. | Ampliar: cinco dimensiones independientes, no solo región y estilos. |
| P26 | Clasificar los recursos auxiliares tanto por su función como por su tipo nativo, incluyendo Props y Trees. | Añadir clasificación dual función/tipo nativo, incluidos Props y Trees. |
| P27 | Definir la geometría y producción de Embedded Buildings independientemente de su posterior asignación a Networks. | Añadir independencia de diseño/producción de Embedded Buildings y asignación. |
| P28 | Mantener las Markings como elementos de diseño, especificando su integración en _d para Vanilla Edition y excluyendo IMT como dependencia. | Conforme; P146 precisa marcas longitudinales. |

## P29–P38 — CONTRATO_MODELO_DOMINIO.md
Propuestas: bloque 03586. Respuesta literal (03599):

P29. si P30. Si, pero esto se llama Floodwalls en el juego y tienen sus propia AI. También contemplar crear los canals. P31. Si P32. Si P33. Si P34. Si P35. Si P36. Si P37. Si P38. Si

| ID | Enunciado original | Disposición documental |
|---|---|---|
| P29 | ¿Incorporar Quays como familia independiente de AIN? | Conforme: familia independiente. |
| P30 | ¿Contemplar también Quays utilizadas como muros de contención en tierra, sin contacto con agua? | Corrección expresa 03599: Flood Walls AI propia y Canals; no Quays terrestres como categoría equivalente. |
| P31 | ¿Separar perfil geométrico, función y equipamiento? | Añadir separación perfil, función y equipamiento. |
| P32 | ¿Contemplar circulación peatonal y ciclista integrada? | Añadir circulación peatonal/ciclista condicionada a evidencia Vanilla. |
| P33 | ¿Contemplar Quays industriales con equipamiento portuario? | Añadir Quays industriales con equipamiento portuario. |
| P34 | ¿Mantener Flood Walls como familia diferenciada de Quays? | Conforme: Flood Walls independiente. |
| P35 | ¿Definir parámetros dimensionales específicos, sin heredar las restricciones de Roads? | Conforme: dimensiones específicas. |
| P36 | ¿Mantener Land Side y Water Side como referencias de orientación? | Añadir Land Side / Water Side. |
| P37 | ¿Investigar la compatibilidad nativa con terreno y agua antes de fijar dimensiones y variantes? | Conforme: investigación nativa previa. |
| P38 | ¿Asignar provisionalmente la familia a AIN-18, sin modificar AIN-03? | Asignación histórica provisional AIN-18; P183 separa contrato temprano y curaduría; no ampliar AIN-03. |

## P39–P42 — CONTRATO_MODELO_DOMINIO.md
Propuestas: bloque 03653. Respuesta literal (03967):

Ratifico P23–P28 y P39–P52

| ID | Enunciado original | Disposición documental |
|---|---|---|
| P39 | Mantener Quays, Flood Walls y Canals como familias con contratos geométricos específicos. | Conforme: contratos geométricos específicos. |
| P40 | Clasificar Canals por perfil geométrico, función y acabado. | Añadir clasificación Canals por perfil, función y acabado. |
| P41 | Incorporar Terrain & Water Compatibility como categoría transversal de validación. | Añadir Terrain & Water Compatibility transversal. |
| P42 | Diferir la investigación detallada de las tres familias sin bloquear AIN-03. | Conforme: diferir detalle sin bloquear AIN-03. |

## P43–P52 — CONTRATO_MODELO_DOMINIO.md
Propuestas: bloque 03961. Respuesta literal (03967):

Ratifico P23–P28 y P39–P52

| ID | Enunciado original | Disposición documental |
|---|---|---|
| P43 | Interpretar las propiedades nativas según la AI de cada Network. | Conforme: interpretación contextual AI. |
| P44 | Separar ancho nominal, ancho físico del Mesh y ancho funcional. | Añadir distinción ancho nominal, físico y funcional. |
| P45 | Interpretar Half Width como Corner Radius en Quays y como semiancho en Flood Walls y Canals. | Precisar Half Width: Corner Radius Quays; semiancho Flood Walls y Canals según decisión ratificada, sin generalizar W/HW/PW/C. |
| P46 | Conservar Pavement Width sin utilizarlo en cálculos de estas tres familias, salvo nueva evidencia. | Precisar PW conservado sin cálculo en las tres familias salvo evidencia nueva. |
| P47 | Mantener independientes Min Height, Water Block Offset y profundidad física del Mesh. | Añadir independencia Min Height, Water Block Offset y profundidad mesh. |
| P48 | Utilizar la igualdad entre Min Height y Water Block Offset como configuración sugerida de Canals, no como restricción obligatoria. | Añadir igualdad sugerida, no obligatoria, en Canals. |
| P49 | Utilizar Medium Canal como referencia de las transiciones nativas verificadas. | Añadir Medium Canal como referencia de transiciones observadas, no certificación nueva. |
| P50 | Adoptar Bridge Shader para Quays y Canals, y Basic Shader para Flood Walls, como perfiles de producción de referencia. | Conforme: perfiles shader de referencia, no exclusividad universal. |
| P51 | Incorporar Lanes de tipo Ferry en el modelo funcional de Canals. | Añadir Ferry Lanes en Canals. |
| P52 | Representar terreno, depresión y bloqueo de agua sin implementar simulación hidráulica. | Añadir representación de terreno, depresión y bloqueo agua; no simulación hidráulica. |

## P53–P64 — CONTRATO_MODELO_DOMINIO.md
Propuestas: bloque 04243. Respuesta literal (04278):

P53. Si P54. En este caso, lo que se puede desarrollar es ventanas diferentes (opestañas) con calculos diferentes para roads network, quays, flood walls, canals y fences; cada uno su logica diferente y no tratar de hacer complejo el calculo con "if". P55. Si P56. Si P57. Si P58. Si P59. Si P60. Si P61. Si P62. Si P63. Si P64. Si

| ID | Enunciado original | Disposición documental |
|---|---|---|
| P53 | Conservar SPEC-001 como base y ampliarla mediante revisión trazable, sin sustituirla. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P54 | Restringir las fórmulas W/HW/PW/C de US-015 al dominio vial correspondiente. | Conservar restricción W/HW/PW/C original además de corrección expresa: cinco editores con cálculos/lógica propios, evitar condicionales dispersos. |
| P55 | Mantener las cuatro divisiones existentes e incorporar Quays, Flood Walls y Canals como familias de Auxiliary Networks. | Conservar cuatro divisiones; Quays/Flood Walls/Canals en Auxiliary Networks; Fences según P54. |
| P56 | Definir los contratos comunes de familia y AI antes de implementar geometría y biblioteca no vial. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P57 | Conservar las 104 propuestas históricas, consolidándolas en requisitos sin duplicidades. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P58 | Mantener WF-04 como autoridad de identidad y nomenclatura, incorporando asistencia de nombres sin sustituir su gramática. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P59 | Mantener los 32 tickets como base y permitir subdivisiones justificadas tras consolidar los contratos. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P60 | Asignar un propietario explícito a las capacidades transversales de interfaz, edición y preferencias. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P61 | Aprobar la delimitación de AIN-03 indicada en §9. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P62 | Mantener la producción manual en CS1, sin convertir AIN en generador de CRP, modelador 3D o editor de texturas. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P63 | Conservar las 97 historias y los 24 AT originales como base trazable, ampliando o refinando los necesarios sin renumerarlos arbitrariamente. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P64 | No reabrir AIN-01 ni AIN-02 salvo que se identifique una incompatibilidad concreta que lo justifique. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |

## P65–P84 — CONTRATO_UI_UX.md
Propuestas: bloque 04683. Respuesta literal (04715):

P65. Si P66. Si P67. Si P68. Si P69. Si P70. Si P71. Si P72. Si P73. Si P74. Si P75. Si P76. Si P77. Si P78. Si P79. Si P80. Si P81. Si P82. Si P83. Si P84. Si Sobre la definición de cada termino que aparece en asset editor, lo puedo enviar ya que cuando se pasa el puntero aparece que significa, de manera general, no dice en tipo de network se aplica. Para actualizar o verificar los terminos. Me dices si es útil.

| ID | Enunciado original | Disposición documental |
|---|---|---|
| P65 | Una ventana principal con navegación por familia y editores especializados. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P66 | Paneles redimensionables y ocultables, con contexto permanente del candidato. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P67 | Compartir servicios y controles mediante composición, manteniendo cálculos independientes. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P68 | Diccionario centralizado utilizado por inspector, diagnósticos, ayudas y fichas. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P69 | Diferenciar estado del valor, aplicabilidad y evidencia. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P70 | Capas gráficas configurables según familia y contexto. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P71 | Zoom, desplazamiento, encuadre y exageración vertical sin alterar los datos. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P72 | Mantener independientes reflexión física e inversión funcional. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P73 | Diferenciar Undo/Redo del historial de revisiones persistidas. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P74 | Free Width y Fixed Width con ajustes explícitamente autorizados. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P75 | Comparación de elevaciones preservando las reglas de proyección existentes. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P76 | Diagnósticos navegables con gravedad y alcance de bloqueo. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P77 | Biblioteca con definiciones, presets, instancias y procedencia diferenciados. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P78 | Catálogo común con filtros específicos de familia. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P79 | Recuperación de borradores sin sobrescribir revisiones confirmadas. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P80 | Preferencias diferenciadas por ámbito. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P81 | Panel de preparación manual para Asset Editor con copia de parámetros. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P82 | Mantener los contratos existentes de thumbnails y tooltips hasta WF-UX-05. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P83 | Introducir las capacidades transversalmente según sus dependencias, sin esperar hasta AIN-32. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P84 | Mantener protegido el alcance de AIN-03 conforme a §13. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |

## P85–P99 — DICCIONARIO_NATIVO.md
Propuestas: bloque 04997. Respuesta literal (05003):

Ratifico P85–P99

| ID | Enunciado original | Disposición documental |
|---|---|---|
| P85 | Conservar literalmente las descripciones nativas en inglés. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P86 | Separar descripción nativa, traducción, interpretación y comportamiento observado. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P87 | Identificar cada propiedad por entidad y nombre. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P88 | Diferenciar ausencia de tooltip, comportamiento desconocido y ausencia de efecto observado. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P89 | Conservar valores de donantes para propiedades insuficientemente verificadas. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P90 | Mantener enumeraciones nativas con agrupaciones visuales propias de AIN. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P91 | Separar Native Network Tags de Catalog Tags. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P92 | No convertir hipótesis no verificadas en validaciones bloqueantes. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P93 | Utilizar un diccionario común con interpretaciones específicas por AI, familia y elevación. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P94 | Conservar las fuentes originales y su historial de correcciones. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P95 | Incorporar un registro independiente de Native Flags con sus descripciones y evidencia. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P96 | Conservar las opciones nativas duplicadas o ambiguas hasta verificar su identidad interna. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P97 | Diferenciar disponibilidad de una propiedad, aplicabilidad y comportamiento efectivo. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P98 | Mantener Double Length y Double Decker como conceptos independientes. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P99 | Introducir progresivamente el diccionario según las necesidades de cada etapa, sin ampliar innecesariamente AIN-03. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |

## P100–P121 — CONTRATO_VISUAL.md
Propuestas: bloque 05157. Respuesta literal (05166):

P100. si P101. si P102. Que Z sea vertical y Y longitudinal. P103-P111. Si P112. Mejorar paleta semántica, se puede usar los colores que se usan sobre las calzadas. P113-P121. SI Sobre los iconos mostrados en el programa se pueden usar los disponibles como google icons, también se pueden crear desde 0.

| ID | Enunciado original | Disposición documental |
|---|---|---|
| P100 | Diferenciar representación técnica, funcional, de producción y de presentación. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P101 | Compartir componentes gráficos sin compartir obligatoriamente los motores geométricos. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P102 | Utilizar X transversal, Y vertical y Z longitudinal como convención interna. | Propuesta original sustituida por respuesta 05166 y P122: X transversal, Y longitudinal, Z vertical. |
| P103 | Identificar explícitamente los orígenes y referencias de coordenadas. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P104 | Disponer de vistas especializadas según cada familia. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P105 | Diferenciar geometría física, funcional, mesh y envolventes de comportamiento. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P106 | Incorporar las 16 capas gráficas propuestas según su aplicabilidad. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P107 | Organizar las cotas en cuatro niveles de detalle. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P108 | Permitir configurar la precisión visual sin alterar la precisión interna. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P109 | Mantener sincronizada la selección entre vistas, tabla e inspector. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P110 | Incorporar zoom, pan, encuadre, cuadrícula e indicador de escala. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P111 | Permitir exageración vertical identificada explícitamente. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P112 | Utilizar una paleta semántica adaptable a los temas de interfaz. | Respuesta 05166 añade mejorar paleta con colores de calzadas; P123–132 desarrollan; no HEX aprobados. |
| P113 | Utilizar símbolos vectoriales reconocibles en lugar de cajas genéricas. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P114 | No depender exclusivamente del color para comunicar estados. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P115 | Representar las diferencias entre elevaciones mediante estados visuales. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P116 | Mantener los formatos de thumbnail y tooltip previamente establecidos. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P117 | Utilizar composiciones independientes para vistas técnicas, thumbnails y tooltips. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P118 | Diseñar plantillas visuales específicas para las cinco familias. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P119 | Vincular los recursos visuales a la revisión de origen del candidato. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P120 | Adoptar los criterios CV-01–CV-14 como base de aceptación visual. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P121 | Mantener protegido el alcance de AIN-03 según §11. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |

## P122–P132 — CONTRATO_VISUAL.md
Propuestas: bloque 05223. Respuesta literal (05231):

ratifico P122–P132

| ID | Enunciado original | Disposición documental |
|---|---|---|
| P122 | Adoptar definitivamente X transversal, Y longitudinal y Z vertical. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P123 | Separar las paletas de materiales, funciones, representación técnica e interfaz. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P124 | Utilizar colores representativos de materiales reales y superficies Vanilla como referencia. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P125 | Permitir variaciones cromáticas según los perfiles regionales. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P126 | Utilizar Material Symbols como biblioteca preferente de iconos generales. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P127 | Permitir bibliotecas externas complementarias cuando aporten símbolos adecuados. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P128 | Crear símbolos propios para elementos especializados de AIN. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P129 | Diferenciar iconos de interfaz, símbolos técnicos, siluetas físicas y símbolos de presentación. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P130 | Utilizar SVG como formato preferente y distribuir los recursos localmente. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P131 | Registrar procedencia, licencia y versión de los recursos gráficos. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P132 | Evaluar la paleta definitiva y la legibilidad mediante prototipos gráficos reales. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |

## P133–P165 — CONTRATO_PRODUCCION_CS1.md
Propuestas: bloque 05478. Respuesta literal (05490):

P133-P165. SI, pero tener en cuenta que la textura _c y _i no existe en network

| ID | Enunciado original | Disposición documental |
|---|---|---|
| P133 | Separar diseño, definición técnica, producción de recursos, configuración, verificación y publicación. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P134 | Mantener la producción manual en Blender y Asset Editor. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P135 | Diferenciar Network Candidate, Candidate Revision, Network Variant y Production Record. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P136 | Mantener independientes Network Family, Network AI y Shader. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P137 | Proporcionar tablas de coordenadas y geometría de referencia para producción. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P138 | No convertir AIN en un modelador automático de meshes tridimensionales. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P139 | Permitir múltiples Segment Definitions por variante. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P140 | Permitir múltiples Node Definitions por variante. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P141 | Conservar las condiciones nativas de segmentos y nodos. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P142 | Diferenciar reflexión física, inversión funcional, reflexión de mesh y orientación nativa. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P143 | Incorporar Shader Profiles versionados. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P144 | Registrar mapas de textura y sus canales según el shader aplicable. | Corrección 05490: no exigir _c/_i para meshes Networks; no extrapolar a otros recursos. |
| P145 | No incorporar un editor de UV Maps o texturas. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P146 | Mantener las marcas longitudinales integradas en _d, sin dependencia de IMT. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P147 | Incorporar Vertex Paint Profiles específicos por shader. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P148 | Registrar Main Mesh, LOD Mesh y sus texturas como recursos relacionados. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P149 | Registrar indicadores de complejidad sin imponer presupuestos universales no verificados. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P150 | Diferenciar estructuras físicas de las propiedades nativas Pillar y Middle Pillar. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P151 | Mantener Double Decker como configuración estructural independiente. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P152 | Diferenciar Prop Resource, Prop Placement, Prop Condition y Prop Preset. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P153 | Reutilizar el diccionario Native Flags para las condiciones de producción. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P154 | Identificar los recursos independientemente de sus nombres de archivo. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P155 | Permitir recursos compartidos con referencias a versiones concretas. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P156 | Diferenciar biblioteca reutilizable y paquete de producción. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P157 | Incorporar comprobaciones de integridad y disponibilidad de archivos. | Corrección 05490: ausencia _c/_i no es diagnóstico para meshes Networks. |
| P158 | Incorporar un panel de preparación manual para Asset Editor. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P159 | Diferenciar preparación del diseño, disponibilidad de recursos y verificación. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P160 | Vincular las verificaciones a revisiones concretas. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P161 | Detectar verificaciones potencialmente desactualizadas tras modificaciones. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P162 | Adoptar CP-01–CP-18 como base de aceptación de producción. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P163 | Mantener la independencia de los cinco editores especializados durante la producción. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P164 | Diferir las reglas técnicas de shaders, canales y Vertex Paint que carezcan de evidencia suficiente. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P165 | Mantener protegido el alcance de AIN-03. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |

## P166–P195 — PLAN_IMPLEMENTACION.md
Propuestas: bloque 05758. Respuesta literal (05775):

P166-P195. Si

| ID | Enunciado original | Disposición documental |
|---|---|---|
| P166 | Conservar los 32 tickets originales como unidades de trazabilidad. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P167 | Mantener AIN-01 y AIN-02 cerrados salvo incompatibilidad demostrada. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P168 | Completar y aceptar AIN-03 antes de iniciar nuevas capacidades de implementación. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P169 | Organizar la implementación en seis bloques de responsabilidad. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P170 | Incorporar los seis tickets transversales AIN-S01–S06. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P171 | Implementar los servicios compartidos progresivamente, evitando abstracciones prematuras. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P172 | Subdividir AIN-07 en biblioteca y cuatro editores auxiliares. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P173 | Subdividir AIN-08 en lanes, overlays, props e inspector. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P174 | Subdividir AIN-12 en apoyos, monorail y configuraciones estructurales especiales. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P175 | Subdividir AIN-19 en siete unidades de producción. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P176 | Subdividir AIN-21 en fichas técnicas y preparación Asset Editor. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P177 | Subdividir AIN-22 en vistas viales, auxiliares y exportación gráfica. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P178 | Subdividir AIN-25 por familia y recursos de objetos. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P179 | Subdividir AIN-26 en revisiones, obsolescencia y regeneración. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P180 | Subdividir AIN-30 en preparación, verificación y autorización de entrega. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P181 | Adoptar provisionalmente las 64 unidades ejecutables propuestas. | 64 unidades provisionales, no aprobación de cada arista. |
| P182 | Definir dependencias por capacidad necesaria, no únicamente por ticket padre. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P183 | Separar el contrato temprano de familias de la curaduría de AIN-18. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P184 | Mantener el catálogo común para los cinco editores. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P185 | Utilizar Quays como primer editor auxiliar de referencia, sujeto a evidencia. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P186 | Adoptar las nueve etapas de entrega E0–E8 como planificación inicial. | Nueve etapas iniciales, no autorización de ejecución. |
| P187 | Mantener TDD por fronteras y pruebas de regresión existentes. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P188 | Adoptar el contrato de trazabilidad de tickets del apartado 17. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P189 | Preservar los identificadores de las historias US y criterios AT originales. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P190 | Incorporar los criterios CV y CP a la aceptación correspondiente. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P191 | Materializar los contratos ratificados en documentación persistente. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P192 | Recuperar la trazabilidad individual de las 104 propuestas históricas antes del cierre documental. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P193 | Verificar formalmente el grafo de dependencias antes de publicar los tickets revisados. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P194 | Adoptar los criterios RI-01–RI-15 para cerrar WF-UX-07. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |
| P195 | Exigir autorización expresa antes de iniciar cada nueva unidad de implementación. | Correspondencia temática con la síntesis del contrato; conservar el enunciado literal como complemento normativo. Verificación de cobertura detallada pendiente. |



---

## Reproducción documental: RATIFICACION_GRAFO_R1_R5.md

# WF-UX-08-RAT-01 — Ratificación del grafo

Fecha de conversación: 2026-12-19. Fuente: respuesta literal del usuario a las cinco propuestas del documento CAMBIOS_PENDIENTES_RATIFICACION.md y mensaje de resolución del grafo.

> **R1–R5: Sí. Continúa.**

R1: S03→04/05 y S04→06 pasan a integración obligatoria, no bloqueo de inicio. S04→04/05 se conserva.
R2: 13/15→18 pasan a integración obligatoria; catalogar no equivale a validar.
R3: dos hitos internos de AIN-23; infraestructura común y thumbnail vial. Se conservan los seis bloqueos existentes hasta definir y ratificar un hito independiente verificable.
R4: contratos comunes de coordenadas y producción; ninguna arista nueva.
R5: aceptación AIN-32 exige evidencia de las siete unidades del gate y de las cinco integraciones diferidas. No se modifica autorización de ninguna unidad.

159 bloqueos de inicio, cinco relaciones de integración, 64 ejecutables, nueve agregadores. Se conservan las 47 aristas transitivas revisadas. Ratificación del grafo no certifica equivalencia semántica de requisitos ni aceptación del producto.


---

## Reproducción documental: RATIFICACION_RC_R6.md

# Ratificación del bloque B

WF-UX-08-RAT-03: «Apruebo las 26 resoluciones restantes y R6. Continúa con el bloque C». Ratifica las disposiciones comunicadas, no detalles adicionales no presentados ni ejecución. R6: AIN-26A propietario principal RC-095; S05 soporte UI; 25E integración Props/Decals; 23 y auxiliares proveedores. Sin aristas nuevas.


---

## Reproducción documental: RATIFICACION_R7_R7_1.md

# R4 — R7 y R7.1 ratificadas; historial del contrato mínimo

> Estado operativo único: `INICIO_SIGUIENTE_CHAT.md` (R4.4b). Los checkpoints anteriores consignan el estado en su fecha; no sustituyen R7/R7.1 ni reabren decisiones.

Fuente de aprobación: mensaje del propietario «Apruebo R7, continuemos» (20-12-2026), respuesta a la propuesta R7 del turno anterior. R1–R6 preservadas.

## Disposición aprobada
Delimitar contrato mínimo verificable de recuperación y estado de borradores; mantener bloqueo S06→26A hasta definición y ratificación del contrato; no exigir temas, atajos ni preferencias para iniciar 26A una vez satisfecho el contrato; mantener integración completa S06→32 y demás dependencias. No equivale a autorización de implementación.

## Contrato presentado para ratificación específica (histórico; aprobado por R7.1)
Fuentes: AIN-S06 (RC-026, RC-027; P79), AIN-26A (US-097, RC-102, CV-13; P73/P79/P135/P155), AIN-32. No se define API ni almacenamiento.

| Caso | Entrada y acción | Resultado observable requerido |
|---|---|---|
| R7-C1 | Revisión confirmada A; editar sin confirmar | Borrador distinguible de A; indicador de cambios pendientes; A intacta |
| R7-C2 | Cierre inesperado con borrador disponible; reabrir | Se ofrece recuperación; no se sustituye silenciosamente A |
| R7-C3 | Recuperar borrador asociado a candidato existente | Se conserva identidad del candidato y referencia a revisión base; no se presenta borrador como revisión confirmada |
| R7-C4 | Confirmar o cancelar edición | Estado pendiente coherente con resultado; historial confirmado preservado; confirmación sujeta a contrato de revisiones de 26A, no se exige implementarlo en S06 |
| R7-C5 | No existe borrador recuperable | No se inventa borrador ni se altera revisión confirmada |

Proveedor S06: estado y recuperación; consumidor 26A: referencias versionadas, transacción e historial. S03 y 19A conservan sus bloqueos. S06 completo sigue siendo requisito de AIN-32. Evidencia futura: casos reproducibles con estado inicial/final y referencias de identidad; no ejecutados. El hito no constituye unidad ejecutable adicional. Tras ratificación específica, actualizar condición de arista sin perder integración final; hasta entonces grafo intacto.

## Reserva de continuidad histórica (superada por R4.3)
Base materializada R2, no R3ABCD. Los cuatro informes R3 están localizados como referencias de Biblioteca, no como bytes incorporados. No reconstruirlos ni sustituir checkpoint posterior. Este suplemento conserva aprobación nueva y propuesta de contrato; debe fusionarse sobre R3ABCD verificado. RI-06/07/11/13 y cierre integral siguen pendientes. No implementación.

## Ratificación definitiva del contrato
Fuente: mensaje del propietario «R7.1 Si lo apruebo.» en respuesta a R7-C1–C5. Los cinco casos quedan ratificados. La reserva anterior es histórica: base actual R3ABC verificada; R3-D no incorporado.


## R4.3 — estado histórico
R3ABCD recuperado y fusionado con R7/R7.1. Consultar `especificacion/ux/R4_REEVALUACION_RI.md` y `especificacion/ux/R4_4_INDICE_COMPLETO.md`. WF-UX-08 abierto, SPEC candidata. Las reservas anteriores sobre ausencia de R3-D son históricas. No iniciar implementación.


---

## Reproducción documental: RATIFICACION_R8.md

# R8 — ratificación del propietario y cierre RI-06 con reserva
Fuente: mensaje del propietario de esta conversación: «Apruebo R8.1–R8.4. Cierra RI-06 con las reservas indicadas, aplica PQA-01 y continúa con RI-07 sin iniciar implementación.»

- R8.1: conservar las 159 aristas del grafo ratificado.
- R8.2: conservar los 137 contratos candidatos como oportunidades de optimización futura.
- R8.3: exigir evidencia de suficiencia y autorización antes de flexibilizar cualquier bloqueo.
- R8.4: cerrar RI-06 con reserva expresa, sin declarar demostrada la eliminación de todas las dependencias innecesarias.

Base: RI06_DICTAMEN_INDIVIDUAL.md y RI06_SUFICIENCIA.md. No se demuestra necesidad de todos los bloqueos completos ni suficiencia de contratos mínimos. Se acepta riesgo residual de secuenciación restrictiva. R1–R7.1, cinco integraciones diferidas y gate R5 intactos. Cierre condicionado a PQA-01 salida PASS. No implementación.


---

## Reproducción documental: RATIFICACION_R9.md

# R9 — ratificación del propietario
Fuente literal: «Apruebo R9.1–R9.4. Cierra RI-07 con las reservas indicadas, aplica PQA-01 y continúa con RI-11 sin iniciar implementación.»

Se ratifican R9.1–R9.4 en RI07_DISPOSICION_INTEGRAL.md, sin ampliar alcance. RI-07 cerrado con reserva tras PASS de salida: 97 US y 24 AT trazables, 301 elementos revisados (172 E, 96 P, 33 D); 129 reservas conservadas. RI-11/13 abiertos. No equivalencia integral ni aceptación funcional; no implementación.


---

## Ocho sustituciones — registro vigente reproducido

# Decisiones sustituidas o precisadas

| Fuente anterior | Autoridad posterior | Disposición vigente |
|---|---|---|
| P12 y P102 WF-UX | P122, respuesta 05166 | X transversal, Y longitudinal, Z vertical; XZ sección, XY planta, YZ perfil. No migrar código ni offsets nativos. |
| P30 propuesta Quays terrestres | Respuesta 03599, P34–39 | Flood Walls y Canals separados de Quays. |
| US-015/031/032 generalizadas | P54, P35–46 | W/HW/PW/C y proyección vial solo Roads aplicables. |
| P38 asignación provisional AIN-18 | P183 y tracker RAT-01 | Contratos de familia tempranos, curaduría separada; AIN-03 intacto. |
| Inventario genérico de texturas | Corrección 05490 a P144/P157 | No exigir ni advertir ausencia de _c/_i en meshes Networks. |
| Ciclovía central solo recta | P101.13 histórica | Segmento recto o curvo sin serpenteo. |
| 164 bloqueos | RAT-01 R1–R5 | 159 bloqueos, cinco integraciones obligatorias, gate de siete unidades. |
| US-048 ejemplo histórico | P164 y cotejo US-048 | No universalizar Center Platform; dato contextual pendiente de contraste. |

Las fuentes originales permanecen intactas. Las precisiones de alcance no son pruebas del motor.


## Límites de esta entrega

No se certifica propagación exhaustiva de las ocho sustituciones ni cobertura operativa de los 135 detalles. La consolidación por reproducción y referencia no reemplaza ese contraste. No se declara cierre de RI-11.
