# AIN-S02.2-V2-CIERRE-F01 — corrección H01 (candidato)

Base certificada V2.4: `443c504154f81f6415f16bea87b1b3c2bc1036ab`, árbol `6f0e00448efe3761f7dab566544e3992c8a298f3`; CI 52612249551, 562 PASS bilateral. [Cierre V2.4](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8202383262); [auditoría V2 y H01](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8202588006). Autoridad VP01–VP06 y contrato V2.1. Frontera pública CatalogV3.query_claims: revisión positiva o latest; inexistente KeyError, propiedad fuera de revisión KeyError con motivo distinto, otros argumentos inválidos ValueError.

## Diagnóstico y TDD

Reproducción determinista local en base sintética: 2**63-1 devuelve KeyError esperado; 2**63 y 2**100 desencadenan OverflowError de SQLite. Prueba RED ejecutada dos veces, exit 1. Hipótesis: desbordamiento en bind / validación previa / interpretación de resultado. SELECT ? en conexión temporal reproduce el límite antes de interpretar el resultado, confirma desbordamiento de INTEGER. Corrección mínima: en query_claims, para entero positivo >= 2**63, rev=None, por el camino existente de revisión inexistente y rollback; no hay bind imposible. Conserva validación anterior y motivos distintos. No cambia APIs V1, esquema ni reglas de registro. Prueba GREEN 1/1; 23/23 proyección local Python 3.12.16, no acredita regresión integral. Se conserva fixture temporal, consultas negativas y reapertura sin mutación. Evidencia [TDD](../../.github/ain-s02-2-v2-cierre-f01/TDD.txt).

## Límites y salida

Rango superior no representa revisión SQLite; no se añade nuevas revisiones ni DDL. B01–B05 y FV04 preservadas; no acredita CS1 ni completa F1/F2 o CA02/03/07. No V2-CIERRE definitivo, V3, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9.

PQA sucesor previsto: 562 históricos + 1 H01 = 563, 146 pruebas producto, H01 explícito. C01 entrada 119/481/0; salida 122/484/0: tres selecciones espontáneas (cierre V2.4, auditoría V2 pendiente, F01 actual), indexadas retrospectivamente sin presellado ni cierre anticipado de V2. Cierre sujeto al PASS del SHA exacto en Ubuntu y Windows, y conciliación posterior.
