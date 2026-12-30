# AIN-S02.2-V2-CIERRE-F02-PLAN — propuesta pendiente de ratificación

Base certificada F01: `53b6b8b2ce6aedf8660b5d456f6c26627cd1f85c`, árbol `48b086a3cc3139952a6b0fc80fc210ab22e5591b`, [CI 52642556710](https://github.com/zeldslayer/AIN/actions/runs/52642556710), 563 históricos / 146 producto, C01 122/484/0; [H01 cerrado](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8204648281), [R2/H02](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8204851973). Autoridad [VP01–VP06](AIN-S02_2_V2_PLAN.md) y [ratificación](AIN-S02_2_V2_PLAN_RAT_CIERRE.md). No implementar, no DDL, no V2 cerrado.

## Trazabilidad de autorizaciones
- AIN-S02.2-V2-CIERRE-F01-CIERRE: confirmación previa H01.
- AIN-S02.2-V2-CIERRE-R2: revalidación integral previa que detectó H02.
- AIN-S02.2-V2-CIERRE-F02-PLAN/RAT: autorización documental vigente, no implementación.

## Hallazgo H02 y frontera propuesta
VP03 exige observación acotada, no mera falta de información. R2 reprodujo aceptación de scope: synthetic run A seguido de No observation performed como no_effect_observed, con nota contradictoria: revisión 1 pasó a 2. La guardia detecta cualquier línea no scope. El defecto es falta de declaración categórica, no falta de análisis lingüístico. Aún abierto. El sistema custodia afirmaciones explícitas sintéticas, nunca certifica la verdad del texto libre; ninguna gramática puede garantizar que una persona no mienta ni detectar toda negación en alcance o notas. No usar NLP ni blacklist. Se propone aprovechar campos existentes: effect_state, observation, evidence; preservar literalmente la observación, no agregar campos, DDL, conversiones ni normalizaciones.

| Estado de efecto | Declaración y límites propuestos |
|---|---|
| observed_effect | Mantener guardas actuales: efecto textual, observación y evidencia observation explícitos. |
| no_effect_observed | F02-DP01 / F02-DP02: observación de dos líneas, scope: seguido de alcance no vacío (no exclusivamente espacios), luego result: no_effect_observed o el literal histórico exacto No effect observed. No se admiten renglones adicionales, dato ausente o resultado incompatible. Saltos LF/CRLF se reconocen sin cambiar bytes; un terminador final no crea renglón adicional. No trim/casefold del token. |
| unknown / pending | Distinguir desconocimiento de pendiente de comprobación, no afirmar ausencia de efecto. Pueden coexistir con una observación que no investigue ese efecto; no prohibir observaciones independientes. |
| not_applicable | Mantener estado explícito, no deducir ausencia. |

Verification/effect son independientes. No se deduce verification=observed de efecto ni se modifica su contrato. Las notas libres son evidencia declarada, no una segunda fuente categórica de resultado; incluso con token válido no se acredita veracidad del texto. Se limita la forma sintáctica de la frontera negativa, no se promete validación semántica universal. DP02 ratifica el formato de alcance ya introducido en V2.2 y lo precisa en cuanto al resultado, preservando VT04 histórico. El texto libre de una línea aunque parezca una observación negativa no basta. Si se requiere admitir otra forma, solicitar decisión nueva.

## Convenciones detectadas en R2
F02-DP03: conservar exigencia V2.2 de ancla de unidad nativa original, literal exacto; notas adicionales no sustituyen, B02 intacta. F02-DP04: conservar restricción original a kind=property, linked, PID activo, revisión visible; encabezado/opción no constituyen ancla de definición aunque opción vinculada; adicional permitido no equivale a inferencia de enum ni identidad. B01/FV04 intactas. Estas convenciones son propuestas de ratificación, no correcciones funcionales. Ver preguntas [F02-DP01–DP04](../../continuidad/fuentes/AIN-S02-2-V2-CIERRE-F02-PLAN-R1.md).

## Matriz de aceptación futura, no ejecutada
| ID | Resultado esperado (frontera CatalogV3, BD sintética) |
|---|---|
| FT01 | Repro H02 con scope + No observation performed y evidencia de falta de observación: ValueError, última y anterior intactas, reapertura; RED antes del cambio; GREEN después. |
| FT02 | Positivos de ambos tokens exactos, alcance no vacío, evidencia observation; literal retornado y snapshot intactos. Negativos: ausencia de resultado, token contrario/duplicado, scope vacío, líneas extra, texto libre no estructurado, variación de token, falta de evidencia. LF/CRLF y terminador final compatibles; no se reescriben bytes. |
| FT03 | unknown/pending/not_applicable independientes; observed_effect y verification mantienen contrato; no inferir ausencia de efecto ni rechazar observación no relacionada. |
| FT04 | Caracterizar convención unidad original: exactitud, soporte adicional aislado no suficiente; sin conversión y sin cambio de valor. |
| FT05 | Caracterizar ancla propiedad frente a opción vinculada/encabezado, adicionales válidos, rechazo atómico de original no válido. |

FT01–FT05 son propuestas, no controles nuevos acreditados. Para implementación futura exigir autorización separada, TDD sin modificar pruebas heredadas, regresión, dos ejes, perfil sucesor bilateral. No fabricar RED de caracterizaciones ya verdes. Si se requiere cambiar API, gramática fuera de lo ratificado o DDL, detener y pedir autorización. Preserve B01–B05, F1/F2 no completos, FV04, V3/V4, S02.3, AIN-S04 y AIN-04 no iniciados; no migrar BD real ni fusionar PR #9.

## C01 y PQA
Tres selecciones espontáneas retrospectivas (F01-CIERRE, R2, autorización PLAN/RAT), sin presellado. Plan prospectivo de cuatro decisiones con fuentes literales y hashes; no existe cierre del lote de preguntas. Entrada 122/484/0; salida candidata 126 lotes/491 registros/4 pendientes. Repetir gate F01 exacto con sus 563 controles, sin sumar controles funcionales; verificar overlay documental, C01, historia y producto protegido. No presentar bloque hasta PASS bilateral del SHA exacto; luego solicitar ratificación explícita, no ejecutar corrección.
