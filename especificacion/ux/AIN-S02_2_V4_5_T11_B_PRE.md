# AIN-S02.2-V4.5-T11-B-PRE — Protocolo de cotejo real (no ejecutado)

## Entrada y alcance
AIN-S02.2-V4.5-IMPL-CIERRE: [acta](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8260182015), [PQA bilateral](https://github.com/zeldslayer/AIN/actions/runs/52992228533), SHA e7601c384bdc70a7130b94f210000855b908fcf8, árbol 0fb8afd613e1b380f2fadd4b7b8389f8a5f43aec; Windows 164077426627 y Ubuntu 164077427151, 676 controles, 258 pruebas producto (19 específicas V4.5), C01 180/589/0. T09–T10 y T11-A sintético cerrados. Rigen K05 (identidad), K06 (evidencia y rendimiento), K07 (secuencia): [K05–K07](AIN-S02_2_V4_5.md) y su [ratificación](AIN-S02_2_V4_5_RAT_CIERRE.md). Este candidato documental no autoriza la lectura, análisis ni importación real. No cambios de producto ni pruebas existentes. No T12, S02.3, AIN-S04, AIN-04, migración ni fusión PR #9. B01–B05 y reserva de rendimiento permanecen abiertas: B01 identidad/duplicados; B02 factor real; B03 MT04; B04 efecto/AIN-12C; B05 consumidores futuros.

## PRE-01 — Identidad y procedencia
| Fuente | Identidad histórica | Disponibilidad/condición |
|---|---|---|
| PropertiesC.txt | Git blob d877fbb87d8027bab58f9929990805f80f3d4bda, fuentes_ux/PropertiesC.txt | Ruta y blob constatados por inventario Git; aún no cotejar bytes |
| Inventario independiente | Git blob 9f571d6b3296d1095fc27a8ff1a58ac2474124f8, especificacion/ux/DICCIONARIO_INVENTARIO.tsv | Referencia histórica, no fuente de importación; no cotejado |
| addons.zip | SHA-256 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7 | Copia de proyecto identificada por nombre; correspondencia binaria pendiente, no abrir ni subir |

En ejecución futura comprobar Git blob sobre bytes exactos (no normalizar CRLF ni reconstruir texto), SHA-256 de cada fuente y de cada miembro, identidad histórica e inventario independiente antes de importar; comparar huellas al terminar. Si falta una fuente o no coincide, marcar no_evaluado y detener, no sustituir ni ajustar expectativas. Confirmar por fuente nombre y método reales, edición, herramienta, versión, fecha ISO YYYY-MM-DD o null justificado para campos opcionales desconocidos; no transferir metadatos de AIN_ModTools_Evidence_01.zip a addons.zip. Especificación mínima del objeto de procedencia v1: version, name, source_kind, format, dialect, encoding, edition, tool, tool_version, origin_date, method. name/method no vacíos; resto según contrato. PropertiesC: property_document/text/propertiesc-text-v1/utf-8; ZIP: donor_export/zip/netinfo-zip-v1/utf-8. Sellar hash de JSON UTF-8 compacto, claves ordenadas, ensure_ascii=False. Propietario confirma metadatos y autoriza ejecución específica antes de abrir las fuentes; si desconocidos, documentar limitación y pedir aceptación, jamás inventar.

## PRE-02 — Referencia congelada (esperado, no observado)
PropertiesC: 213 raíces (108 property + 80 flag_description + 25 no entradas), 543 option, total 756; 188 entradas no son 188 PID. Ocho WaitingPath con ordinal independiente (líneas históricas 97/99/101/103); Position Lane y LaneProp separados. Flags/opciones sin PID propio. Las 25 no entradas se desglosan por tipo con el inventario independiente, sin inferir su distribución.

| Miembro | Datos | Columnas | Raíces | Hijos | Total |
|---|---:|---:|---:|---:|---:|
| NetInfo_Master.tsv | 761 | 17 | 762 | 12954 | 13716 |
| NetInfo_Master_v2.tsv | 761 | 51 | 762 | 38862 | 39624 |
| NetInfo_Lanes.tsv | 4385 | 11 | 4386 | 48246 | 52632 |
| NetInfo_LaneProps.tsv | 31508 | 27 | 31509 | 850743 | 882252 |
| NetInfo_Nodes.tsv | 2333 | 30 | 2334 | 70020 | 72354 |
| NetInfo_Segments.tsv | 1676 | 31 | 1677 | 51987 | 53664 |
| NetInfo_List.txt | 761 | 1 | 761 | 761 | 1522 |
| ZIP | | | 42191 | 1073573 | 1115764 |

Para TSV: una raíz header, N data, (N+1)*W hijos; List sin header, una raíz y un hijo por línea. Ambos maestros independientes, no deduplicar ni contar List como activo nuevo. Total combinado esperado 1116520 ocurrencias, no claims ni equivalencias. Fuente independiente y bytes físicos son dos comparadores; no derivar el esperado del importador.

## PRE-03 — Aislamiento y secuencia futura
1. Tras PASS bilateral del candidato PRE y autorización expresa posterior, congelar SHA código y perfil, fuente y procedencia. Ejecutar localmente, preferentemente Windows propietario, fuera del repo, CI, carpetas sincronizadas y bases reales; red desconectada de ser posible. Directorio privado con acceso restringido, espacio libre y memoria registrados, ruta nueva de SQLite inexistente; entradas privadas solo lectura. No extractar ZIP al disco, no ejecutar contenido fuente. Mantener límites V4.2/Z06 (16 MiB ZIP, central 64 KiB, miembro 12 MiB, total 24 MiB, expansión 100:1, línea 16 KiB, celda 4 KiB, 50000 líneas/miembro, 80000 total, 2000000 ocurrencias).
2. Generar inventario independiente local por streaming acotado, sin utilizar parser productivo ni generar expectativas desde la BD: líneas, ordinales, tipo y literal/bytes; tabuladores y celdas incluso vacías, raíces/cabecera, índices desde 1 y ordinal raíz 0; preservar finales de línea según gramática ratificada. Mantener localizadores/bytes exclusivamente privados. Contrastar con PRE-02 e inventario histórico. Si no puede construirse comparador independiente fiable, detener y solicitar autorización de la frontera necesaria.
3. Crear únicamente BD temporal nueva con CatalogV3(path), import_source(raw, provenance, expected_revision=0) para PropertiesC y luego ZIP con expected_revision igual al campo revision devuelto por la primera operación. Registrar source_id, revision, state (new esperado en ambas). No usar migrate_to_v3, no DDL externo, no publicar claims/edges, no reparar. Cerrar y reabrir; query_reconciliation(revision) para cada revisión numérica, no latest ni query_revision masivo. Primera revisión solo PropertiesC, segunda ambas. Contrastar permanencia histórica.
4. Contrastar cada localizador por flujo ordenado independiente: miembro, record_no, ordinal, parent_ordinal, tipo, entidad/literal y raw; la comprobación de integridad de query_reconciliation no sustituye la comparación independiente. Si se requiere acceso por fila, se propone lectura SQLite mode=ro / query_only en la BD temporal cerrada, exclusivamente de tablas dict_source, dict_member, dict_occurrence, dict_revision_source, sin mutaciones ni acceso a producción. Esta lectura diagnóstica privada queda sujeta a autorización de ejecución; verificar columnas contra schema_v3.py. No modificar APIs ni esquema. Comparar también los hashes de fuente/miembro y cobertura sin duplicación.
5. Medir tiempos por etapa, RSS pico por plataforma (unidad y método), volumen BD y revisiones; registrar Python/SQLite/OS/RAM/disco y excepciones sin datos privados. Sin umbral de rendimiento nuevo; reserva V4.2 RSS 1225520 KiB Linux y V4.3 sigue abierta, sin certificado de capacidad. Si recursos insuficientes, cancelar, sin reetiquetar como PASS. No aceptar métricas tomadas en CI sintética como reales.
6. Verificar cierre de conexiones, huellas de fuentes inalteradas, ausencia de intervención en producción y conservar informe detallado local bajo control del propietario. Limpiar únicamente temporales identificados tras autorización del propietario, sin borrar fuentes ni evidencia. No subir logs crudos ni rutas, bases, filas, nombres de activos, valores o archivos a GitHub/CI. Solo agregado revisado y autorizado.

## PRE-04 — Criterios de aceptación de T11-B (todos pendientes)
| Control | Condición |
|---|---|
| CB01 | Identidades históricas, huellas, procedencia, autorización y aislamiento verificables |
| CB02 | PropertiesC: poblaciones y localizadores coinciden con referencia y comparador independiente; duplicados y contextos conservados |
| CB03 | ZIP: siete miembros exactos, hashes, anchos, poblaciones, raíces/hijos y localizadores independientes |
| CB04 | Importaciones atómicas nuevas, revisiones fijas, reapertura y verificación de integridad, fuente/revisión anterior intactas |
| CB05 | Denominadores explícitos, observado/esperado/delta por fuente, miembro y tipo/localizador; ninguna equivalencia raw→claim/PID/activo |
| CB06 | Evidencia reproducible privada y agregado sin fugas; métricas con método y reserva preservada |
| CB07 | Dictamen separado: coincidencia física completa y sin errores para PASS; discrepancias documentales válidas se explicitan sin resolver automáticamente B01–B05; discrepancias físicas/integridad no explicadas o no_evaluado impiden PASS; no cierre automático de V4 |

Informe privado: SHA código/perfil, entorno y método, huellas exactas fuente/miembro/procedencia, revisión, denominadores, esperado/observado/delta, estado evaluado/coincide/discrepa/no_evaluado, causa, pendiente, tiempos y recursos. Informe GitHub solo agregado autorizado sin valores o localizadores reales. No ejecutar mientras fuente, procedencia, recursos, responsable o permiso no estén confirmados. Un fallo no habilita corrección de fuente ni de producto.

## PRE-05 — C01 y PQA-01
Dos mandatos contextuales retrospectivos (cierre anterior y PRE), sin acreditar presellado, C01 entrada 180/589/0, salida prevista 182/591/0. Reejecutar los 676 controles históricos íntegros en Windows/Ubuntu y comprobar entrada/salida documental, inventario, hashes y preservación del código. No son nuevos controles de producto. No declarar PASS bilateral hasta obtener ambos jobs exitosos en el SHA exacto. Próxima etapa PRE-CIERRE, después aprobación expresa de ejecución T11-B y confirmación privada de procedencia. No T12.
