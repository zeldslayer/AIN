# AIN-S02.2-V4.2 · Contrato ratificado de importación ZIP

El propietario ratificó expresamente Z01–Z06 en conjunto. Rige el dialecto `netinfo-zip-v1` conforme a DP02 y DP07 del [plan ratificado](AIN-S02_2_V4_PLAN_RAT_CIERRE.md). El cierre documental de R1 se hace efectivo al obtener PASS bilateral del commit que incorpora esta acta. T03 y T04 siguen sin implementar ni ejecutar.

## Trazabilidad de R1

La [auditoría y propuesta](AIN-S02_2_V4_2.md) se conserva íntegra en la base fc984c1129afa40afe42f707d08481968095c496, árbol 79d7abaa2406fed0846abe9e6f3bab2648723ad6. El [PQA de espera](https://github.com/zeldslayer/AIN/actions/runs/52842709552) acreditó 610 controles por sistema, DO 115/115 y C01 165/550/6. Este documento sustituye únicamente el estado pendiente y formaliza Z05 opción A. Permanecen vigentes las seis cláusulas, las huellas y los criterios de aceptación originales.

[Plan sellado](../../continuidad/planes/AIN-S02-2-V4-2-R1.json) · [Preguntas](../../continuidad/fuentes/AIN-S02-2-V4-2-R1.md) · [Respuesta literal](../../continuidad/fuentes/AIN-S02-2-V4-2-R1-RESPUESTA.md) · [Cierre individualizado](../../continuidad/cierres/AIN-S02-2-V4-2-R1.json)

Una respuesta conjunta dispone seis registros existentes. El resultado esperado de C01 es 165 lotes, 550 registros y 0 pendientes. No se crea un lote adicional por el mismo mandato. Los conteos de la tabla son referencias documentales, sin fuerza de límite ni clave.

## Z01 — Contenedor

Exactamente una entrada regular por nombre de la tabla, ASCII exacto, sin cambiar caja, recortar ni normalizar. member_no desde 1 en orden del directorio central, independiente del papel lógico. No extraer a disco. ZIP clásico monovolumen, métodos 0 u 8, sin cifrado, ZIP64, descriptor de datos, rutas, enlaces, directorios, nombres alternativos ni miembros extra. Permitir metadatos de tiempo sin efecto semántico. Validar nombres crudos y longitudes antes de cualquier truncamiento, concordancia local/central en nombre, método, flags, CRC y tamaños (admitir archivo DOS 0x20 sin modo Unix y extra temporal NTFS 0x000a central de 36 bytes sin extra local), rangos sin solapes ni entradas ocultas, fin de flujo, tamaños y CRC. Rechazar también alias, NUL, truncación, prefijos o sufijos ajenos. Política exclusiva de este dialecto.

## Z02 — Gramática y mapa

Cada huella cubre exactamente la primera línea UTF-8 sin CRLF, incluidos todos los TAB. Vincula nombre, orden y grafía de columnas. Para cada TSV el campo j corresponde únicamente al token j de su propia cabecera. Sin alias, recorte, escape, inferencia de tipos o traducción. Prohibir BOM, NUL, UTF-8 inválido y finales mixtos o ausentes. CRLF obligatorio por línea TSV, LF por línea List. Una línea física por registro. Comillas ordinarias sin semántica CSV. Separar por TAB conservando extremos vacíos. Sin CR o LF internos. El terminador final no crea otra fila.

| Nombre | Datos | Ancho | SHA-256 de cabecera |
|---|---:|---:|---|
| NetInfo_LaneProps.tsv | 31508 | 27 | 6c8a1057657a7bbbc6b96d795ee1caab16856bce52660ecad7a8fcf24cc5a3e2 |
| NetInfo_Lanes.tsv | 4385 | 11 | 8dcfc17f24b06e4559e4baa2a0a18aa109bccf42c4995fe5bc1111c187a06a8f |
| NetInfo_List.txt | 761 | 1 | Sin cabecera |
| NetInfo_Master.tsv | 761 | 17 | 93332b52c3ccd929ed8cc4bab5302ee7a9ca877fc08581a630c9abd8cdc8279e |
| NetInfo_Master_v2.tsv | 761 | 51 | a43d9628b29844aac42cbb2b5985d0be1a879be97b11bb0a31dba1665d3214a4 |
| NetInfo_Nodes.tsv | 2333 | 30 | b315b1d2039c96adb3d26108145c64fc13bdf61cd9795cc492cf86f2ec109c5d |
| NetInfo_Segments.tsv | 1676 | 31 | f45c7935f5a94c804a8d0f3dcf296c6107fd29d0fc076e29421bd4e2f69956dc |

## Z03 — Ocurrencias

Al menos una fila de datos en cada miembro. List es inventario independiente de una columna sin TAB, sin líneas vacías, sin cabecera ni correspondencia implícita. No sumar List y los dos maestros como activos ni exigir igualdad de filas. Conservar repeticiones físicas aunque sean idénticas. Una celda TSV presente vacía vale cadena vacía. Si falta columna o archivo, rechazar todo. Conservar espacios, ceros, signos y flags.

Localizador (source_id, member_no, record_no, ordinal). record_no desde 1, incluida cabecera TSV. Padre ordinal 0 sin parent_ordinal, donor_header para cabecera o donor_row para datos, raw_text línea sin terminador. Hijo donor_field por posición desde 1 incluso en cabecera y List, parent_ordinal 0, raw_text token íntegro. entity_literal nulo, literal nulo en padre y token en hijo. Binding not_applicable sin property_id, motivo documental. Sin definiciones, claims ni edges nuevos. Ejemplo fabricado de sufijo TAB seguido de CRLF produce un último campo vacío. Quitar el TAB reduce la anchura y rechaza el lote.

## Z04 — Frontera observable

En codigo/ain, catalog_v3.py ya ofrece CatalogV3 opt-in. Conservar import_source(raw, provenance, expected_revision) y query_revision(revision o latest). Módulo interno aislado. Procedencia V1 exacta de dictionary_v11.py, version 1, source_kind donor_export, format zip, dialect netinfo-zip-v1, encoding utf-8. Conservar name, method, edition, tool, tool_version y origin_date con reglas actuales y JSON canónico. Sin autodetección ni fallback. Resultado revision, source_id y state new o unchanged. ValueError por rechazo contractual, conservar errores de almacenamiento con rollback.

schema_v3.py admite ZIP, dict_member y tipos de ocurrencia necesarios. El escritor actual fija property_document y miembro 1. La lista de formatos y _snapshot todavía impiden ZIP. El hash del ZIP completo no valida un miembro. Conservar dict_source.raw_bytes una vez y SHA-256 por flujo descomprimido en dict_member. En lectura revalidar fuente y canon, conjunto, orden, nombre y digest de cada miembro frente a los bytes originales. Fallar ante divergencia. Mantener forma pública, sin exponer columnas adicionales. Revisiones previas estables, miembros y ocurrencias ordenados como V1. Conservar V1–V3 y PropertiesC sin cambios de contrato.

## Z05 — Identidad y atomicidad

Validar revisión entera vigente dentro de transacción incluso para reintentos. Igual par de hashes exige mismos bytes y mismo canon antes de unchanged, sin nueva revisión. Si colisionan con contenidos distintos, rechazo. El esquema UNIQUE(content_sha256,provenance_sha256) permite repetir BLOB al variar metadatos. Para ZIP idéntico con otro canon, rechazar por conflicto explícito antes de insertar. La segunda procedencia queda sin registrar en V4.2 (opción A). Alternativa de compartir BLOB entre procedencias requiere revisar esquema por separado. ZIP reempaquetado con bytes distintos es fuente distinta aunque coincidan miembros. Una sola revisión por alta válida. Fallo tardío revierte fuentes, miembros, ocurrencias, bindings y revisión.

## Z06 — Recursos

Máximos inclusivos por operación. ZIP 16 MiB, directorio central 64 KiB, siete miembros, 12 MiB descomprimidos por miembro y 24 MiB en total, expansión por miembro y global 100 a 1 sobre bytes comprimidos de carga, tamaño comprimido cero inválido. Línea sin terminador 16 KiB, celda 4 KiB, 50 000 líneas físicas por miembro, 80 000 totales y 2 000 000 de ocurrencias incluidos padres y cabeceras. KiB y MiB binarios. Comprobar antes de reservar y durante lectura incremental acotada, contar bytes efectivos y abortar al exceder cualquier techo. Misma política en reapertura. La referencia suma 1 115 764 ocurrencias bajo Z03. La proyección acumulativa y las copias por revisión pueden dominar RAM y disco. Medir en bases sintéticas antes de aceptar, sin prometer capacidad del equipo real.

## Aceptación futura por frontera pública

- V4-T03 / PF02, PF05, CA03. Siete miembros fabricados, orden permutado, archivo DOS con extra temporal solo central y ambos métodos, maestros distinguibles, List, campos inicial, intermedio y final vacíos, Unicode, espacios, flags, duplicado físico. Comprobar bytes, localizadores y valores exactos por consulta, reabrir, repetir y comparar revisión anterior y latest. Dos filas por miembro dan 20 padres y 503 hijos (3 × 167 + 2). Verificar procedencia e integridad. CI usará cabeceras fabricadas con mapa de huellas de prueba aislado mediante sustitución interna solo en pruebas, jamás un selector público. Probar también rechazo del mapa fabricado con configuración normal. Esto no demuestra aceptación del donante real.
- V4-T04 / PF02, PF06. Variar un defecto por caso en fixture válido. Cubrir rutas absolutas y relativas, duplicado, falta, extra, enlace, cifrado, CRC, truncación, discordancia central, formato desconocido, cabecera permutada, BOM, UTF-8 roto, CRLF/LF incorrecto, fila vacía, ancho ±1, revisión obsoleta, colisión y conflicto de procedencia. Verificar límite y exceso mínimo con presupuestos reducidos de prueba donde otra cota lo enmascare. Forzar fallo tras escritura parcial. Comparar estado completo antes y tras reapertura, sin artefactos extraídos. Corromper digest o inventario en copia sintética y exigir fallo de lectura.

## Estado y límites del cierre

B01 identidad y duplicados, B02 unidades y factor real, B03 MT04, B04 efecto y AIN-12C y B05 consumidores futuros permanecen abiertas. Z05 solo regula la identidad documental de la fuente ZIP. Z06 exige mediciones sintéticas antes de la aceptación. La ejecución histórica de 610 controles no acredita el comportamiento futuro de T03–T04.

Se requiere autorización separada para implementar. Sin cambios de producto, pruebas funcionales, DDL, migración, datos reales, V4.3, S02.3, AIN-S04, AIN-04 ni fusión del PR #9.
