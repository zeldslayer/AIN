# AIN-S02.2-V4.1-IMPL — T01–T02, DP01 y SI01–SI03

Base `391557963c006abb7c8aee802215e44d2073c756`, árbol `c6530652b3f1285f92f8b229a08dc174ded1dae4`. [PQA bilateral de entrada](https://github.com/zeldslayer/AIN/actions/runs/52821978992), Ubuntu 163509750430, Windows 163509750845: 603 controles, 186 pruebas producto, C01 159/539/0. [Cierre SI01–SI03](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8232644015). [Contrato exacto](AIN-S02_2_V4_1_SEAM.md), [ratificación](AIN-S02_2_V4_1_SEAM_RAT_CIERRE.md).

## AIN-S02.2-V4.1-SEAM-RAT-CIERRE
Solicitud retrospectiva de confirmar el PASS bilateral y cerrar SI01–SI03. Evidencia literal en continuidad; no se acredita presellado.

## AIN-S02.2-V4.1-IMPL
Autorización expresa de T01–T02 conforme a DP01 y SI01–SI03. Se añade el dialecto explícito text / propertiesc-text-v1 / UTF-8, exclusivamente mediante CatalogV3.import_source. Se preservan bytes, procedencia, ámbitos, líneas físicas, literales, descripciones, opciones y orden. Reutiliza identidad, transacción, revisión esperada, idempotencia, bindings y snapshots V1. El único ajuste transversal es extracción de descripción nativa por dialecto de la procedencia canónica y concordancia del formato persistido en las acciones V3 existentes (antes asumían TSV). No reglas nuevas de selección o conciliación, sin DDL ni API adicional.

| Criterio | Evidencia sintética pública |
|---|---|
| T01 | Dos pruebas: fuente/miembro/ocurrencias/snapshot y reapertura; ocho encabezados, blancos, descripciones, tokens, duplicados y ordinales. |
| T02 | Cinco pruebas: rechazo sin mutación, identidad y procedencia mixta, corrección V3, selección y conciliación explícitas V3, rechazo de metadato persistido incoherente. |

Siete pruebas nuevas: 603 + 7 = 610 controles previstos; 186 + 7 = 193 pruebas de producto. Regresión local de proyección exacta: 83 pruebas (76 históricas + 7) PASS; no equivale a la suite completa. Registro TDD disponible en el perfil. PQA de salida bilateral pendiente del SHA publicado. C01 161/541/0 previsto, dos autorizaciones retrospectivas sin presellado.

B01 identidad/cotejo; B02 unidades/factor; B03 MT04; B04 efecto/AIN-12C; B05 consumidores futuros siguen abiertas. No se importa PropertiesC real, no se modifica fuente original, no se migra base real. Sin V4.2, S02.3, AIN-S04, AIN-04 ni fusión PR #9. Cierre de T01–T02 requiere PQA bilateral exacto.

Revisión independiente: se reprodujo H01 (formato SQLite redundante alterado podía reinterpretar una descripción). Se corrigió mediante prueba RED/GREEN de consulta y publicación, selección del dialecto canónico y comprobación de concordancia, sin tocar DDL.

## Conciliación C01 de SI01–SI03
El candidato 1456c48cfef2797030dbcb202fe521a7e90fdf1c falló en C01 de salida en ambos sistemas (run 52831250460). El identificador de etapa no figuraba en la solicitud literal de cierre. El lote AIN-S02-2-V4-1-SEAM-RAT-CIERRE-AUT utiliza ahora SI01–SI03 como ID y ancla del único mandato de cierre. Se mantienen las tres ratificaciones individuales previas y las dos fuentes literales sin cambios. Rama hermana desde la misma base certificada, sin alterar el candidato fallido, código, pruebas ni verificador. Pendiente de certificación bilateral.
