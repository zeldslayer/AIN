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
