# AIN-S02.2-V4.3-RAT-CIERRE · Contrato de enlaces de donantes

**E01–E07 ratificadas expresamente en conjunto.** Rige el contrato siguiente bajo [DP03 y DP07](AIN-S02_2_V4_PLAN_RAT_CIERRE.md), [PF05](AIN-S02_2_SQLITE_DISENO.md) y [Z01–Z06](AIN-S02_2_V4_2_RAT_CIERRE.md). El cierre documental de R1 se certifica con PASS bilateral del SHA que incorpore esta acta. T05–T06 siguen sin implementar ni ejecutar.

## Procedencia

[Auditoría y propuesta](AIN-S02_2_V4_3.md) en 12b56c0ed2b48d032d5f7f1bb83ff96e2f136806, árbol 53d554717df98f6ac71be8291315f9b4d4707c9c. [PQA de espera 52859153104](https://github.com/zeldslayer/AIN/actions/runs/52859153104) con 625 controles por sistema, DO 115/115 y C01 169/560/7. Se conserva íntegra la fuente de cada decisión.

[Plan sellado](../../continuidad/planes/AIN-S02-2-V4-3-R1.json) · [Preguntas](../../continuidad/fuentes/AIN-S02-2-V4-3-R1.md) · [Respuesta literal](../../continuidad/fuentes/AIN-S02-2-V4-3-R1-RESPUESTA.md) · [Cierre C01](../../continuidad/cierres/AIN-S02-2-V4-3-R1.json)

Los siete registros de R1 reciben aprobación explícita sobre la misma línea. Salida prevista de 169 lotes, 560 registros y cero pendientes. La instrucción de continuar se aplica a esta consolidación documental. La publicación de enlaces de E06 será una operación local del catálogo.

## E01 — Referencias entre elevaciones

En una única fuente validada netinfo-zip-v1, las cuatro columnas de cada maestro representan en orden ElevatedInfo, BridgeInfo, SlopeInfo y TunnelInfo. Destino candidato en la columna 2 del mismo miembro, por igualdad literal completa. Cero a cuatro referencias por fila, una por celda no vacía, incluso si coinciden los cuatro textos. Una celda vacía no emite relación. Espacios, signos, delimitadores y valores escritos como 0 o None permanecen literales. Sin separar listas, cambiar caja, recortar, traducir ni normalizar Unicode o números. Se conservan autorreferencias y ciclos documentales sin recorrerlos. Sin enlaces implícitos de versión a versión. List permanece inventario sin relaciones.

## E02 — Pertenencia a maestros

Cada fila de detalle origina dos evaluaciones documentales por separado, primero Master y después Master_v2. No sumarlas como dos activos. No elegir ganador ni usar la otra versión como sustituta.

| Origen | Evidencia primaria | Clave de origen → clave de destino | Máximo por fila |
|---|---|---|---:|
| Lanes | 1 PrefabName | 1 → 2 | 2 |
| Nodes | 1 NetInfoIndex | (1, 2) → (1 Index, 2 PrefabName) | 2 |
| Segments | 1 NetInfoIndex | (1, 2) → (1, 2) | 2 |
| LaneProps | 1 NetInfoIndex | (1, 2) → (1, 2) | 2 |

E02 ratifica la correspondencia de NetInfoIndex con Index bajo la condición de comparabilidad dentro del ZIP. La ratificación no acredita estabilidad de índices entre sesiones de exportación. Un índice por sí solo no autoriza un enlace. Si las exportaciones no comparten esa clave, suspender E02 para las filas afectadas. No recurrir al nombre como sustituto del par. No enlazar por UIName, AI, número de fila o posición de miembro.

## E03 — Pertenencia de LaneProps a Lanes

Otra relación independiente por fila. Evidencia primaria en LaneProps 4 LaneIndex. Clave (2 PrefabName, 4 LaneIndex) contra Lanes (1 PrefabName, 2 LaneIndex). Lanes carece de NetInfoIndex. Un carril puede recibir múltiples referencias. No preferir el primer carril ni usar posición, ancho, tipo o coincidencia aproximada. La clave compuesta se reconstruye a partir de los dos campos de la misma fila y se exponen ambos localizadores. No concatenar componentes en raw_reference.

## E04 — Evidencia y motivo reproducible sin DDL

Localizador completo (source_id, member_no, record_no, ordinal) más revisión de consulta. Origen y destino válido son donor_row con ordinal 0. Evidencia donor_field, parent_ordinal 0 y misma fuente, miembro y registro del origen. relation_literal conserva la cabecera exacta de la evidencia primaria. raw_reference conserva su valor íntegro, incluso cadena vacía si la clave está incompleta. Los demás componentes son campos de esa misma fila, siempre localizables desde el contrato. Excluir cabeceras, propiedades, AS y fuentes ajenas de los candidatos.

Para E02 y E03, una fila estructural siempre emite sus evaluaciones, aunque falte contenido en una clave. Para E01 se excluye solo la celda de longitud cero. Aplicar en este orden y sobre ocurrencias físicas, sin DISTINCT que oculte duplicados.

| Condición | Estado y motivo de consulta | Destino |
|---|---|---|
| Falta físicamente un campo requerido, el localizador es falso o la evidencia difiere de los bytes | Rechazo por integridad | Sin escritura |
| Componente presente de longitud cero | unresolved / incomplete_key | Todo NULL |
| Exactamente una fila con clave completa idéntica en el rol previsto | linked / motivo nulo | Localizador completo |
| Dos o más filas con la misma clave completa | unresolved / ambiguous_target | Todo NULL |
| Cero pares idénticos en E02 con índice presente en destino pero nombre distinto, o nombre presente con índice distinto | unresolved / conflicting_key | Todo NULL |
| Resto de claves completas sin candidato | unresolved / missing_target | Todo NULL |

Para E03 compartir solo nombre o solo índice no es contradicción. La clave es el par. En E02 con dos componentes, la coincidencia exacta del par prevalece sobre otras coincidencias parciales. Un campo de destino vacío nunca satisface una clave completa.

**Demostración documental.** Fijados el ZIP inmutable, sus ocurrencias verificadas, el rol y la regla congelada para netinfo-zip-v1, el conjunto de candidatos es reproducible. Por ejemplo, para LaneProps con par fabricado (P, 03), las filas Lanes (P, 3) y (Q, 03) producen cero coincidencias. Añadir (P, 03) en otro ejemplar da una. Repetir esa fila en un tercer ejemplar da dos. Los tres resultados son respectivamente missing_target, linked y ambiguous_target. Con (P, cadena vacía) resulta incomplete_key. Para un nodo (07, P) frente a (07, Q) resulta conflicting_key. Los dos casos sin destino con igual referencia primaria se distinguen por la fila de evidencia y su población de destino. Nunca se necesita escribir el motivo en los dos literales. El motivo es una proyección calculada, no una nota persistida.

La consulta debe recalcular con la regla original y verificar la relación almacenada antes de devolverla. Si cambia la regla, falta evidencia o se requiere una nota humana persistente, detener y ratificar la representación por separado. No reinterpretar historia ni introducir DDL. La demostración depende de E05 para identificar el rol cuando el destino es NULL.

## E05 — Orden, integridad e historial

Por fuente procesar en orden físico de member_no, record_no y ordinal de evidencia. Para una evidencia compartida por los dos maestros asignar dos posiciones contiguas en orden fijo Master y Master_v2, incluso si ambos destinos son NULL. Ejemplo fabricado para un carril con nombre X que falta en ambos maestros. Las dos filas mantienen el mismo literal y evidencia. Ordenadas por edge_no dentro del grupo, la primera representa Master y la segunda Master_v2. No deducir el rol de la paridad global ni de la posición del archivo. Validar grupo completo, incluida la segunda posición. Si se pierde una, la lectura falla. E01 distingue sus columnas por ordinal y E03 tiene un único rol.

Cada publicación completa añade un bloque consecutivo desde max(edge_no) + 1 o 1. Preservar números previos, multiplicidad y orden. Sin identidad semántica global de edge_no. Numeración y completitud se cotejan contra la fuente verificada. Prohibir huecos, filas adicionales, bloques intercalados, destinos parciales y cruces de ZIP. En cada sucesor de import_source, register_claims, publish_semantic_revision o publicación de enlaces copiar todas las relaciones visibles con la nueva revisión y los mismos números. Las revisiones previas siguen consultables tras reapertura. No resolver automáticamente por llegada posterior de otro ZIP.

## E06 — Frontera pública ratificada

- CatalogV3.publish_donor_links(expected_revision, source_id). Una fuente por operación. El llamador no suministra extremos, motivos ni destinos. Validar revisión entera vigente antes de decidir idempotencia, fuente visible y dialecto. Recalcular desde los bytes y contrastar los localizadores y campos necesarios. Si hay datos corruptos, fuente ajena, estado parcial, revisión obsoleta o conflicto, ValueError y reversión completa. Conservar errores de almacenamiento. Si el bloque coincide, devolver unchanged y revisión vigente. Si no existía, crear una revisión sucesora atómica y devolver new. Resultado con revision, source_id, state, linked y unresolved. El motivo de revisión identifica de forma determinista la publicación y el source_id, sin guardar aquí motivos de enlaces.
- CatalogV3.query_donor_links(revision, source_id). Entero positivo o latest. Lectura consistente. KeyError si no existe revisión o la fuente no es visible. ValueError para argumentos inválidos, dialecto ajeno o inconsistencia. Devolver revision, source_id, estado unpublished o published, conteos y tupla ordenada de enlaces. Por enlace devolver edge_no, rol, relation_literal, raw_reference, estado, motivo, origen, destino o nulo, evidencia primaria, localizadores de los componentes y número de candidatos exactos. Para clave incompleta no se buscan candidatos. Retornar contador nulo en ese caso.
- Distinguir una fuente sin publicar de la pérdida de un bloque. La publicación de enlaces usa como motivo de revisión AIN/donor-links/v1/ seguido del source_id. La marca por sí sola no basta, pues V3 admite texto libre. Comparar con el padre ignorando rev en las copias. Una revisión de enlaces conserva las fuentes, definiciones por revisión, bindings, claims y evidencias y añade exactamente el bloque verificable de la fuente marcada. Una revisión V3 con el mismo texto que cambie contenido semántico y copie todos los enlaces sigue siendo V3. No restringir textos V3. Si hay marca y no hay cambios semánticos ni bloque nuevo, rechazar por incoherencia. Un bloque ausente tras una publicación acreditada tampoco es unpublished. Toda fuente Z03 contiene al menos una fila Lanes, así que la población de enlaces prevista nunca es cero. El contrato cubre inconsistencia observable, sin prometer detección de una reescritura conjunta del historial y sus evidencias.

## E07 — Criterios antes de aceptación

T05 y T06 son especificaciones futuras, sin código ni pruebas de producto en este corte. La población de prueba debe ser independiente del algoritmo. Solo bases temporales nuevas y ZIP fabricados con las huellas de prueba aisladas de V4.2.

| Caso | Entrada fabricada | Resultado exigido |
|---|---|---|
| T05-A | En cada maestro filas P y Q con índices 07 y 08. Solo una referencia de P a Q por maestro. Un carril (P, 03), dos props para ese carril, un nodo y un segmento de P, todas las claves completas y concordantes. List sin relación. | 14 linked. Dos elevaciones, diez pertenencias a maestro y dos enlaces prop a carril. Un localizador de evidencia por relación, 14 usos de 9 campos distintos por la reutilización de cinco entre roles. Cero AS y claims nuevos. |
| T05-B | Permutar miembros, repetir fila de prop y duplicar texto en otra columna de elevación. | Orden central, físico y por rol reproducible. +3 por prop y +1 por celda. Verificar literales y destinos exactos, sin deduplicación. |
| T05-C | Publicar, reintentar, reabrir y crear sucesores V1, V2 y V3 válidos, incluido un motivo libre idéntico a la marca. | Misma identidad de bloque y resultados anteriores. Reintento vigente sin nueva revisión. Revisión previa a la publicación sigue unpublished. |
| T06-A | Las variantes P y 03 de E04, índices divergentes, clave incompleta, blanco literal, destino duplicado y dos maestros sin destino. | Verificar cada estado, motivo, cardinalidad, rol y las cuatro columnas nulas. No enlazar por el primer resultado. |
| T06-B | Inyectar en una copia sintética localizador ajeno, encabezado como origen, ordinal incorrecto, celda de otra fila, alteración de token, destino parcial o bloque amputado. | Si el esquema lo impide, comprobar el rechazo físico. Si las FK permiten la inconsistencia, exigir error en lectura o publicación según la ruta y ausencia de reparación silenciosa. |
| T06-C | Conflicto de revisión incluso en reintento, fuente ajena, fallo tras escritura parcial, pérdida de bloque con marca. | Rechazo y estado SQL idéntico tras reapertura. Una fuente posterior con clave coincidente nunca resuelve un enlace de la anterior. |

Estimación condicional sin cotejo entre archivos. Con el mapa ratificado, si se usan las poblaciones históricas, se evaluarían 2 × (4 385 + 31 508 + 2 333 + 1 676) + 31 508 + 2 × (207 + 169 + 118 + 118) = 112 536 relaciones por ZIP. No equivale a destinos únicos ni a enlaces comprobados. No es un límite de seguridad. Una fila emite como máximo cuatro relaciones. Con las 80 000 líneas totales de Z06, 320 000 es una cota conservadora por ZIP. Mantener límites Z06, no materializar el snapshot global para buscar enlaces. Leer por fuente y campos relevantes, agrupar por clave exacta y evitar un escaneo de toda la tabla por referencia. Medir en Linux y Windows publicación, consulta, crecimiento de base, memoria y coste de sucesores con una y varias revisiones sintéticas. El pico previo de 1 225 520 KiB para una consulta completa en Linux mantiene abierta la reserva de rendimiento. Sin umbral de aceptación inventado.

## Alcance del cierre

E02 queda aprobada con su condición original de comparabilidad. Debe preservarse el dato literal cuando los índices de exportaciones distintas no sean comparables. La estimación de 112 536 evaluaciones no prueba correspondencias reales. E04 y E05 se aplican conjuntamente para reconstruir el motivo y el rol de los destinos sin resolver.

B01 identidad y duplicados, B02 unidades y factor real, B03 MT04, B04 efecto y AIN-12C y B05 consumidores futuros permanecen abiertas. La reserva de rendimiento sigue abierta hasta contar con mediciones y su evaluación. Se requiere autorización separada para implementar. Sin cambios de producto, DDL, datos reales, migración, V4.4, V4.5, S02.3, AIN-S04, AIN-04 ni fusión del PR #9.
