# AIN-S02.2-V4.3-IMPL · T05 y T06

Base [cierre E01–E07](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8239664118), PQA 52865875072. El mandato de reanudar V4.3 delimita el punto de partida. El propietario autoriza por separado esta implementación. Ambos mensajes en C01 son retrospectivos, sin presellado. Se mantienen DP03 y DP07 según el [contrato](AIN-S02_2_V4_3_RAT_CIERRE.md).

En CatalogV3, publish_donor_links(expected_revision, source_id) publica una sola fuente de forma atómica. query_donor_links(revision, source_id) valida historia y devuelve links ordenados. Cada localizador es una tupla (source_id, member_no, record_no, ordinal). role identifica Master, Master_v2 o Lanes. components conserva el orden de clave. candidate_count es nulo en incomplete_key.

- T05 cubre las 14 relaciones de 9 evidencias, permutación, multiplicidad, sucesores y marca semántica coincidente. E01 usa posiciones 14–17 y 11–14, E02 exige par literal donde existe índice y E03 usa nombre y carril. La comparabilidad de índices entre exportaciones sigue condicionada al origen. No se presume estabilidad entre sesiones.
- T06 cubre ambigüedad, conflicto, ausencia, blancos, aislamiento, corrupción, pérdida de bloques y reversión. E04 y E05 se reconstruyen al leer. El historial compara prefijos entre sucesores y contrasta cada publicación con los bytes de su propia fuente. No detecta reescritura coordinada de toda la historia.
- E07 usa ZIP sintéticos con cabeceras sustituidas solo en pruebas. El perfil mide 500 y 501 props, consulta de la primera fuente tras ambas publicaciones, tamaño SQLite y pico Python por operación. El coste crece con la historia por la comprobación de copias y con la población de cada ZIP. La medición excluye memoria nativa de SQLite y no acredita escala real. Reserva de rendimiento abierta.

C01 de 169/560/0 a 171/562/0. Perfil de salida de 625 a 639 controles únicos, 222 de producto incluyendo 14 nuevos. La repetición focal no suma controles. Esperar resultados bilaterales. B01, B02, B03, B04 y B05 abiertas. Sin DDL, base real, migración, V4.4, S02.3, AIN-04 ni fusión del PR #9.

## Incidentes de revisión de V4.3

- H01, E06. La validación genérica de procedencia admitía un dialecto TSV canónico con SHA actualizado en un registro ZIP. test_t06_inconsistent_provenance reprodujo la aceptación indebida. Se exige el dialecto específico antes de consultar o publicar.
- H02, E05–E06. El recuento de escrituras nuevas omitía las copias suprimidas por un trigger. test_t06_incomplete_successor reprodujo el defecto. Se cotejan recuentos y prefijo en el camino común, y el historial tras publicar antes de confirmar. Incluye mutación posterior a inserción. Ambas regresiones verdes. El recotejo tiene un coste incluido en E07. Permanece la reserva de rendimiento.
