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
