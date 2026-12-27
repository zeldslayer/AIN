# WF-UX-08 — Contraste semántico individual R3-A (unidades transversales)

**Estado:** suplemento de auditoría, no implementación ni ratificación nueva. Base comprobada: AIN_Traspaso_Consolidado_WF-UX-08.zip (366 entradas SHA-256, CRC correcto). R2 no pudo materializarse por fallo de conexión; este suplemento NO sustituye ni reconstruye R2. Integrar sobre R2 solo después de verificar que no existen cambios incompatibles. Se conservan R1–R6, 159 bloqueos y 5 integraciones.

## 1. Contraste de criterios primarios

Fuentes: tickets `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-Sxx.md`, `especificacion/ux/COTEJO_P23_P195.md`, `REQUISITOS_COMPLEMENTARIOS_RC104.md`, `COTEJO_CV_CP_RI_047.md`, `BLOQUE_B_RC034.md` y RAT-03. E = criterio documental suficiente para la obligación concreta (no aceptación ejecutada); P = brecha semántica en el caso actual; D = evidencia nativa imprescindible. La última columna precisa casos observables candidatos, no requisitos nuevos ratificados. C/P/D históricos de RC se conservan.

| Propietario / ID | Fuente normativa | Dictamen y brecha real | Criterio de contraste propuesto |
|---|---|---|---|
| S01 — capacidad propia (sin ID nuevo) | P54–56,65,67,136,183 | P: caso de selección de familia no demuestra independencia de equipos de cálculo, división/familia/AI/shader. | Cambiar familia entre las cinco manteniendo AS; comprobar campos aplicables y lógica por familia; cambiar shader sin reclasificar familia ni AI; no aplicar W/PW/C vial a auxiliares; composición de servicios comunes. |
| S02 RC-001 | P68,85,87 | P: equivalencia de dos propiedades no demuestra identidad por entidad+nombre ni uso por todos los consumidores. | Consultar misma entrada en inspector, ayuda, diagnóstico y ficha; dos nombres iguales de entidades diferentes no se fusionan. |
| S02 RC-025 | P68,85–86 | P: enlace a definición no demuestra separación literal/traducción/interpretación. | Abrir ayuda de propiedad con tooltip inglés y traducción; distinguir ambos de observación; indicar falta de tooltip sin inventarlo. |
| S02 RC-038 | P85–97 | P: distinguir unidad y procedencia no exige conservar raw, flags ni opciones ambiguas. | Comparar propiedad nativa y derivada; mostrar raw y origen intactos; conservar WaitingPath duplicado como entradas no resueltas hasta evidencia; no fusionar tags de catálogo con nativos. |
| S02 RC-062 | P69,93,97 | D: caso presupone dependencia de Map Theme que debe acreditarse. | Comparar superficie acreditada y una sin evidencia; mostrar dependencia solo en la primera, sin atribuir efecto ni equivalencia a la segunda. |
| S02 RC-096 | P25,68,87; RAT-03 | P: conversión acreditada sin caso de falta de factor ni conservación raw; resolución aprobada dentro de alcance comunicado. | Visualizar valor nativo/métrico con unidad, factor y fuente donde exista; mantener raw y desconocido si falta conversión. |
| S02 CP-12 | P149,164,92,190 | E: comparación desconocido/cero y ausencia de límite inventado cubre obligación; no valida parámetros reales. | Registrar vacío/desconocido, cero explícito y no aplicable como estados distintos sin sustitución automática. |
| S03 RC-010 | P72,73,142; RAT-02 | P: duplicar/reflejar seleccionados no comprueba edición múltiple y original intacto en la duplicación. | Duplicar, reflejar y editar por lote como acciones separadas; comprobar selección exclusiva, originales conservados al duplicar, dirección funcional no invertida por reflejo. |
| S03 RC-011 | P73 | P: deshacer/rehacer valor no distingue historial persistido de edición. | Editar, deshacer, rehacer y confirmar; historial confirmado permanece independiente; undo no reescribe revisión publicada. |
| S03 RC-045 | P73,74,76; RAT-03 | P: rechazo de reordenamiento incompatible cubre negativo pero no entrega de ajuste explícito. | Comparar reordenamiento válido e incompatible; prevalidar y presentar consecuencias; cancelar sin mutar; confirmar solo ajuste autorizado. |
| S03 RC-090 | P72,142 | P: preservar dirección tras reflexión física no prueba operación inversa ni diferencia de orientación nativa/mesh. | Reflejar geometría y después invertir función separadamente; no inferir mesh u orientación nativa a partir de ambas. |
| S04 RC-014 | P76,114 | P: localizar entidad y motivo omite gravedad, revisión y alcance de bloqueo. | Navegar advertencia y error desde regla y entidad; identificar nivel/revisión/salida afectada; no bloquear salida independiente. |
| S04 RC-041 | P69,92,97 | P: etiquetas no bastan si se confunde dependencia con verificación. | Mostrar Vanilla, DLC, Mod y no verificado según evidencia por revisión; no deducir obligación por presencia. |
| S04 RC-046 | P74,76; RAT-03 | P: previsualización genérica omite consecuencias desconocidas y cancelación. | Mostrar diff de efectos conocidos y diagnósticos y áreas sin evidencia; cancelar sin mutación; confirmar por S03. |
| S04 RC-058 | P69,97 | E: distinción nativo/mod acreditada cubre obligación, independiente de uso obligatorio. | Consultar dos recursos con fuentes y estado verificado; tercero desconocido no clasificado como vanilla ni mod necesario. |
| S04 RC-066 | P69,92,97 | D: no existe lista universal demostrada de exclusiones superficiales. | Caso acreditado emite incompatibilidad por regla y contexto; combinación no verificada queda hipótesis, no error vinculante. |
| S04 RC-076 | P69,76,92 | D: coincidencia geométrica no demuestra incompatibilidad funcional. | Demostrar coincidencia de dos superficies, informar regla acreditada y no corregir automáticamente; sin evidencia, advertencia condicionada. |
| S04 RC-104 | P69,97,159; RAT-03 | P: distinguir indicadores sin registrar procedencia y condición de obligatoriedad. | Mostrar dependencia detectada, obligatoria acreditada y desconocida por revisión; bloquear exclusivamente salida con obligación incumplida. |
| S04 CV-10 | P114,190 | E: caso sin color prueba posibilidad de identificar estado; no certifica toda accesibilidad. | Desactivar color y distinguir advertencia/error por texto o símbolo en la navegación diagnóstica. |
| S05 RC-004 | P65–67 | P: redimensionamiento no verifica ocultar/restaurar ni contexto permanente. | Ocultar, restaurar y redimensionar panel; contexto de candidato y familia permanece visible; modelo no cambia. |
| S05 RC-005 | P70,106 | P: alternar una capa no demuestra aplicabilidad a cada familia. | Alternar capas aplicables en Roads y auxiliar; mostrar no aplicabilidad sin generar contenido; ninguna capa modifica datos. |
| S05 RC-008 | P71,110 | P: zoom+ajuste no cubre desplazamiento, indicador de escala y cuadrícula del contrato visual. | Zoom, pan, encuadre de selección, cuadrícula y escala: geometría y selección lógica intactas. |
| S05 RC-009 | P71,111 | P: escala visual sin etiqueta de exageración deja ambigua medida. | Cambiar exageración vertical, identificar modo explícitamente; volver a proporcional; cotas internas constantes. |
| S05 RC-024 | P66,114; RAT-03 | P: DPI usable no equivale a accesibilidad completa; sin umbrales numéricos aprobados. | Cambiar DPI, inspeccionar controles/textos y señales no cromáticas; registrar condiciones reales de prueba, sin inventar matriz obligatoria. |
| S05 CV-06 | P109,190 | E: selección sucesiva por identidad en vista, tabla e inspector corresponde al criterio. | Selección bidireccional y misma identidad; no deducir ID por posición de píxel. |
| S05 CV-08 | P108,164,190 | E: distinguir desconocido/cero en vistas e inspector cubre criterio. | Mostrar cero explícito, desconocido y no aplicable sin convertirlos a cero gráfico. |
| S06 RC-019 | P80; RAT-02 | E: menú y atajo para misma acción autorizada, sin bindings nuevos. | Ejecutar acción permitida por ambas vías; no saltar permisos/validación. |
| S06 RC-020 | P80,112; RAT-02 | P: legibilidad sin verificar advertencias no cromáticas ni contenido. | Cambiar claro/oscuro; mismo candidato y valores; advertencias distinguibles sin depender de color; paleta exacta pendiente. |
| S06 RC-021 | P80 | P: recuperar una preferencia no comprueba aislamiento respecto al candidato. | Cambiar preferencia, cerrar y reabrir; restaurar ámbito y comprobar revisión intacta. |
| S06 RC-026 | P73,79; RAT-03 | P: editar y confirmar omite cancelar y diferencia borrador/revisión. | Editar, confirmar y cancelar en casos independientes; indicador refleja estado sin promover revisión por sí mismo. |
| S06 RC-027 | P79 | E: ofrece recuperación sin sobrescritura silenciosa; no fija periodicidad ni mecanismo. | Simular borrador tras cierre inesperado y recuperar/rechazar; revisión confirmada permanece intacta hasta confirmación expresa. |
| S06 RC-093 | P80 | E: cambiar ámbito sin afectar otro corresponde a obligación. | Cambiar preferencia en ámbito A; B permanece intacto y ambos se restauran según ámbito. |

### Obligaciones transversales no asignadas a un RC único

- S01: P56 exige contrato temprano antes de geometría/biblioteca no vial; no equiparar catálogo AIN-18 con discriminador básico.
- S02: P99 exige diccionario progresivo: una interfaz de consulta por contexto puede estar lista sin acreditar toda propiedad nativa. P94 exige conservar fuentes e historial; P95–96 registro flags separado y duplicados sin resolver. Añadir comprobación documental por contexto sin extender AIN-03.
- S03: P74: ajustes de Free/Fixed Width requieren autorización explícita; rechazo no muta. No confundir transacción de edición con diagnóstico de dominio (S04).
- S05: P100–105 requieren representar tipos de vista separados; convención vigente P122 X transversal/Y longitudinal/Z vertical; S05 comparte controles y 22A/B representa geometría especializada, no compartir motor por obligación. P106: 16 capas según aplicabilidad; verificar contra contrato visual antes de aceptación. R6: S05 solo presentación RC-095, dueño 26A.
- S06: P79–80 no prescribe período de autoguardado ni un mecanismo de almacenamiento; mantener independiente de la autorización de revisión.

## 2. Interfaces RI-06

Cada fila indica **entrega mínima observable** y prueba de uso consumidor. B = bloqueo de inicio ratificado; I = integración obligatoria, no bloqueo de inicio. En B se distingue necesidad de contrato mínimo (sí, propuesta razonada) de necesidad de cierre completo (no demostrada salvo gate final AIN-32). No modificar el grafo. Los campos descritos son semánticos, no diseños API aprobados ni estructuras implementadas.

| Proveedor → consumidor | Tipo | Entrega / prueba contractual individual | Alcance de bloqueo |
|---|---|---|---|
| S01 → 04 | B | Discriminador Road Ground y aplicabilidad W/PW/C; candidato auxiliar rechazado para cálculo vial, no para guardado. | Contrato familia, no catálogo ni cinco editores terminados. |
| S04 → 04 | B | Diagnóstico de cabida por regla, gravedad y alcance; W15 zonable ordinario error, desconocido no imputado. | Diagnóstico mínimo de regla vial, no todas reglas nativas. |
| S01 → 05 | B | Road no zonable/rampa con contexto de nivel; adaptar ancho sin arrastrar cálculo auxiliar. | Discriminador y aplicabilidad. |
| S04 → 05 | B | Incompatibilidad de ancho vehicular y propuesta de ajuste separadas; rechazo no muta. | Diagnóstico de ancho; no navegación completa restante. |
| S01 → 06 | B | Familia y contexto de superficie/nivel; bordillo vial no se extrapola a Fence. | Aplicabilidad, no catálogo. |
| S04 → 09 | B | Diagnóstico por nivel y elemento huérfano; diff de proyección no oculta excepción. | Contratos de severidad y referencia, no reglas ajenas. |
| S02 → 16 | B | Definición de magnitud económica, unidad y fuente; estimación con antecedente o desconocida. | Subconjunto económico, no diccionario universal (P99). |
| S01 → 17 | B | AS común y discriminador familia; filtros usan familia sin cambiar código/identidad. | Identidad y contexto, no geometría. |
| S02 → 27 | B | Identidad de propiedad, raw, unidad y evidencia serializables; round trip conserva ambigüedad. | Contrato de datos, no traducciones completas. |
| S03 → 29 | B | Transacción atómica de modificación; conflicto en una fila rechaza lote sin mutar maestro. | Atomicidad y conflicto, no interfaz Undo/Redo completa. |
| S06 → 32 | B | Restauración de preferencias/borrador y aislamiento de revisión; reabrir flujo completo. | Gate final: aceptación efectiva de S06 aplicable. |
| 03 → S01 | B | Identidad y sección Ground existente más cotas; separar ese modelo de contextos auxiliares sin modificar 03. | Protección AIN-03: mantener hasta aceptación Windows. |
| S01 → S02 | B | Contexto familia/AI/elevación para resolver aplicabilidad; misma etiqueta con contextos distintos no se fusiona. | Discriminador, no geometría especializada. |
| 03 → S03 | B | Sección y revisión confirmada editables por acciones; revertir borrador sin alterar revisión. | Protección AIN-03: mantener hasta aceptación Windows. |
| S02 → S04 | B | Estado, aplicabilidad y evidencia separados; propiedad desconocida no genera error por valor inventado. | Metadatos contextuales, no todas entradas. |
| S01 → S05 | B | Contexto activo e identidad; conmutar familia carga controles aplicables sin sustituir AS. | Contrato de contexto. |
| S03 → S05 | B | Acciones permitidas y resultado de transacción; cancelar edición conserva modelo y selección lógica. | Comandos y resultado, no todo historial. |
| S04 → S05 | B | Diagnóstico con destino y gravedad; activar advertencia enfoca entidad, identificación sin color. | Contrato de presentación, no todas reglas. |
| S03 → S06 | B | Estado de borrador vs confirmado y transacción; recuperar no equivale a confirmar. | Estado de edición, no todas operaciones. |
| S05 → S06 | B | Preferencias de panel/tema/capa por ámbito; reapertura restaura sin persistir geometría de UI como dominio. | Contrato preferencias, no todas vistas. |
| S01 → 07A | B | Familia/función aplicable de barrera; instancia lateral/central no hereda ancho universal. | Contexto de anfitrión. |
| S02 → 07B | B | Quay: nombre raw Half Width/Corner Radius, evidencia y PW conservado no calculado; consultar parámetro sin fórmula vial. | Entradas Quay, no todo diccionario. |
| S05 → 07B | B | Panel/selección/capas configurables Quay; perfil/equipamiento editables independientemente. | Workspace común, no render vial. |
| S02 → 07C | B | Flood Wall: semiancho, Min Height, Water Block Offset separados de mesh; Land/Water Side. | Entradas Flood Wall, no inferir equivalencia. |
| S05 → 07C | B | Workspace presenta lados tierra/agua, controles aplicables y selección común; cambiar offset no cambia malla. | Controles compartidos, no cálculo vial. |
| S02 → 07D | B | Canal: PW raw, semiancho, Min Height y Water Block Offset independientes; distinguir Ferry Lane acreditada. | Entradas Canal y evidencia pertinente. |
| S05 → 07D | B | Capas y selección de perfil/terreno del canal; no simular hidráulica ni redes viales. | Workspace común, no render vial terminado. |
| S02 → 07E | B | Fence con propiedad nativa y estado desconocido/no aplicable; sin dimensión inferida. | Entradas Fence acreditadas. |
| S05 → 07E | B | Panel especializado con controles aplicables y datos faltantes explícitos; no muestra carriles Road. | Controles y contexto, no geometría vial. |
| S02 → 08A | B | LaneType/VehicleType, dirección, posición, ancho y speed raw con unidades; separar ancho físico/funcional. | Diccionario Lane; factores solo acreditados. |
| S03 → 08A | B | Cambio de lane autorizado y transaccional; edición que invalida ancho no muta. | Comando de edición, no todas operaciones batch. |
| S05 → 08B | B | Capas independientes y selección por ID; overlay Tram+Car no suma ancho. | Interfaz gráfica funcional, no thumbnail. |
| S02 → 08C | B | Flags por dominio, referencia de posición de props; propiedad homónima no confundida entre entidades. | Datos Lane Props, no lista universal. |
| S05 → 08D | B | Contexto/selección del inspector; sincronización tabla-vista-inspector sin identificar por píxel. | Selección y panel, no gráficos de publicación. |
| S02 → 08D | B | Consulta contextual propiedad/raw/unidad/evidencia; tooltip inexistente distinto de comportamiento desconocido. | Interfaz diccionario, cobertura incremental. |
| S02 → 12A | B | Definición Pillar/Middle Pillar, bounds/huella/colisión separados; sin umbral universal. | Entradas apoyos y evidencia. |
| S02 → 12C | B | Double Length nativo distinto de Double Decker opcional; no inventar bits/segunda red. | Identidad conceptual y evidencia pertinente. |
| S01 → 19A | B | Contexto familia/variante para recurso versionado; referencia no modifica AS. | Clasificación mínima. |
| S02 → 19A | B | Identidad y procedencia de propiedades; registro conserva raw y evidencia de recurso. | Metadatos mínimos versionables. |
| S02 → 19B | B | Identidad Segment, flags/orientaciones nativas y condiciones; distinguir disponibilidad y efecto. | Subdiccionario Segment. |
| S02 → 19C | B | Identidad Node, flags y condiciones; no reutilizar nombres Segment como equivalencia. | Subdiccionario Node. |
| S02 → 19D | B | Shader y propiedades de textura con fuente/aplicabilidad; no inferir Vertex Paint. | Identidad shader y evidencia, no reglas desconocidas. |
| S01 → 21A | B | Contexto familia/AI y AS; ficha de auxiliar omite reglas de Road sin borrar raw. | Discriminador y aplicabilidad. |
| S02 → 21A | B | Definiciones/unidades/raw/evidencia para campos de ficha; no traducir nombre nativo como original. | Consulta por contexto. |
| S04 → 21B | B | Diagnóstico de dato faltante y preparación manual por revisión; salida afectada queda condicionada. | Alcance diagnóstico específico, no validación automática. |
| S05 → 22A | B | Escala y selección comunes, capas y convención XZ/XY/YZ; zoom no altera geometría. | Controles técnicos viales, no generación nativa. |
| S05 → 22B | B | Misma convención y selección, capas de auxiliar según aplicabilidad; PW raw sin cota vial. | Contrato visual compartido; no dependencia 22A. |
| S03 → 26A | B | Transacción de confirmación y estado previo; revisión publicada no modificada por nueva edición. | Confirmación consistente, no todas operaciones editoriales. |
| S06 → 26A | B | Estado de recuperación y borrador separado de revisión; recuperar no promociona publicación. | Contrato de recuperación, no todas preferencias de UI; cuestionable bloqueo completo. |
| S04 → 26B | B | Diagnóstico referido a regla, revisión y recurso; obsolescencia invalida solo dependientes. | Identidad y alcance, no todas reglas. |
| S04 → 30A | B | Gravedad, ámbito, evidencia y salida afectada; borrador inválido guardable, estado no promovido. | Estado diagnóstico aplicable a producción. |
| S03 → 04 | I | Editar ancho zonable, confirmar y revertir sin mutación de revisión; integración R1 antes de 32. | No bloquea cálculo puro. |
| S03 → 05 | I | Ajuste de ancho propuesto/autorizado y revertido; resultados de cabida intactos; R1. | No bloquea cálculo puro. |
| S04 → 06 | I | Diagnóstico contextual de superficie/bordillo, distinguir evidencia y hipótesis; R1. | No bloquea tipología, sí aceptación global. |

## 3. Disposición y aplicación

- RI-07/11: incorporar las precisiones de la tabla como apéndice a cada ticket S01–S06, sin modificar criterios históricos ni elevar casos analíticos a decisiones ratificadas. Las resoluciones RAT-02/03 prevalecen sobre los estados P históricos; no volver a solicitar la misma aprobación. Mantener pendientes únicamente detalles adicionales no ratificados y evidencia nativa.
- RI-06: las interfaces mínimas anteriores son concretas y verificables documentalmente. No prueban que todos los consumidores requieran cierre íntegro de un proveedor. P99 respalda entrega incremental de S02. S06→26A es candidato claro a división de hito o integración: 26A requiere contrato de borrador/recuperación, no temas/atajos/despliegue de preferencias. Conservar arista ratificada hasta que se resuelva expresamente, junto a las restantes; no crear hito ni ticket automáticamente.
- RI-05: conservar cinco editores, capacidades independientes y servicios comunes por composición. Contrastar los criterios específicos de cada familia en siguiente tramo.
- RI-13: publicar este suplemento junto a R2, después de controlar compatibilidad. No alterar DEPENDENCIAS.json, tickets protegidos ni código. SPEC v1.1 sigue candidata.
- Siguiente tramo: propietarios viales AIN-04/05/06/08A–D/09/10/11/12A–C/13/14/15 y sus obligaciones US/AT/RC/P101; cotejar antes de pasar a inventario/producción. No repetir los 31 criterios primarios transversales ni interfaces enumeradas aquí salvo discrepancia posterior. Ningún caso ejecutado.

## 4. Pregunta material candidata (no cambio automático)

**R7 candidata — frontera S06→26A:** conservar la integración obligatoria de recuperación de borradores y revisiones, pero no exigir implementación completa de preferencias, temas claros/oscuros ni atajos para iniciar la infraestructura de revisiones de AIN-26A. Si se aprueba la separación, documentar el hito mínimo de estado de borrador/recuperación y cómo se acreditará antes de reclasificar el bloqueo. La aceptación global AIN-32 mantiene S06. No se propone eliminar la obligación funcional ni modificar el grafo en este suplemento.

[Probable] Juzgar por el consumidor, no por el título del proveedor: el cierre total S06 no está justificado por RC-018/095/102, US-097 y CV-13 de AIN-26A; estos requieren identidad, revisión, dependencias y trazabilidad, mientras temas/atajos son presentación. La recuperación completa debe integrarse antes de aceptación global. Verificar cualquier restricción adicional de R2 una vez accesible.
