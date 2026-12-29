# AIN-S02.1 — contrato de dominio y arquitectura (candidato R1)
Fecha Lima 2026-12-28. Base F01 6c3220a8f8a429cd2bfb7c76a20b184e4c42b27f, árbol 0acd9bf8b8c59bf36ac47cb6957088a973484c6e; ejecución bilateral 52417829966. 518 controles históricos; 13 ratificaciones y B01–B05 intactas. No se autoriza implementación, S02.2, AIN-S04, AIN-04 ni fusión PR #9.

## Autoridad y hallazgos
AIN-S02_0_AUDITORIA.md, AIN-S02_0_RAT_CIERRE.md, DICCIONARIO_NATIVO.md, DICCIONARIO_INVENTARIO.tsv, ticket AIN-S02, datos/CONTRATO_WF19.md §4/§9 y fuentes_ux/PropertiesC.txt. 213 líneas, 188 filas: 108 propiedades (Road 48, Lane 15, LaneProps 20, Segment 12, Node 13) y 80 descripciones de flags (16+32+32). 25 líneas vacías/encabezados. No son 188 Property IDs ni catálogo exhaustivo. Ocho ocurrencias de WaitingPath en cuatro listas de segmento L97/99/101/103; L155 descripción única. Create/Created, ForwardRight, stop2/Stop2, AccessFailed, OneWayIn sin equivalencia acreditada. Position en Lane/LaneProp; Connect Group en Road/Node; no combinar. Donante addons.zip SHA-256 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7, 7 miembros CRC correcto; no se publican datos privados ni se infieren bits, unidades o efectos.

## Glosario candidato y fronteras
- Property ID: identificador permanente de definición; distinto de clave literal, localizador, identificador interno motor y ordinal de opción.
- Ocurrencia de fuente: lista original + localizador + ordinal + literal. No afirma identidad de enum. La agrupación visual AIN es proyección, no mutación.
- Contexto de consulta: AI/familia/elevación explícitos; no escribe clasificación. Una coincidencia de identidad no prueba aplicabilidad ni efecto.
- Evidencia: fuente, edición, localizador, original raw, alcance, fecha y modo de obtención. Traducción, interpretación y observación son campos separados; tooltip ausente no es un efecto negativo.
- Revisión: historial de interpretación/regla y evidencia; no sustituye revisión AS ni versión de esquema. Tipos exactos (incluido bool vs int) y valor cero no se convierten en falta de datos. Un valor desconocido o no aplicable conserva motivo; hipótesis no bloqueante frente a regla aplicable acreditada incumplida.
- API de lectura común (propuesta conceptual): consultar identidad/contexto/revisión y devolver definición, ocurrencias, procedencia y estados; resultado ambiguo/ausente explícito. No diseñar todavía endpoints, importador, API de escritura ni consumidores.
- Catalog actual schema 2 (codigo/ain/catalog.py), revisiones AS con JSON aditivo; migrate solo v1→v2 explícita con backup. No tabla diccionario actual. Candidate y Datum no constituyen contrato nativo; evitar extender el payload AS ni reutilizar Measure dimensional para evidencia general. common_query.query_network es consulta SC01–SC05 contextual de solo lectura; no duplicar clasificación ni promover observaciones. El inspector actual no tiene consumidor S02. Una frontera de lectura independiente del almacenamiento permitirá reutilización futura por inspector, ayuda, diagnóstico y ficha (S02.4); producción 08C futura.

## Alternativas y decisiones pendientes
DP01: población acotada verificable vs catálogo exhaustivo no demostrable. DP02: clave fuente mutable vs ID estable más clave literal; colisiones preservadas sin inventar enum. DP03: herencia implícita vs contexto explícito; un contexto desconocido no es comodín. DP04: estado único vs ejes independientes; el segundo evita falsos bloqueos. DP05: actualización destructiva vs revisiones con evidencia inmutable; coste de historial justificado por trazabilidad. DP06: duplicar payload AS (deriva entre assets), archivo JSON maestro (contradice P25 SQLite maestro), SQLite central versionado (recomendado, coste futuro de migración). No fija tablas, columnas, esquema nuevo ni código. En fase posterior, si se requiere migración, autorización, backup, prueba v2 y rollback explícitos antes de DDL.
Las seis preguntas exactas se conservan en ../../continuidad/fuentes/AIN-S02-1-DP-R1_PROPUESTA.md. No aprobadas; no se inicia S02.2.

## Criterios de diseño, verificables posteriormente sin afirmar PASS funcional
| Criterio | Escenario positivo / negativo | Decisiones |
|---|---|---|
| CA01 | mismo Property ID para la misma definición consultada desde las cuatro fronteras; homónimos de entidad distinta no fusionados; contexto no escribe AS, sin extrapolación de efecto | DP02/03/06 |
| CA02 | literal inglés y grafía preservados; traducción, interpretación y observación independientes; tooltip ausente != efecto desconocido != no efecto observado | DP04/05 |
| CA03 | evidencia raw, orden y duplicados conservados; corrección añade revisión; no inferir enum; agrupación AIN no altera fuente | DP01/02/05 |
| CA05 | 0, false, None nativo, ausencia y desconocido distinguidos; hipótesis no bloquea, incumplimiento acreditado de regla aplicable sí; límite sin evidencia no inventado | DP03/04/06 |

B01 identidad interna y bits desconocidos; B02 raw y conversión sin factor desconocida; B03 tema G1 pendiente; B04 efecto contextual y Double Length (AIN-12C); B05 consumidores futuros. CA04/06/07/08 no se implementan ni se reabren. Próxima actividad: ratificar DP01–06; revisar coherencia dependiente antes de cerrar diseño. No implementación.
