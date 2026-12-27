# Cotejo individual US-001–097 — propuesta de consolidación

Base literal: ../AIN_SPEC_v1.0.md. P: decisiones recuperadas en COTEJO_P01_P22.md y COTEJO_P23_P195.md. Los enlaces UX por propietario son candidatos de contraste, no equivalencia semántica. M conserva CA, A añade obligación propuesta, R corrige alcance o ejes. No se altera SPEC histórica ni autorización de implementación. Los requisitos complementarios sin US histórica y los AT se auditan después.

## US-001 — A
- Propietario histórico en revisión UX: AIN-17.
- Historia original: Como curador, quiero consultar y filtrar el catálogo único por división, familia, región, variante, estado, DLC y colección, para localizar diseños sin replicarlos.
- CA original: Un asset con dos membresías conserva un solo AS; los filtros devuelven la misma revisión.
- Decisiones de contraste: P55,P54.
- UX candidatas según matriz: UX-02, UX-03, UX-47, UX-48, UX-89, UX-101.
- Disposición y criterio propuesto: Filtrar las cuatro divisiones y distinguir las cinco familias de editor sin duplicar AS.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-002 — A
- Propietario histórico en revisión UX: AIN-18.
- Historia original: Como curador, quiero crear candidatos en las cuatro divisiones Roads, Auxiliary Networks, Props, Decals, para cubrir el alcance ratificado.
- CA original: Las 36 filas de la matriz WF-10 son evaluables; piezas BuildingInfo no se fuerzan a PropInfo.
- Decisiones de contraste: P54,P55,P56.
- UX candidatas según matriz: UX-17.
- Disposición y criterio propuesto: Crear candidatos de las familias ratificadas con contrato AI propio; no imponer geometría vial a auxiliares.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-003 — M
- Propietario histórico en revisión UX: AIN-01.
- Historia original: Como curador, quiero asignar un ID AS global permanente, para mantener identidad a lo largo del tiempo.
- CA original: Cambiar nombre, W, región o código no cambia AS; no reutilizar IDs retirados.
- Decisiones de contraste: P53,P154.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar identidad AS; identidad de recurso es distinta y no sustituye AS.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-004 — A
- Propietario histórico en revisión UX: AIN-17.
- Historia original: Como curador, quiero generar y editar código descriptivo y alias, para reconocer configuraciones sin usar nombres como clave.
- CA original: Colisiones se detectan, alias conservados; no deduplicar por código.
- Decisiones de contraste: P23,P24,P58.
- UX candidatas según matriz: UX-02, UX-03, UX-47, UX-48, UX-89, UX-101.
- Disposición y criterio propuesto: Distinguir asimetría por carriles y descriptores de otros componentes; conservar gramática WF-04.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-005 — A
- Propietario histórico en revisión UX: AIN-17.
- Historia original: Como curador, quiero nombrar en inglés títulos y descripciones Workshop, para publicar contenido reconocible.
- CA original: AIN y regiones ordenadas con +; W físico condicional en título, siempre en código/ficha/imágenes de roads; no renombrar publicación automáticamente.
- Decisiones de contraste: P58,P44.
- UX candidatas según matriz: UX-02, UX-03, UX-47, UX-48, UX-89, UX-101.
- Disposición y criterio propuesto: Aplicar W físico en roads según WF-04; no inventar códigos dimensionales no viales.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-006 — A
- Propietario histórico en revisión UX: AIN-17.
- Historia original: Como curador, quiero asociar regiones acreditadas y colecciones N:M, para reutilizar contenido compatible.
- CA original: PE+US explícito, EU solo documentado; SHARED ambiguo no permitido; colección no crea otro asset.
- Decisiones de contraste: P25.
- UX candidatas según matriz: UX-02, UX-03, UX-47, UX-48, UX-89, UX-101.
- Disposición y criterio propuesto: Registrar Design Region, Signage Style, Marking Style, Driving Side y Measurement System independientemente.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-007 — M
- Propietario histórico en revisión UX: AIN-20.
- Historia original: Como curador, quiero comparar D/E/G/F/V y ficha técnica, para evitar duplicados y falsas equivalencias.
- CA original: Cada eje indica igual/diferente/no acreditado/no aplica; W igual no implica G igual.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar comparación D/E/G/F/V; no inferir equivalencia por perfil visual.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-008 — A
- Propietario histórico en revisión UX: AIN-20.
- Historia original: Como curador, quiero reutilizar una revisión geométrica sin copiar todo el asset, para evitar redundancia.
- CA original: G igual permite referencia; diferencias F/V relevantes se conservan; edición no cambia otro AS sin adopción expresa.
- Decisiones de contraste: P135,P155.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Referenciar revisiones concretas sin modificar otros AS ni recursos compartidos implícitamente.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-009 — M
- Propietario histórico en revisión UX: AIN-18.
- Historia original: Como curador, quiero priorizar Standard y variantes N/W útiles, para evitar producto cartesiano.
- CA original: N/S/W contextual con evidencia, no por W total o número de carriles; no tripleta obligatoria.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-17.
- Disposición y criterio propuesto: No extender N/S/W a familias sin evidencia.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-010 — A
- Propietario histórico en revisión UX: AIN-16.
- Historia original: Como curador, quiero seleccionar donantes por función, AI, nivel y magnitud, para usar referencias adecuadas.
- CA original: Nombre exacto, nivel, alcance, diferencia y evidencia visibles; None del dump no acredita base game.
- Decisiones de contraste: P43,P136.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Distinguir familia, AI y shader al seleccionar donante; no inferir uno del otro.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-011 — M
- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como curador, quiero distinguir DLC de autoría, servicio, recurso y ejecución, para publicar requisitos correctos.
- CA original: DLC específicos por asset y edificio; desconocido distinto de ninguno; filtro base game solo acreditado.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar distinción de dependencias; complementar inventario en producción.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-012 — M
- Propietario histórico en revisión UX: AIN-18.
- Historia original: Como curador, quiero registrar candidatos, descartes y diferimientos, para conservar decisiones sin inflar catálogo.
- CA original: Motivo visible; catálogo histórico 112 no se importa como aprobado; réplicas exactas JP y nuevas corsie IT diferidas.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-17.
- Disposición y criterio propuesto: Conservar descartes y diferimientos históricos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-013 — A
- Propietario histórico en revisión UX: AIN-18.
- Historia original: Como curador, quiero distinguir jerarquía real, clase constructiva y categoría UI, para clasificar sin confundir función y apariencia.
- CA original: Avenue no equivale automáticamente a arterial; gravel no es tipo de lane.
- Decisiones de contraste: P31,P40,P55.
- UX candidatas según matriz: UX-17.
- Disposición y criterio propuesto: Separar clasificación por familia, perfil, función y acabado donde corresponda.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-014 — M
- Propietario histórico en revisión UX: AIN-03.
- Historia original: Como autor, quiero editar numéricamente franjas con inserción por zona y orden físico, para construir secciones coherentes.
- CA original: Añadir, borrar, mover, modificar desde tabla/vista; frontal y planta sincronizados; no usar píxeles como autoridad.
- Decisiones de contraste: P61,P73,P165.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar alcance AIN-03; Undo/Redo y edición múltiple se especifican aparte en AIN-S03.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-015 — R
- Propietario histórico en revisión UX: AIN-03.
- Historia original: Como autor, quiero consultar W/HW/PW/C y X exactos, para obtener medidas para Asset Editor.
- CA original: W=2HW=C+2PW; bordes ±HW; límites PW simétricos; centro de cada componente derivado de orden y ancho.
- Decisiones de contraste: P54.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Aplicar ecuaciones únicamente al dominio vial pertinente; cinco editores con lógica propia.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-016 — M
- Propietario histórico en revisión UX: AIN-02.
- Historia original: Como autor, quiero conservar precisión original y adaptar nominales, para no perder evidencia.
- CA original: 3.75→3.7 m, 2×1.25→2×1.2=2.4 si se elige truncamiento; no redondear X, HW, PW calculado ni sumas; no afirmar conformidad IT.
- Decisiones de contraste: P64.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: No reabrir AIN-02 sin incompatibilidad concreta.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-017 — M
- Propietario histórico en revisión UX: AIN-04.
- Historia original: Como autor, quiero diseñar Ground zonable bilateral modular, para ajustar a cuadrícula CS1.
- CA original: W8–64 múltiplo de 8; W8 condicionado, W16–40 principales, W48–64 justificados; gravel 10/12 es excepción acreditada.
- Decisiones de contraste: P54.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar modularidad de Roads Ground zonable; no extrapolar a auxiliares.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-018 — M
- Propietario histórico en revisión UX: AIN-04.
- Historia original: Como autor, quiero separar W físico de ancho efectivo de zoning gravel, para representar su caso particular.
- CA original: W10/HW5/zoning12; otros módulos gravel no se extrapolan sin evidencia.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar excepción gravel acreditada.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-019 — A
- Propietario histórico en revisión UX: AIN-05.
- Historia original: Como autor, quiero diseñar carreteras no zonables por función, para usar anchos libres coherentes.
- CA original: W8–64 no exige múltiplo de 8; no crear duplicado urbano solo por quitar zoning; unilateral opcional/mod.
- Decisiones de contraste: P74.
- UX candidatas según matriz: UX-12, UX-42, UX-92.
- Disposición y criterio propuesto: Distinguir Free Width y Fixed Width sin alterar restricciones de cabida.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-020 — A
- Propietario histórico en revisión UX: AIN-05.
- Historia original: Como autor, quiero ver W objetivo y propuestas de ajuste, para resolver sobrantes deliberadamente.
- CA original: Aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último; nunca ajustar carril automáticamente; aplicar explícitamente.
- Decisiones de contraste: P74.
- UX candidatas según matriz: UX-12, UX-42, UX-92.
- Disposición y criterio propuesto: Mostrar modo y ancho objetivo; ajustes explícitos sin modificar carriles automáticamente.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-021 — A
- Propietario histórico en revisión UX: AIN-03.
- Historia original: Como autor, quiero editar contenido asimétrico dentro de límites simétricos, para diseñar carriles y laterales distintos.
- CA original: PW izquierdo/derecho de igual ancho, contenido diferente permitido; X=0 no tiene que ser eje de tráfico.
- Decisiones de contraste: P23,P24,P142,P165.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar límites viales; distinguir asimetría funcional y física en ampliación posterior, no ampliar AIN-03.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-022 — M
- Propietario histórico en revisión UX: AIN-04.
- Historia original: Como autor, quiero ubicar arcenes y parking paralelo en C, para respetar estándar AIN.
- CA original: Lane y franja de parking íntegros en C; arcén pertenece a C; TWLTL no añade lane de circulación.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar regla C de parking y arcenes viales.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-023 — M
- Propietario histórico en revisión UX: AIN-03.
- Historia original: Como autor, quiero distinguir ancho físico, útil, resguardo y marca, para evitar doble conteo.
- CA original: Partición física sin solape; pieza cruzando zona desglosada; bordillo integrado y marcas lineales sin ancho propio.
- Decisiones de contraste: P165.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar partición física y alcance AIN-03.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-024 — M
- Propietario histórico en revisión UX: AIN-05.
- Historia original: Como autor, quiero aplicar ancho vehicular nominal uniforme, para mantener configuración coherente.
- CA original: Todos los carriles vehiculares incluidos auxiliares y bus/trolley/tram integrados iguales o candidato incompatible; fuentes mixtas intactas.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-12, UX-42, UX-92.
- Disposición y criterio propuesto: Conservar uniformidad vehicular en ámbito vial.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-025 — A
- Propietario histórico en revisión UX: AIN-05.
- Historia original: Como autor, quiero crear asimetrías, calzadas independientes y rampas, para cubrir redes útiles.
- CA original: Hasta 4 carriles por sentido habitual, 6 especial, superiores justificados; sin cambiar ancho por número de lanes; barrera en rampas asimétricas evaluable.
- Decisiones de contraste: P142.
- UX candidatas según matriz: UX-12, UX-42, UX-92.
- Disposición y criterio propuesto: Distinguir reflexión física de inversión funcional al derivar rampas y asimetrías.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-026 — M
- Propietario histórico en revisión UX: AIN-04.
- Historia original: Como autor, quiero configurar W8 excepcional, para aprovechar calles estrechas útiles.
- CA original: Bici o sentido único con parking unilateral evaluables; sin relajar PW ni cabida; si no cabe, diagnosticar y sugerir W16.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar cabida y diagnóstico W8.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-027 — M
- Propietario histórico en revisión UX: AIN-06.
- Historia original: Como autor, quiero seleccionar tipología con bordillo, autopista, gravel o pavimentada sin bordillo, para separar sección y superficie.
- CA original: Material y tipología independientes de zoning/familia; PW fijo autopista solo donde aplica.
- Decisiones de contraste: P54.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar tipologías viales y ámbito PW.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-028 — R
- Propietario histórico en revisión UX: AIN-06.
- Historia original: Como autor, quiero ver bordillos y alturas físicas, para entender el desnivel real.
- CA original: h ordinaria fija 0.15; acera/mediana elevada Y0, calzada/parking/mediana pintada −0.15; bici Y0; no convertir a VerticalOffset nativo.
- Decisiones de contraste: P122.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Sustituir Y vertical por Z vertical en CA; conservar alturas y VerticalOffset separado.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-029 — R
- Propietario histórico en revisión UX: AIN-06.
- Historia original: Como autor, quiero distinguir superficie sin bordillo y gravel, para mantener representación correcta.
- CA original: Autopista y pavimentada sin bordillo base Y0; gravel superficie completa Y0, dos carriles ordinarios; >2 documentado.
- Decisiones de contraste: P122.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Sustituir Y0 por Z0 en CA; conservar superficies y excepciones.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-030 — M
- Propietario histórico en revisión UX: AIN-06.
- Historia original: Como autor, quiero usar separadores ciclistas y medianas físicas o pintadas, para representar su función real.
- CA original: Separador físico ocupa ancho; mediana pintada no lane; marca lineal no aumenta W.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar ocupación física y marcas sin doble conteo.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-031 — R
- Propietario histórico en revisión UX: AIN-09.
- Historia original: Como autor, quiero editar C exclusivamente en Ground, para mantener coherencia por elevación.
- CA original: Cambio de C se proyecta automáticamente a niveles existentes del mismo asset; C bloqueada allí; no crear niveles nuevos.
- Decisiones de contraste: P54,P75.
- UX candidatas según matriz: UX-13, UX-32, UX-43, UX-56, UX-84.
- Disposición y criterio propuesto: Limitar propagación de C a niveles existentes del mismo asset vial; comparación visual posterior.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-032 — R
- Propietario histórico en revisión UX: AIN-09.
- Historia original: Como autor, quiero ajustar PW local simétrico y previsualizar adaptación, para preservar diferencias por nivel.
- CA original: PW>0 en todos; G/S≥1.5, autopista G/S=1.5; E/B/T sin mínimo numérico adicional; W=C+2PW recalculado.
- Decisiones de contraste: P54,P46,P75.
- UX candidatas según matriz: UX-13, UX-32, UX-43, UX-56, UX-84.
- Disposición y criterio propuesto: Limitar PW y ecuación a Roads; PW no interviene en cálculos de Quays/Flood Walls/Canals salvo evidencia.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-033 — A
- Propietario histórico en revisión UX: AIN-09.
- Historia original: Como autor, quiero conservar parámetros compartidos por rol explícito, para evitar copias erróneas.
- CA original: No emparejar por índice; campos consultados WF-05 compartidos; offsets, AI, speed, flags y props no se heredan por esa sola regla.
- Decisiones de contraste: P75,P115.
- UX candidatas según matriz: UX-13, UX-32, UX-43, UX-56, UX-84.
- Disposición y criterio propuesto: Mostrar parámetros compartidos y excepciones por elevación sin emparejar por índice.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-034 — M
- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero adaptar vegetación al pasar a derivados, para evitar componentes incompatibles.
- CA original: Sin césped/árboles dentro de sección E/B/S/T; reemplazo duro compatible conserva huella; terreno exterior no afectado; diagnóstico si falta solución.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar adaptación de vegetación vial por nivel.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-035 — M
- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero eliminar función de parada en derivados, para mantener regla Ground-only.
- CA original: Conservar huella de andén/isla/bahía, retirar stop y props exclusivos; no borrar transporte ni convertir bahía automáticamente en lane.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar stops Ground-only y huella en derivados.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-036 — M
- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero conservar funciones de circulación compatibles E/B/S/T, para diseñar continuidad útil.
- CA original: Parking C, peatón y bici admisibles según candidato; si falta espacio/protección, diagnóstico o no habilitar nivel.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar compatibilidad condicionada de circulación.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-037 — M
- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero elegir superficies laterales por nivel, para usar estética Map Theme.
- CA original: Autopista Ground grava, E/B/S pavement predeterminado; T según diseño; no material de hormigón fijo por defecto.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar superficies por nivel y Map Theme.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-038 — M
- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero adaptar gravel en niveles permitidos, para no copiar superficie de Ground.
- CA original: Madera E/B candidata, hormigón/asfalto justificados; S/T excepcionales con evidencia; estructura no equivale a rodadura.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar gravel condicionado por evidencia.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-039 — M
- Propietario histórico en revisión UX: AIN-11.
- Historia original: Como autor, quiero modelar Slope como trinchera de muros laterales, para representar la transición automática de túnel.
- CA original: Un único segmento automático sin nodos físicos internos; conservar recursos de nodo de donantes; portal simple/doble/separado condicionado.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar Slope automático de segmento único.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-040 — R
- Propietario histórico en revisión UX: AIN-11.
- Historia original: Como autor, quiero referenciar perfiles longitudinales y ejemplos Slope, para no universalizar un modelo.
- CA original: AAH W8, Bézier 64×12 m como referencia, no regla de pendiente/longitud/gálibo ni PW deducido.
- Decisiones de contraste: P122.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Perfil longitudinal YZ; ejemplo AAH sigue siendo referencia no universal.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-041 — A
- Propietario histórico en revisión UX: AIN-12A.
- Historia original: Como autor, quiero seleccionar soporte E/B por espacio y contexto, para diseñar puentes y viaductos.
- CA original: Central, pareado, pórtico, cabezal y estribo; bounds no prueban huella, colisión ni gálibo; cables/arcos según contexto sin umbral inventado.
- Decisiones de contraste: P150.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Distinguir soporte físico de Pillar y Middle Pillar nativos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-042 — M
- Propietario histórico en revisión UX: AIN-12B.
- Historia original: Como autor, quiero colocar monorraíl integrado centrado, para resolver soportes sin invadir otros modos.
- CA original: Eje X0, central si cabe o pórtico lateral; conflicto si falta espacio; Ground/E/B, sin S/T.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar monorraíl centrado y restricciones de nivel.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-043 — A
- Propietario histórico en revisión UX: AIN-12C.
- Historia original: Como autor, quiero considerar pilar Doubledecker básico opcional, para facilitar redes superpuestas con mods.
- CA original: No generar segunda red automática; distinguir Double Length de Doubledecker; dimensiones pendientes.
- Decisiones de contraste: P151.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Registrar Double Decker como configuración estructural independiente, no Double Length ni segunda red automática.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-044 — M
- Propietario histórico en revisión UX: AIN-11.
- Historia original: Como autor, quiero registrar paredes, techo, pasillo técnico y gálibo Tunnel, para no confundir datos estructurales y tránsito.
- CA original: Pasillo técnico no equivale a acera funcional; campos crudos separados; dato faltante visible.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar datos estructurales y tránsito separados.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-045 — A
- Propietario histórico en revisión UX: AIN-13.
- Historia original: Como autor, quiero documentar extremos y compatibilidad de nivel, para evitar prometer nodos funcionales.
- CA original: Matriz por familia/nivel existente, W/PW/continuidad/barreras/apoyos; C igual no prueba conexión.
- Decisiones de contraste: P139,P140,P141.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Relacionar extremos con definiciones Segment/Node y condiciones nativas sin prometer conexión.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-046 — A
- Propietario histórico en revisión UX: AIN-08B.
- Historia original: Como autor, quiero separar franjas físicas, lanes y overlays, para representar transporte compartido.
- CA original: Tram+vehículo pueden superponerse con evidencia sin sumar ancho; capas y roles visibles.
- Decisiones de contraste: P105,P106.
- UX candidatas según matriz: UX-29, UX-36, UX-50, UX-55.
- Disposición y criterio propuesto: Mostrar capas física y funcional independientes; conservar superposición acreditada.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-047 — A
- Propietario histórico en revisión UX: AIN-08A.
- Historia original: Como autor, quiero editar parámetros de lane y categorías, para generar ficha manual exacta.
- CA original: Tipo, vehículos, dirección, X, width, VerticalOffset, speed, selectores y Allow Connect cuando documentados; Mixed no inferido.
- Decisiones de contraste: P85,P86,P88.
- UX candidatas según matriz: UX-29, UX-36, UX-50, UX-55.
- Disposición y criterio propuesto: Consultar propiedades de lane por contexto y procedencia; no inventar selectores.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-048 — R
- Propietario histórico en revisión UX: AIN-10.
- Historia original: Como autor, quiero registrar stop type, offset y plataforma central, para conservar evidencia nativa de andenes.
- CA original: Medium Road Tram peatones 2/3: 0/true; lane 10: 0/false; no inferir por otros assets ni heredar stops a derivados.
- Decisiones de contraste: P92,P164.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar ejemplos Medium Road Tram; disponibilidad universal de Center Platform no acreditada; no inferir por AI o lane.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-049 — M
- Propietario histórico en revisión UX: AIN-14.
- Historia original: Como autor, quiero usar carriles ordinarios sin Car Both único, para evitar configuración excluida.
- CA original: P101.01 no permitido; caso Pit Lane fuente intacta; 2+1 alternancia longitudinal no reversibilidad temporal.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar exclusión Car Both y distinción temporal.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-050 — M
- Propietario histórico en revisión UX: AIN-14.
- Historia original: Como autor, quiero diseñar ciclovías bilaterales/centrales/contraflujo, para cubrir configuraciones admisibles.
- CA original: Dos lanes unidireccionales para doble sentido; Bicycle Both excluido; mediana sin serpentear dentro del segmento recto o curvo.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar Bicycle Both excluido y trazado de mediana.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-051 — M
- Propietario histórico en revisión UX: AIN-14.
- Historia original: Como autor, quiero representar coche+bici o bus+bici condicionado, para no ocultar conflictos de velocidad.
- CA original: Preferir lane bici separado en franja compartida; bus+bici condiciones no inferidas; no prometer eliminar atascos.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar condiciones de uso compartido sin promesas de tráfico.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-052 — M
- Propietario histórico en revisión UX: AIN-14.
- Historia original: Como autor, quiero distinguir marcas ciclistas no funcionales, para evitar falsas prioridades.
- CA original: Schutzstreifen funcional y bike box funcional excluidos; parada sobre bici visual con clipping; isla con desvío posterior excluida.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar distinción marca visual y función.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-053 — M
- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como autor, quiero crear BRT con plataforma central y sobrepaso separado, para representar configuraciones útiles.
- CA original: Acceso peatonal y puertas compatibles; bahía y carril adyacente; no sobrepaso dinámico en mismo lane; COSAC genérico no réplica.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar BRT genérico y sobrepaso separado.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-054 — M
- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como autor, quiero representar bus/tram/trolley/taxi según permisos, para evitar atribuciones nativas falsas.
- CA original: Bus-only nativo, plataforma bus/tram admitida; taxi-only, bus+taxi exclusivo y trolley-only fuera depósito requieren TM:PE.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar permisos y dependencias mod acreditadas.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-055 — M
- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como autor, quiero registrar acceso peatonal restringido y emergencias, para documentar condiciones DLC.
- CA original: Plazas & Promenades con políticas de distrito y variantes de transporte específicas; fuera de zona especial restricciones mediante TM:PE.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar condiciones DLC y distrito.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-056 — M
- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como autor, quiero documentar manejos de conexiones y prioridad, para separar geometría y control de tráfico.
- CA original: Managed lanes, incorporación selectiva, auxiliar en nodo TM:PE; bus-priority con giro requiere mod+nodos; bahía emergencia funcional no admitida.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar distinción geometría/control y dependencias mod.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-057 — A
- Propietario histórico en revisión UX: AIN-14.
- Historia original: Como autor, quiero registrar LHT/RHT como alcance, para no duplicar ni espejar sin evidencia.
- CA original: Inversión por mapa, no segmento; no garantizar props/marcas correctos; espejo explícito y comprobable.
- Decisiones de contraste: P25,P142.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Driving Side independiente; distinguir inversión funcional, reflexión física, mesh y orientación nativa.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-058 — A
- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como autor, quiero distinguir red y edificio requerido, para no anunciar servicio inexistente.
- CA original: Peaje funcional y parada taxi especializada requieren edificio; DLC específico pendiente si no se conoce.
- Decisiones de contraste: P26,P27.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Diseñar Embedded Buildings independientemente de su asignación a Networks; conservar dependencias de servicio.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-059 — M
- Propietario histórico en revisión UX: AIN-07A.
- Historia original: Como autor, quiero clasificar función de barreras/muros, para no atribuir física autónoma.
- CA original: Ruido parametrizado en network; muro independiente no excava; no certificar efecto de malla.
- Decisiones de contraste: P31.
- UX candidatas según matriz: UX-15, UX-16, UX-28, UX-35, UX-37, UX-91.
- Disposición y criterio propuesto: Conservar función de barreras y ausencia de física autónoma; no confundir con Quays/Flood Walls.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-060 — A
- Propietario histórico en revisión UX: AIN-07A.
- Historia original: Como autor, quiero reutilizar definiciones de componentes y sus colocaciones, para editar sin duplicar biblioteca.
- CA original: Separar tipo, subtipo, definición/revisión, instancia, fuente y anfitrión.
- Decisiones de contraste: P152,P154,P155,P156.
- UX candidatas según matriz: UX-15, UX-16, UX-28, UX-35, UX-37, UX-91.
- Disposición y criterio propuesto: Separar recurso, colocación, condición y preset; identidad y versión independientes de archivo.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-061 — M
- Propietario histórico en revisión UX: AIN-07A.
- Historia original: Como autor, quiero colocar barreras centrales, laterales o peatonales desde editor, para usar perfiles documentados.
- CA original: Ancho/alto/longitud/huella/resguardo por perfil; si desconocidos, pendiente; no ancho universal.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-15, UX-16, UX-28, UX-35, UX-37, UX-91.
- Disposición y criterio propuesto: Conservar dimensiones por perfil y faltantes explícitos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-062 — A
- Propietario histórico en revisión UX: AIN-07B.
- Historia original: Como autor, quiero diseñar redes auxiliares de barreras, vallas, muros o pantallas, para publicar complementos independientes.
- CA original: Un nivel, W<8 admisible, PW y modularidad vial no aplican; sin rangos nuevos inventados.
- Decisiones de contraste: P29,P34,P35,P39,P54,P55.
- UX candidatas según matriz: UX-69.
- Disposición y criterio propuesto: Incorporar familias auxiliares con contratos propios; no universalizar un nivel o W<8 a nuevas familias sin evidencia.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-063 — A
- Propietario histórico en revisión UX: AIN-08C.
- Historia original: Como autor, quiero añadir lane auxiliar de props bajo demanda, para representar mobiliario real.
- CA original: No sumar ancho; múltiples props, X/Y/Z, giro, repetición, flags, lane anfitrión; huella preserva paso útil.
- Decisiones de contraste: P85,P122,P152,P153.
- UX candidatas según matriz: UX-01, UX-25, UX-31, UX-38, UX-40, UX-52, UX-53, UX-62, UX-96.
- Disposición y criterio propuesto: Usar ejes X transversal Y longitudinal Z vertical; distinguir recurso, colocación, condición y preset y flags nativos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-064 — A
- Propietario histórico en revisión UX: AIN-09.
- Historia original: Como autor, quiero resolver huérfanos tras cambios Ground, para no perder configuraciones locales.
- CA original: Conservar pendiente de reasignación/eliminación explícita; impedir ficha final afectada hasta resolver.
- Decisiones de contraste: P75,P115.
- UX candidatas según matriz: UX-13, UX-32, UX-43, UX-56, UX-84.
- Disposición y criterio propuesto: Mostrar excepción local y reasignación explícita en comparación de elevaciones.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-065 — M
- Propietario histórico en revisión UX: AIN-19F.
- Historia original: Como autor, quiero distinguir árbol dinámico y prop fijo, para mantener núcleo vanilla.
- CA original: Solo árboles sustitución dinámica nativa; otros props requieren mod; variante fija si justificada.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-30, UX-39.
- Disposición y criterio propuesto: Conservar distinción árbol dinámico y prop fijo; producción de recursos se complementa aparte.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-066 — A
- Propietario histórico en revisión UX: AIN-19F.
- Historia original: Como autor, quiero diseñar marcas y recursos visuales coherentes, para separar representación y mecánica.
- CA original: Decals puntuales, marcas longitudinales integradas o IMT voluntario; registrar material, shader, máscaras, UV/tiling, mallas y flags por pieza/nivel.
- Decisiones de contraste: P143,P144,P145,P146,P147,P148,P164.
- UX candidatas según matriz: UX-30, UX-39.
- Disposición y criterio propuesto: Registrar perfiles shader/versiones, canales, Main/LOD y Vertex Paint; marcas longitudinales _d; no exigir _c/_i en meshes Networks ni editar UV/texturas; reglas no acreditadas pendientes.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-067 — A
- Propietario histórico en revisión UX: AIN-21A.
- Historia original: Como autor, quiero consultar ficha transversal y ficha manual separadas, para preparar trabajo del editor.
- CA original: Ficha incluye medidas por nivel, AI/donante, lanes, props, estructuras, valores y evidencia según tipo; sin fabricar parámetros desconocidos.
- Decisiones de contraste: P158,P163.
- UX candidatas según matriz: UX-22, UX-34.
- Disposición y criterio propuesto: Panel de preparación manual por editor especializado; ficha no equivale a configuración automática ni CRP.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-068 — A
- Propietario histórico en revisión UX: AIN-08A.
- Historia original: Como autor, quiero registrar speed por lane y velocidad real por separado, para no confundir unidades.
- CA original: 50 km/h→1.0 nominal; guardar unidad original y conversión exacta; no inferir límite legal de diseño.
- Decisiones de contraste: P85,P86.
- UX candidatas según matriz: UX-29, UX-36, UX-50, UX-55.
- Disposición y criterio propuesto: Diccionario con unidad original, conversión y procedencia; conservar speed nominal separado.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-069 — M
- Propietario histórico en revisión UX: AIN-16.
- Historia original: Como autor, quiero consultar coste construcción, mantenimiento, Noise Accumulation y Radius, para preparar ficha económica.
- CA original: Raw AI por nivel/magnitud y donante, método y objetivo separados; no confundir radio con dB.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar valores AI crudos y magnitudes económicas/ruido separadas.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-070 — M
- Propietario histórico en revisión UX: AIN-16.
- Historia original: Como autor, quiero estimar mediante donante equivalente o interpolación justificada, para evitar fórmulas arbitrarias.
- CA original: Diferencias observadas y dominio explícitos; si evidencia insuficiente dejar pendiente; no sumar recargos de niveles ni inferir cero.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar dominio y evidencia de estimación.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-071 — M
- Propietario histórico en revisión UX: AIN-16.
- Historia original: Como autor, quiero distinguir valor AI bruto de UI, para no introducir valores erróneos.
- CA original: Hipótesis raw/100 y raw×0.0016 no aplicadas como regla; correspondencia exacta controles editor pendiente.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar hipótesis de conversión sin elevarlas a regla.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-072 — M
- Propietario histórico en revisión UX: AIN-03.
- Historia original: Como autor, quiero seleccionar componentes desde tabla y vistas sincronizadas, para editar de manera intuitiva.
- CA original: Inspector contextual, inserción ordenada, cotas y nivel visibles; cambios coherentes en vistas.
- Decisiones de contraste: P61,P109,P165.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar selección e inspector histórico; inspector avanzado y workspace en unidades posteriores.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-073 — A
- Propietario histórico en revisión UX: AIN-08B.
- Historia original: Como autor, quiero ver flechas grandes y siluetas reconocibles, para identificar funciones y modos.
- CA original: Peatón, árbol, bus, coche, tram, trolley, monorail reconocibles sin cajas genéricas; apilar representación tram+vehículo compartida.
- Decisiones de contraste: P112,P113.
- UX candidatas según matriz: UX-04, UX-05, UX-08, UX-09, UX-24.
- Disposición y criterio propuesto: Conservar siluetas reconocibles; paleta semántica vinculada a calzadas sin HEX definitivos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-074 — A
- Propietario histórico en revisión UX: AIN-08B.
- Historia original: Como autor, quiero activar/desactivar personas, cotas y overlays de edición, para inspeccionar sin contaminar imágenes.
- CA original: Capas de editor no aparecen en PNG CS1; props ordinarios excluidos, distintivos conservados.
- Decisiones de contraste: P105,P106,P110,P111.
- UX candidatas según matriz: UX-04, UX-05, UX-08, UX-09, UX-24.
- Disposición y criterio propuesto: Capas de geometría, función y apariencia independientes; zoom y escala de editor no contaminan exportación.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-075 — A
- Propietario histórico en revisión UX: AIN-23.
- Historia original: Como autor, quiero generar thumbnail axonométrico vanilla-compatible, para identificar asset en juego.
- CA original: PNG 109×100 transparente, sin deformación; semántica común con tooltip.
- Decisiones de contraste: P112,P116.
- UX candidatas según matriz: UX-33, UX-94, UX-97.
- Disposición y criterio propuesto: Conservar dimensiones y transparencia; perfil visual no altera semántica.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-076 — M
- Propietario histórico en revisión UX: AIN-24.
- Historia original: Como autor, quiero generar tooltip frontal y planta corta alineada, para reconocer sección y dirección.
- CA original: PNG 492×147; orden/anchos relativos, separadores físicos y marcas sin duplicar ancho; dos composiciones independientes.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar dimensiones, alineación y composiciones independientes.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-077 — A
- Propietario histórico en revisión UX: AIN-23.
- Historia original: Como autor, quiero reconocer ancho, región, N/S/W y función en ambas imágenes, para distinguir configuraciones.
- CA original: W físico, región/edición y N/S/W ratificada si aplica; sin velocidad o nivel; preservar cantidad/dirección/asimetría y rasgos distintivos.
- Decisiones de contraste: P25,P58,P112.
- UX candidatas según matriz: UX-33, UX-94, UX-97.
- Disposición y criterio propuesto: Distinguir región y estilo; conservar atributos históricos y gramática WF-04.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-078 — M
- Propietario histórico en revisión UX: AIN-24.
- Historia original: Como autor, quiero representar secciones densas, para no excluir vías por tamaño gráfico.
- CA original: 6+6 y pares difíciles legibles, agrupación solo contiguos homogéneos con conteo/dirección; detectar conflicto en vez de ocultar atributos.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar legibilidad y agrupación homogénea.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-079 — A
- Propietario histórico en revisión UX: AIN-25A.
- Historia original: Como autor, quiero generar imágenes de auxiliares con plantilla propia, para mostrar silueta funcional.
- CA original: Axonometría + lateral/longitudinal y perfil si pertinente; no carriles o PW ficticios.
- Decisiones de contraste: P39,P54,P163.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Usar representación específica por familia sin carriles/PW ficticios.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-080 — M
- Propietario histórico en revisión UX: AIN-25E.
- Historia original: Como autor, quiero generar imágenes de props y decals desde referencias, para mantener apariencia real.
- CA original: Imagen/malla/material/patrón/silueta fiable o entrada manual; desconocido no inventado; pareja por asset publicable.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-95.
- Disposición y criterio propuesto: Conservar referencias fiables y ausencia explícita de apariencia desconocida.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-081 — M
- Propietario histórico en revisión UX: AIN-25E.
- Historia original: Como autor, quiero usar preset Blender externo opcional, para encuadrar objetos largos sin alterar origen.
- CA original: Encuadre por extremos proyectados visibles y proporción de salida; poste, brazo y cabezales completos; origen/escala/transform intactos.
- Decisiones de contraste: P134,P138.
- UX candidatas según matriz: UX-95.
- Disposición y criterio propuesto: Conservar preset externo sin transformar origen ni modelado automático.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-082 — A
- Propietario histórico en revisión UX: AIN-26C.
- Historia original: Como autor, quiero previsualizar y regenerar imágenes individuales o por lotes, para mantener salidas vigentes.
- CA original: Preview a tamaño nativo, revisión de plantilla/fuente/asset, aviso de obsolescencia y override excepcional trazable.
- Decisiones de contraste: P119,P161.
- UX candidatas según matriz: UX-18, UX-98, UX-102.
- Disposición y criterio propuesto: Comparar revisiones y regenerar selectivamente salidas obsoletas; conservar override trazable.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-083 — R
- Propietario histórico en revisión UX: AIN-22C.
- Historia original: Como autor, quiero exportar snapshot mínimo y vistas técnicas separadas, para ahorrar espacio sin confundir formatos.
- CA original: Snapshot 1×1 admitido, no preview Workshop; frontal/planta PNG/SVG independientes de zoom/DPI.
- Decisiones de contraste: P122,P137.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Frontal XZ, planta XY, perfil YZ cuando corresponda; preservar snapshot y exportación independiente de DPI.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-084 — M
- Propietario histórico en revisión UX: AIN-01.
- Historia original: Como operador, quiero guardar todo el catálogo en SQLite local, para mantener una autoridad única.
- CA original: Reapertura conserva AS/revisión, geometría, referencias y estados; Excel no es segundo maestro.
- Decisiones de contraste: P64,P135.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar SQLite como autoridad; persistencia de nuevas entidades se añade sin reabrir AIN-01 automáticamente.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-085 — A
- Propietario histórico en revisión UX: AIN-27.
- Historia original: Como operador, quiero exportar JSON versionado, para intercambiar y respaldar datos.
- CA original: Versiones de esquema, catálogo y entidades separadas; importación valida referencias y preserva faltantes.
- Decisiones de contraste: P135,P154,P155.
- UX candidatas según matriz: UX-44, UX-57.
- Disposición y criterio propuesto: Intercambiar entidades y referencias a versiones concretas sin perder faltantes.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-086 — M
- Propietario histórico en revisión UX: AIN-28.
- Historia original: Como operador, quiero exportar XLSX y CSV derivados, para consultar catálogo fuera de la app.
- CA original: Hojas por entidad y vistas aplanadas identificadas; datos derivados no autoridad; revisión de origen incluida.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar exportaciones derivadas no autoritativas.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-087 — M
- Propietario histórico en revisión UX: AIN-29.
- Historia original: Como operador, quiero importar Excel de plantilla controlada, para editar por lote con seguridad.
- CA original: ID/revisión y campos autorizados; diff altas/cambios/conflictos; rechazo de obsoletos/errores y transacción atómica; no fórmulas derivadas como autoridad.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar importación controlada y atómica; no confundir con Undo/Redo.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-088 — M
- Propietario histórico en revisión UX: AIN-01.
- Historia original: Como operador, quiero respaldar antes de migración, para evitar pérdida de datos.
- CA original: Copia previa y migración explícita; histórico y referencias publicadas preservados; sin exigir Git/nube.
- Decisiones de contraste: P64,P79.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar backup de migración; recuperación de borradores pertenece a AIN-S06.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-089 — M
- Propietario histórico en revisión UX: AIN-01.
- Historia original: Como autor, quiero distinguir dato conocido, desconocido, no aplicable y pendiente, para no fabricar valores.
- CA original: Cero/false/None nativo conocido separado de null con motivo; original y adaptación independientes.
- Decisiones de contraste: P64,P85,P86.
- UX candidatas según matriz: UX-01, UX-25, UX-38, UX-62, UX-96.
- Disposición y criterio propuesto: Conservar estados de dato; diccionario y procedencia avanzada se añaden en AIN-S02.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-090 — A
- Propietario histórico en revisión UX: AIN-30A.
- Historia original: Como autor, quiero guardar borrador inválido con diagnóstico, para seguir trabajando sin maquillar errores.
- CA original: Error vinculante o faltante imprescindible bloquea solo salida/promoción afectada; borrador exportable identificado.
- Decisiones de contraste: P76,P114,P159.
- UX candidatas según matriz: UX-14, UX-41, UX-46, UX-58, UX-66, UX-76, UX-104.
- Disposición y criterio propuesto: Diagnósticos navegables y estados de preparación separados; no bloquear por hipótesis nativa.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-091 — M
- Propietario histórico en revisión UX: AIN-02.
- Historia original: Como autor, quiero consultar evidencia y adaptaciones, para entender alcance de conformidad.
- CA original: Fuente, edición, página/tabla, ámbito/fecha/unidad, valor original/exacto/AIN y motivo; submínimos declarados no conformidad exacta.
- Decisiones de contraste: P64,P25.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar evidencia normativa y adaptaciones; perfiles independientes no reabren AIN-02.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-092 — A
- Propietario histórico en revisión UX: AIN-30C.
- Historia original: Como curador, quiero registrar compatibilidad por revisión y nivel, para no propagar observaciones sin prueba.
- CA original: Criterio, fuente, entorno, resultado, límites, DLC/mod/edificio; diseño válido no equivale a juego validado.
- Decisiones de contraste: P159,P160.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Separar preparación, recursos y verificación; vincular evidencia a revisión concreta.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-093 — A
- Propietario histórico en revisión UX: AIN-30A.
- Historia original: Como curador, quiero promover manualmente entre seis estados, para registrar producción real.
- CA original: Requisitos por tipo y revisión; editar/exportar/importar no asciende automáticamente; evidencia de archivo real para Asset creado.
- Decisiones de contraste: P159.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar seis estados históricos sin equipararlos a disponibilidad de recursos o preparación.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-094 — A
- Propietario histórico en revisión UX: AIN-30B.
- Historia original: Como curador, quiero registrar comprobación real en CS1, para identificar revisión verificada.
- CA original: Versión, condiciones, DLC/mods, resultado y evidencia; no validar por cálculo, donante o render.
- Decisiones de contraste: P160,P161.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Verificar revisión exacta y señalar evidencia potencialmente obsoleta tras cambio.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-095 — M
- Propietario histórico en revisión UX: AIN-30C.
- Historia original: Como curador, quiero registrar publicación por colecciones, para conservar historial y alcance.
- CA original: Publicado requiere validación real de esa revisión, referencia real, fecha, versión y dependencias; sin subir desde app.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar publicación manual y validación real de revisión.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-096 — A
- Propietario histórico en revisión UX: AIN-31.
- Historia original: Como curador, quiero exportar asset, selección o colección, para producir entregas reproducibles.
- CA original: Manifiesto con ID/revisión, fecha, versión de plantilla, salida, estado, advertencias y archivos relativos; no CRP.
- Decisiones de contraste: P154,P155,P156,P157.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Distinguir paquete de producción y biblioteca; manifiesto de recursos/versiones e integridad; sin CRP.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

## US-097 — A
- Propietario histórico en revisión UX: AIN-26A.
- Historia original: Como curador, quiero revisar un diseño o metadata sin borrar historial, para preservar publicación anterior.
- CA original: Obsolescencia selectiva de evidencia e imágenes; nueva revisión no certificada por la antigua; no invalidar por cambio irrelevante.
- Decisiones de contraste: P119,P135,P160,P161.
- UX candidatas según matriz: UX-18, UX-98, UX-102.
- Disposición y criterio propuesto: Comparar revisiones y detectar obsolescencia selectiva de verificaciones y recursos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.
