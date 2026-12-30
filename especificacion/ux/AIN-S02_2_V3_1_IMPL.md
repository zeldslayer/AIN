# AIN-S02.2-V3.1-IMPL — implementación candidata de T01–T02

Base certificada `84c31bb6ec164bda218a84c1d35efdac6dc25a92`, árbol `dafa130d02015fdf2b12cf8d69b153b9d66c98fd`; [PQA 52734852390](https://github.com/zeldslayer/AIN/actions/runs/52734852390), [cierre ratificación](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8219586889). C01 136/508/0 y 568 históricos, 151 producto. Autoridades [V3-DP01–07](AIN-S02_2_V3_PLAN.md), [SI01/SI02](AIN-S02_2_V3_1_SEAM.md), [cierre SI](AIN-S02_2_V3_1_SEAM_RAT_CIERRE.md).

| Criterio | Frontera pública y evidencia |
|---|---|
| V3-T01 | Publicación de corrección con PID estable, selección atómica indispensable y opciones documentales; snapshot anterior y raw preservados; consulta de claims y contexto exacto, reapertura/intercalado |
| V3-T02 | Validación de motivo, evidencia, claves, tipos, localizadores, selección y CAS; null/omitido/vacío y sobre canónico; no-op exacto y lote mixto; rollback observable y reintento |

Cambios funcionales: CatalogV3 opt-in añade las dos firmas ratificadas; dictionary_v31 implementa el corte, reutiliza la copia transaccional de V1 y la proyección de contexto V2. dictionary_v11 extrae la proyección existente a un helper sin cambiar el contrato ni la deuda overflow V1. Sin DDL. [TDD](../../.github/ain-s02-2-v3-1-impl/TDD.txt): dos rojos auténticos (API ausente y selección no admitida); verde 7 nuevos casos y regresión local parcial de diccionario. Suite completa en PQA sucesor, 151+7=158 pruebas y 568+7=575 controles acumulativos previstos. No se declara aceptación hasta PASS bilateral exacto.

C01: incorporar dos autorizaciones espontáneas retrospectivas, sin presellado (confirmación SEAM-RAT-CIERRE y AIN-S02.2-V3.1-IMPL), salida prevista 138/510/0; ninguna decisión material adicional. Mantener B01 identidad, B02 unidades/factores reales, B03 MT04, B04 efecto/AIN-12C, B05 consumidores abiertas. V2/H01/H02 cerrados. Sin retiro/sustitución, conciliación autónoma, creación de PID por selección, conversión, DDL, migración real, AS, S02.3, V3.2–V3.5, AIN-S04, AIN-04 ni fusión PR #9. Próximo paso: confirmar PQA bilateral y cerrar V3.1.
