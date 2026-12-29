# AIN-S02.2 — revisión de entrada documental
2026-12-28 Lima. Base fdf8b7b51865669ace32193220b2b774e45a9e7c, árbol 01a1b8d1c8f0d59b5e6a6a7e9214b1d1a5688247. Run [52428269280](https://github.com/zeldslayer/AIN/actions/runs/52428269280), Windows 162181087255 y Ubuntu 162181087779: entrada/salida PASS y 518 históricos, C01 95/428/0. La autorización actual cubre revisión de entrada, no ejecución funcional. Mantener main y PR #9 intactos.

## Contrato de entrada
Autoridad: [auditoría y plan S02.0](AIN-S02_0_AUDITORIA.md), [DP ratificados](AIN-S02_1_RAT_CIERRE.md), [MT01](AIN-S02_1_MT01.md), [metadatos](AIN-S02_1_MT01_E07.md). S02.2 corresponde a CA02/03/07: importación literal, inventario, donante e historial. CA01/05 son restricciones transversales, no aceptación de consumidores. CA04 pertenece a S02.3; CA06/08 y consumidores a S02.4 y propietarios posteriores.

| DP | Obligación de entrada | Caso de rechazo |
|---|---|---|
| DP01 | 213 líneas, 188 entradas (108 propiedades + 80 descripciones flags), 25 no entradas; 543 ocurrencias de opción. Población documental, no exhaustividad. | convertir descripciones en Property IDs o añadir opciones implícitas |
| DP02 | ID opaco estable de definición, entidad + literal + discriminador acreditado; ID independiente de localizador/traducción y estable tras revisión; ocurrencias separadas por fuente, lista, ordinal y literal | fusionar Position Lane/LaneProp, WaitingPath o alias por valor |
| DP03 | contexto AI/familia/elevación separado, coincidencia explícita, desconocido no es comodín, sin herencia ni escritura de clasificación implícita | declarar aplicabilidad de un campo solo por aparecer en una muestra |
| DP04 | disponibilidad, aplicabilidad, valor, evidencia/verificación y efecto independientes; 0, false, None nativo, ausencia, desconocido, no aplicable y pendiente distinguidos | interpretar FIELD_ABSENT como no aplicable o hipótesis como bloqueo |
| DP05 | raw, orden, fuente y revisiones inmutables; traducción/interpretación/observación separados; donante distinto de adaptación | sobrescribir fuente o revisión previa |
| DP06 | SQLite maestro central separado de Candidate; JSON intercambio, no maestro paralelo | DDL sin autorización, payload AS duplicado, persistencia paralela definitiva |

### Evidencia y reservas
B01 parcial: 103 candidatos de campo y 5 no unívocos; de 543 opciones, 463 coincidencias literales, 72 sin coincidencia y 8 WaitingPath sin desambiguar. No asignar identidad UI por coincidencia literal, no normalizar grafía ni equivalencias. B02 abierta: MT03 raw corroborado, todos los factores no verificados en esa extracción; conservar raw sin conversiones no acreditadas. B03 abierta: MT04 no aportado; no afecta importación literal, no declarar efecto del tema. B04 parcial: MT05 relaciones y Double Length observados estructuralmente, sin efectos ni expansión de AIN-12C. B05 abierta: no implementar consumidores ni declarar CA01/05 funcionalmente aceptados. Donante addons.zip de S02.0 (distinto de MT01): SHA-256 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7, siete miembros, identidad local cotejada. Cobertura candidata por entidad: 761 maestros, 4385 lanes, 31508 laneprops, 2333 nodes y 1676 segments según auditoría; conservar cabeceras y relaciones raw sin inferir campos faltantes. Metadatos declarados por propietario, assets personalizados y versión Harmony no determinados separadamente. ZIP privado no se publica; CI coteja las matrices/manifiestos documentales, no tiene acceso al archivo raw.

## Fronteras propuestas para TDD (pendientes de confirmación antes de escribir pruebas)
- F1: módulo de importación/consulta por revisión; entrada de fuente explícita y resultado de importación/consulta observable. Encapsula análisis literal, identidad, ocurrencias, estados y procedencia; no expone parser ni tablas. Captura integridad, rechazo y relectura; no prueba efectos CS1.
- F2: módulo de persistencia central y migración explícita, sujeto a autorización específica de DDL. Observa apertura, persistencia, revisión y rechazo/rollback desde interfaz pública; no inspección de internals ni mutación automática. Actualmente Catalog SCHEMA_VERSION=2 y no tiene tabla diccionario. No crear maestro alternativo ni extender Candidate. No se fija un esquema físico ahora.

## Secuencia candidata (no ejecutada)
| Paso | Criterio | Señal observable futura |
|---|---|---|
| S02.2-A | CA02/03, DP01/02/05 | primera vertical: importar fuente pequeña con original literal y consultar revisión; homónimos de entidad no confluyen; duplicados originales conservan ocurrencias, sin multiplicar filas por reimportación de la misma fuente |
| S02.2-B | CA02/03, DP02/05 | población completa 188 entradas, 543 opciones; no inventar IDs de flags de S02.3; 8 WaitingPath distintos por ordinal sin resolver identidad |
| S02.2-C | CA03/07, DP03/04/05 | raw donante con origen, 0/false/ausente/desconocido distintos y valor nativo y métrico solo con unidad, factor y fuente acreditados; sin redondeo ni deducir sistema o precisión de región/estilo/señalización/lado de conducción; datos sintéticos cuando no se autoriza publicación |
| S02.2-D | CA03, DP05/06 | persistencia/relectura de revisión, corrección aditiva y rechazo atómico de entrada inválida, sin destruir anterior; diseño físico y migración v2 requieren aprobación antes de DDL |
| S02.2-E | CA02/03/07 | revisión de suficiencia, regresión íntegra, C01 y PQA sucesor bilateral; no aceptación anticipada de CA04/06/08 |

Expectativas independientes desde PropertiesC y ratificaciones, no desde el algoritmo bajo prueba. Una vertical roja→verde por vez tras ratificar F1/F2 y alcance DDL. Casos mínimos: Position en entidades distintas; WaitingPath ordinal 9/10 en líneas 97/99/101/103; Create/Created y stop2/Stop2 no normalizados; 0/false/None/ausente; Max Slope raw sin factor; revisión previa consultable; rechazo de actualización corrupta; migración/backup/rollback explícitos cuando autorizados. Añadir caso positivo sintético de conversión con unidad, factor y fuente explícitos; no confundir bool con int; distinguir tooltip ausente, efecto desconocido y ausencia de efecto observado, así como no aplicable y pendiente. Preservar significado documental de opciones sin inferir semántica de motor; agrupación visual AIN es proyección, sin implementar UI. No son pruebas ejecutadas ni nuevos CA.

## Dictamen
Entrada documental apta con B01–B05 preservadas. Bloqueo de implementación persistente: F1/F2 requieren ratificación, y DP06 reserva autorización de DDL/migración; no confundir diseño conceptual con permiso de implementación. No se inicia S02.3, S04, AIN-04 ni se fusiona PR #9. PQA sucesor reproduce 518 históricos, C01 esperado 96/429/0, coteja inventario/diff y contrato. Cierre de entrada condicionado a PASS bilateral del SHA nuevo; no es aceptación funcional.
