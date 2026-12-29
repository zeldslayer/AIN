# AIN-S02.2-F1/F2-PLAN-RAT-CIERRE — candidato documental (2026-12-29 Lima)

## Autoridad y entrada
Base exacta 76e24e3a6da758cf48f9bc1149b626ad9eab9df1, árbol 85adbb4b5d7187a41bc1f3de23a1af4ab6e650ee. [Certificación bilateral de la espera](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8185818519), [run 52517625771](https://github.com/zeldslayer/AIN/actions/runs/52517625771): Windows 162478722474, Ubuntu 162478722950; ambos PASS entrada y salida, 532 históricos, C01 103/448/6. Main 0f024e3dd8a489d589397276338ea9222d0119c5; PR #9 abierto, borrador y no fusionado.

## Disposición ratificada
Autoridad de alcance: [plan presellado](AIN-S02_2_F1_F2_PLAN.md), [preguntas originales](../../continuidad/fuentes/AIN-S02-2-F1-F2-PLAN-R1.md), [respuesta literal](../../continuidad/fuentes/AIN-S02-2-F1-F2-PLAN-R1_RESPUESTA.md), [cierre C01](../../continuidad/cierres/AIN-S02-2-F1-F2-PLAN-R1.json). Las seis decisiones reciben aprobación explícita individual sin modificación.

| ID | Disposición | Alcance ratificado |
|---|---|---|
| FV01 | Sí | V1 fuente sintética → revisión persistida → consulta tras reapertura, misma SQLite v3 opt-in; solo fuente, ocurrencias, definiciones y vínculos. |
| FV02 | Sí | TSV-V1 estrictamente sintético; conservar bytes, localizadores y literales; no importador PropertiesC ni donante real. |
| FV03 | Sí | Identidad por SHA-256 de bytes y procedencia canónica, cotejo de contenido real; no-op únicamente para fuente/procedencia idénticas en revisión vigente. |
| FV04 | Sí | Identidad opaca estable para clave exacta unívoca; flags sin ID, duplicados preservados y ambigüedades sin ID. |
| FV05 | Sí | Fronteras ImportarFuente y ConsultarRevision; transacción única, revisión esperada obligatoria, rechazo de obsoleta, consulta histórica y rollback. |
| FV06 | Sí | T01–T12 y V1.1–V1.4; TDD y controles acumulativos; autorización de implementación separada. |

Los enunciados completos y límites normativos son los del plan original, no los resúmenes de esta tabla. No cambiar DP01–DP06, PF01–PF06, F1/F2 ni DP06-MIG. Mantener B01–B05 y las obligaciones de aceptación abiertas. Ninguna prueba funcional nueva ni cambio de DDL, migración, importación real, recuperación, API, UI, CLI ni producto. Catalog/CLI v2 por defecto. La ratificación no acepta funcionalmente V1, F1 o F2; T01–T12 aún no ejecutados.

## C01 y PQA-01
Entrada 103 lotes/448 registros/6 pendientes; salida prevista 103/448/0. Mismo lote y población; nueva fuente y cierre, no reescribir preguntas. Perfil sucesor reproduce gate de espera sobre su SHA exacto y verifica integridad documental, huellas, diff, disposición y conservación histórica. Mínimo 532 controles sin doble conteo; no se incorporan tests de V1. Cierre formal propio condicionado al PASS bilateral del sucesor exacto, no acreditado por este acta candidata.

## Paso siguiente condicionado
Confirmar bilateralidad del sucesor. Con cierre certificado, solicitar autorización expresa exclusiva de V1.1 (T01–T02); no iniciarla automáticamente. Sin S02.3, AIN-S04, AIN-04 ni fusión del PR #9.
