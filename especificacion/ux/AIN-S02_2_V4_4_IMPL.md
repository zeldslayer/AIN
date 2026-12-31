# AIN-S02.2-V4.4-IMPL — T07–T08

Base certificada: `70e3e55ae791d8cd92a16b90a61eebaf74664e43`, árbol `7e873a2e047600c807fac0fe7668b04bcc754b43`; [PQA bilateral previo](https://github.com/zeldslayer/AIN/actions/runs/52895297604). Contrato íntegro [A01–A07](AIN-S02_2_V4_4_RAT_CIERRE.md), DP04, DP05, DP07. Mandato literal C01, sin presellado retrospectivo. Candidato sometido a PQA bilateral; no equivale a cierre.

## Implementación y aceptación focal

- T07-A/B: lexemas 0, false, None y vacío, estados explícitos, campo físico y cabecera, raw preservado; rechazo de cabecera/List/no mapeado.
- T07-C/D: mapeo contextual exacto, multiplicidad, maestros separados, PID, soporte e invalidez del lote completo, revisión obsoleta, roles aislados de V2.
- T08-A/B: original histórico por revisión/número, propuesta y autorización explícitas, consulta y copias verificadas; no aplicar adaptación a AS.
- T08-C: conversiones exactas con prueba independiente del factor; métricas pendientes sin factor.
- T08-D: rollback por copia incompleta o alteración de claims, evidencia, origen y contexto; edges preservados, reapertura y archivo sin reactivar PID.

Fronteras nuevas en CatalogV3: register_donor_claims y query_donor_claims. Sin DDL ni cambio de API histórica. Exclusivamente archivos y bases sintéticos temporales. Sin migración real ni datos privados.

## TDD y revisión

Señales RED/GREEN y límites locales en [TDD.txt](../../.github/ain-s02-2-v4-4-impl/TDD.txt). Revisión independiente inicial detectó integridad de fuentes/contextos, binding original vigente y contrato de errores; se añadieron regresiones y correcciones. La revisión final se registra separadamente por eje en REGISTRO_REVISION.json.

Entrada 639 controles (222 pruebas producto); salida prevista 656 (239 producto, 17 casos nuevos), C01 de 174/571/0 a 175/572/0; el gate comprueba ambas poblaciones y replay de la historia. No se acredita PASS bilateral antes de comprobar ambos jobs en SHA exacto.

## Reservas y restricciones

B01 (identidad/duplicados), B02 (unidades/factor real), B03 (MT04), B04 (efecto/AIN-12C), B05 (consumidores futuros) permanecen abiertas; reserva de rendimiento sin umbral nuevo ni certificación adicional. V4.5, S02.3, AIN-S04 y AIN-04 no iniciadas; PR #9 sin fusión. Cierre T07–T08 posterior a conciliación de PQA y C01.
