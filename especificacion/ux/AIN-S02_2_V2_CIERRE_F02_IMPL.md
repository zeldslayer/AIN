# AIN-S02.2-V2-CIERRE-F02-IMPL — candidato H02

Base exacta `8d6acb4c7a9f9b466ea559190f9fedc65311c27c` (árbol `10089e539852d3fca80576ca0ed67623da6e168e`), [PQA bilateral 563/146](https://github.com/zeldslayer/AIN/actions/runs/52654105273), [ratificación cerrada](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8206323785). Autoridades [F02 ratificado](AIN-S02_2_V2_CIERRE_F02_RAT_CIERRE.md), [matriz FT01–FT05](AIN-S02_2_V2_CIERRE_F02_PLAN.md), [autorización literal](../../continuidad/fuentes/AIN-S02-2-V2-CIERRE-F02-IMPL-AUT.md).

## Diagnóstico y corrección mínima
Reproducción pública CatalogV3, BD sintética: no_effect_observed + scope válido + No observation performed + evidencia observation publicaba rev2 sin ValueError. Dos RED reproducidos. Pruebas discriminantes: resultado arbitrario aceptado, sin alcance o evidencia rechazado, verificación observed y CRLF no corrigen el síntoma. Causa: guarda aceptaba cualquier línea no scope no vacía, no declaración categórica. Cambiar exclusivamente _validate_support de dictionary_v21.py para exigir la gramática ratificada: dos líneas exactas, scope no blanco, segundo token exacto, LF/CRLF y un terminador final opcional. No normaliza almacenamiento, no evalúa notas, no cambia API/DDL ni valores. DP03/DP04 quedan intactas; FT04/05 caracterizan guardas existentes.

| Control | Local | Naturaleza |
|---|---|---|
| FT01 | RED → GREEN | H02, rechazo atómico, revisión previa/última y reapertura |
| FT02 | RED de gramática en base → GREEN | Ambos tokens exactos, LF/CRLF, negativos y literal/snapshot |
| FT03 | GREEN base y sucesor | Independencia de estados y verification |
| FT04 | GREEN base y sucesor | Unidad original literal, no conversión |
| FT05 | GREEN base y sucesor | Propiedad/option vinculada/heading; evidencia adicional y atomicidad |

[TDD y diagnóstico](../../.github/ain-s02-2-v2-cierre-f02-impl/TDD.txt). 23 pruebas históricas del diccionario + 5 nuevas = 28 locales PASS (proyección de 19 archivos base contrastados por Git blob SHA, Python 3.12.16; no suite Qt ni CI bilateral local). Sucesor exige replay exacto 563 históricos, suite producto completa 151 (146 existentes + 5), suite FT01–FT05 exacta sin skips ni expected failures; total acumulado 568. No reinterpretar los 563 como pruebas de producto únicas. Cierre H02 condicionado al PASS bilateral del SHA exacto y conciliación posterior. V2 sigue abierto.

C01 entrada 126/491/0, salida prevista 127/492/0: autorización espontánea retrospectiva (sin presellado). B01–B05 preservadas; F1/F2 no completos, FV04, V3/V4, S02.3, AIN-S04 y AIN-04 no iniciados. No migrar BD real, modificar DDL, otras reglas ni fusionar PR #9.
