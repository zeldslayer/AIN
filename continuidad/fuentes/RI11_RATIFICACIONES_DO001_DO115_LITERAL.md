# RI-11 — Ratificaciones DO001–DO115: evidencia literal recuperada

Fuente: transcripción pegada por el propietario en el mensaje actual. Extracción manual de enunciados y recomendaciones, con formato normalizado. No es exportación autenticada; no contiene IDs técnicos ni fechas individuales de mensajes. Referencias P contrastadas con RI11_MATRIZ_DO_P.md. No certifica cobertura operativa.

## Bloque DO-01 — DO001–DO010

### DO001 — Continuidad de SPEC-001 (P53)

¿Mantener SPEC-001 v1.0 como antecedente inmutable y consolidar v1.1 mediante modificaciones trazables, incorporando las ratificaciones posteriores sin perder requisitos originales vigentes?

**Recomiendo: Sí.** Evita pérdidas de información y sustituciones implícitas.

### DO002 — Contratos previos de familia (P56)

¿Considerar los contratos comunes de familia y AI como prerrequisitos para desarrollar la geometría y biblioteca de Networks no viales, respetando las dependencias ratificadas?

**Recomiendo: Sí.** No implica crear nuevas aristas en el grafo.

### DO003 — Propuestas históricas (P57)

¿Permitir que varias de las 104 propuestas UX estén cubiertas por un mismo requisito consolidado, siempre que cada propuesta conserve su identificador, trazabilidad y disposición individual?

**Recomiendo: Sí.** Evita duplicar requisitos sin perder cobertura.

### DO004 — Identidad y nomenclatura (P58)

¿Establecer que el asistente de nomenclatura utilice la gramática de WF-04, sin introducir reglas propias que contradigan el contrato de identidad?

**Recomiendo: Sí.** WF-04 debe seguir siendo la autoridad.

### DO005 — Subdivisión de tickets (P59)

¿Considerar las subdivisiones ratificadas como unidades operativas del tracker, conservando la relación con los 32 tickets originales, sin autorizar nuevas subdivisiones automáticamente?

**Recomiendo: Sí.**

### DO006 — Propiedad de capacidades transversales (P60)

¿Considerar insuficiente la cobertura de una capacidad transversal cuando únicamente aparece mencionada en varios tickets, pero ninguno tiene asignada explícitamente la responsabilidad principal?

**Recomiendo: Sí.** Debe distinguirse el propietario principal de los proveedores y consumidores de la capacidad, conforme a las asignaciones existentes.

### DO007 — Protección de AIN-03 (P61)

¿Mantener fuera de AIN-03 las ampliaciones posteriores de WF-UX, aunque compartan componentes o conceptos con su alcance original?

**Recomiendo: Sí.** La relación conceptual no justifica ampliar un ticket protegido.

### DO008 — Producción manual (P62)

¿Considerar fuera de alcance cualquier interpretación de los requisitos de producción que convierta AIN en un generador automático de CRP, modelador 3D o editor de texturas, conservando las herramientas de asistencia documental y visual ya aprobadas?

**Recomiendo: Sí.**

### DO009 — Identidad de historias y criterios (P63)

¿Conservar los identificadores de las 97 historias de usuario y los 24 AT originales, incluso cuando su contenido se refine, complemente o quede parcialmente sustituido por decisiones posteriores?

**Recomiendo: Sí.** Las sustituciones deben quedar registradas, no eliminar el antecedente.

### DO010 — Protección de tickets cerrados (P64)

¿Mantener AIN-01 y AIN-02 cerrados, exigiendo una incompatibilidad concreta, evidencia y autorización expresa para su reapertura?

**Recomiendo: Sí.**

**Respuesta literal del usuario:**

> Apruebo DO001–DO010

**Confirmación del asistente (formato normalizado):**

> DO001–DO010: ratificadas sin modificaciones.

## Bloque DO-02 — DO011–DO020

### DO011 — Visualización y navegación (P71)

¿Considerar que el zoom, desplazamiento, encuadre y exageración vertical son operaciones exclusivamente visuales, que no deben modificar las dimensiones ni coordenadas almacenadas?

**Recomiendo: Sí.**

### DO012 — Reflexión e inversión (P72)

¿Exigir que la reflexión física de una sección y la inversión funcional de sus elementos sean operaciones independientes, sin que una active implícitamente la otra?

**Recomiendo: Sí.**

### DO013 — Historial de edición (P73)

¿Mantener diferenciados Undo/Redo y el historial de revisiones persistidas, sin que deshacer una edición modifique automáticamente una revisión confirmada?

**Recomiendo: Sí.**

### DO014 — Modos de ancho (P74)

¿Considerar que Free Width y Fixed Width deben respetar las dimensiones introducidas, permitiendo únicamente los ajustes expresamente autorizados por el usuario?

**Recomiendo: Sí.** Evita modificaciones geométricas silenciosas.

### DO015 — Comparación de elevaciones (P75)

¿Mantener las reglas de proyección entre Ground, Elevated, Bridge, Slope y Tunnel durante la comparación visual, sin convertir dicha comparación en una operación de edición?

**Recomiendo: Sí.**

### DO016 — Diagnósticos navegables (P76)

¿Considerar completa la cobertura de diagnósticos cuando estos permiten identificar el elemento afectado, la gravedad del problema y el alcance concreto del bloqueo?

**Recomiendo: Sí.**

### DO017 — Organización de la biblioteca (P77)

¿Mantener diferenciadas las definiciones, presets, instancias y su procedencia, evitando que se traten como entidades equivalentes?

**Recomiendo: Sí.**

### DO018 — Catálogo común (P78)

¿Mantener un catálogo común para las familias de Networks, con filtros específicos según sus propiedades, sin imponer los parámetros de Roads a las demás familias?

**Recomiendo: Sí.**

### DO019 — Recuperación de borradores (P79)

¿Exigir que la recuperación de borradores preserve las revisiones confirmadas, respetando las condiciones R7-C1–C5 previamente ratificadas?

**Recomiendo: Sí.**

### DO020 — Ámbito de preferencias (P80)

¿Mantener las preferencias diferenciadas por su ámbito de aplicación, evitando que una preferencia específica se propague automáticamente a otros ámbitos?

**Recomiendo: Sí.**

**Respuesta literal del usuario:**

> Apruebo DO011–DO020

**Confirmación del asistente (formato normalizado):**

> DO011–DO020: ratificadas sin modificaciones.

## Bloque DO-03 — DO021–DO030

### DO021 — Ventana principal (P65)

¿Mantener una única ventana principal con navegación por familias de Networks y acceso a editores especializados?

**Recomiendo: Sí.** Permite compartir la infraestructura de navegación sin uniformizar los editores.

### DO022 — Distribución de paneles (P66)

¿Permitir redimensionar y ocultar los paneles, manteniendo permanentemente visible el contexto del candidato activo?

**Recomiendo: Sí.**

### DO023 — Composición de componentes (P67)

¿Compartir servicios y controles mediante composición, manteniendo independientes los cálculos específicos de cada familia?

**Recomiendo: Sí.** Evita trasladar reglas geométricas incompatibles entre familias.

### DO024 — Diccionario centralizado (P68)

¿Utilizar un único diccionario como fuente común para el inspector, diagnósticos, ayudas y fichas informativas?

**Recomiendo: Sí.** Evita definiciones contradictorias de una misma propiedad.

### DO025 — Estado, aplicabilidad y evidencia (P69)

¿Mantener independientes estas tres dimensiones de cada propiedad, evitando confundir un valor desconocido con uno no aplicable o insuficientemente verificado?

**Recomiendo: Sí.**

### DO026 — Capas gráficas (P70)

¿Permitir configurar las capas gráficas según la familia y el contexto, sin alterar los datos del modelo?

**Recomiendo: Sí.**

### DO027 — Preparación para Asset Editor (P81)

¿Mantener un panel de preparación manual para Asset Editor que permita consultar y copiar parámetros, sin automatizar la creación de assets?

**Recomiendo: Sí.** Respeta el alcance de Vanilla Edition.

### DO028 — Thumbnails y tooltips (P82)

¿Preservar los contratos existentes de thumbnails y tooltips hasta su revisión específica en WF-UX-05, sin introducir cambios implícitos desde otros componentes?

**Recomiendo: Sí.**

### DO029 — Integración progresiva (P83)

¿Incorporar las capacidades transversales conforme a sus dependencias ratificadas, sin aplazar innecesariamente su incorporación hasta AIN-32?

**Recomiendo: Sí.** AIN-32 debe conservar su función de integración y validación final.

### DO030 — Protección de AIN-03 (P84)

¿Mantener protegido el alcance de AIN-03 conforme al apartado 13 de SPEC-001, aplicando la misma protección ratificada en DO007?

**Recomiendo: Sí.** Ambas decisiones deben ser trazables, aunque compartan una misma resolución operativa.

**Respuesta literal del usuario:**

> Apruebo DO021–DO030

**Confirmación del asistente (formato normalizado):**

> DO021–DO030: ratificadas sin modificaciones.

## Bloque DO-04 — DO031–DO045

### DO031 — Descripciones originales (P85)

¿Conservar literalmente las descripciones nativas en inglés, sin sustituirlas por traducciones o interpretaciones de AIN?

**Recomiendo: Sí.**

### DO032 — Separación de información (P86)

¿Mantener diferenciadas la descripción nativa, traducción, interpretación técnica y comportamiento observado?

**Recomiendo: Sí.** Una interpretación no debe presentarse como comportamiento confirmado.

### DO033 — Identificación de propiedades (P87)

¿Identificar cada propiedad mediante la entidad a la que pertenece y su nombre nativo, evitando confundir propiedades homónimas?

**Recomiendo: Sí.**

### DO034 — Estados de conocimiento (P88)

¿Diferenciar explícitamente la ausencia de tooltip, el comportamiento desconocido y la ausencia de efecto observado?

**Recomiendo: Sí.** Ninguno de estos estados implica necesariamente que la propiedad carezca de función.

### DO035 — Valores de donantes (P89)

¿Conservar los valores originales de los assets donantes cuando el comportamiento de una propiedad no esté suficientemente verificado?

**Recomiendo: Sí.** Evita introducir valores arbitrarios.

### DO036 — Enumeraciones nativas (P90)

¿Permitir agrupaciones visuales propias de AIN sin modificar las enumeraciones nativas ni el significado de sus valores?

**Recomiendo: Sí.**

### DO037 — Clasificación de etiquetas (P91)

¿Mantener independientes Native Network Tags y Catalog Tags, diferenciando las etiquetas nativas del juego de las utilizadas para organizar el catálogo de AIN?

**Recomiendo: Sí.**

### DO038 — Hipótesis y validaciones (P92)

¿Impedir que una hipótesis sobre el comportamiento nativo se convierta en una validación bloqueante mientras no exista evidencia suficiente?

**Recomiendo: Sí.**

### DO039 — Diccionario contextual (P93)

¿Utilizar un diccionario común, permitiendo interpretaciones específicas según AI, familia y elevación?

**Recomiendo: Sí.**

### DO040 — Trazabilidad de fuentes (P94)

¿Conservar las fuentes originales del diccionario y su historial de correcciones, evitando sobrescribir la evidencia histórica?

**Recomiendo: Sí.**

### DO041 — Native Flags (P95)

¿Mantener un registro independiente de Native Flags, incluyendo sus descripciones y evidencia disponible?

**Recomiendo: Sí.**

### DO042 — Opciones ambiguas (P96)

¿Conservar las opciones nativas aparentemente duplicadas o ambiguas hasta verificar su identidad interna, sin fusionarlas por similitud de nombre?

**Recomiendo: Sí.**

### DO043 — Disponibilidad y aplicabilidad (P97)

¿Diferenciar la disponibilidad de una propiedad en el editor, su aplicabilidad al contexto y su comportamiento efectivo?

**Recomiendo: Sí.** Una propiedad disponible no necesariamente produce efectos en todas las familias o elevaciones.

### DO044 — Double Length y Double Decker (P98)

¿Mantener ambos conceptos independientes, sin asumir equivalencia ni dependencia funcional entre ellos?

**Recomiendo: Sí.**

### DO045 — Incorporación progresiva (P99)

¿Incorporar el diccionario progresivamente según las necesidades de cada etapa, sin ampliar el alcance protegido de AIN-03?

**Recomiendo: Sí.**

**Respuesta literal del usuario:**

> DO031–DO045

**Confirmación del asistente (formato normalizado):**

> DO031–DO045: ratificadas sin modificaciones, interpretando tu respuesta como aprobación del bloque completo.

## Bloque DO-05 — DO046–DO060

### DO046 — Tipos de representación (P100)

¿Mantener diferenciadas las representaciones técnica, funcional, de producción y de presentación, aunque compartan los datos del candidato?

**Recomiendo: Sí.**

### DO047 — Componentes gráficos (P101)

¿Compartir componentes gráficos entre familias sin imponer un motor geométrico común cuando sus características sean diferentes?

**Recomiendo: Sí.**

### DO048 — Referencias de coordenadas (P103)

¿Identificar explícitamente los orígenes y referencias de coordenadas, diferenciando las convenciones internas de AIN de las nativas de CS1?

**Recomiendo: Sí.**

### DO049 — Vistas especializadas (P104)

¿Mantener vistas especializadas según las necesidades de cada familia de Networks?

**Recomiendo: Sí.**

### DO050 — Tipos de geometría (P105)

¿Representar de manera diferenciada la geometría física, funcional, mesh y las envolventes de comportamiento?

**Recomiendo: Sí.** Evita confundir la representación física con el comportamiento funcional.

### DO051 — Capas gráficas (P106)

¿Incorporar las 16 capas gráficas previamente aprobadas según su aplicabilidad a cada familia, sin exigir que todas estén disponibles en todos los contextos?

**Recomiendo: Sí.**

### DO052 — Niveles de acotación (P107)

¿Mantener los cuatro niveles de detalle de acotación previamente ratificados?

**Recomiendo: Sí.**

### DO053 — Precisión dimensional (P108)

¿Permitir configurar la precisión de los valores mostrados sin modificar la precisión de los datos almacenados ni de los cálculos internos?

**Recomiendo: Sí.**

### DO054 — Selección sincronizada (P109)

¿Mantener sincronizada la selección del elemento activo entre las vistas gráficas, la tabla y el inspector?

**Recomiendo: Sí.**

### DO055 — Navegación gráfica (P110)

¿Conservar las funciones de zoom, pan, encuadre, cuadrícula e indicador de escala como parte del contrato visual?

**Recomiendo: Sí.**

### DO056 — Exageración vertical (P111)

¿Permitir la exageración vertical únicamente como transformación visual, identificándola explícitamente cuando esté activa?

**Recomiendo: Sí.**

### DO057 — Símbolos vectoriales (P113)

¿Utilizar símbolos vectoriales reconocibles para representar los elementos físicos y funcionales, en lugar de cajas genéricas?

**Recomiendo: Sí.**

### DO058 — Comunicación de estados (P114)

¿Evitar que el color sea el único mecanismo para comunicar estados, advertencias y diferencias funcionales?

**Recomiendo: Sí.**

### DO059 — Diferencias entre elevaciones (P115)

¿Representar mediante estados visuales las diferencias entre elevaciones, respetando la aplicabilidad de cada elemento?

**Recomiendo: Sí.**

### DO060 — Thumbnails y tooltips (P116)

¿Preservar los formatos previamente establecidos para thumbnails y tooltips, sin introducir modificaciones implícitas desde las vistas técnicas?

**Recomiendo: Sí.**

**Respuesta literal del usuario:**

> DO046–DO060

**Confirmación del asistente (formato normalizado):**

> DO046–DO060: ratificadas sin modificaciones.

## Bloque DO-06 — DO061–DO070

### DO061 — Paleta semántica (P112)

¿Mantener la adaptación a temas claro y oscuro, incorporando colores representativos de calzadas y preservando la identificación de estados sin depender exclusivamente del color?

**Recomiendo: Sí.**

Nota editorial posterior: precisión complementaria fuera de la población residual; aprobación preservada.

### DO062 — Plantillas por familia (P118)

¿Exigir que Roads, Quays, Flood Walls, Canals y Fences tengan plantillas visuales acordes con sus características, sin imponer representaciones viales a las familias auxiliares?

**Recomiendo: Sí.**

### DO063 — Separación de paletas (P123)

¿Mantener cuatro categorías cromáticas diferenciadas?

- Materiales.
- Funciones.
- Representación técnica.
- Interfaz.

**Recomiendo: Sí.** Cambiar el tema de interfaz no debe alterar el significado de los materiales o funciones.

### DO064 — Referencias cromáticas (P124)

¿Utilizar materiales reales y superficies Vanilla como referencias cromáticas, sin exigir una reproducción fotométrica exacta ni establecer todavía valores HEX definitivos?

**Recomiendo: Sí.**

### DO065 — Variaciones regionales (P125)

¿Permitir variaciones cromáticas asociadas a perfiles regionales, preservando la geometría y las propiedades funcionales del candidato?

**Recomiendo: Sí.**

### DO066 — Material Symbols (P126)

¿Mantener Material Symbols como biblioteca preferente para los iconos generales de interfaz, sin exigir su utilización exclusiva?

**Recomiendo: Sí.**

### DO067 — Bibliotecas complementarias (P127)

¿Permitir otras bibliotecas gráficas cuando aporten símbolos adecuados, respetando las condiciones de licencia y procedencia de P131?

**Recomiendo: Sí.**

### DO068 — Símbolos propios (P128)

¿Crear símbolos específicos de AIN cuando las bibliotecas existentes no representen adecuadamente elementos especializados?

**Recomiendo: Sí.**

### DO069 — Categorías gráficas (P129)

¿Mantener diferenciadas las cuatro categorías de recursos gráficos: iconos de interfaz, símbolos técnicos, siluetas físicas y símbolos de presentación?

**Recomiendo: Sí.**

### DO070 — Formato y distribución (P130)

¿Mantener SVG como formato preferente de recursos vectoriales y distribuir localmente dichos recursos, sin sustituir los formatos PNG nativos exigidos para thumbnails y tooltips?

**Recomiendo: Sí.**

**Respuesta literal del usuario:**

> Apruebo DO061–DO070

**Confirmación del asistente (formato normalizado):**

> DO061–DO070: ratificadas sin modificaciones.

## Bloque DO-07 — DO071–DO080

### DO071 — Entidades de producción (P135)

¿Mantener Network Candidate, Candidate Revision, Network Variant y Production Record como entidades conceptualmente diferenciadas, conservando sus relaciones y trazabilidad?

**Recomiendo: Sí.**

### DO072 — Familia, AI y Shader (P136)

¿Mantener estas tres propiedades independientes, sin deducir automáticamente una de ellas a partir de las otras?

**Recomiendo: Sí.**

### DO073 — Referencias para producción (P137)

¿Proporcionar tablas de coordenadas y geometría de referencia conforme a P122, diferenciando las coordenadas internas de los parámetros nativos de CS1?

**Recomiendo: Sí.**

### DO074 — Segment Definitions (P139)

¿Permitir múltiples definiciones de segmentos dentro de una misma Network Variant?

**Recomiendo: Sí.**

### DO075 — Node Definitions (P140)

¿Permitir múltiples definiciones de nodos dentro de una misma Network Variant?

**Recomiendo: Sí.**

### DO076 — Condiciones nativas (P141)

¿Conservar las condiciones nativas asociadas a las definiciones de segmentos y nodos, sin sustituirlas por reglas propias de AIN?

**Recomiendo: Sí.**

### DO077 — Orientación y reflexión (P142)

¿Mantener diferenciadas las cuatro operaciones descritas anteriormente, sin que ejecutar una implique automáticamente ejecutar las demás?

**Recomiendo: Sí.**

Contexto literal previo de P142:

- Reflexión física.
- Inversión funcional.
- Reflexión del mesh.
- Orientación nativa.

### DO078 — Shader Profiles (P143)

¿Mantener perfiles de shaders versionados, diferenciando sus propiedades verificadas de aquellas pendientes de evidencia?

**Recomiendo: Sí.**

### DO079 — Main Mesh y LOD Mesh (P148)

¿Registrar Main Mesh, LOD Mesh y sus texturas como recursos relacionados, preservando sus identidades individuales?

**Recomiendo: Sí.**

### DO080 — Complejidad de recursos (P149)

¿Mostrar indicadores de complejidad sin establecer límites universales bloqueantes que carezcan de evidencia suficiente?

**Recomiendo: Sí.**

**Respuesta literal del usuario:**

> Apruebo DO071–DO080

**Confirmación del asistente (formato normalizado):**

> DO071–DO080: ratificadas sin modificaciones.

## Bloque DO-08 — DO081–DO092

### DO081 — Pilares (P150)

¿Diferenciar las estructuras físicas de soporte de las referencias nativas Pillar y Middle Pillar, sin asumir equivalencia automática entre ellas?

**Recomiendo: Sí.**

### DO082 — Double Decker (P151)

¿Mantener Double Decker como configuración independiente, respetando las limitaciones de Vanilla Edition?

**Recomiendo: Sí.**

### DO083 — Entidades de Props (P152)

¿Preservar las cuatro entidades relacionadas con Props definidas en el contrato de producción, evitando confundir recursos, definiciones y colocaciones?

**Recomiendo: Sí.**

### DO084 — Native Flags (P153)

¿Reutilizar el diccionario centralizado de Native Flags en producción, sin mantener definiciones paralelas potencialmente contradictorias?

**Recomiendo: Sí.**

### DO085 — Identidad de recursos (P154)

¿Mantener identificadores de recursos independientes de sus nombres de archivo, de modo que un cambio de nombre no implique necesariamente un cambio de identidad?

**Recomiendo: Sí.**

### DO086 — Versionado de recursos (P155)

¿Vincular los recursos compartidos a versiones concretas, evitando que su actualización modifique silenciosamente revisiones previamente confirmadas?

**Recomiendo: Sí.**

### DO087 — Biblioteca y paquete de producción (P156)

¿Mantener diferenciada la biblioteca reutilizable de recursos del conjunto de recursos seleccionado para una producción concreta?

**Recomiendo: Sí.**

### DO088 — Comprobación de recursos (P157)

¿Comprobar la integridad y disponibilidad de los recursos conforme a su aplicabilidad, respetando la exclusión ratificada de `_c` y `_i` para meshes de Networks?

**Recomiendo: Sí.**

Nota editorial posterior: precisión complementaria fuera de la población residual; aprobación preservada.

### DO089 — Estados de producción (P159)

¿Mantener diferenciados los estados de preparación documental, disponibilidad de recursos y verificación efectiva en Asset Editor?

**Recomiendo: Sí.** Completar la preparación no equivale a verificar el funcionamiento.

### DO090 — Trazabilidad de verificaciones (P160)

¿Vincular cada verificación de producción a la revisión concreta sobre la que fue realizada?

**Recomiendo: Sí.**

### DO091 — Vigencia de verificaciones (P161)

¿Identificar como potencialmente desactualizadas las verificaciones afectadas por modificaciones posteriores, conservando su evidencia histórica?

**Recomiendo: Sí.**

### DO092 — Editores especializados (P163)

¿Preservar la independencia funcional de los cinco editores especializados, permitiendo compartir componentes y servicios comunes sin imponer reglas incompatibles entre familias?

**Recomiendo: Sí.**

**Respuesta literal del usuario:**

> Apruebo DO081–DO092

**Confirmación del asistente (formato normalizado):**

> DO081–DO092: ratificadas sin modificaciones.

## Bloque DO-09 — DO093–DO105

### DO093 — Gate de implementación (P168)

¿Exigir la finalización y aceptación de AIN-03 antes de iniciar nuevas capacidades de implementación?

**Recomiendo: Sí.**

### DO094 — Bloques de responsabilidad (P169)

¿Conservar los seis bloques de responsabilidad como estructura organizativa de la implementación?

**Recomiendo: Sí.**

### DO095 — Servicios transversales (P170)

¿Preservar los seis tickets transversales AIN-S01–S06, respetando sus responsabilidades y dependencias ratificadas?

**Recomiendo: Sí.**

### DO096 — Abstracciones progresivas (P171)

¿Implementar los servicios compartidos progresivamente, evitando abstracciones prematuras?

**Recomiendo: Sí.**

### Subdivisiones de tickets

Para las siguientes nueve preguntas recomiendo conservar las subdivisiones ratificadas, sin crear unidades adicionales ni modificar el grafo.

| Dictamen | Decisión | Subdivisión que se ratifica |
|---|---|---|
| DO097 | P172 | AIN-07: biblioteca y cuatro editores auxiliares. |
| DO098 | P173 | AIN-08: lanes, overlays, props e inspector. |
| DO099 | P174 | AIN-12: apoyos, monorail y configuraciones estructurales especiales. |
| DO100 | P175 | AIN-19: siete unidades de producción. |
| DO101 | P176 | AIN-21: fichas técnicas y preparación Asset Editor. |
| DO102 | P177 | AIN-22: vistas viales, auxiliares y exportación gráfica. |
| DO103 | P178 | AIN-25: familias y recursos de objetos. |
| DO104 | P179 | AIN-26: revisiones, obsolescencia y regeneración. |
| DO105 | P180 | AIN-30: preparación, verificación y autorización de entrega. |

**Recomiendo: Sí a DO097–DO105.**

**Respuesta literal del usuario:**

> Apruebo DO093–DO105

**Confirmación del asistente (formato normalizado):**

> DO093–DO105: ratificadas sin modificaciones.

## Bloque DO-10 — DO106–DO115

### DO106 — Dependencias por capacidad (P182)

¿Definir las dependencias según la capacidad necesaria y no únicamente según el ticket padre, preservando las 159 aristas ratificadas y las condiciones de R8 para cualquier modificación futura?

**Recomiendo: Sí.**

### DO107 — Quays como referencia (P185)

¿Mantener Quays como primer editor auxiliar de referencia, condicionado a la evidencia disponible y sin extrapolar automáticamente sus características a las demás familias?

**Recomiendo: Sí.**

### DO108 — TDD y regresión (P187)

¿Mantener TDD por fronteras funcionales, preservando las pruebas de regresión existentes durante la futura implementación?

**Recomiendo: Sí.**

### DO109 — Trazabilidad de tickets (P188)

¿Exigir que los tickets revisados cumplan el contrato de trazabilidad establecido en el apartado 17 de SPEC-001?

**Recomiendo: Sí.**

### DO110 — Criterios de aceptación (P190)

¿Incorporar CV01–CV14 y CP01–CP18 en los ámbitos de aceptación correspondientes, preservando las reservas técnicas identificadas en RI-07?

**Recomiendo: Sí.**

### DO111 — Persistencia documental (P191)

¿Materializar los contratos ratificados en documentación persistente, versionada y trazable, evitando que las decisiones dependan exclusivamente del historial de conversaciones?

**Recomiendo: Sí.**

### DO112 — Propuestas históricas (P192)

¿Exigir la trazabilidad individual de las 104 propuestas UX antes del cierre documental, conservando las reservas ratificadas mediante R9?

**Recomiendo: Sí.**

### DO113 — Validación del grafo (P193)

¿Exigir una nueva validación formal del grafo ratificado antes de publicar el tracker revisado en RI-13, sin modificar automáticamente sus dependencias?

**Recomiendo: Sí.**

### DO114 — Criterios de cierre (P194)

¿Mantener RI-01–RI-15 como criterios de cierre, distinguiendo los satisfechos, cerrados con reservas y pendientes?

**Recomiendo: Sí.**

### DO115 — Autorización de implementación (P195)

¿Mantener la exigencia de autorización expresa antes de iniciar cada nueva unidad de implementación, sin considerar la aprobación de SPEC o del tracker como autorización automática?

**Recomiendo: Sí.**

**Respuesta literal del usuario:**

> Apruebo DO106–DO115

**Confirmación del asistente (formato normalizado):**

> DO106–DO115: ratificadas sin modificaciones.

## Correcciones y precisiones posteriores

No se observa revocación o modificación expresa por el usuario de los DO en la transcripción aportada. Citas del asistente como contexto, no nuevas aprobaciones:

> He identificado una discrepancia en la población utilizada durante las preguntas: P112 y P157 fueron ratificadas mediante DO061 y DO088, respectivamente, pero no pertenecían al grupo original de disposiciones con verificación detallada pendiente.

> Esto no invalida tus aprobaciones. Deben conservarse como precisiones complementarias, sin contabilizarlas como resolución de dos disposiciones residuales.

> La corrección expresa 05490 establece que los mapas `_c` y `_i` no deben exigirse ni generar diagnósticos de ausencia en meshes de Networks.

> Esta corrección no se extrapola a Props o Buildings. No necesita una nueva ratificación.

> Por tanto, DO012 no cubre íntegramente P142.

> P190 queda reclasificada como obligación documental, no como reserva técnica global.

> Una coincidencia numérica entre ellas no acredita identidad normativa. Esta distinción debe aplicarse antes de aceptar cualquier enlace como evidencia de cobertura.

## Control editorial

115 identificadores consecutivos; 115 referencias P únicas; 10 respuestas de bloque; 106 preguntas individuales y 9 filas de ratificación colectiva. 113 disposiciones residuales y 2 complementarias según matriz previa. Las 76 brechas y cuatro reservas técnicas permanecen abiertas; no se altera la precedencia normativa ni se autoriza implementación. No se ejecutó PQA-01 ni se modificó el checkpoint en esta extracción. Se han seleccionado las correcciones relevantes a las ratificaciones, no reproducido íntegramente los mensajes de auditoría posteriores.
