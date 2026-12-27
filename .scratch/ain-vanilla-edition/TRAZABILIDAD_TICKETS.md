# Matriz de trazabilidad de implementación

Todas las filas son asignaciones documentales; ninguna prueba ejecutada. CA exactos en cada ticket, anexos y precedencia siguen vinculantes.

## US → ticket propietario

| Historia | Ticket | Criterio de aceptación (SPEC-001) |
|---|---|---|
| US-001 | [AIN-17](issues/17-catalogo-identidad.md) | Un asset con dos membresías conserva un solo AS; los filtros devuelven la misma revisión. |
| US-002 | [AIN-18](issues/18-familias.md) | Las 36 filas de la matriz WF-10 son evaluables; piezas BuildingInfo no se fuerzan a PropInfo. |
| US-003 | [AIN-01](issues/01-primer-candidato.md) | Cambiar nombre, W, región o código no cambia AS; no reutilizar IDs retirados. |
| US-004 | [AIN-17](issues/17-catalogo-identidad.md) | Colisiones se detectan, alias conservados; no deduplicar por código. |
| US-005 | [AIN-17](issues/17-catalogo-identidad.md) | AIN y regiones ordenadas con +; W físico condicional en título, siempre en código/ficha/imágenes de roads; no renombrar publicación automáticamente. |
| US-006 | [AIN-17](issues/17-catalogo-identidad.md) | PE+US explícito, EU solo documentado; SHARED ambiguo no permitido; colección no crea otro asset. |
| US-007 | [AIN-20](issues/20-equivalencia.md) | Cada eje indica igual/diferente/no acreditado/no aplica; W igual no implica G igual. |
| US-008 | [AIN-20](issues/20-equivalencia.md) | G igual permite referencia; diferencias F/V relevantes se conservan; edición no cambia otro AS sin adopción expresa. |
| US-009 | [AIN-18](issues/18-familias.md) | N/S/W contextual con evidencia, no por W total o número de carriles; no tripleta obligatoria. |
| US-010 | [AIN-16](issues/16-donantes-economia.md) | Nombre exacto, nivel, alcance, diferencia y evidencia visibles; None del dump no acredita base game. |
| US-011 | [AIN-15](issues/15-p101-transporte.md) | DLC específicos por asset y edificio; desconocido distinto de ninguno; filtro base game solo acreditado. |
| US-012 | [AIN-18](issues/18-familias.md) | Motivo visible; catálogo histórico 112 no se importa como aprobado; réplicas exactas JP y nuevas corsie IT diferidas. |
| US-013 | [AIN-18](issues/18-familias.md) | Avenue no equivale automáticamente a arterial; gravel no es tipo de lane. |
| US-014 | [AIN-03](issues/03-ground-editor.md) | Añadir, borrar, mover, modificar desde tabla/vista; frontal y planta sincronizados; no usar píxeles como autoridad. |
| US-015 | [AIN-03](issues/03-ground-editor.md) | W=2HW=C+2PW; bordes ±HW; límites PW simétricos; centro de cada componente derivado de orden y ancho. |
| US-016 | [AIN-02](issues/02-evidencia-medidas.md) | 3.75→3.7 m, 2×1.25→2×1.2=2.4 si se elige truncamiento; no redondear X, HW, PW calculado ni sumas; no afirmar conformidad IT. |
| US-017 | [AIN-04](issues/04-zonable.md) | W8–64 múltiplo de 8; W8 condicionado, W16–40 principales, W48–64 justificados; gravel 10/12 es excepción acreditada. |
| US-018 | [AIN-04](issues/04-zonable.md) | W10/HW5/zoning12; otros módulos gravel no se extrapolan sin evidencia. |
| US-019 | [AIN-05](issues/05-no-zonable.md) | W8–64 no exige múltiplo de 8; no crear duplicado urbano solo por quitar zoning; unilateral opcional/mod. |
| US-020 | [AIN-05](issues/05-no-zonable.md) | Aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último; nunca ajustar carril automáticamente; aplicar explícitamente. |
| US-021 | [AIN-03](issues/03-ground-editor.md) | PW izquierdo/derecho de igual ancho, contenido diferente permitido; X=0 no tiene que ser eje de tráfico. |
| US-022 | [AIN-04](issues/04-zonable.md) | Lane y franja de parking íntegros en C; arcén pertenece a C; TWLTL no añade lane de circulación. |
| US-023 | [AIN-03](issues/03-ground-editor.md) | Partición física sin solape; pieza cruzando zona desglosada; bordillo integrado y marcas lineales sin ancho propio. |
| US-024 | [AIN-05](issues/05-no-zonable.md) | Todos los carriles vehiculares incluidos auxiliares y bus/trolley/tram integrados iguales o candidato incompatible; fuentes mixtas intactas. |
| US-025 | [AIN-05](issues/05-no-zonable.md) | Hasta 4 carriles por sentido habitual, 6 especial, superiores justificados; sin cambiar ancho por número de lanes; barrera en rampas asimétricas evaluable. |
| US-026 | [AIN-04](issues/04-zonable.md) | Bici o sentido único con parking unilateral evaluables; sin relajar PW ni cabida; si no cabe, diagnosticar y sugerir W16. |
| US-027 | [AIN-06](issues/06-superficies-y.md) | Material y tipología independientes de zoning/familia; PW fijo autopista solo donde aplica. |
| US-028 | [AIN-06](issues/06-superficies-y.md) | h ordinaria fija 0.15; acera/mediana elevada Y0, calzada/parking/mediana pintada −0.15; bici Y0; no convertir a VerticalOffset nativo. |
| US-029 | [AIN-06](issues/06-superficies-y.md) | Autopista y pavimentada sin bordillo base Y0; gravel superficie completa Y0, dos carriles ordinarios; >2 documentado. |
| US-030 | [AIN-06](issues/06-superficies-y.md) | Separador físico ocupa ancho; mediana pintada no lane; marca lineal no aumenta W. |
| US-031 | [AIN-09](issues/09-proyeccion.md) | Cambio de C se proyecta automáticamente a niveles existentes del mismo asset; C bloqueada allí; no crear niveles nuevos. |
| US-032 | [AIN-09](issues/09-proyeccion.md) | PW>0 en todos; G/S≥1.5, autopista G/S=1.5; E/B/T sin mínimo numérico adicional; W=C+2PW recalculado. |
| US-033 | [AIN-09](issues/09-proyeccion.md) | No emparejar por índice; campos consultados WF-05 compartidos; offsets, AI, speed, flags y props no se heredan por esa sola regla. |
| US-034 | [AIN-10](issues/10-adaptaciones.md) | Sin césped/árboles dentro de sección E/B/S/T; reemplazo duro compatible conserva huella; terreno exterior no afectado; diagnóstico si falta solución. |
| US-035 | [AIN-10](issues/10-adaptaciones.md) | Conservar huella de andén/isla/bahía, retirar stop y props exclusivos; no borrar transporte ni convertir bahía automáticamente en lane. |
| US-036 | [AIN-10](issues/10-adaptaciones.md) | Parking C, peatón y bici admisibles según candidato; si falta espacio/protección, diagnóstico o no habilitar nivel. |
| US-037 | [AIN-10](issues/10-adaptaciones.md) | Autopista Ground grava, E/B/S pavement predeterminado; T según diseño; no material de hormigón fijo por defecto. |
| US-038 | [AIN-10](issues/10-adaptaciones.md) | Madera E/B candidata, hormigón/asfalto justificados; S/T excepcionales con evidencia; estructura no equivale a rodadura. |
| US-039 | [AIN-11](issues/11-slope-tunnel.md) | Un único segmento automático sin nodos físicos internos; conservar recursos de nodo de donantes; portal simple/doble/separado condicionado. |
| US-040 | [AIN-11](issues/11-slope-tunnel.md) | AAH W8, Bézier 64×12 m como referencia, no regla de pendiente/longitud/gálibo ni PW deducido. |
| US-041 | [AIN-12](issues/12-apoyos-monorrail.md) | Central, pareado, pórtico, cabezal y estribo; bounds no prueban huella, colisión ni gálibo; cables/arcos según contexto sin umbral inventado. |
| US-042 | [AIN-12](issues/12-apoyos-monorrail.md) | Eje X0, central si cabe o pórtico lateral; conflicto si falta espacio; Ground/E/B, sin S/T. |
| US-043 | [AIN-12](issues/12-apoyos-monorrail.md) | No generar segunda red automática; distinguir Double Length de Doubledecker; dimensiones pendientes. |
| US-044 | [AIN-11](issues/11-slope-tunnel.md) | Pasillo técnico no equivale a acera funcional; campos crudos separados; dato faltante visible. |
| US-045 | [AIN-13](issues/13-extremos.md) | Matriz por familia/nivel existente, W/PW/continuidad/barreras/apoyos; C igual no prueba conexión. |
| US-046 | [AIN-08](issues/08-lanes-props.md) | Tram+vehículo pueden superponerse con evidencia sin sumar ancho; capas y roles visibles. |
| US-047 | [AIN-08](issues/08-lanes-props.md) | Tipo, vehículos, dirección, X, width, VerticalOffset, speed, selectores y Allow Connect cuando documentados; Mixed no inferido. |
| US-048 | [AIN-10](issues/10-adaptaciones.md) | Medium Road Tram peatones 2/3: 0/true; lane 10: 0/false; no inferir por otros assets ni heredar stops a derivados. |
| US-049 | [AIN-14](issues/14-p101-car-bici.md) | P101.01 no permitido; caso Pit Lane fuente intacta; 2+1 alternancia longitudinal no reversibilidad temporal. |
| US-050 | [AIN-14](issues/14-p101-car-bici.md) | Dos lanes unidireccionales para doble sentido; Bicycle Both excluido; mediana sin serpentear dentro del segmento recto o curvo. |
| US-051 | [AIN-14](issues/14-p101-car-bici.md) | Preferir lane bici separado en franja compartida; bus+bici condiciones no inferidas; no prometer eliminar atascos. |
| US-052 | [AIN-14](issues/14-p101-car-bici.md) | Schutzstreifen funcional y bike box funcional excluidos; parada sobre bici visual con clipping; isla con desvío posterior excluida. |
| US-053 | [AIN-15](issues/15-p101-transporte.md) | Acceso peatonal y puertas compatibles; bahía y carril adyacente; no sobrepaso dinámico en mismo lane; COSAC genérico no réplica. |
| US-054 | [AIN-15](issues/15-p101-transporte.md) | Bus-only nativo, plataforma bus/tram admitida; taxi-only, bus+taxi exclusivo y trolley-only fuera depósito requieren TM:PE. |
| US-055 | [AIN-15](issues/15-p101-transporte.md) | Plazas & Promenades con políticas de distrito y variantes de transporte específicas; fuera de zona especial restricciones mediante TM:PE. |
| US-056 | [AIN-15](issues/15-p101-transporte.md) | Managed lanes, incorporación selectiva, auxiliar en nodo TM:PE; bus-priority con giro requiere mod+nodos; bahía emergencia funcional no admitida. |
| US-057 | [AIN-14](issues/14-p101-car-bici.md) | Inversión por mapa, no segmento; no garantizar props/marcas correctos; espejo explícito y comprobable. |
| US-058 | [AIN-15](issues/15-p101-transporte.md) | Peaje funcional y parada taxi especializada requieren edificio; DLC específico pendiente si no se conoce. |
| US-059 | [AIN-07](issues/07-biblioteca-auxiliar.md) | Ruido parametrizado en network; muro independiente no excava; no certificar efecto de malla. |
| US-060 | [AIN-07](issues/07-biblioteca-auxiliar.md) | Separar tipo, subtipo, definición/revisión, instancia, fuente y anfitrión. |
| US-061 | [AIN-07](issues/07-biblioteca-auxiliar.md) | Ancho/alto/longitud/huella/resguardo por perfil; si desconocidos, pendiente; no ancho universal. |
| US-062 | [AIN-07](issues/07-biblioteca-auxiliar.md) | Un nivel, W<8 admisible, PW y modularidad vial no aplican; sin rangos nuevos inventados. |
| US-063 | [AIN-08](issues/08-lanes-props.md) | No sumar ancho; múltiples props, X/Y/Z, giro, repetición, flags, lane anfitrión; huella preserva paso útil. |
| US-064 | [AIN-09](issues/09-proyeccion.md) | Conservar pendiente de reasignación/eliminación explícita; impedir ficha final afectada hasta resolver. |
| US-065 | [AIN-19](issues/19-recursos-visuales.md) | Solo árboles sustitución dinámica nativa; otros props requieren mod; variante fija si justificada. |
| US-066 | [AIN-19](issues/19-recursos-visuales.md) | Decals puntuales, marcas longitudinales integradas o IMT voluntario; registrar material, shader, máscaras, UV/tiling, mallas y flags por pieza/nivel. |
| US-067 | [AIN-21](issues/21-fichas.md) | Ficha incluye medidas por nivel, AI/donante, lanes, props, estructuras, valores y evidencia según tipo; sin fabricar parámetros desconocidos. |
| US-068 | [AIN-08](issues/08-lanes-props.md) | 50 km/h→1.0 nominal; guardar unidad original y conversión exacta; no inferir límite legal de diseño. |
| US-069 | [AIN-16](issues/16-donantes-economia.md) | Raw AI por nivel/magnitud y donante, método y objetivo separados; no confundir radio con dB. |
| US-070 | [AIN-16](issues/16-donantes-economia.md) | Diferencias observadas y dominio explícitos; si evidencia insuficiente dejar pendiente; no sumar recargos de niveles ni inferir cero. |
| US-071 | [AIN-16](issues/16-donantes-economia.md) | Hipótesis raw/100 y raw×0.0016 no aplicadas como regla; correspondencia exacta controles editor pendiente. |
| US-072 | [AIN-03](issues/03-ground-editor.md) | Inspector contextual, inserción ordenada, cotas y nivel visibles; cambios coherentes en vistas. |
| US-073 | [AIN-08](issues/08-lanes-props.md) | Peatón, árbol, bus, coche, tram, trolley, monorail reconocibles sin cajas genéricas; apilar representación tram+vehículo compartida. |
| US-074 | [AIN-08](issues/08-lanes-props.md) | Capas de editor no aparecen en PNG CS1; props ordinarios excluidos, distintivos conservados. |
| US-075 | [AIN-23](issues/23-thumbnail-road.md) | PNG 109×100 transparente, sin deformación; semántica común con tooltip. |
| US-076 | [AIN-24](issues/24-tooltip-road.md) | PNG 492×147; orden/anchos relativos, separadores físicos y marcas sin duplicar ancho; dos composiciones independientes. |
| US-077 | [AIN-23](issues/23-thumbnail-road.md) | W físico, región/edición y N/S/W ratificada si aplica; sin velocidad o nivel; preservar cantidad/dirección/asimetría y rasgos distintivos. |
| US-078 | [AIN-24](issues/24-tooltip-road.md) | 6+6 y pares difíciles legibles, agrupación solo contiguos homogéneos con conteo/dirección; detectar conflicto en vez de ocultar atributos. |
| US-079 | [AIN-25](issues/25-imagenes-no-viales.md) | Axonometría + lateral/longitudinal y perfil si pertinente; no carriles o PW ficticios. |
| US-080 | [AIN-25](issues/25-imagenes-no-viales.md) | Imagen/malla/material/patrón/silueta fiable o entrada manual; desconocido no inventado; pareja por asset publicable. |
| US-081 | [AIN-25](issues/25-imagenes-no-viales.md) | Encuadre por extremos proyectados visibles y proporción de salida; poste, brazo y cabezales completos; origen/escala/transform intactos. |
| US-082 | [AIN-26](issues/26-revisiones-regeneracion.md) | Preview a tamaño nativo, revisión de plantilla/fuente/asset, aviso de obsolescencia y override excepcional trazable. |
| US-083 | [AIN-22](issues/22-vistas-tecnicas.md) | Snapshot 1×1 admitido, no preview Workshop; frontal/planta PNG/SVG independientes de zoom/DPI. |
| US-084 | [AIN-01](issues/01-primer-candidato.md) | Reapertura conserva AS/revisión, geometría, referencias y estados; Excel no es segundo maestro. |
| US-085 | [AIN-27](issues/27-json.md) | Versiones de esquema, catálogo y entidades separadas; importación valida referencias y preserva faltantes. |
| US-086 | [AIN-28](issues/28-xlsx-csv.md) | Hojas por entidad y vistas aplanadas identificadas; datos derivados no autoridad; revisión de origen incluida. |
| US-087 | [AIN-29](issues/29-excel-import.md) | ID/revisión y campos autorizados; diff altas/cambios/conflictos; rechazo de obsoletos/errores y transacción atómica; no fórmulas derivadas como autoridad. |
| US-088 | [AIN-01](issues/01-primer-candidato.md) | Copia previa y migración explícita; histórico y referencias publicadas preservados; sin exigir Git/nube. |
| US-089 | [AIN-01](issues/01-primer-candidato.md) | Cero/false/None nativo conocido separado de null con motivo; original y adaptación independientes. |
| US-090 | [AIN-30](issues/30-produccion.md) | Error vinculante o faltante imprescindible bloquea solo salida/promoción afectada; borrador exportable identificado. |
| US-091 | [AIN-02](issues/02-evidencia-medidas.md) | Fuente, edición, página/tabla, ámbito/fecha/unidad, valor original/exacto/AIN y motivo; submínimos declarados no conformidad exacta. |
| US-092 | [AIN-30](issues/30-produccion.md) | Criterio, fuente, entorno, resultado, límites, DLC/mod/edificio; diseño válido no equivale a juego validado. |
| US-093 | [AIN-30](issues/30-produccion.md) | Requisitos por tipo y revisión; editar/exportar/importar no asciende automáticamente; evidencia de archivo real para Asset creado. |
| US-094 | [AIN-30](issues/30-produccion.md) | Versión, condiciones, DLC/mods, resultado y evidencia; no validar por cálculo, donante o render. |
| US-095 | [AIN-30](issues/30-produccion.md) | Publicado requiere validación real de esa revisión, referencia real, fecha, versión y dependencias; sin subir desde app. |
| US-096 | [AIN-31](issues/31-exportacion-lote.md) | Manifiesto con ID/revisión, fecha, versión de plantilla, salida, estado, advertencias y archivos relativos; no CRP. |
| US-097 | [AIN-26](issues/26-revisiones-regeneracion.md) | Obsolescencia selectiva de evidencia e imágenes; nueva revisión no certificada por la antigua; no invalidar por cambio irrelevante. |

## AT → propietario / contribuciones

| AT | Propietario | Contribuyen | Resultado exigido |
|---|---|---|---|
| AT-01 | [AIN-02](issues/02-evidencia-medidas.md) | AIN-03 | 3.7 y 2×1.2=2.4 si se trunca; original intacto; X exacta, adaptación no conformidad. |
| AT-02 | [AIN-04](issues/04-zonable.md) | AIN-03 | HW8, límites C±6.5; partición exacta, parking íntegro C. W15 zonable ordinario error. |
| AT-03 | [AIN-04](issues/04-zonable.md) | AIN-07 | Caso 10/12 admitido, otro sin evidencia no definitivo; auxiliar W0.8 ilustrativo no error vial. |
| AT-04 | [AIN-09](issues/09-proyeccion.md) | AIN-03 | Cero error; positivo no error por mínimo de G/S, sin afirmar conexión. |
| AT-05 | [AIN-05](issues/05-no-zonable.md) | AIN-08 | Error uniformidad, sin corrección automática; donante crudo conservado. |
| AT-06 | [AIN-09](issues/09-proyeccion.md) | AIN-03, AIN-08 | C y X coherentes; W local recalculado; no crear S/T ni tocar otro AS; diff PW explícito. |
| AT-07 | [AIN-10](issues/10-adaptaciones.md) | AIN-09 | Huellas conservadas, adaptación dura, stop retirado, no crear lane; conflicto si sin transformación. |
| AT-08 | [AIN-08](issues/08-lanes-props.md) | AIN-09 | Sin aumento W, huella y anfitrión; huérfano retenido y bloquea ficha afectada. |
| AT-09 | [AIN-18](issues/18-familias.md) | AIN-07, AIN-09, AIN-10, AIN-12, AIN-14, AIN-15 | Estado/condición exactos, exclusiones y mod no nativo; caso ciclovía curva sin serpentear permitido y Bicycle Both excluido. |
| AT-10 | [AIN-12](issues/12-apoyos-monorrail.md) | AIN-11 | Sin imponer 64×12 universal, sin nodos físicos internos; Double Length no dos tableros; no prueba juego. |
| AT-11 | [AIN-20](issues/20-equivalencia.md) | AIN-17, AIN-19 | Compartir GeometryRevision, evaluar AS distinto; desconocido no igual; cambio no propaga. |
| AT-12 | [AIN-17](issues/17-catalogo-identidad.md) | AIN-01, AIN-18 | AS inmutable, alias/colisión, PE+US explícito, no publicación renombrada automáticamente. |
| AT-13 | [AIN-16](issues/16-donantes-economia.md) | AIN-02, AIN-15 | Estados distintos; DLC no inferido; escala UI hipotética no aplicada. |
| AT-14 | [AIN-01](issues/01-primer-candidato.md) | AIN-27, AIN-29 | Datos e historial íntegros; operación fallida no aplica parcialmente; copia previa a migración. |
| AT-15 | [AIN-27](issues/27-json.md) | AIN-30 | Conserva precisión, revisiones, relaciones/faltantes; versión incompatible diagnosticada sin destruir maestro. |
| AT-16 | [AIN-29](issues/29-excel-import.md) | AIN-28, AIN-30 | Diff previo, lote válido atómico; conflicto obsoleto/derivado no autoridad, no modificación parcial. |
| AT-17 | [AIN-31](issues/31-exportacion-lote.md) | AIN-22, AIN-24, AIN-25, AIN-27, AIN-28, AIN-30 | Manifiesto coherente, archivos relativos, formato real y diagnóstico; PNG/SVG técnico, XLSX/CSV/JSON; sin CRP. |
| AT-18 | [AIN-24](issues/24-tooltip-road.md) | AIN-22, AIN-23 | Misma semántica, tamaño nativo 109×100/492×147, transparencia thumbnail, sin overlays/velocidad/nivel; snapshot válido 1×1. |
| AT-19 | [AIN-24](issues/24-tooltip-road.md) | AIN-23 | Función, orden, dirección y distintivos reconocibles; conflicto reportado si no cabe; no modificar medidas. |
| AT-20 | [AIN-25](issues/25-imagenes-no-viales.md) | AIN-07, AIN-19 | Plantilla pertinente, fuente conocida o pendiente, encuadre sin recorte/deformación/origen alterado; no W vial inventado. |
| AT-21 | [AIN-26](issues/26-revisiones-regeneracion.md) | AIN-20, AIN-30 | Invalidar solo salidas/criterios afectados, conservar revisión publicada y overrides trazables. |
| AT-22 | [AIN-30](issues/30-produccion.md) | AIN-21, AIN-31 | Guardable/export diagnóstico; promoción afectada bloqueada; no aplica no error; geometría válida no certificar CS1. |
| AT-23 | [AIN-30](issues/30-produccion.md) | AIN-26, AIN-31 | Rechazada según requisitos; evidencia real de revisión exacta permite registro manual, sin subida automática. |
| AT-24 | [AIN-32](issues/32-flujo-windows.md) | AIN-01, AIN-02, AIN-03, AIN-04, AIN-05, AIN-06, AIN-07, AIN-08, AIN-09, AIN-10, AIN-11, AIN-12, AIN-13, AIN-14, AIN-15, AIN-16, AIN-17, AIN-18, AIN-19, AIN-20, AIN-21, AIN-22, AIN-23, AIN-24, AIN-25, AIN-26, AIN-27, AIN-28, AIN-29, AIN-30, AIN-31 | Edición numérica y sincronía frontal/planta, flechas/modos/inspector, diff PW/Excel, selección/lote, reapertura sin servidor. |

## P101 → propietario (verificación completa AIN-18)

| Fila | Estado | Ticket |
|---|---|---|
| P101.01 | No | [AIN-14](issues/14-p101-car-bici.md) |
| P101.02 | Condicionado | [AIN-15](issues/15-p101-transporte.md) |
| P101.03 | TM:PE | [AIN-15](issues/15-p101-transporte.md) |
| P101.04 | TM:PE | [AIN-15](issues/15-p101-transporte.md) |
| P101.05 | Condicionado | [AIN-14](issues/14-p101-car-bici.md) |
| P101.06 | Sí | [AIN-14](issues/14-p101-car-bici.md) |
| P101.07 | TM:PE | [AIN-15](issues/15-p101-transporte.md) |
| P101.08 | TM:PE | [AIN-15](issues/15-p101-transporte.md) |
| P101.09 | TM:PE | [AIN-15](issues/15-p101-transporte.md) |
| P101.10 | No | [AIN-15](issues/15-p101-transporte.md) |
| P101.11 | Sí | [AIN-14](issues/14-p101-car-bici.md) |
| P101.12 | No | [AIN-14](issues/14-p101-car-bici.md) |
| P101.13 | Sí | [AIN-14](issues/14-p101-car-bici.md) |
| P101.14 | Sí | [AIN-14](issues/14-p101-car-bici.md) |
| P101.15 | Condicionado | [AIN-14](issues/14-p101-car-bici.md) |
| P101.16 | Condicionado | [AIN-14](issues/14-p101-car-bici.md) |
| P101.17 | No | [AIN-14](issues/14-p101-car-bici.md) |
| P101.18 | Condicionado | [AIN-14](issues/14-p101-car-bici.md) |
| P101.19 | No | [AIN-14](issues/14-p101-car-bici.md) |
| P101.20 | Visual | [AIN-14](issues/14-p101-car-bici.md) |
| P101.21 | TM:PE | [AIN-15](issues/15-p101-transporte.md) |
| P101.22 | TM:PE | [AIN-15](issues/15-p101-transporte.md) |
| P101.23 | Condicionado | [AIN-15](issues/15-p101-transporte.md) |
| P101.24 | Mod + nodos | [AIN-15](issues/15-p101-transporte.md) |
| P101.25 | Sí | [AIN-15](issues/15-p101-transporte.md) |
| P101.26 | Sí | [AIN-15](issues/15-p101-transporte.md) |
| P101.27 | Condicionado | [AIN-15](issues/15-p101-transporte.md) |
| P101.28 | Sí | [AIN-15](issues/15-p101-transporte.md) |
| P101.29 | TM:PE | [AIN-15](issues/15-p101-transporte.md) |
| P101.30 | Sí | [AIN-12](issues/12-apoyos-monorrail.md) |
| P101.31 | Condicionado | [AIN-15](issues/15-p101-transporte.md) |
| P101.32 | Edificio requerido | [AIN-15](issues/15-p101-transporte.md) |
| P101.33 | Sí | [AIN-10](issues/10-adaptaciones.md) |
| P101.34 | Sí | [AIN-10](issues/10-adaptaciones.md) |
| P101.35 | No | [AIN-09](issues/09-proyeccion.md) |
| P101.36 | No | [AIN-07](issues/07-biblioteca-auxiliar.md) |
