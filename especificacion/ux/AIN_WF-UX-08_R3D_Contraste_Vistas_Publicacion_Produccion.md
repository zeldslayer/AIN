# WF-UX-08 — R3-D: contraste semántico de vistas, renderizado, publicación, revisión, intercambio y producción

## Alcance y método

Base R3ABC exacta: CRC correcto, 371/371 SHA-256. Se cotejan 21 unidades restantes no protegidas, más control externo de 3 protegidas; 73 criterios primarios (60 + 13) y tres capacidades sin ID primario en 25B/25C/25D. Se preservan 97 US, 24 AT, 104 RC, 14 CV, 18 CP y 36 P101. Fuentes: SPEC-001 v1.0 y v1.1 candidata, COTEJO_US_097, COTEJO_AT_024, COTEJO_CV_CP_RI_047, REQUISITOS_COMPLEMENTARIOS_RC104, BLOQUE_B_RC034, RATIFICACION_RC_R6, COTEJO_P23_P195, CONTRATO_VISUAL, CONTRATO_PRODUCCION_CS1, tickets propietarios, evidencia histórica de unidades protegidas. Los enunciados originales y las ratificaciones se conservan; estas filas son síntesis de auditoría y casos observables candidatos, no pruebas ejecutadas. E = suficiente documentalmente; P = precisión documental; D = evidencia técnica específica o prototipo requerido. No cambiar los estados históricos RC C/P/D ni confundir E con aceptación del producto. Las filas capacidad no crean IDs.

| Unidad | ID | Dictamen/fundamento | Comprobación observable propuesta |
|---|---|---|---|
| 01 | US-003 | E: P53/P154; v1.79 acepta identidad y retiro, no confundir AS con recurso. | Conservar AS al editar nombre, W, región o código; identidad de resource independiente; evidencia histórica test_identity_history_and_retirement. |
| 01 | US-084 | E: P64/P135; v1.79 reapertura SQLite, no segundo maestro Excel. | Conservar AS/revisión, datos y referencias al reabrir; nuevas entidades se integran posteriormente, no reabrir 01. |
| 01 | US-088 | E: P64/P79; v1.79 test_migration_explicit_backup_history_and_publication_reference. | Copia previa y migración explícita; publicación histórica preservada, sin Git/nube obligatorio. |
| 01 | US-089 | E: P64/P85–86; v1.79 test_data_states_original_and_adaptation_survive_reopen. | Distinguir cero/false/None conocido de null motivado; original/adaptación independientes; diccionario avanzado S02. |
| 01 | AT-14 | E: P73/P79/P167–168; v1.79 núcleo local aceptado, integración pendiente. | Transacción fallida no altera maestro, reinicio e historial intactos; integración 27/29/32 no acreditada por cierre 01. |
| 02 | US-016 | E: P64; v1.81 demo aceptada y v1.82 Windows 10/10 comunicado. | 3.75→3.7 m, 2×1.25→2×1.2=2.4 si truncar; conservar X/HW/PW/sumas exactas y no afirmar conformidad. |
| 02 | US-091 | E: P64/P25; v1.81 demo y v1.82 reapertura evidencia. | Fuente, edición, página/tabla, ámbito/fecha/unidad, original/exacto/AIN y motivo; submínimo no conformidad. |
| 02 | AT-01 | E: P108; v1.82 test_nominal_and_derived_at01 comunicado OK. | Caso numérico original; incremento visual no altera precisión; integración posterior 03/32 pendiente. |
| 03 | US-014 | E: P61/P73/P165; alcance histórico protegido, v1.100 Windows pendiente. | Editar franjas desde tabla/vista y sincronizar frontal/planta por modelo; 30/30 sin omisiones y REV-07/08/09 pendientes. |
| 03 | US-015 | P: P54 restringe W/HW/PW/C a Roads, sin modificación del ticket protegido. | W=2HW=C+2PW y bordes ±HW para Road pertinente; no usar en auxiliares; aclaración externa, no ampliar 03. |
| 03 | US-021 | E: P23–24/P142/P165; límites Road conservados, ampliación funcional fuera de 03. | PW simétrico de contenido diferente y X0 geométrico distinto de eje de tráfico; no inferir inversión funcional. |
| 03 | US-023 | E: P165; partición física y marcación histórica protegidas. | Comprobar franjas sin solape, desglose al cruzar zona, bordillo integrado y marcas sin ancho adicional; aceptación v1.100 pendiente. |
| 03 | US-072 | E: P61/P109/P165; inspector mínimo y edición ordenada; avanzada 08D/S05. | Seleccionar y editar en contexto, cotas y nivel visibles, vistas coherentes; validar inserción y advertencias de REV-07/08/09. |
| 22A | RC-006 | P: P103/P107/P108/P137: coordenadas requieren marco y cuatro niveles de detalle. | Seleccionar vértice/cota en XZ, XY, YZ; mostrar origen, unidad, marco y D1 general/D2 componentes/D3 funcional/D4 producción; dato exacto intacto. |
| 22A | RC-059 | P: P100/P105/P106: separar representación, no solo alternar apariencia. | Alternar físico, funcional, mesh, envolventes y máscaras según aplicabilidad; no crear geometría no definida. |
| 22A | RC-060 | E: P106/P144: máscara disponible separada de textura/geometría. | Activar máscara acreditada sin alterar ambas; ausencia o desconocido explícitos. |
| 22A | RC-073 | D: P106/P144/P164: Alpha carece de interpretación universal. | Comparar dos shaders/contextos, mostrar interpretación acreditada o desconocida sin deducir efecto. |
| 22A | RC-083 | D: P106/P144/P164: representación de Alpha condicionada por perfil. | Mostrar canal acreditado o ausencia de evidencia; no simular efectos no documentados. |
| 22A | RC-099 | E: P72/P105: simetría física vs funcional. | Dos secciones físicas simétricas con carriles asimétricos; estados distintos y geometría intacta. |
| 22A | RC-100 | E: P105/P106: X0 no equivale al límite sentidos. | Mostrar ambos ejes en sección asimétrica, consultar valores sin coincidir por defecto. |
| 22A | CV-01 | E: P107/P108/P190: precisión visual independiente. | Comparar cotas de modelo y vista al cambiar precisión; dato interno idéntico. |
| 22A | CV-02 | E: P110/P111/P190: proporcionalidad a escala normal. | Medir dos distancias conocidas y razón; exageración identificada y reversible. |
| 22A | CV-03 | E: P103/P122/P190: convención corregida prevalece. | Punto XZ/XY/YZ con referencia, origen y unidad; no reinterpretar offsets raw. |
| 22A | CV-04 | E: P105/P190: límites funcional/físico no coincidentes. | Consultar ambos límites de un caso conocido, sin confundir coordenadas. |
| 22A | CV-05 | E: P105/P190: geometría referencia no equivale a mesh. | Candidato sin mesh: no dibujar supuesto; identificar geometría de referencia. |
| 22A | CV-07 | E: P106/P164/P190: ausencia y no aplicabilidad no generan contenido. | Activar capa no aplicable/máscara desconocida: no geometría ficcional. |
| 22A | CV-09 | E: P111/P190: exageración solo presentación. | Cambiar factor, identificarlo, restaurar escala normal; modelo y cotas intactos. |
| 22A | CP-03 | E: P105/P142/P190: física y funcional separadas. | Comparar geometrías no coincidentes y preservar registros; no inferir reflexión mesh/orientación. |
| 22B | CV-14 | P: P54/P104/P163: especificidad de cinco familias requiere casos concretos. | Comparar Road, Quay (HW Corner Radius), Flood Wall y Canal (HW semiancho), Fence condicionado; sin W/PW/C vial fuera de Road, PW raw no calculado en tres familias, no simular agua. |
| 22C | US-083 | P: P122/P137: orientación histórica corregida; composiciones independientes. | PNG/SVG técnico frontal XZ, planta XY y perfil YZ pertinente; origen/revisión/escala, zoom/DPI no afectan semántica; snapshot 1×1 distinto de preview Workshop. |
| 23 | US-075 | E: P112/P116–119: 109×100 transparente y composición independiente. | Inspeccionar axonometría nativa sin deformación y semántica compartida con tooltip; no copiar vista técnica. |
| 23 | US-077 | P: P25/P58/P112: región y estilo independientes. | W físico, región/edición y N/S/W ratificada si aplica; preservar sentido, conteo, asimetría y distintivos; sin velocidad/nivel. |
| 23 | RC-033 | E: P116/P117/P119: derivar de revisión concreta. | Solicitar thumbnail de A tras editar B; identifica modelo/versiones de A, no resultado de revisión activa equivocada. |
| 23 | RC-094 | E: RAT-03/P116–118: plantilla/perfil distintos de modelo. | Cambiar perfil conservando fuente/revisión, geometría y tamaño nativo; plantilla por familia. |
| 23 | RC-097 | P: RAT-03/P123–132: paletas separadas, regionalidad, procedencia; HEX no aprobados. | Cambiar identidad gráfica sin cambiar función, geometría ni título; registrar recursos gráficos y licencia/versión. |
| 23 | CV-11 | D: P132/P190: reconocimiento exige prototipo real a resolución nativa. | Inspeccionar 109×100 a tamaño nativo; documentar elementos reconocibles y conflictos, sin umbral inventado. |
| 24 | US-076 | E: P53/P116–117: tooltip 492×147, composiciones distintas. | Frontal/planta corta alineadas; orden/anchos relativos, separadores y marcas sin doble ancho. |
| 24 | US-078 | E: P53: legibilidad de densidad no autoriza ocultar atributos. | 6+6 y pares difíciles; agrupar solo contiguos homogéneos con conteo/dirección, diagnosticar si no cabe. |
| 24 | AT-18 | P: P106/P116–119: caso integra 23/24/22C, perfiles independientes. | Misma revisión con zoom/selección/DPI distintos: 109×100/492×147, transparencia thumbnail, sin overlay/velocidad/nivel; snapshot 1×1 separado. |
| 24 | AT-19 | P: P72/P105/P106: simetría y límites físicos/funcionales deben distinguirse. | 2+3/3+2, césped/árbol, tram compartido/reservado y 6+6 reconocibles; conflicto visible, no cambiar medidas. |
| 24 | CV-12 | D: P132/P190: legibilidad requiere prototipo a resolución real. | Inspeccionar 492×147 a tamaño nativo; documentar fallos y atributos, sin fijar densidad máxima no ratificada. |
| 25A | US-079 | P: P39/P54/P163: contrato específico y fuente fiable; no extrapolar Road. | Quay axonometría y lateral/longitudinal, perfil pertinente; equipamiento acreditado, no PW o lanes ficticios. |
| 25B | capacidad | D: P34–37/P45/P50/P118: Flood Wall representación depende de fuente. | Pareja nativa con Land/Water Side y silueta funcional acreditada; no W vial, no inferir bloqueo agua por dibujo. |
| 25C | capacidad | D: P39–52/P118: Canal perfil propio sin agua inventada. | Pareja nativa de perfil y extensión longitudinal, referencia Medium Canal si pertinente; Ferry sin permiso inferido. |
| 25D | capacidad | D: P54–56/P118: apariencia Fence condicionada. | Pareja nativa desde referencia comprobable; si faltante mostrar pendiente, no fabricar dimensión/material. |
| 25E | US-080 | E: P53: imagen/malla/patrón/silueta fiable o entrada manual. | Señal/decal con referencia y versión, desconocido no inventado; pareja de asset publicable. |
| 25E | US-081 | E: P134/P138: preset Blender externo opcional y no modelado automático. | Encuadrar extremos proyectados, poste/brazo/cabezales completos; origen, escala y transform intactos. |
| 25E | AT-20 | P: P29–54/P116–119: caso transversal no certifica todos auxiliares. | Auxiliar, señal/decal y brazo largo: plantilla pertinente, fuente conocida o pendiente, no recorte/deformación/W vial inventado. |
| 26A | US-097 | P: P119/P135/P160–161: 26A registra dependencia/revisión; 26B evalúa obsolescencia y 26C regenera. | Cambiar recurso relacionado y comparar A/B; marcar relación potencial sin invalidar irrelevantes ni copiar certificación. |
| 26A | RC-018 | E: RAT-02/P119/P135: comparación aprobada; layout abierto. | Comparar visualmente dos revisiones, identificar cambios; ninguna se modifica. |
| 26A | RC-095 | P: RAT-03/R6: propietario único 26A, 25E integración, S05 soporte de presentación. | Mostrar thumbnail y tooltip simultáneos con revisión, plantilla y origen; abrir vista no regenera ni modifica; discrepancia visible. |
| 26A | RC-102 | E: P73/P79/P135: creación vs revisión. | Crear AS nuevo; editar existente conserva AS y crea revisión solo al confirmar; cancelación intacta. |
| 26A | CV-13 | E: P119/P190: revisión de origen rastreable. | Recurso de A al editar B conserva vínculo A; estado desactualizado si depende del cambio. |
| 26B | CP-15 | E: P160/P161/P190: obsolescencia potencial selectiva. | Modificar recurso vinculado; marcar verificación afectada y conservar independientes. |
| 26C | US-082 | P: P119/P161: regeneración individual/lote solo dependientes, override trazable. | Preview 109×100/492×147 con revisión de modelo/plantilla/fuente; regenerar obsoleto, conservar override excepcional y registro. |
| 26C | AT-21 | E: P119/P135/P160–161: cambio título vs geometría vs plantilla. | Invalidar salidas/criterios dependientes según contenido; publicada intacta y override rastreable. |
| 26C | RC-098 | E: P119/P161: regeneración selectiva y dependencia. | Modificar recurso, identificar solo salidas relacionadas; conservar otros archivos/versiones. |
| 27 | US-085 | P: P135/P154–156: esquema, catálogo y entidades/versiones separados. | JSON de revisión consistente, conservar raw/exactos, relaciones a versiones concretas y faltantes; no alterar maestro por incompatibilidad. |
| 27 | AT-15 | E: P135/P154–156: ida/vuelta y rechazo de esquema. | Verificar precisión, revisiones, referencias y desconocidos; esquema no soportado diagnosticado sin mutación. |
| 27 | RC-044 | E: RAT-03/P135/P156: biblioteca reusable distinta de paquete. | Exportar configuración con esquema/identidad/versión origen; recuperar sin sobrescribir maestro silenciosamente. |
| 27 | RC-057 | E: P135/P155: serialización versionada. | Recuperar valores y versión exacta; faltantes permanecen explícitos. |
| 28 | US-086 | E: P53: exportación derivada no autoridad. | XLSX/CSV por entidad y vistas aplanadas identificadas, revisión/origen y diagnóstico; no segundo maestro. |
| 29 | US-087 | E: P53/P73: plantilla autorizada, diff y atomicidad. | Previsualizar altas/cambios/conflictos por ID/revisión y campo autorizado; rechazo de lote fallido, derivados no autoridad. |
| 29 | AT-16 | E: P73/P187: lote válido vs obsoleto/prohibido. | Confirmar válido atómico; conflicto deja maestro íntegro, no modificación parcial. |
| 30A | US-090 | P: P76/P114/P159: diagnóstico bloquea solo salida afectada, hipótesis no error probado. | Borrador inválido guardable/export diagnóstico, mostrar gravedad/regla/alcance sin color exclusivo; no promover automáticamente. |
| 30A | US-093 | P: P159: seis estados históricos distintos de preparación/disponibilidad/verificación. | Conservar Propuesto, Diseño transversal definido, Parámetros editor definidos, Asset creado, Validado en juego y Publicado según SPEC §4.8; edición/importación/exportación no asciende; Asset creado requiere archivo real de revisión. |
| 30A | AT-22 | E: P69/P76/P92/P114/P159: errores, economía pendiente, no aplica. | Guardar/exportar diagnóstico; bloquear promoción pertinente, no aplica no error; geometría válida no acredita CS1. |
| 30B | US-094 | E: P160/P161: verificación real contextual. | Registrar revisión exacta, versión CS1, condiciones, DLC/mods, resultado, evidencia y límites; cálculo/donante/render no sustituyen prueba. |
| 30B | CP-14 | E: P160/P190: revisión verificada explícita. | Verificación A no atribuida a B; modificación relevante señala potencial obsolescencia. |
| 30C | US-092 | P: P159/P160: preparación, disponibilidad y verificación separadas. | Criterio, fuente, entorno, revisión, resultado y límites; DLC/mod/edificio acreditado o desconocido, diseño válido no validación juego. |
| 30C | US-095 | E: P53: publicación manual y referencia real. | Publicado requiere validación real exacta, referencia, fecha, versión y dependencias; no subir automáticamente. |
| 30C | AT-23 | E: P134/P158–161: gates reales por estado. | Rechazar promover Asset creado/Validado/Publicado sin evidencia pertinente; registrar manualmente cuando acreditada. |
| 30C | CP-16 | E: P28/P134/P146/P190: Vanilla Edition sin dependencia obligatoria IMT/mod. | Distinguir DLC específico y mod opcional, no anunciar función dependiente como nativa; sin CRP automático. |
| 31 | US-096 | P: P154–157: paquete distinto de biblioteca y salida por revisión. | Manifiesto ID/revisión, fecha, plantilla, salida/estado, advertencias, archivos relativos y versiones/hash; distinguir faltante, no CRP. |
| 31 | AT-17 | P: P148/P157–159: lote y formato real, diagnóstico por revisión. | Exportar dos revisiones con PNG/SVG técnico, XLSX/CSV/JSON pertinentes; manifiesto coherente, presentes/faltantes y diagnóstico, no CRP. |
| 32 | AT-24 | P: P54/P65–81/P163/P184: flujo histórico más cinco editores, gates y aceptación global. | Windows local catálogo→edición numérica frontal/planta, flechas/modos/inspector, diff PW/Excel, selección/lote, reapertura; rutas especializadas, verificar AT/CV/CP aplicables y 5 integraciones; no certificar assets. |

## Control protegido externo

AIN-01: v1.79-aceptacion.md registra 6/6 Windows y declaración manual 8/8; AT-14 local, integrado pendiente. AIN-02: v1.81-aceptacion-manual.md registra 6/6 manual y su condición histórica pendiente de suite Windows; v1.82-windows.md registra 10/10 Windows y ningún ResourceWarning observado (transcripción comunicada), satisface esa condición histórica según handoff/estado ratificado closed; no es nueva reejecución. AIN-03: v1.100-estado.md mantiene 30 pruebas Linux (21 OK/9 omitidas/0 fallos), Windows v1.99 reportado 28/28, v1.100 30/30 sin omisiones y comprobaciones manuales REV-07/08/09 aún pendientes. Ningún cambio de código, fixtures, evidencia, ticket o autorización de las tres unidades. P54 y P122 son precisiones externas sin ampliación del alcance de AIN-03.

## Complementos transversales de la frontera visual y de producción

- P100 distingue técnica/funcional/producción/presentación. P101 permite compartir componentes gráficos sin motor geométrico común obligatorio. P106 conserva 16 capas según aplicabilidad: Physical Geometry, Functional Geometry, Mesh Geometry, Dimensions, Coordinates, Direction, Props & Trees, Markings, Terrain, Water, Collision Envelope, Water Blocking, Structures, Reference, Diagnostics, Selection. Comprobar que su alternancia no altera el modelo ni inventa geometría; la disponibilidad de máscaras/interpretaciones es contextual. P107 conserva D1 general, D2 componentes, D3 funcional, D4 producción. La selección se sincroniza por identidad (S05), las vistas especializadas son 22A/B, no cinco catálogos.
- P122 prevalece sobre P102 original: X transversal, Y longitudinal, Z vertical. Sin migración de código ni cambio de raw nativos. Origen y signos concretos pendientes cuando no acreditados.
- P112–114/P123–132: cuatro paletas separadas (materiales/funciones/técnica/interfaz), referencias reales/Vanilla, variantes regionales, Material Symbols preferente, bibliotecas complementarias y símbolos propios, separar iconos UI/técnicos/siluetas/presentación, SVG local preferente y fuente/licencia/versión. HEX, símbolos definitivos y umbrales de legibilidad no ratificados: evaluación futura mediante prototipo, sin inventar resultados.
- P116–119: formatos PNG 109×100 y 492×147, composiciones independientes, cinco editores (y plantilla Props/Decals pertinente), recurso vinculado a revisión. 26A conserva RC-095 como propietario único por R6, 25E integración específica, S05 soporte y 23/auxiliares proveedores; no nuevas aristas. Preview no regenera.
- P159–163: seis estados históricos de SPEC §4.8 y seis etapas de producción P133 son conceptos diferentes. Preparación de diseño, disponibilidad de recursos y verificación son dimensiones independientes. Blender y Asset Editor manuales; ni CRP automático, ni publicación automática, ni simulación juego.
- Intercambio JSON/XLSX/CSV no convierte exportación en segundo maestro; revisión fuente y autoridad SQLite intactas. Exportación diagnóstica permitida; manifiesto no certifica juego. Condiciones dependientes de DLC/mod/edificio y raw no acreditados quedan explícitos.

## RI-06 — 32 aristas restantes

Cada fila indica contrato mínimo observable, no API aprobada ni prueba de cierre total del proveedor. Se conserva RAT-01/R1–R5, el grafo y cinco integraciones previamente contrastadas. B = bloqueo ratificado.

| Proveedor → consumidor | Tipo | Entrega mínima verificable / uso | Límite |
|---|---|---|---|
| 01 → 02 | B | Evidencia histórica: AS/revisión SQLite, transacción, estados y reapertura; fuente/medida se vincula a AS existente. | Protegida, cierre histórico 01 preservado; no reejecutar. |
| 02 → 03 | B | Evidencia histórica: original/exacto/AIN y unidades vinculables a sección; dominio no redondea derivados. | Protegida, cierre histórico 02 preservado; no reejecutar. |
| 22A → 23 | B | Modelo visual físico/funcional, atributos y símbolos; axonometría deriva de revisión sin copiar vista técnica. | Contrato visual compartido; no exigir toda vista técnica acabada. |
| 23 → 24 | B | Semántica común, referencias de plantilla/revisión y distintivos; tooltip 492×147 composición propia. | No derivar tooltip redimensionando thumbnail; necesidad de cierre completo no demostrada. |
| 26A → 27 | B | Identidades y referencias versionadas, revisión consistente y estado de faltantes; JSON no mezcla revisiones. | Contrato de versión/persistencia, no todas vistas previas. |
| 26A → 28 | B | Revisión estable, relaciones y procedencia; tablas derivadas por entidad con origen. | Contrato lectura coherente; no todas operaciones de comparación. |
| 28 → 29 | B | Plantilla/campos autorizados, IDs/revisiones y distinción derivado/maestro; validar diff. | No cualquier XLSX exportado es plantilla autorizada; contrato, no toda exportación. |
| 27 → 31 | B | JSON versionado con precisión, referencias y faltantes; paquete contiene formato real y manifiesto. | Contrato serialización, no importar automáticamente. |
| 29 → 31 | B | Resultado de importación atómica y revisión confirmada; exportar sin datos parciales o conflicto silenciado. | Contrato consistencia de revisión; no toda interfaz Excel. |
| 30C → 31 | B | Autorización por estado/revisión y evidencia pertinente; distinguir borrador de paquete publicable. | Borrador no requiere autorización publicable; conservar arista ratificada. |
| 22C → 31 | B | PNG/SVG técnico y snapshot con revisión y escala identificadas; manifiesto referencia formatos pertinentes. | Contrato archivo y metadatos, no toda vista exportada. |
| 26C → 31 | B | Recursos gráficos actualizados por revisión y override trazable; paquete no presenta obsoleto como vigente. | Contrato estado/recurso, sin regenerar todo por defecto. |
| 31 → 32 | B | Paquete reproducible y manifiesto, salida/estado, archivos y faltantes; flujo final verifica reapertura y exportación. | Gate final requiere aceptación aplicable. |
| 22A → 22C | B | Vista técnica vial XZ/XY/YZ, escala, capas y cotas del modelo; exportar sin zoom/selección. | Contrato de vista y modelo, no todas prestaciones. |
| 22B → 22C | B | Vista técnica auxiliar específica y estados de no aplicabilidad; exportar sin fórmula vial ficticia. | Contrato representación pertinente, no certificar todos donantes. |
| 23 → 25A | B | Formatos nativos y semántica general; plantilla Quay compone perfil propio desde referencia. | R3 conserva bloqueo gráfico; no copia axonometría Road. |
| 23 → 25B | B | Formatos nativos e identidad gráfica; plantilla Flood Wall usa silueta y orientación propias. | R3 conserva bloqueo gráfico; no W vial. |
| 23 → 25C | B | Formatos nativos y composición independiente; plantilla Canal usa perfil/extensión pertinentes. | R3 conserva bloqueo gráfico; no agua inventada. |
| 23 → 25D | B | Formatos nativos y referencia de composición; Fence solo apariencia acreditada. | R3 conserva bloqueo gráfico; no fabricar geometría. |
| 23 → 25E | B | Formatos nativos y metadatos de plantilla; Props/Decals encuadre completo sin alterar origen. | R3 conserva bloqueo gráfico; no modelo automático. |
| 26A → 26B | B | Dependencias y versiones exactas entre revisión, recurso, plantilla y evidencia; detectar cambios relevantes. | Contrato identificadores, no toda vista previa. |
| 26B → 26C | B | Conjunto de salidas potencialmente obsoletas por cambio; regenerar solo seleccionadas y preservar otras. | Contrato obsolescencia, no certificar efecto nativo. |
| 24 → 26C | B | Tooltip vial nativo, casos densos y metadatos de plantilla/revisión; regenerar sin pérdida semántica. | Contrato render y diagnóstico; no todas combinaciones verificadas. |
| 25A → 26C | B | Pareja Quay identificada por fuente, plantilla/revisión y estado; regeneración selectiva. | Contrato salida específica, evidencia de apariencia pendiente donde corresponda. |
| 25B → 26C | B | Pareja Flood Wall y metadatos de referencia/orientación; conservar fuente al regenerar. | Contrato salida específica, no física de agua certificada. |
| 25C → 26C | B | Pareja Canal y referencias de perfil/longitud; regeneración sin inventar agua. | Contrato salida específica. |
| 25D → 26C | B | Pareja Fence o estado desconocido, fuente y revisión; regenerar solo salida afectada. | No certificar apariencia sin referencia. |
| 25E → 26C | B | Pareja Props/Decals, encuadre y origen, plantilla/revisión; preservar override trazable. | Contrato salida específica, no modelado automático. |
| 26B → 30A | B | Diagnóstico de evidencia/recursos potencialmente obsoletos ligado a revisión; preparación por dimensión. | No bloquear por hipótesis; gate depende de requisito acreditado. |
| 30A → 30B | B | Estado de preparación, identidad/revisión y faltantes; registrar verificación real solo de revisión ensayada. | No confundir preparado con validado. |
| 30B → 30C | B | Registro verificación real con versión, entorno, condiciones, dependencias y límites; gate por revisión. | No promover por cálculo/render ni evidencia de A a B. |
| 26C → 30C | B | Estado de recursos visuales pertinentes, revisión, plantilla y override; autorizar solo salida compatible. | No hacer obligatoria toda salida para borrador ni certificar publicación automáticamente. |

## Resultado y disposiciones

- R3-D: 73 primarios (48 E, 21 P, 4 D), más tres capacidades sin IDs (25B/C/D). De los 73, 13 son revisiones externas protegidas (12 E/1 P), no cambios de sus tickets. Acumulado R3-A/B/C/D: 293/293 primarios (169 E, 95 P, 29 D) y 64/64 unidades ejecutables; nueve agregadores conservados. La cobertura de contraste es 100 %, no la aceptación del producto ni la certificación de las precisiones candidatas. Las capacidades sin ID primario se excluyen del recuento.
- RI-06: 159/159 bloqueos y cinco de cinco integraciones con contraste mínimo documentado. Necesidad de bloqueo completo no demostrada para numerosas aristas, incluidas las gráficas conservadas por R3; no se altera ratificación vigente. R7 S06→26A sigue candidata: separar recuperación/borrador de la obligación de terminar temas, atajos y preferencias antes de infraestructura de revisiones. Si se ratifica, definir hito mínimo verificable y reclasificación expresa; gate S06→32 permanece. No implementar ni editar grafo.
- RI-05: cinco editores con fronteras y casos documentales individualizados; evidencia nativa de auxiliares aún condicionada. RI-07: 97 US y 24 AT trazables y contrastados individualmente, faltan aceptación y revisión normativa residual de precisiones. RI-08/09: 14 CV y 18 CP con casos, no pruebas. RI-11: SPEC v1.1 candidata, depuración normativa residual y discrepancias pendientes. RI-13: tracker ratificado, 64 unidades contrastadas; publicación definitiva condicionada al cierre documental. RI-15: autorización explícita por unidad intacta.
- No se identifica otra decisión nueva suficientemente definida para someter a ratificación en este bloque. El siguiente paso es consolidar los cuatro informes contra matriz integral y SPEC v1.1, revisar obligatoriedad de bloqueos/decisión R7 y reevaluar RI-01–15 con evidencia y reservas. No repetir cotejo individual indiscriminadamente, no exigir pruebas de producto como condición de cierre de planificación si corresponde diferirlas; no cerrar WF-UX-08 ni SPEC sin resolver el control residual y aprobación expresa.
