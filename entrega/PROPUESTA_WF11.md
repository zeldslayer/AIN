# WF-11 — Criterios de entrega y registro (propuesta v1.72)

Estado: propuesta histórica v1.72, ratificada íntegramente en v1.73. Ver [resolución vinculante](../tickets/WF-11.md#resolución-hitl-v173--p103p110). Base v1.71. Se conserva la autoridad de CONTEXTO y las adendas vinculantes (WF-04/05/06/07/08/09/10/12/19/20/40, P101 y Slope AAH). No se introducen DDL, formatos físicos obligatorios ni fases específicas de pruebas del editor. No se construyen CRP, aplicación, Excel maestro ni imágenes finales. Se consultó el ZIP v1.71 directamente; no fue necesario volver a extraer addons.zip ni fuentes externas.

## 1. Estados de producción y criterios propuestos

| Estado ya ratificado | Evidencia para registrar la transición (propuesta) |
|---|---|
| Propuesto | Ficha identificada, familia/configuración candidata, procedencia o motivo; faltantes permitidos. |
| Diseño transversal definido | Sección válida según reglas AIN, por niveles aplicables; componentes, roles, dimensiones y posiciones, superficies/alturas y geometría pertinente (auxiliares/props/decals según tipo); referencias y adaptaciones identificadas. No equivale a validación en CS1. |
| Parámetros editor definidos | Ficha manual coherente con revisión, valores aplicables por nivel/pieza/lane, AI/donantes, economía, ruido, speed, dependencias concretas, referencias visuales y límites. Sin faltantes imprescindibles para el alcance. |
| Asset creado | Archivo real creado por autor y referencia verificable o declarada, revisión asociada y recursos correspondientes; no basta con ficha o render. |
| Validado en juego | Evidencia de comprobación real para esa revisión, versión del juego, condiciones, DLC/mods, resultados y límites. No afirmar validación por cálculo o declaración de factibilidad general. |
| Publicado | Referencia real de publicación, fecha, versión/revisión, colecciones, dependencia y alcance descritos; política de validación previa P109 pendiente. |

Registrar estados manualmente con requisitos comprobables, no ascender por editar, exportar o importar. Aplicar requisitos por tipo y finalidad, sin imponer W/PW/lanes a props/decals. Compatibilidad, evidencia, diagnóstico y estado de render son registros asociados, no nuevos estados de producción. Un estado histórico no certifica una revisión nueva.

## 2. Ficha y alcance de entrega

Identidad AS estable, código mutable, título/description Workshop en inglés, familia/regiones/N/S/W contextual, revisión, niveles aplicables, donantes exactos y procedencia. Geometría frontal/planta y cotas por nivel; W/HW/C/PW y X donde corresponda; módulos y zoning efectivo; componentes/roles/lanes/overlays, offsets y propiedades del editor; parámetros AI económicos (bruto y objetivo con método, UI provisional no aplicada), ruido y speed nominal por alcance. Referencias de mallas/materiales/shader/flags/props/marcas y estructuras pertinentes; no exigir producir mallas en diseño. Slope: segmento único automático, muros perfil longitudinal; referencia AAH 64×12 m no universal, distinguir recursos de nodo de nodos internos. Requisitos DLC específicos (autoría y uso separados), edificio cuando corresponda, mods por función y opcionales, evidencia y limitaciones. Para auxiliares/props/decals usar ficha adaptada sin inventar parámetros viales. Registro de producción y publicación por revisión. Ningún dato desconocido se transforma en cero/false/None nativo.

## 3. Diagnóstico y exportaciones

- Error vinculante: incoherencia de geometría/identidad/referencia, incumplimiento del contrato AIN (p.ej. PW=0, ancho vehicular desigual, parking fuera de C) o incompatibilidad funcional conocida; bloquear promoción correspondiente y salida definitiva afectada; permitir borrador identificado.
- Pendiente imprescindible: p.ej. dato AI objetivo sin método/evidencia, dependencia concreta desconocida, parámetro necesario para ficha manual, imagen obligatoria obsoleta; bloquear solo la entrega para la cual es indispensable. Un dato no aplicable no es error; un desconocido no esencial queda visible como advertencia (motivo/alcance).
- Desviación documentada respecto a fuente real: advertencia si válida en AIN y declarada adaptación; no atribuir conformidad normativa exacta. Diagnóstico con criterio, ámbito, revisión, resultado y motivo.
- SQLite maestro; JSON versionado para intercambio/respaldo, XLSX/CSV derivados y PNG/SVG de vistas/fichas. Importación Excel controlada por ID/revisión y campos autorizados, diff/validación atómica conforme P41; no doble maestro. Propuesta de manifiesto legible por lote (ID/revisión, fecha, versión de plantilla, tipo de salida, estado, advertencias, archivos relativos); nomenclatura estable sin usar título como clave. Ficha definitiva de diseño separada de paquete publicable; no exigir CRP para exportar diseño ni imágenes de juego definitivas para exportar diagnóstico. No prometer .crp desde app.

## 4. Registro funcional y visual

Compatibilidad vinculada a revisión/nivel/criterio, fuente (observación nativa, documento, declaración autor, adaptación o comprobación de juego), versión y entorno cuando conocidos, resultado y límites. Distinguir nativo, DLC específico, condicionado, visual, mod por función, edificio requerido y no admitido de P101; no confundir dependencia de autoría con uso. Un asset puede ser utilizable vanilla y necesitar TM:PE para una función avanzada; no anunciarla nativa. Ninguna prueba nueva obligatoria del editor. No propagar resultado de un donante o revisión a todos los diseños. Para economía seguir WF-18; no exportar escala UI hipotética como valor listo.

Imágenes de identificación por asset publicable (network, prop, decal): PNG thumbnail 109×100, tooltip 492×147, snapshot mínimo 1×1 permitido; misma semántica, composiciones independientes, tamaños reales, correspondencia con revisión, fuente visual y plantilla, ausencia de conflicto material de legibilidad, no obsoletas. Overrides explícitos conservados. No exigir Blender, no confundir con preview Workshop ni texturas funcionales. Vistas frontal/planta PNG/SVG separadas.

## 5. Revisiones

Nueva revisión de diseño, parámetros o visual según afectación; historial conservado. No cambiar otros assets que comparten geometría sin adopción expresa; cambios de título/metadata no invalidan automáticamente geometría o comprobaciones irrelevantes. Marcar evidencia o imágenes afectadas como pendientes/obsoletas; conservar historial y revisión publicada independiente. No regresar silenciosamente todo el estado de producción; mostrar qué criterios siguen vigentes y qué falta para nueva revisión. No afirmar nueva validación a partir de una antigua. Copia antes de migración conforme WF-19.

## 6. Ronda HITL (ratificada íntegramente en v1.73)

- P103. ¿Aprobar criterios de transición de §1, con confirmación expresa y evidencia por revisión, sin añadir estados ni promociones automáticas? Recomiendo sí.
- P104. ¿Aprobar ficha de entrega de §2, con requisitos según tipo/nivel y distinción de ficha transversal vs manual del editor? Recomiendo sí.
- P105. ¿Aprobar bloqueo por error vinculante o faltante imprescindible para esa salida/estado, permitir borradores diagnósticos y advertencias no bloqueantes justificadas, sin exigir completar campos no aplicables? Recomiendo sí.
- P106. ¿Aprobar registro de compatibilidad por revisión y criterio de §4, con evidencia, alcance nativo/visual/mod/DLC específico/edificio, sin certificar CS1 mediante cálculo o donante? Recomiendo sí.
- P107. ¿Aprobar criterio de entrega de imágenes de §4: pareja a tamaño nativo, snapshot mínimo admitido, coherencia, legibilidad, revisiones y regeneración, sin pruebas adicionales del editor? Recomiendo sí.
- P108. ¿Aprobar exportación por asset/selección/colección con manifiesto de revisión y diagnóstico, formatos ya acordados y distinción de ficha de diseño vs paquete publicable? Recomiendo sí; no crear doble maestro ni exportar CRP desde app.
- P109. ¿Exigir comprobación real en juego de la revisión que se publica para marcarla Publicado, sin añadir una fase específica de pruebas del editor? Recomiendo sí para publicación pública; si se prefiere permitir publicación no validada, exigir registro inequívoco de ello, conservar los seis estados y no inferir Validado en juego por haber publicado.
- P110. ¿Aprobar política de revisiones de §5, con obsolescencia selectiva y preservación de historial y publicación previa? Recomiendo sí.

WF-11 cerrado tras ratificación de P103–P110 en v1.73. Tras cierre: Wayfinder 40/40; consolidar especificación y preparar implementación mediante /to-spec, /to-tickets o flujo adecuado, sin afirmar que existe aplicación ni catálogo final; tracker local. No abrir otro ticket Wayfinder en esta sesión.
