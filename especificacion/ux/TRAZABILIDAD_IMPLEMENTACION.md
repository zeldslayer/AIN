# Auditoría individual US / AT — revisión parcial

97 historias y 24 escenarios conservados textualmente en v1.0. La revisión propuesta v1.1 ajusta alcance de ejes y fórmulas y añade contratos. Cobertura de asignación ≠ cobertura completa de decisiones UX, ≠ ejecución. Para cada fila sin cambio específico se mantiene CA original y se contrasta nuevamente con fuentes al cerrar RI-07. Todos los AT siguen sin cierre integrado.

## US

| ID | Propietario | Colaboradores | Revisión documental | CA original |
|---|---|---|---|---|
| US-001 | AIN-17 | — | Conservar CA; sin modificación identificada en síntesis disponible | Un asset con dos membresías conserva un solo AS; los filtros devuelven la misma revisión. |
| US-002 | AIN-18 | — | Conservar CA; sin modificación identificada en síntesis disponible | Las 36 filas de la matriz WF-10 son evaluables; piezas BuildingInfo no se fuerzan a PropInfo. |
| US-003 | AIN-01 | — | Conservar CA; sin modificación identificada en síntesis disponible | Cambiar nombre, W, región o código no cambia AS; no reutilizar IDs retirados. |
| US-004 | AIN-17 | — | Conservar CA; sin modificación identificada en síntesis disponible | Colisiones se detectan, alias conservados; no deduplicar por código. |
| US-005 | AIN-17 | — | Conservar CA; sin modificación identificada en síntesis disponible | AIN y regiones ordenadas con +; W físico condicional en título, siempre en código/ficha/imágenes de roads; no renombrar publicación automáticamente. |
| US-006 | AIN-17 | — | Conservar CA; sin modificación identificada en síntesis disponible | PE+US explícito, EU solo documentado; SHARED ambiguo no permitido; colección no crea otro asset. |
| US-007 | AIN-20 | — | Conservar CA; sin modificación identificada en síntesis disponible | Cada eje indica igual/diferente/no acreditado/no aplica; W igual no implica G igual. |
| US-008 | AIN-20 | — | Conservar CA; sin modificación identificada en síntesis disponible | G igual permite referencia; diferencias F/V relevantes se conservan; edición no cambia otro AS sin adopción expresa. |
| US-009 | AIN-18 | — | Conservar CA; sin modificación identificada en síntesis disponible | N/S/W contextual con evidencia, no por W total o número de carriles; no tripleta obligatoria. |
| US-010 | AIN-16 | — | Conservar CA; sin modificación identificada en síntesis disponible | Nombre exacto, nivel, alcance, diferencia y evidencia visibles; None del dump no acredita base game. |
| US-011 | AIN-15 | — | Conservar CA; sin modificación identificada en síntesis disponible | DLC específicos por asset y edificio; desconocido distinto de ninguno; filtro base game solo acreditado. |
| US-012 | AIN-18 | — | Conservar CA; sin modificación identificada en síntesis disponible | Motivo visible; catálogo histórico 112 no se importa como aprobado; réplicas exactas JP y nuevas corsie IT diferidas. |
| US-013 | AIN-18 | — | Conservar CA; sin modificación identificada en síntesis disponible | Avenue no equivale automáticamente a arterial; gravel no es tipo de lane. |
| US-014 | AIN-03 | — | Conservar CA; sin modificación identificada en síntesis disponible | Añadir, borrar, mover, modificar desde tabla/vista; frontal y planta sincronizados; no usar píxeles como autoridad. |
| US-015 | AIN-03 | — | Roads pertinente solamente; no aplicar a Quays/Canals/Flood Walls/Fences. | W=2HW=C+2PW; bordes ±HW; límites PW simétricos; centro de cada componente derivado de orden y ancho. |
| US-016 | AIN-02 | — | Conservar CA; sin modificación identificada en síntesis disponible | 3.75→3.7 m, 2×1.25→2×1.2=2.4 si se elige truncamiento; no redondear X, HW, PW calculado ni sumas; no afirmar conformidad IT. |
| US-017 | AIN-04 | — | Conservar CA; sin modificación identificada en síntesis disponible | W8–64 múltiplo de 8; W8 condicionado, W16–40 principales, W48–64 justificados; gravel 10/12 es excepción acreditada. |
| US-018 | AIN-04 | — | Conservar CA; sin modificación identificada en síntesis disponible | W10/HW5/zoning12; otros módulos gravel no se extrapolan sin evidencia. |
| US-019 | AIN-05 | — | Conservar CA; sin modificación identificada en síntesis disponible | W8–64 no exige múltiplo de 8; no crear duplicado urbano solo por quitar zoning; unilateral opcional/mod. |
| US-020 | AIN-05 | — | Conservar CA; sin modificación identificada en síntesis disponible | Aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último; nunca ajustar carril automáticamente; aplicar explícitamente. |
| US-021 | AIN-03 | — | Conservar CA; sin modificación identificada en síntesis disponible | PW izquierdo/derecho de igual ancho, contenido diferente permitido; X=0 no tiene que ser eje de tráfico. |
| US-022 | AIN-04 | — | Conservar CA; sin modificación identificada en síntesis disponible | Lane y franja de parking íntegros en C; arcén pertenece a C; TWLTL no añade lane de circulación. |
| US-023 | AIN-03 | — | Conservar CA; sin modificación identificada en síntesis disponible | Partición física sin solape; pieza cruzando zona desglosada; bordillo integrado y marcas lineales sin ancho propio. |
| US-024 | AIN-05 | — | Conservar CA; sin modificación identificada en síntesis disponible | Todos los carriles vehiculares incluidos auxiliares y bus/trolley/tram integrados iguales o candidato incompatible; fuentes mixtas intactas. |
| US-025 | AIN-05 | — | Asymmetric Road: desigualdad de carriles por sentido; recuperar texto P23–24. | Hasta 4 carriles por sentido habitual, 6 especial, superiores justificados; sin cambiar ancho por número de lanes; barrera en rampas asimétricas evaluable. |
| US-026 | AIN-04 | — | Conservar CA; sin modificación identificada en síntesis disponible | Bici o sentido único con parking unilateral evaluables; sin relajar PW ni cabida; si no cabe, diagnosticar y sugerir W16. |
| US-027 | AIN-06 | — | Conservar CA; sin modificación identificada en síntesis disponible | Material y tipología independientes de zoning/familia; PW fijo autopista solo donde aplica. |
| US-028 | AIN-06 | — | Y vertical histórico → Z; conservar referencias físicas y offset nativo distinto. | h ordinaria fija 0.15; acera/mediana elevada Y0, calzada/parking/mediana pintada −0.15; bici Y0; no convertir a VerticalOffset nativo. |
| US-029 | AIN-06 | — | Y vertical histórico → Z; no migrar datos todavía. | Autopista y pavimentada sin bordillo base Y0; gravel superficie completa Y0, dos carriles ordinarios; >2 documentado. |
| US-030 | AIN-06 | — | Conservar CA; sin modificación identificada en síntesis disponible | Separador físico ocupa ancho; mediana pintada no lane; marca lineal no aumenta W. |
| US-031 | AIN-09 | — | Conservar CA; sin modificación identificada en síntesis disponible | Cambio de C se proyecta automáticamente a niveles existentes del mismo asset; C bloqueada allí; no crear niveles nuevos. |
| US-032 | AIN-09 | — | Fórmula y mínimo propios de Roads; no aplicar a auxiliares. | PW>0 en todos; G/S≥1.5, autopista G/S=1.5; E/B/T sin mínimo numérico adicional; W=C+2PW recalculado. |
| US-033 | AIN-09 | — | Conservar CA; sin modificación identificada en síntesis disponible | No emparejar por índice; campos consultados WF-05 compartidos; offsets, AI, speed, flags y props no se heredan por esa sola regla. |
| US-034 | AIN-10 | — | Conservar CA; sin modificación identificada en síntesis disponible | Sin césped/árboles dentro de sección E/B/S/T; reemplazo duro compatible conserva huella; terreno exterior no afectado; diagnóstico si falta solución. |
| US-035 | AIN-10 | — | Conservar CA; sin modificación identificada en síntesis disponible | Conservar huella de andén/isla/bahía, retirar stop y props exclusivos; no borrar transporte ni convertir bahía automáticamente en lane. |
| US-036 | AIN-10 | — | Conservar CA; sin modificación identificada en síntesis disponible | Parking C, peatón y bici admisibles según candidato; si falta espacio/protección, diagnóstico o no habilitar nivel. |
| US-037 | AIN-10 | — | Conservar CA; sin modificación identificada en síntesis disponible | Autopista Ground grava, E/B/S pavement predeterminado; T según diseño; no material de hormigón fijo por defecto. |
| US-038 | AIN-10 | — | Conservar CA; sin modificación identificada en síntesis disponible | Madera E/B candidata, hormigón/asfalto justificados; S/T excepcionales con evidencia; estructura no equivale a rodadura. |
| US-039 | AIN-11 | — | Conservar CA; sin modificación identificada en síntesis disponible | Un único segmento automático sin nodos físicos internos; conservar recursos de nodo de donantes; portal simple/doble/separado condicionado. |
| US-040 | AIN-11 | — | Conservar CA; sin modificación identificada en síntesis disponible | AAH W8, Bézier 64×12 m como referencia, no regla de pendiente/longitud/gálibo ni PW deducido. |
| US-041 | AIN-12A | — | Conservar CA; sin modificación identificada en síntesis disponible | Central, pareado, pórtico, cabezal y estribo; bounds no prueban huella, colisión ni gálibo; cables/arcos según contexto sin umbral inventado. |
| US-042 | AIN-12B | — | Conservar CA; sin modificación identificada en síntesis disponible | Eje X0, central si cabe o pórtico lateral; conflicto si falta espacio; Ground/E/B, sin S/T. |
| US-043 | AIN-12C | — | Conservar CA; sin modificación identificada en síntesis disponible | No generar segunda red automática; distinguir Double Length de Doubledecker; dimensiones pendientes. |
| US-044 | AIN-11 | — | Conservar CA; sin modificación identificada en síntesis disponible | Pasillo técnico no equivale a acera funcional; campos crudos separados; dato faltante visible. |
| US-045 | AIN-13 | — | Conservar CA; sin modificación identificada en síntesis disponible | Matriz por familia/nivel existente, W/PW/continuidad/barreras/apoyos; C igual no prueba conexión. |
| US-046 | AIN-08B | AIN-08A | Conservar CA; sin modificación identificada en síntesis disponible | Tram+vehículo pueden superponerse con evidencia sin sumar ancho; capas y roles visibles. |
| US-047 | AIN-08A | — | Conservar CA; sin modificación identificada en síntesis disponible | Tipo, vehículos, dirección, X, width, VerticalOffset, speed, selectores y Allow Connect cuando documentados; Mixed no inferido. |
| US-048 | AIN-10 | — | Cotejar Center Platform por tipo de lane: PropertiesC lo enumera, historial de usuario indica UI distinta. No inferir disponibilidad por prefab ni borrar observación histórica. | Medium Road Tram peatones 2/3: 0/true; lane 10: 0/false; no inferir por otros assets ni heredar stops a derivados. |
| US-049 | AIN-14 | — | Conservar CA; sin modificación identificada en síntesis disponible | P101.01 no permitido; caso Pit Lane fuente intacta; 2+1 alternancia longitudinal no reversibilidad temporal. |
| US-050 | AIN-14 | — | Conservar CA; sin modificación identificada en síntesis disponible | Dos lanes unidireccionales para doble sentido; Bicycle Both excluido; mediana sin serpentear dentro del segmento recto o curvo. |
| US-051 | AIN-14 | — | Conservar CA; sin modificación identificada en síntesis disponible | Preferir lane bici separado en franja compartida; bus+bici condiciones no inferidas; no prometer eliminar atascos. |
| US-052 | AIN-14 | — | Conservar CA; sin modificación identificada en síntesis disponible | Schutzstreifen funcional y bike box funcional excluidos; parada sobre bici visual con clipping; isla con desvío posterior excluida. |
| US-053 | AIN-15 | — | Conservar CA; sin modificación identificada en síntesis disponible | Acceso peatonal y puertas compatibles; bahía y carril adyacente; no sobrepaso dinámico en mismo lane; COSAC genérico no réplica. |
| US-054 | AIN-15 | — | Conservar CA; sin modificación identificada en síntesis disponible | Bus-only nativo, plataforma bus/tram admitida; taxi-only, bus+taxi exclusivo y trolley-only fuera depósito requieren TM:PE. |
| US-055 | AIN-15 | — | Conservar CA; sin modificación identificada en síntesis disponible | Plazas & Promenades con políticas de distrito y variantes de transporte específicas; fuera de zona especial restricciones mediante TM:PE. |
| US-056 | AIN-15 | — | Conservar CA; sin modificación identificada en síntesis disponible | Managed lanes, incorporación selectiva, auxiliar en nodo TM:PE; bus-priority con giro requiere mod+nodos; bahía emergencia funcional no admitida. |
| US-057 | AIN-14 | — | Conservar CA; sin modificación identificada en síntesis disponible | Inversión por mapa, no segmento; no garantizar props/marcas correctos; espejo explícito y comprobable. |
| US-058 | AIN-15 | — | Conservar CA; sin modificación identificada en síntesis disponible | Peaje funcional y parada taxi especializada requieren edificio; DLC específico pendiente si no se conoce. |
| US-059 | AIN-07A | — | Separar bloqueo de agua, colisión y ruido; no extrapolar AI de Walls. | Ruido parametrizado en network; muro independiente no excava; no certificar efecto de malla. |
| US-060 | AIN-07A | — | Conservar CA; sin modificación identificada en síntesis disponible | Separar tipo, subtipo, definición/revisión, instancia, fuente y anfitrión. |
| US-061 | AIN-07A | — | Conservar CA; sin modificación identificada en síntesis disponible | Ancho/alto/longitud/huella/resguardo por perfil; si desconocidos, pendiente; no ancho universal. |
| US-062 | AIN-07B | AIN-07C, AIN-07D, AIN-07E | Repartir entre 07B/C/D/E; ejemplos históricos de muros/vallas no equivalen a contratos específicos nuevos. | Un nivel, W<8 admisible, PW y modularidad vial no aplican; sin rangos nuevos inventados. |
| US-063 | AIN-08C | AIN-S02 | X/Y/Z de AIN no equivalen automáticamente al orden vector nativo; registrar referencia. | No sumar ancho; múltiples props, X/Y/Z, giro, repetición, flags, lane anfitrión; huella preserva paso útil. |
| US-064 | AIN-09 | — | Conservar CA; sin modificación identificada en síntesis disponible | Conservar pendiente de reasignación/eliminación explícita; impedir ficha final afectada hasta resolver. |
| US-065 | AIN-19F | — | Conservar CA; sin modificación identificada en síntesis disponible | Solo árboles sustitución dinámica nativa; otros props requieren mod; variante fija si justificada. |
| US-066 | AIN-19F | — | _d longitudinal, IMT opcional; no exigir _c/_i en networks; perfiles por shader pendientes. | Decals puntuales, marcas longitudinales integradas o IMT voluntario; registrar material, shader, máscaras, UV/tiling, mallas y flags por pieza/nivel. |
| US-067 | AIN-21A | AIN-21B | 21A ficha, 21B panel manual; no campos ficticios. | Ficha incluye medidas por nivel, AI/donante, lanes, props, estructuras, valores y evidencia según tipo; sin fabricar parámetros desconocidos. |
| US-068 | AIN-08A | — | Conservar CA; sin modificación identificada en síntesis disponible | 50 km/h→1.0 nominal; guardar unidad original y conversión exacta; no inferir límite legal de diseño. |
| US-069 | AIN-16 | — | Conservar CA; sin modificación identificada en síntesis disponible | Raw AI por nivel/magnitud y donante, método y objetivo separados; no confundir radio con dB. |
| US-070 | AIN-16 | — | Conservar CA; sin modificación identificada en síntesis disponible | Diferencias observadas y dominio explícitos; si evidencia insuficiente dejar pendiente; no sumar recargos de niveles ni inferir cero. |
| US-071 | AIN-16 | — | Conservar CA; sin modificación identificada en síntesis disponible | Hipótesis raw/100 y raw×0.0016 no aplicadas como regla; correspondencia exacta controles editor pendiente. |
| US-072 | AIN-03 | — | AIN-03 protegido; ampliación transversal S05 solo después del cierre. | Inspector contextual, inserción ordenada, cotas y nivel visibles; cambios coherentes en vistas. |
| US-073 | AIN-08B | AIN-S05 | Conservar CA; sin modificación identificada en síntesis disponible | Peatón, árbol, bus, coche, tram, trolley, monorail reconocibles sin cajas genéricas; apilar representación tram+vehículo compartida. |
| US-074 | AIN-08B | AIN-S05 | S05 capas semánticas; no contaminar imágenes CS1. | Capas de editor no aparecen en PNG CS1; props ordinarios excluidos, distintivos conservados. |
| US-075 | AIN-23 | — | Conservar CA; sin modificación identificada en síntesis disponible | PNG 109×100 transparente, sin deformación; semántica común con tooltip. |
| US-076 | AIN-24 | — | Conservar CA; sin modificación identificada en síntesis disponible | PNG 492×147; orden/anchos relativos, separadores físicos y marcas sin duplicar ancho; dos composiciones independientes. |
| US-077 | AIN-23 | — | Conservar CA; sin modificación identificada en síntesis disponible | W físico, región/edición y N/S/W ratificada si aplica; sin velocidad o nivel; preservar cantidad/dirección/asimetría y rasgos distintivos. |
| US-078 | AIN-24 | — | Conservar CA; sin modificación identificada en síntesis disponible | 6+6 y pares difíciles legibles, agrupación solo contiguos homogéneos con conteo/dirección; detectar conflicto en vez de ocultar atributos. |
| US-079 | AIN-25A | AIN-25B, AIN-25C, AIN-25D | 25A/B/C/D contribuyen; no forzar W vial. | Axonometría + lateral/longitudinal y perfil si pertinente; no carriles o PW ficticios. |
| US-080 | AIN-25E | — | Conservar CA; sin modificación identificada en síntesis disponible | Imagen/malla/material/patrón/silueta fiable o entrada manual; desconocido no inventado; pareja por asset publicable. |
| US-081 | AIN-25E | — | Conservar CA; sin modificación identificada en síntesis disponible | Encuadre por extremos proyectados visibles y proporción de salida; poste, brazo y cabezales completos; origen/escala/transform intactos. |
| US-082 | AIN-26C | AIN-26A, AIN-26B | 26A/B/C: revisión, obsolescencia y regeneración separadas. | Preview a tamaño nativo, revisión de plantilla/fuente/asset, aviso de obsolescencia y override excepcional trazable. |
| US-083 | AIN-22C | — | Conservar CA; sin modificación identificada en síntesis disponible | Snapshot 1×1 admitido, no preview Workshop; frontal/planta PNG/SVG independientes de zoom/DPI. |
| US-084 | AIN-01 | — | Conservar CA; sin modificación identificada en síntesis disponible | Reapertura conserva AS/revisión, geometría, referencias y estados; Excel no es segundo maestro. |
| US-085 | AIN-27 | — | Conservar CA; sin modificación identificada en síntesis disponible | Versiones de esquema, catálogo y entidades separadas; importación valida referencias y preserva faltantes. |
| US-086 | AIN-28 | — | Conservar CA; sin modificación identificada en síntesis disponible | Hojas por entidad y vistas aplanadas identificadas; datos derivados no autoridad; revisión de origen incluida. |
| US-087 | AIN-29 | — | Conservar CA; sin modificación identificada en síntesis disponible | ID/revisión y campos autorizados; diff altas/cambios/conflictos; rechazo de obsoletos/errores y transacción atómica; no fórmulas derivadas como autoridad. |
| US-088 | AIN-01 | — | Conservar CA; sin modificación identificada en síntesis disponible | Copia previa y migración explícita; histórico y referencias publicadas preservados; sin exigir Git/nube. |
| US-089 | AIN-01 | AIN-S02 | S02 amplía separación estado/aplicabilidad/evidencia sin reabrir 01. | Cero/false/None nativo conocido separado de null con motivo; original y adaptación independientes. |
| US-090 | AIN-30A | AIN-S04 | S04 diagnósticos; 30A promoción; borrador no bloqueado globalmente. | Error vinculante o faltante imprescindible bloquea solo salida/promoción afectada; borrador exportable identificado. |
| US-091 | AIN-02 | — | Conservar CA; sin modificación identificada en síntesis disponible | Fuente, edición, página/tabla, ámbito/fecha/unidad, valor original/exacto/AIN y motivo; submínimos declarados no conformidad exacta. |
| US-092 | AIN-30C | AIN-30B | 30B evidencia real, 30C compatibilidad; no generalizar por revisión. | Criterio, fuente, entorno, resultado, límites, DLC/mod/edificio; diseño válido no equivale a juego validado. |
| US-093 | AIN-30A | — | Conservar seis estados originales; preparación independiente. | Requisitos por tipo y revisión; editar/exportar/importar no asciende automáticamente; evidencia de archivo real para Asset creado. |
| US-094 | AIN-30B | — | Conservar CA; sin modificación identificada en síntesis disponible | Versión, condiciones, DLC/mods, resultado y evidencia; no validar por cálculo, donante o render. |
| US-095 | AIN-30C | — | Conservar CA; sin modificación identificada en síntesis disponible | Publicado requiere validación real de esa revisión, referencia real, fecha, versión y dependencias; sin subir desde app. |
| US-096 | AIN-31 | — | Conservar CA; sin modificación identificada en síntesis disponible | Manifiesto con ID/revisión, fecha, versión de plantilla, salida, estado, advertencias y archivos relativos; no CRP. |
| US-097 | AIN-26A | AIN-26B, AIN-26C | 26A revisión; 26B obsolescencia; 26C salidas. | Obsolescencia selectiva de evidencia e imágenes; nueva revisión no certificada por la antigua; no invalidar por cambio irrelevante. |

## AT

| ID | Propietario | Integración adicional | Escenario y resultado original |
|---|---|---|---|
| AT-01 | AIN-02 | — | Dominio: nominal 3.75, dos 1.25, posición resultante  /  3.7 y 2×1.2=2.4 si se trunca; original intacto; X exacta, adaptación no conformidad. |
| AT-02 | AIN-04 | — | Ground W16 zonable, PW1.5, C13, asimetría  /  HW8, límites C±6.5; partición exacta, parking íntegro C. W15 zonable ordinario error. |
| AT-03 | AIN-04 | AIN-07B, AIN-07C, AIN-07D, AIN-07E | Gravel W10/zoning12 y otra pareja no acreditada  /  Caso 10/12 admitido, otro sin evidencia no definitivo; auxiliar W0.8 ilustrativo no error vial. |
| AT-04 | AIN-09 | — | PW E/B/T=0 y PW E/B/T positivo inferior a 1.5  /  Cero error; positivo no error por mínimo de G/S, sin afirmar conexión. |
| AT-05 | AIN-05 | — | Ancho mixto car 3.0 y bus/tram 3.5 integrados  /  Error uniformidad, sin corrección automática; donante crudo conservado. |
| AT-06 | AIN-09 | — | Cambio C Ground con E/B existentes, PW local diferente  /  C y X coherentes; W local recalculado; no crear S/T ni tocar otro AS; diff PW explícito. |
| AT-07 | AIN-10 | — | Ground con árboles, césped, andén y bahía a E/B/S/T  /  Huellas conservadas, adaptación dura, stop retirado, no crear lane; conflicto si sin transformación. |
| AT-08 | AIN-08B | AIN-08A, AIN-08C, AIN-09 | Lane de props y overlay tram+car  /  Sin aumento W, huella y anfitrión; huérfano retenido y bloquea ficha afectada. |
| AT-09 | AIN-18 | — | Tabla P101 parametrizada (36 filas)  /  Estado/condición exactos, exclusiones y mod no nativo; caso ciclovía curva sin serpentear permitido y Bicycle Both excluido. |
| AT-10 | AIN-12C | AIN-11, AIN-12A, AIN-12B | Slope AAH y soporte Doubledecker como referencia  /  Sin imponer 64×12 universal, sin nodos físicos internos; Double Length no dos tableros; no prueba juego. |
| AT-11 | AIN-20 | — | D/E/G/F/V iguales solo en G, distinto prop fijo  /  Compartir GeometryRevision, evaluar AS distinto; desconocido no igual; cambio no propaga. |
| AT-12 | AIN-17 | — | Identidad/código y regiones  /  AS inmutable, alias/colisión, PE+US explícito, no publicación renombrada automáticamente. |
| AT-13 | AIN-16 | — | Donante con None nativo y campo ausente, AI cero  /  Estados distintos; DLC no inferido; escala UI hipotética no aplicada. |
| AT-14 | AIN-01 | — | Transacciones y reinicio SQLite  /  Datos e historial íntegros; operación fallida no aplica parcialmente; copia previa a migración. |
| AT-15 | AIN-27 | — | JSON ida/vuelta y esquema no soportado  /  Conserva precisión, revisiones, relaciones/faltantes; versión incompatible diagnosticada sin destruir maestro. |
| AT-16 | AIN-29 | — | XLSX autorizado y lote con revisión antigua o campo prohibido  /  Diff previo, lote válido atómico; conflicto obsoleto/derivado no autoridad, no modificación parcial. |
| AT-17 | AIN-31 | — | Salidas de lote de dos revisiones  /  Manifiesto coherente, archivos relativos, formato real y diagnóstico; PNG/SVG técnico, XLSX/CSV/JSON; sin CRP. |
| AT-18 | AIN-24 | AIN-23, AIN-22C | Render misma revisión con zoom/selección distintos  /  Misma semántica, tamaño nativo 109×100/492×147, transparencia thumbnail, sin overlays/velocidad/nivel; snapshot válido 1×1. |
| AT-19 | AIN-24 | — | Comparar 2+3/3+2, césped/árbol, tram compartido/reservado, 6+6  /  Función, orden, dirección y distintivos reconocibles; conflicto reportado si no cabe; no modificar medidas. |
| AT-20 | AIN-25E | AIN-25A, AIN-25B, AIN-25C, AIN-25D | Auxiliar, señal/decal, brazo largo de semáforo  /  Plantilla pertinente, fuente conocida o pendiente, encuadre sin recorte/deformación/origen alterado; no W vial inventado. |
| AT-21 | AIN-26C | AIN-26A, AIN-26B | Editar título sin efecto geométrico y cambiar geometría/plantilla  /  Invalidar solo salidas/criterios afectados, conservar revisión publicada y overrides trazables. |
| AT-22 | AIN-30A | AIN-S04 | Borrador con geometría errónea, economía pendiente o dato no aplicable  /  Guardable/export diagnóstico; promoción afectada bloqueada; no aplica no error; geometría válida no certificar CS1. |
| AT-23 | AIN-30C | AIN-30A, AIN-30B | Promoción a Asset creado/Validado/Publicado sin evidencia  /  Rechazada según requisitos; evidencia real de revisión exacta permite registro manual, sin subida automática. |
| AT-24 | AIN-32 | AIN-01, AIN-02, AIN-03, AIN-S01, AIN-S03, AIN-17, AIN-S02, AIN-07A, AIN-S04, AIN-19A, AIN-04, AIN-05, AIN-06, AIN-S05, AIN-19B, AIN-19C, AIN-19D, AIN-08A, AIN-S06, AIN-07B, AIN-07C, AIN-07D, AIN-07E, AIN-19E, AIN-14, AIN-16, AIN-08B, AIN-08C, AIN-08D, AIN-26A, AIN-22B, AIN-22A, AIN-09, AIN-19F, AIN-21A, AIN-27, AIN-26B, AIN-22C, AIN-10, AIN-11, AIN-12A, AIN-23, AIN-19G, AIN-28, AIN-15, AIN-12B, AIN-12C, AIN-24, AIN-25A, AIN-25B, AIN-25C, AIN-25D, AIN-25E, AIN-21B, AIN-29, AIN-13, AIN-26C, AIN-30A, AIN-18, AIN-30B, AIN-20, AIN-30C, AIN-31 | Flujo GUI Windows de catálogo a exportación  /  Edición numérica y sincronía frontal/planta, flechas/modos/inspector, diff PW/Excel, selección/lote, reapertura sin servidor. |

## P101 histórico (serie WF-10, no UX)

36/36 filas únicas; conservar estado y condición de `catalogo/RESOLUCION_P101.md`.

| Fila | Propietario anterior | Propietario propuesto |
|---|---|---|
| P101.01 | AIN-14 | AIN-14 |
| P101.02 | AIN-15 | AIN-15 |
| P101.03 | AIN-15 | AIN-15 |
| P101.04 | AIN-15 | AIN-15 |
| P101.05 | AIN-14 | AIN-14 |
| P101.06 | AIN-14 | AIN-14 |
| P101.07 | AIN-15 | AIN-15 |
| P101.08 | AIN-15 | AIN-15 |
| P101.09 | AIN-15 | AIN-15 |
| P101.10 | AIN-15 | AIN-15 |
| P101.11 | AIN-14 | AIN-14 |
| P101.12 | AIN-14 | AIN-14 |
| P101.13 | AIN-14 | AIN-14 |
| P101.14 | AIN-14 | AIN-14 |
| P101.15 | AIN-14 | AIN-14 |
| P101.16 | AIN-14 | AIN-14 |
| P101.17 | AIN-14 | AIN-14 |
| P101.18 | AIN-14 | AIN-14 |
| P101.19 | AIN-14 | AIN-14 |
| P101.20 | AIN-14 | AIN-14 |
| P101.21 | AIN-15 | AIN-15 |
| P101.22 | AIN-15 | AIN-15 |
| P101.23 | AIN-15 | AIN-15 |
| P101.24 | AIN-15 | AIN-15 |
| P101.25 | AIN-15 | AIN-15 |
| P101.26 | AIN-15 | AIN-15 |
| P101.27 | AIN-15 | AIN-15 |
| P101.28 | AIN-15 | AIN-15 |
| P101.29 | AIN-15 | AIN-15 |
| P101.30 | AIN-12 | AIN-12B |
| P101.31 | AIN-15 | AIN-15 |
| P101.32 | AIN-15 | AIN-15 |
| P101.33 | AIN-10 | AIN-10 |
| P101.34 | AIN-10 | AIN-10 |
| P101.35 | AIN-09 | AIN-09 |
| P101.36 | AIN-07 | AIN-07A |
