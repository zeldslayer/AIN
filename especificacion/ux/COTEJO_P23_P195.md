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

