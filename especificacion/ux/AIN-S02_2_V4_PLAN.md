# AIN-S02.2-V4-PLAN — Importación documental real, trazabilidad de donantes y conciliación
Fecha 2026-12-30 (Lima). Base certificada V3: 859c33d021bf2928299c6ff376a17f4ae38a7542, árbol efbc4f61d4f245b9e861a6b155b9146d4e8963db. [Acta V3](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8228782656), [H02](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8228700822), [PQA bilateral 603](https://github.com/zeldslayer/AIN/actions/runs/52796993869). V1–V3, H01/H02 cerrados; V4 no implementada. Autoridad: [FV06](AIN-S02_2_F1_F2_PLAN.md), [VP06](AIN-S02_2_V2_PLAN.md), [PF01–PF06](AIN-S02_2_SQLITE_DISENO.md), [CA02/03/07](AIN-S02_0_AUDITORIA.md), [V3](AIN-S02_2_V3_PLAN.md), [contrato entrada](AIN-S02_2_ENTRADA_CONTRATO.json). No se modifica ninguna decisión ratificada. Prevalecen los cierres ratificados: [DP01–DP06](AIN-S02_1_RAT_CIERRE.md), [F1/F2](AIN-S02_2_RAT_CIERRE.md), [PF01–PF06](AIN-S02_2_SQLITE_RAT.md), [FV01–FV06](AIN-S02_2_F1_F2_PLAN_RAT_CIERRE.md), [VP01–VP06](AIN-S02_2_V2_PLAN_RAT_CIERRE.md), [F02-DP01–04](AIN-S02_2_V2_CIERRE_F02_RAT_CIERRE.md), [V3-DP01–07](AIN-S02_2_V3_PLAN_RAT_CIERRE.md), [SI01–02](AIN-S02_2_V3_1_SEAM_RAT_CIERRE.md). Referencias del árbol remoto exacto (no del subconjunto local); [esquema](../../codigo/ain/schema_v3.py), [CatalogV3](../../codigo/ain/catalog_v3.py).

## Auditoría de frontera
| Obligación | Situación y brecha | Corte propuesto |
|---|---|---|
| CA02 / PF02 / FV06 | V1 acepta solo synthetic-tsv-v1; PropertiesC real requiere gramática explícita, raw bytes y localización física; traducción/interpretación independientes V3 | V4.1 |
| CA03 / PF02–03 | raíz/ordinal y conflicto ya implementados para fixture; población histórica aún no conciliada | V4.1, V4.5 |
| CA03 / PF05 | esquema donor_row/donor_header/donor_field y donor_edge existe; no hay importador, escritor ni consulta donante real | V4.2–V4.3 |
| CA03/07 / PF04–05 | V2 admite definition; V3 conversión acreditada; faltan donor_original y adaptation con evidencia específica y relación no destructiva | V4.4 |
| PF06 / F1–F2 | atomicidad y aislamiento ya ensayados sintéticamente; falta reapertura y conciliación transversal con formato real | V4.5 |
| CA02/03/07 | aceptación global pendiente, no se equipara plan o importación raw a certificación CS1 | auditoría posterior |

## Evidencia documental y confidencialidad
PropertiesC.txt e inventario histórico: 213 líneas, 188 entradas (108 property, 80 flag_description) + 25 no entradas; 543 opciones; 8 WaitingPath (9/10, líneas 97/99/101/103), Position Lane/LaneProp separados. Valores de referencia tomados de auditoría CA02/03 y PF; no reimportados en este PLAN. Cotejo de lectura Git sobre el blob d877fbb87d8027bab58f9929990805f80f3d4bda: 213 líneas, cinco encabezados # de propiedades y tres ## de flags; L73 y L97 muestran marcador literal Tiene estas opciones: con y sin espacio anterior, L106 RGB con comas que no constituyen opciones. Inventario blob 9f571d6b3296d1095fc27a8ff1a58ac2474124f8. Estos ejemplos requieren gramática por sección y marcador acreditado, no dividir cada coma indiscriminadamente.
Revisión local de addons.zip aportado por usuario: SHA-256 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7, 7 miembros, CRC íntegro, sin BOM; TSV CRLF y List LF. Conteos de líneas físicas y columnas, no equivalencia semántica:
| Miembro | Datos | Columnas |
|---|---:|---:|
| NetInfo_Master.tsv | 761 | 17 |
| NetInfo_Master_v2.tsv | 761 | 51 |
| NetInfo_Lanes.tsv | 4385 | 11 |
| NetInfo_LaneProps.tsv | 31508 | 27 |
| NetInfo_Nodes.tsv | 2333 | 30 |
| NetInfo_Segments.tsv | 1676 | 31 |
| NetInfo_List.txt | 761 (sin cabecera tabular) | 1 |
Todas las filas TSV tienen la anchura de su cabecera por separación literal TAB. No sumar maestros y lista como activos distintos ni inferir claves por nombre o posición. El cotejo local solo contó bytes/líneas/columnas; no inspeccionó valores, no publicó archivo, ni importó la base. CI público exclusivamente fixtures fabricados; evidencia real local deliberadamente separada. No comparar Web/Steam ni recuperar datos ajenos.

## V4-DP01 — Ingesta de documentos
Proponer un dialecto explícito de PropertiesC, separado del sintético existente. Previo a codificar: derivar gramática del archivo exacto y cotejar inventario, documentar encabezados/flags/opciones/blancos y límites; no inventar delimitadores. Bytes SHA-256, procedencia canónica, idempotencia exacta, posición física, raw_text y orden, ninguna normalización de literal, opciones repetidas con ordinal distinto. Error estructural => rechazo atómico con localizador; ambigüedad semántica explícita sin PID automático. No reemplazar V1. Flags de descripción, encabezados, blancos y opciones no reciben PID propio; motivo not_applicable donde corresponda. Extender validación y snapshot por dialecto sin alterar synthetic-tsv-v1.
## V4-DP02 — Ingesta de donantes
Proponer dialecto versionado explícito de los siete miembros históricos con mapeo de cabeceras y contrato de List previo a codificar. Usar dict_source ZIP, member y ocurrencias sin extraer a rutas arbitrarias; preserve orden del archivo, bytes crudos, cabeceras, celdas vacías y filas duplicadas, no convertir flags ni números automáticamente. Rechazar nombre de miembro duplicado solo para este dialecto histórico de siete miembros (no redefinir PF02 para formatos futuros); verificar SHA-256 descomprimido por miembro y cotejo de bytes/canon ante colisión, sin duplicar BLOB fuente. Rechazar ruta insegura, miembro no esperado, codificación/anchura incompatible o límite de recursos definido antes de implementación; nunca subir donantes al repo público. Idempotencia y procedencia como V1.
## V4-DP03 — Enlaces de donantes
Proponer dict_donor_edge solo por referencia raw y localizador completo acreditado. Previo a codificar, identificar campos y cardinalidades en cabeceras/ejemplos locales minimizados; si no se acredita destino único, unresolved con destino nulo, motivo/evidencia visibles, sin coincidencia heurística ni enlace AS. Conservar roles de ambas versiones Master, múltiples referencias y orden. Los extremos from/to acreditados son donor_row visibles en esa revisión; evidencia es el donor_field de referencia completo. dict_donor_edge carece de reason/note: antes de implementar demostrar representación documental de motivo sin sobrecargar raw_reference/relation_literal; si no es posible suspender y ratificar aparte, sin DDL implícito. Revisión histórica intacta; no resolver B01.
## V4-DP04 — Claims de donante
Proponer donor_original explícito por propiedad activa y triple de contexto, con enlace al campo original raw, evidencia original de Property ID acreditada, propósito donor en donor_field, identidad/contexto y soporte V2 para ejes; sin mapeo acreditado queda raw sin claim. Separar valores tipados y ejes, no deducir availability/effect/verification ni unidades del texto; no generar claims en lote por mera presencia de columnas. Mantener API y lectura V2/V3 sin alterar su significado.
## V4-DP05 — Adaptación y unidades
Proponer claim adaptation como propuesta independiente, vinculada documentalmente a donor_original y evidencia original de Property ID, propósito donor/adaptation explícitos, motivo y contexto; no sobrescribir original, aplicar al Candidate/AS ni elegir ganador. Conversión solo con unidad/factor acreditados y exactitud V3; Max Slope u otros sin factor quedan raw/estado explícito. B02/B04 no resueltas. Antes de implementar, demostrar cómo identificar vínculo con original dentro de esquema 3 sin DDL; si imposible, detener y ratificar cambio separado.
## V4-DP06 — Conciliación, consulta e historial
Proponer consulta por revisión y localizadores completos, población de origen vs ocurrencias vs bindings vs claims vs relaciones; categorías disjuntas y denominadores explícitos, sin doble conteo; diferencias con motivo rastreable. No prometer todas las correspondencias como identificadas. Ejecutar fixtures análogos en CI; importación y cotejo de artefactos reales únicamente en base aislada local tras autorización específica, con informe agregado sin publicar datos privados. Brecha de integración concreta: _append_revision de V1 hoy no copia dict_donor_edge; _snapshot usa validación de procedencia sintética y digest de miembro igual al de fuente. Prever extensión interna por dialecto y miembro (SHA-256 individual distinto en ZIP), copia de edges en todo sucesor V1/V2/V3, sin cambiar sus contratos. Prueba de reapertura, revisión previa, reimportación, stale/conflicto y fallo transaccional; no migración de base real ni nuevo DDL.
## V4-DP07 — Secuencia, límites y criterio de cierre
Proponer cinco verticales TDD con puerta bilateral y cierre individual, más auditoría integral V4. Antes de cada vertical, ratificar frontera pública/gramática donde no esté acreditada (sin API genérica ni DDL por defecto); reutilizar CatalogV3 opt-in y transacciones existentes, módulo de formato aislado, sin fallback sintético silencioso. V4 PLAN no autoriza sus implementaciones. No levantar B01–B05 por conteos, fixtures o importación raw. CA02/03/07, F1/F2 y S02.2 requieren aceptación posterior.

## Escenarios de aceptación propuestos (no ejecutados)
| ID | Vertical | Frontera observable y prueba | Autoridad |
|---|---|---|---|
| V4-T01 | V4.1 | Documento pequeño de gramática acreditada: bytes, orden, blank/heading/property/flag/option, grafía exacta, flags descriptivos/heading/blank/options sin PID propio, reapertura | PF02 CA02/03 |
| V4-T02 | V4.1 | Duplicados WaitingPath análogos; homónimos, conflicto, idempotencia y otra procedencia; entrada inválida sin mutación | FV04 CA03 B01 |
| V4-T03 | V4.2 | ZIP sintético siete miembros análogos, cabecera y filas/celdas raw incluidas, vacío vs ausencia, ambos maestros separados | PF02/05 CA03 |
| V4-T04 | V4.2 | Rechazo zip inseguro, miembro duplicado, dialecto desconocido, codificación o anchura inválida, tamaño excesivo; no mutación | PF02/06 |
| V4-T05 | V4.3 | Enlace acreditado entre donor_row, referencia raw y evidencia; cardinalidad múltiple, no vínculo AS | PF05 CA03 |
| V4-T06 | V4.3 | Destino ausente/ambiguo queda unresolved; localizador ajeno/falso rechazado; revisión anterior intacta | PF05 B01 |
| V4-T07 | V4.4 | donor_original con soporte raw y definición/contexto explícitos; sin soporte queda raw; 0/false/None separados | PF04/05 CA02/03 |
| V4-T08 | V4.4 | adaptation independiente con donor y adaptation; raw original intacto; sin autorización no claim; conversión exacta acreditada, falta factor no convertida | PF05 CA07 B02/B04 |
| V4-T09 | V4.5 | Consulta por revisión, conteo por miembro/tipo y discrepancia documentada; no combinar maestro/lista; no equivalencia raw/claim | PF03/05 CA03 |
| V4-T10 | V4.5 | Lote obsoleto, rollback inducido, reapertura, reintento, intercalar importación ZIP → import_source V1 → register_claims V2 → publish_semantic_revision V3; edges, miembros y consultas old/latest intactos tras reapertura; AS y SQLite v2 por defecto intactos; preservar V1–V3 | PF06 |
| V4-T11 | V4.5 | Cotejo local autorizado de poblaciones históricas exactas: 213 raíces, 188 entradas, 543 opciones, 80 flags descriptivos sin PID, 8 WaitingPath y Position Lane/LaneProp separados; conteos por miembro según tabla, diferencias explicadas y evidencia agregada; sin fuentes privadas en CI | FV06 VP06 CA02/03 |
| V4-T12 | auditoría | Matriz F1/F2 y CA02/03/07, faltantes, pruebas de integridad y PQA bilateral sin cierre automático de S02.2 | VP06 PF06 |

## Reservas y exclusiones
B01 identidad/cotejo UI/duplicados; B02 unidades/factor real; B03 MT04; B04 efecto/AIN-12C; B05 consumidores futuros: todas abiertas, sin redefinir ni levantar. Deuda V1 overflow separada. No DDL, migración real, importación efectiva, UI, CLI, AS, S02.3, AIN-S04 ni AIN-04. No merge PR #9; main y cabeza PR intactos.
C01: 150/522/0 entrada; tres autorizaciones retrospectivas literales sin presellado, siete preguntas prospectivas pendientes: salida 154/532/7. PQA reproduce exactamente 603 controles (186 producto), protege todo código/pruebas e inventario. No presentar DP para ratificación hasta PASS bilateral SHA exacto. No se crea control funcional nuevo en PLAN.

### Conciliación de autorizaciones
- AIN-S02.2-V3-CIERRE-F01-CIERRE: cierre H02 acreditado en acta anterior.
- AIN-S02.2-V3-CIERRE-R2: cierre integral V3 acreditado en acta anterior.
- AIN-S02.2-V4-PLAN: alcance documental autorizado en este corte.
