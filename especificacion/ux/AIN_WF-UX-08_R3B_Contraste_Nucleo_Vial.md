# WF-UX-08 — R3-B — Contraste semántico del núcleo vial

Base R2 local: CRC y 368 entradas SHA-256 comprobadas. R3-A compatible: ningún ticket ni grafo cambió entre consolidado y R2. R7 permanece candidata, no ratificada. Este cotejo no ejecuta pruebas de producto ni autoriza implementación.

Fuentes: tickets `.scratch/ain-vanilla-edition/revision_ux/issues/AIN-*.md`, COTEJO_US_097, COTEJO_AT_024, COTEJO_P23_P195, REQUISITOS_COMPLEMENTARIOS_RC104, BLOQUE_B_RC034, COTEJO_CV_CP_RI_047, DECISIONES_SUSTITUIDAS y catalogo/RESOLUCION_P101. La norma ratificada prevalece sobre casos candidatos. E = suficiente documentalmente para el criterio individual; P = precisión necesaria; D = evidencia específica condicionada (sin afirmar comportamiento nativo). Estado histórico RC C/P/D no se cambia. Las comprobaciones propuestas no son pruebas ejecutadas.

| Unidad | ID | Dictamen y contraste con la fuente | Caso observable / precisión |
|---|---|---|---|
| 04 | US-017 | E: P54 preserva modularidad exclusiva Roads Ground zonable; CA conserva módulos y excepción. | W16/40 ordinarios, W8 condicionado, W48/64 justificados; W15 ordinario no admisible; no extrapolar a auxiliar. |
| 04 | US-018 | E: P53 conserva W físico 10/HW5 y zoning12, sin extrapolar. | Registrar W10 y zoning12 separados; una pareja distinta queda sin acreditar. |
| 04 | US-022 | E: P53 parking/arcén íntegros C y TWLTL sin circulación adicional. | Comparar límites C y posición/franja parking; no sumar TWLTL como carril vehicular. |
| 04 | US-026 | E: P53 W8 excepcional no relaja cabida. | Evaluar bici y sentido único con parking unilateral; si no cabe, diagnosticar y sugerir W16 sin ajuste automático. |
| 04 | AT-02 | E: P44/54/74 caso exacto W16, PW1.5, C13 y C±6.5. | Verificar asimetría de reparto con parking en C y error W15 ordinario. |
| 04 | AT-03 | E: P44–54 cubren excepción gravel y ámbito auxiliar. | Verificar 10/12, otro caso desconocido y W0.8 auxiliar sin falso error vial. |
| 05 | US-019 | P: P74 requiere distinguir modos ancho; CA solo dice ancho libre. | Evaluar no zonable W no múltiplo; guardar Free/Fixed explícitos; no duplicar por desactivar zoning; unilateral condicionado. |
| 05 | US-020 | E: P74 ajustes explícitos; CA prioriza franjas y nunca lane automático. | Proponer reparto de sobrante en orden ratificado; cancelar deja estado intacto, confirmar ajuste elegido. |
| 05 | US-024 | E: P53 uniformidad vehicular del candidato, no cambio de fuente. | Comparar carril general 3.0 y bus 3.5, diagnosticar incompatibilidad, raw íntegro. |
| 05 | US-025 | P: P142 diferencia reflexión geométrica, función, mesh y orientación nativa; CA no distingue. | Asimetría por reparto de circulación, rampas con barrera evaluable, invertir función independientemente; 4 habitual/6 especial/>6 justificado, sin ancho automático. |
| 05 | AT-05 | E: P74 caso mixto, error sin autocorrección. | Preservar dimensiones donante antes/después; no sumar ancho por overlay compartido. |
| 05 | RC-012 | E: modos Free/Fixed explícitos conforme P74; fijo no obliga ajuste automático. | Editar en ambos modos, cambio total solo Free; Fixed propuesta autorizada o rechazo. |
| 05 | RC-042 | P: caso genérico de redistribución omite orden de preferencia y consentimiento. | Mostrar diferencia y propuesta priorizada; no redistribuir carriles sin acción; cancelar intacto. |
| 05 | RC-092 | P: RAT-03 alcance comunicado; cambiar incremento no es redondear precisión. | Cambiar incremento sin alterar dato; una edición posterior explícita usa incremento configurado, no altera otros carriles. |
| 06 | US-027 | E: P54 separa tipología, material, familia y zoning; PW autopista solo aplicable. | Seleccionar bordillo/gravel/autopista/sin bordillo; material y zoning independientes. |
| 06 | US-028 | P: CA Y vertical es histórico, sustituido por P122; altura física no es VerticalOffset nativo. | Bordillo ordinario 0.15 m, acera/mediana elevada Z0, calzada/parking/mediana pintada Z−0.15, bici Z0; preservar campo nativo. |
| 06 | US-029 | P: mismo conflicto de eje P122. | Autopista y sin bordillo Z0, gravel superficie Z0; dos lanes ordinarios, >2 documentado; sin migrar offsets. |
| 06 | US-030 | E: P53 separador físico ocupa ancho, pintado/marca no añade lane ni W. | Comparar ancho físico y representación de separador pintado sin duplicar W. |
| 08A | US-047 | P: P85–88 exigen literal, interpretación, procedencia y contexto; CA enumera campos sin ese estado. | Mostrar tipo/vehículos/dirección/X/width/VerticalOffset/speed y selectores acreditados; distinguir desconocido de no aplicable; no inferir Mixed. |
| 08A | US-068 | E: 50 km/h→1.0 nominal exacto; no límite legal. | Conservar unidad original, conversión y fuente; no deducir velocidad real por valor nativo. |
| 08A | RC-029 | P: RAT-03 compositor no implica drag/drop obligatorio; caso no separa geometrías. | Componer dos elementos compatibles en modelo; disposición física y funcional distinguibles, otros intactos; S05/22A renderizan. |
| 08A | RC-036 | P: RAT-03 caso dice usuarios permitidos pero requiere respaldo nativo. | Identificar modos documentados, dejar otros como desconocidos; no inferir compatibilidad del dibujo. |
| 08A | RC-050 | E: P105 entidades coincidentes identificables sin fusionar. | Mantener IDs distintos y ancho físico único; seleccionar cada rol por separado. |
| 08A | RC-055 | D: principal/excepción distingue función, pero soporte nativo por combinación no demostrado. | Registrar dirección principal y excepción documentada sin invertir mesh ni inferir permiso. |
| 08B | US-046 | E: P105–106 separa franjas, lanes y overlays; superposición acreditada. | Tram+car con misma huella, W constante; separar capas y roles. |
| 08B | US-073 | E: P112–113 símbolos reconocibles, no cajas; no HEX definitivo. | Identificar los siete modos/elementos enumerados y apilar tram+vehículo; prueba visual sin colores fijos. |
| 08B | US-074 | P: P105–111 exportación sin contaminación de zoom, precisión/exageración; CA solo capas. | Alternar overlays, cotas/personas/zoom; PNG CS1 conserva contrato nativo, props distintivos únicamente. |
| 08B | AT-08 | E: P103/105/122/152 integra 08A/08C; ancho, anfitrión y huérfano explícitos. | Overlay tram+car y prop lane no suman W; huérfano guardable bloquea solo ficha afectada. |
| 08C | US-063 | P: P122/P152–153 separan recurso, colocación, preset, condición y referencias; CA X/Y/Z sin marco explícito. | Varios props, anclaje/rotación/repetición, flags por dominio, X transversal/Y longitudinal/Z vertical, huella y paso útil; raw intacto. |
| 08C | RC-031 | P: P77/152 recurso y colocación no agotan preset/instancia definida. | Aplicar preset a dos instancias; cambiar una colocación sin mutar recurso, preset ni otra instancia. |
| 08C | RC-040 | P: P103/122 coordenadas locales/globales necesitan origen/unidades; no reinterpretar offsets. | Consultar ambas referencias y origen; conservar offset nativo literal si no hay transformación acreditada. |
| 08C | RC-052 | E: RAT-03 anclajes coincidentes independientes. | Crear dos en misma posición, editar uno y preservar otro; no fusionar por coordenada. |
| 08C | RC-053 | P: RAT-03 presentación por categoría no acredita propiedades nativas. | Seleccionar categorías distintas, mostrar aplicables y desconocidas; 08C semántica, 08D inspector. |
| 08D | RC-007 | E: P68–69 inspector contextual cambia campos aplicables por entidad. | Seleccionar lane y prop, conservar ID y mostrar estado de valor/aplicabilidad. |
| 08D | RC-023 | P: P69/85–89 procedencia no solo introducido/derivado. | Mostrar donante/raw, introducido, derivado y desconocido con referencia; no convertir falta de origen en cero. |
| 08D | RC-049 | P: case distingue campos pero falta efecto de editar uno; P122/RAT-03. | Mostrar Z de superficie y VerticalOffset nativo; editar uno no muta el otro. |
| 08D | RC-051 | P: RAT-03 predeterminado no universal; caso carece del desconocido. | Mostrar default acreditado y personalizado; default no documentado permanece desconocido. |
| 08D | RC-054 | P: conversión visible bidireccional RAT-03; caso actual solo ida. | 50 km/h→1.0 y reversa, mostrar fuente/unidad; no interpretar velocidad legal. |
| 08D | RC-061 | D: disponibilidad de propiedad de superficie no demuestra comportamiento. | Campo acreditado y desconocido diferenciados por contexto; sin validación inferida. |
| 08D | RC-065 | D: shader cambia campos solo según perfil acreditado. | Cambiar shader, conservar familia/AI y raw; desconocidos visibles sin regla inventada. |
| 08D | RC-071 | D: propiedades Wire dependen de evidencia. | Seleccionar Wire, mostrar campos y desconocidos; no atribuir comportamiento por nombre. |
| 08D | RC-078 | D: default textura solo si evidencia, no regla universal. | Comparar unset con valor explícito; no convertir unset en valor supuesto. |
| 08D | RC-079 | D: significado RGB Wire por canal no acreditado universalmente. | Mostrar significado documentado o desconocido por canal, sin inferir efectos de combinación. |
| 09 | US-031 | E: P54/75 C en Ground solo Roads y niveles existentes. | Editar C Ground, proyectar E/B existentes, no crear S/T ni tocar otro AS. |
| 09 | US-032 | E: P46/54/75 PW local simétrico y W=C+2PW solo Road. | G/S mínimo 1.5 y autopista G/S=1.5; E/B/T positivo sin mínimo adicional; diff explícito. |
| 09 | US-033 | P: P75/115 casos necesitan correspondencia explícita de roles y excepciones, no índices. | Reordenar lanes, preservar campos WF-05 compartidos por rol; offsets/AI/speed/flags/props no heredados solo por regla. |
| 09 | US-064 | E: P75/115 conservar huérfano sin borrar y limitar bloqueo. | Retirar anfitrión, mantener huérfano hasta reasignar/eliminar expresamente; impedir ficha afectada. |
| 09 | AT-04 | E: P46/54/75 PW E/B/T cero error, positivo bajo 1.5 no por ese mínimo. | Probar ambos valores y no certificar transición. |
| 09 | AT-06 | E: P75/115 cambio C y PW local, W recalculado y diff. | E/B existentes coherentes; otros AS/S/T intactos; no cambios locales ocultos. |
| 09 | RC-013 | E: comparación entre elevaciones conserva excepciones P75. | Vista de diferencias local/global, sin sobrescribir. |
| 09 | RC-032 | P: RAT-03 excepción local no concede override global entre familias. | Cambiar configuración compartida aplicable, conservar excepción válida y diff; no aplicar a auxiliar. |
| 09 | RC-043 | E: niveles aplicables no creados automáticamente. | Seleccionar conjunto existente, comprobar que nivel no aplicable sigue ausente. |
| 09 | RC-056 | P: comparar unidades comunes no explicita referencia y cotas locales. | Comparar C/PW/W por nivel y referencia, distinguir cambio proyectado de excepción local. |
| 09 | RC-084 | P: RAT-03 superficie local no equivale independencia universal. | Ajustar superficie aplicable y conservar demás salvo proyección explícita; mostrar evidencia/limitación. |
| 10 | US-034 | E: P53 árboles/césped fuera de sección derivados, huella y terreno externo preservados. | Transformación dura compatible; si no hay, diagnóstico; no modificar terreno externo. |
| 10 | US-035 | E: Ground-only stops; huella preservada, sin crear lane en bahía. | Retirar stop y props exclusivos en derivados; conservar transporte compatible. |
| 10 | US-036 | E: P53 y P101.33/34 admisibilidad según cabida/protección. | Parking C y bici/peatón en derivados; diagnóstico sin afirmar compatibilidad universal. |
| 10 | US-037 | E: P53 grava Ground; E/B/S pavement predeterminado, T diseño; no hormigón fijo. | Comparar superficies por nivel, marcar dependencia Map Theme solo acreditada. |
| 10 | US-038 | D: P53 madera E/B candidata, S/T evidencia excepcional. | Registrar alternativas como candidatas y separar estructura/rodadura; no aprobar por extrapolación. |
| 10 | US-048 | D: ejemplares Medium Road Tram por lane aún no contrastados; P164. | Preservar 2/3 0/true y 10 0/false como dato contextual pendiente de cotejo captura/prefab; no universalizar Center Platform ni heredar stops. |
| 10 | AT-07 | E: P75/97 preservación huella, adaptación dura, retirada stop, conflicto si falta. | Proyectar Ground a E/B/S/T existentes; no crear lane ni borrar circulación compatible. |
| 11 | US-039 | E: segmento automático único sin nodos físicos internos; recursos de Node no equivalen geometría. | Representar trinchera y portal simple/doble/separado condicionado; conservar recursos donante. |
| 11 | US-040 | P: P122 plano perfil longitudinal YZ y orígenes explícitos; CA ejemplo 64×12 no norma. | Registrar AAH W8 ejemplo con origen ejes YZ; no inferir pendiente/gálibo/PW universal. |
| 11 | US-044 | E: estructura, pasillo técnico y tránsito distintos. | Pared/techo/gálibo raw y faltantes; pasillo no se convierte en lane peatonal. |
| 12A | US-041 | P: P150 separar soporte físico y campos nativos Pillar/Middle Pillar. | Registrar central/pareado/pórtico/estribo/cabezal y bounds/huella/colisión/gálibo fuentes separadas; no derivar por ancho ni umbral. |
| 12B | US-042 | E: X0, apoyo según cabida, G/E/B sin S/T. | Caso central posible, pórtico si no cabe y conflicto si tampoco cabe; continuidad no certificada. |
| 12C | US-043 | D: P151 Doubledecker estructural opcional, dimensiones pendientes. | Registrar apoyo candidato, no crear segunda red; distinguir Double Length y dependencia mod. |
| 12C | AT-10 | E: P150/151 ejemplo AAH y soporte, no prueba juego; requiere 11. | Conservar 64×12 como referencia; sin nodos físicos internos, Double Length no equivale a dos tableros. |
| 12C | CP-09 | E: P150/151/190 independencia exacta. | Cambiar registro Double Length sin alterar Double Decker y viceversa. |
| 13 | US-045 | P: P139–141 condiciones Segment/Node no están explícitas en CA. | Matriz familia/nivel, W/PW, continuidad, barrera, apoyo y condición Segment/Node documentada; C igual no prueba conexión. |
| 14 | US-049 | E: P101.01/06 ordinario Car Both excluido, alternancia longitudinal no temporal. | Preservar Pit Lane fuente; distinguir 2+1 de reversión temporal. |
| 14 | US-050 | E: P101.11–14 dos unidireccionales y mediana sin serpenteo recto o curvo. | Verificar doble lateral, central y contraflujo segregado; no Bicycle Both. |
| 14 | US-051 | P: P101.15/16 exige conservar limitación 15 como consideración, fuente/unidad no inventadas. | Separar lane bici preferido, mixto condicionado con constancia de riesgo; bus+bici no acreditado por defecto. |
| 14 | US-052 | E: P101.17/19/20 marca visual no función; clipping explicado. | No prioridad por bike box ni Schutzstreifen funcional; parada sobre bici visual y sin promesa de prioridad. |
| 14 | US-057 | P: P25/142 separan Driving Side, reflexión física, inversión funcional, mesh y orientación nativa. | Registrar LHT/RHT por mapa, no por tramo; verificar explícitamente espejo y no garantizar marca/prop. |
| 15 | US-011 | E: P53 DLC autoría/servicio/recurso/ejecución por asset/edificio, desconocido distinto de ninguno. | Registrar requisito y evidencia; filtro base game solo acreditado. |
| 15 | US-053 | E: P101.25–27 BRT genérico plataforma/puertas/peatón/adelantamiento separado. | Bahía y carril adyacente; no adelantamiento dinámico en mismo lane. |
| 15 | US-054 | E: P101.21/22/28/29 bus-only nativo y exclusividades mod. | Distinguir plataforma común bus/tram, taxi-only, bus+taxi exclusivo y trolley-only fuera depósito. |
| 15 | US-055 | P: P101.02/31 exige variantes concretas Bus Lanes/Tram Tracks y emergencia, no acceso general. | Caso calle peatonal simple sin líneas bus; caso variante autorizada, distrito/políticas/DLC; fuera TM:PE. |
| 15 | US-056 | E: P101.07–10/24 control selectivo TM:PE y nodos, bahía emergencia no admitida. | Geometría dibujable no equivale a control de tráfico funcional. |
| 15 | US-058 | P: P27 independencia Embedded Buildings no explícita en CA red/edificio. | Registrar edificio independiente, luego asignación a red; peaje/taxi necesita edificio, DLC exacto desconocido si no acreditado. |
| 14 | P101.01 | E: exclusión ordinaria Car Both ya refleja US-049. | Rechazar candidato ordinario de lane único Both, preservar donante. |
| 15 | P101.02 | D: Plazas & Promenades emergencia condicionada, no coches generales. | Registrar DLC/distrito/variante y distinguir emergencia de circulación general. |
| 15 | P101.03 | E: restricción fuera zona peatonal especial TM:PE. | Marcar dependencia mod y no atribuir al núcleo vanilla. |
| 15 | P101.04 | E: restricciones por categoría requieren TM:PE. | Mostrar requisito por función, no afirmar permiso por forma de lane. |
| 14 | P101.05 | E: inversión por mapa no por tramo, sin garantía prop/marca. | Cambiar contexto Driving Side y registrar componentes que requieren comprobación. |
| 14 | P101.06 | E: alternancia 2+1/1+2 longitudinal no reversibilidad temporal. | Dos secciones longitudinales, no prometer control dinámico de dirección. |
| 15 | P101.07 | E: incorporación selectiva con barrera requiere TM:PE para control. | Geometría admisible; conexión selectiva registrada como dependencia. |
| 15 | P101.08 | E: conexión funcional de auxiliar en nodo requiere TM:PE. | Separar lane auxiliar de control del nodo. |
| 15 | P101.09 | E: managed lanes y conexiones selectivas TM:PE. | Registrar limitación explícita, no clasificar función como nativa. |
| 15 | P101.10 | E: bahía emergencia funcional excluida. | No promover a candidato funcional ni generar por defecto. |
| 14 | P101.11 | E: dos lanes unidireccionales contiguos en un lateral. | Registrar ambos sentidos separados físicamente/funcionalmente. |
| 14 | P101.12 | E: Bicycle Both excluido por clipping. | Proponer dos lanes unidireccionales, no certificar Both. |
| 14 | P101.13 | E: offset transversal constante sin serpenteo recto o curvo; sustituye solo recta. | Comparar trayectoria de mediana en recta y curva sin desvío dentro segmento. |
| 14 | P101.14 | E: contraflujo segregado. | Identificar lane ciclista propio y dirección opuesta. |
| 14 | P101.15 | E: coche+bici condicionado, preferir lane propio en franja y contraflujo propio. | Registrar riesgo atasco por velocidades distintas, no garantizar solución. |
| 14 | P101.16 | P: considerar limitación 15; US-051 no la menciona; unidad/condición solo si acreditada. | Registrar consideración literal y fuente sin convertirla en regla universal. |
| 14 | P101.17 | P: US-052 excluye Schutzstreifen funcional pero no conserva motos como vehículos. | Marcar exclusión y conservar clasificación de motos; marca no habilita prioridad. |
| 14 | P101.18 | D: bus+bici condiciones exactas no especificadas. | Registrar compatibilidad como pendiente por asset, no inferir permisos. |
| 14 | P101.19 | E: bike box funcional no admitido. | Marca opcional visual no prueba prioridad. |
| 14 | P101.20 | E: parada sobre ciclovía visual con clipping. | Advertir cruce bici/peatón y no anunciar prioridad funcional. |
| 15 | P101.21 | E: Taxi-only TM:PE. | Identificar función y dependencia. |
| 15 | P101.22 | E: bus+taxi exclusivo TM:PE; bus-only nativo. | Comparar ambos candidatos distinguiendo dependencia sin extrapolar. |
| 15 | P101.23 | D: parada taxi especializada edificio DLC exacto por identificar. | Registrar edificio requerido y DLC desconocido hasta selección acreditada. |
| 15 | P101.24 | E: Bus-priority con giro mod+nodos. | Documentar geometría y control por separado. |
| 15 | P101.25 | E: BRT plataforma central con acceso peatonal. | Comprobar representación de plataforma y acceso, no prueba circulación. |
| 15 | P101.26 | D: puertas lado plataforma, por vehículo concreto. | Comparar vehículo documentado con lado de acceso; no inferir todos. |
| 15 | P101.27 | E: carril/bahía y sobrepaso adyacente, no adelantamiento dinámico. | Dos lanes separados y función limitada. |
| 15 | P101.28 | E: plataforma compartida bus/tram incluida parada. | Registrar ambos modos y stop Ground, sin sumar ancho por duplicado. |
| 15 | P101.29 | E: trolebús exclusivo fuera depósito requiere TM:PE. | Distinguir depósito vs red ordinaria. |
| 12B | P101.30 | E: monorraíl integrado E/B y continuidad Ground; sin S/T. | Comparar niveles habilitados y soporte; no prometer conexión. |
| 15 | P101.31 | P: US-055 debe distinguir política de distrito, simple vs Bus Lanes/Tram Tracks, servicio/emergencia/transporte. | Registrar variante específica; fuera configuración vanilla no prometer granularidad sin TM:PE. |
| 15 | P101.32 | E: peaje funcional requiere edificio; network no cobra sola. | Candidato red sin edificio no promocionado como peaje funcional. |
| 10 | P101.33 | E: parking paralelo funcional E/B/S/T; no altera stops Ground-only. | Parking C derivado, no parada de transporte. |
| 10 | P101.34 | E: peatones y bicis funcionales E/B/S/T según diseño. | Mostrar cabida/protección y límite del candidato, no prohibición universal ni aceptación automática. |
| 09 | P101.35 | E: PW positivo E/B/T, sin mínimo nuevo ni garantía transición W/PW distintos. | AT-04 y compatibilidad extremo por candidato; cero error, positivo no certificado. |

## Cotejo de interfaces RI-06 (no repetir las 51 aristas transversales R3-A)

B = bloqueo ratificado. Justificación de contrato consumido, no prueba de que todas las tareas del proveedor deban estar terminadas. Las aristas de integración S03→04/05 y S04→06 ya se auditaron en R3-A; 13/15→18 se incorporan aquí. Conservar dirección, estados y gate global.

| Proveedor → consumidor | Tipo | Entrega mínima verificable / uso | Límite |
|---|---|---|---|
| 03 → 04 | B | Sección persistida Ground, franjas y C/PW/cotas; aplicar cabida zonable a copia candidata. | Cierre protegido 03, Windows pendiente. |
| 03 → 05 | B | Sección y edición exacta de franjas numéricas; calcular W objetivo sin mutación automática. | Cierre protegido 03. |
| 03 → 06 | B | Franjas físicas y cotas locales de sección; asociar superficies y alturas sin cambiar contrato 03. | Cierre protegido 03; P122 documental no migración. |
| 08A → 09 | B | Identidades/roles de lane, posición y ancho local; proyectar por rol y no índice. | Semántica lane mínima, no todos permisos acreditados. |
| 08C → 09 | B | Anfitrión, huella y anclaje de prop; detectar huérfano al proyectar sin eliminación. | Referencias/huella, no todos presets. |
| 09 → 10 | B | Difusión C por nivel, PW local y diff de excepción; mantener huella de andén/bahía proyectada. | Proyección local, no todas vistas de comparación. |
| 04 → 10 | B | Cabida Ground y parking/arcén C; transformar andén/vegetación sin ocupar espacio inexistente. | Reglas de cabida zonable aplicables, no todos módulos. |
| 09 → 11 | B | Niveles existentes, C/PW local y restricciones; registrar S/T sin crear niveles automáticamente. | Contrato nivel y proyección, no todas excepciones. |
| 10 → 13 | B | Huellas y circulación compatible por nivel; comparar continuidad en extremo sin stop heredado. | Entrega de restricciones nivel, no acreditar todo donante. |
| 11 → 13 | B | Perfil y extremos S/T, ausencia de nodo físico interno, recursos de nodo separados. | Condiciones de transición, no garantizar portal universal. |
| 12A → 13 | B | Soporte con huella, colisión y gálibo acreditados; comprobar conflictos en extremo. | Contrato apoyo, no todos tipos certificados. |
| 12B → 13 | B | Monorraíl X0 y G/E/B permitidos, soporte seleccionado; comparar continuidad/conflicto. | Geometría y límites del monorraíl. |
| 12C → 13 | B | Configuración estructural opcional Double Decker y Double Length independientes; no inferir conexión doble. | Contrato de apoyo y límite, no exigir modelo doble nativo. |
| 08A → 14 | B | LaneType, VehicleType y dirección raw, unidad y contexto; evaluar P101 Car Both/Bicycle Both. | Semántica y evidencia de lane. |
| 10 → 15 | B | Stop Ground-only, huella plataforma/bahía y reglas de derivados; BRT no hereda stop. | Contrato stops y geometría, no todas superficies. |
| 14 → 15 | B | Reglas de dirección/uso compartido, restricción vs marca visual; consultar compatibilidad en bus+bici y BRT. | Reglas P101 aplicables, no toda curaduría. |
| 08A → 16 | B | Speed nominal por lane, unidad/origen separado de magnitudes; estimación no confunde valor nativo con real. | Contrato dato lane relevante, no todos overlays. |
| 08D → 32 | B | Inspector contextual por propiedad, evidencia/raw y desconocido; flujo global prueba navegación. | Gate final requiere capacidad aceptada, no simulación. |
| 12B → 32 | B | Ejemplo monorraíl y conflicto soporte/nivel; prueba global de criterio específico. | Gate final requiere capacidad aceptada. |
| 05 → 08A | B | Cabida de W libre/fijo y uniformidad vehicular; validar ancho lane sin corrección automática. | Contrato dimensiones. |
| 06 → 08A | B | Altura física y franjas por tipología; distinguir Z superficie de VerticalOffset. | Geometría física mínima, no toda presentación. |
| 07A → 08A | B | Barrera física versionada, lateral/central y ancho ocupado; componer lane sin superponer huella incompatible. | Contrato componente y ocupación, no catálogo completo. |
| 08A → 08B | B | IDs/roles/huella de lanes y overlay; renderiza tram+car sin aumentar ancho. | Modelo funcional, no ficha/política completa. |
| 08A → 08C | B | Lane anfitrión por identidad y referencia; prop lane no añade ancho. | Contrato anfitrión, no todos modos. |
| 07A → 08C | B | Definición/preset/recurso/instancia versionados; prop referencia fuente y huella. | Contrato biblioteca reutilizable, no toda barrera. |
| 08A → 08D | B | Valores lane y contexto, disponibilidad y estado raw; inspector muestra sin deducir permisos. | Contrato lane consultable. |
| 09 → 12A | B | Nivel E/B, anchuras y referencia de estructura; evaluar huella/gálibo apoyo. | Nivel y geometría mínima. |
| 12A → 12B | B | Apoyos centrales/pareados/pórticos y restricciones de huella; elegir según X0 y cabida. | Contrato apoyo, no todas variantes. |
| 12A → 12C | B | Soporte versionado con huella/colisión/gálibo; registrar Double Decker opcional separado. | Contrato estructural mínimo. |
| 08C → 19F | B | Recurso prop, instancia, anclaje, condiciones y referencia nativa; inventario registra origen y no confunde colocación. | Contrato de semántica props, no todos presets. |
| 08D → 21A | B | Consulta contextual de propiedades con nombre raw, unidad y evidencia; ficha refleja aplicables y faltantes. | Contrato consulta, no toda interacción gráfica. |
| 08B → 22A | B | Modelo de overlays/roles y simbología funcional; vista técnica distingue geometría y lane. | Contrato render funcional, no PNG nativo. |
| 06 → 22A | B | Tipología, superficies, bordillo y cotas físicas Z; representación real sin inventar mesh. | Contrato físico, no todas superficies nativas. |
| 13 → 18 | I | Matriz límites de extremos y evidencia; candidato catálogo conserva limitaciones sin certificar conexiones. | R2 no bloquea registro de candidato; integración antes de 32. |
| 15 → 18 | I | Funciones BRT/transporte, DLC/mod/edificio y limitaciones por candidato; catálogo distingue viabilidad y curaduría. | R2 no bloquea catálogo; integración antes de 32. |

## Resoluciones documentales y límites

1. Restituir en 06 el eje Z vertical conforme P122 como aclaración vigente inmediata, conservando el texto histórico Y y sin modificar código ni valores nativos. En 11 declarar perfil YZ; en 08C documentar ejes y conservar offsets nativos.
2. Corregir rutas P101 de los propietarios al anexo real `../../../../catalogo/RESOLUCION_P101.md`. El cotejo semántico individual anterior deja cada condición comprobable; no reabrir decisiones P101.
3. Incorporar precisión de P101.16 (consideración de 15, sin unidad o comportamiento inventado) y P101.17 (motos como vehículos); conservar P101.31 completo. No constituyen decisiones nuevas.
4. RAT-03 prevalece sobre estado histórico P para los RC resueltos; detalles no comunicados y evidencia permanecen condicionados. US-048 sigue pendiente de evidencia por lane, no decisión nueva.
5. R7 de R3-A aún sin aprobación explícita: ninguna modificación de arista. No se identifica otra pregunta material suficientemente definida; las interfaces son entregas semánticas propuestas, no API ni demostración de bloqueo completo.
6. Siguiente R3-C: AIN-07A–E, 16–21B, inventario de recursos 19A–G, catálogo/reutilización, respetando 7 unidades ya precisadas en auditoría de fronteras. Después R3-D: vistas, publicación, revisión, intercambio y producción; no repetir criterios ya cotejados.
