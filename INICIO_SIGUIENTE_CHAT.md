# Estado candidato — AIN-S02.2-V4.5-T11-B-EXEC

[Herramientas auxiliares y mandato](especificacion/ux/AIN-S02_2_V4_5_T11_B_EXEC.md), base c630e1992f3cf2aebd7d93d0888117a63b7ee437. C01 188/601/0 y PQA 676 históricos + 5 auxiliares sintéticos previstos; cotejo real solo Windows propietario después de PASS bilateral. CB01–CB07 no_evaluado; B01–B05 y rendimiento abiertos. Sin migración, base real, T12, S02.3, AIN-S04, AIN-04 ni fusión PR #9.

# Estado candidato — AIN-S02.2-V4.5-T11-B-PROCEDENCIA-R2

[PRV06 ratificada](especificacion/ux/AIN-S02_2_V4_5_T11_B_PROCEDENCIA_R2.md), base ed8a599c838bd71dd9b79b38ecb6a6ab244d152e. PQA bilateral 676, C01 187/600/0 previstos. Métodos limitados y null aceptados; nueva extracción ModTools solo si brecha concreta y autorización separada. No cierre definitivo hasta PASS bilateral; CB01–CB07 no_evaluado, B01–B05 y rendimiento abiertos. Sin cotejo real, importación, migración, T12, S02.3, AIN-S04, AIN-04 ni fusión PR #9. Siguiente: PROCEDENCIA-R2-CIERRE.

# Estado candidato — AIN-S02.2-V4.5-T11-B-PROCEDENCIA-RAT

[Respuestas PRV01–PRV05 registradas y PRV06 pendiente](especificacion/ux/AIN-S02_2_V4_5_T11_B_PROCEDENCIA_RAT.md), base a47e21ad86b572f20bda0dfe08ae3e483f4f68a1. PQA bilateral 676, C01 187/600/1 previstos. Tres confirmaciones parciales y dos ratificaciones completas, no cierre definitivo de procedencia. Presentar PRV06 solo después de PASS bilateral. B01–B05 y rendimiento abiertos. Sin cotejo real, importación, migración, T12, S02.3, AIN-S04, AIN-04 ni fusión PR #9.

# Estado candidato — AIN-S02.2-V4.5-T11-B-PROCEDENCIA

PRE cerrado por acta #8261484213. [Expediente y plan de procedencia](especificacion/ux/AIN-S02_2_V4_5_T11_B_PROCEDENCIA.md), base ebc5c521fe6eb1ea8f893d8afa0c8ae0102f3f2b; 676 controles, C01 185/598/5 previstos. No presentar PRV01–PRV05 hasta PASS bilateral. No abrir fuentes, cotejo real, importación, migración, T12, S02.3, AIN-S04, AIN-04 ni fusión PR #9. B01–B05 y rendimiento abiertos. Siguiente: PROCEDENCIA-RAT.

# Estado candidato — AIN-S02.2-V4.5-T11-B-PRE

T09–T10 y T11-A cerrados por acta #8260182015, base e7601c384bdc70a7130b94f210000855b908fcf8, 676 controles. [Protocolo PRE](especificacion/ux/AIN-S02_2_V4_5_T11_B_PRE.md), C01 previsto 182/591/0, PASS bilateral pendiente. Sin cotejo real, T12, migración, S02.3, AIN-S04, AIN-04 ni fusión PR #9. B01–B05 y rendimiento abiertos. Siguiente: PRE-CIERRE.

# AIN-S02.2-V4.5-IMPL — checkpoint candidato

Base f046196d10ce9b3526291d245de001a108169aa1; [acta F04](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8257948629), [implementación y límites](especificacion/ux/AIN-S02_2_V4_5_IMPL.md). PQA previsto 676 controles (657 + 19), C01 180/589/0. Pendiente PASS bilateral y cierre. T09–T10 sintéticos; T11-A ensayo sintético, T11-B real no ejecutado. B01–B05 y rendimiento abiertos. No cotejo real, migración, T12, S02.3, AIN-S04, AIN-04 ni fusión PR #9.

## Historia

# WF-INFRA-01-F04 — timeout Windows 45 min

Base e79486274741dea851deaaeedf3c5f05bb4daf1a. [Diagnóstico y mandato](especificacion/ux/WF-INFRA-01-F04-EXEC.md), [perfil](.github/wf-infra-01-f04/profile.json). PQA previsto 656 históricos + 1 control F04 = 657, C01 179/588/0. Cierre F04 y V4.5-RAT-CIERRE pendientes PASS bilateral del sucesor. B01–B05 y rendimiento abiertos. No implementación, cotejo real, migración, S02.3, AIN-04 ni fusión PR #9.

## Historia

# AIN-S02.2-V4.5-RAT-CIERRE — siete decisiones registradas

Base 634ca132e9b8120c0af1f11ce4eaa5ec7e63ede6, [contrato ratificado](especificacion/ux/AIN-S02_2_V4_5_RAT_CIERRE.md), [C01](continuidad/cierres/AIN-S02-2-V4-5-R1.json), [perfil](.github/ain-s02-2-v4-5-rat-cierre/profile.json). PQA candidato pendiente: 656 controles por plataforma, C01 178/581/0. Respaldo GitHub por inventario, huellas y referencias C01; no cierre hasta PASS bilateral. Sin implementación, cotejo real, migración, T12, S02.3, AIN-04 ni fusión PR #9; B01–B05 y rendimiento abiertos.

## Historia

# AIN-S02.2-V4.5 — contrato candidato T09–T11

Base 9a91074b188b0601b42d5a731daed3c53eb7b1e8, [cierre V4.4](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8244534362). [Contrato](especificacion/ux/AIN-S02_2_V4_5.md), [perfil](.github/ain-s02-2-v4-5/profile.json). PQA bilateral pendiente de conciliación: 656 controles y C01 178/581/7 previstos. K01–K07 no presentar antes del PASS bilateral exacto. Sin implementación, cotejo real, migración, T12, S02.3, AIN-04 ni fusión PR #9; reservas B01–B05 y rendimiento abiertas.

## Historia

# AIN — checkpoint candidato AIN-S02.2-V4.4-IMPL

T07–T08 implementados, PQA bilateral pendiente de conciliación; base 70e3e55ae791d8cd92a16b90a61eebaf74664e43. 639 históricos + 17 nuevos = 656 previstos. C01 175/572/0 previsto. [Contrato y evidencia](especificacion/ux/AIN-S02_2_V4_4_IMPL.md). B01–B05 y rendimiento abiertos. No migrar, iniciar V4.5/S02.3/AIN-04 ni fusionar PR #9. Siguiente paso: IMPL-CIERRE, no implementación adicional.

# AIN-S02.2-V4.4-RAT-CIERRE · Contrato ratificado, implementación detenida

Leer [contrato consolidado](especificacion/ux/AIN-S02_2_V4_4_RAT_CIERRE.md), [C01](continuidad/cierres/AIN-S02-2-V4-4-R1.json) y [perfil](.github/ain-s02-2-v4-4-rat-cierre/profile.json). Base 77317fb1d2b7d45fb63f0be721611783a448cfd0; [PQA previo 52891672503](https://github.com/zeldslayer/AIN/actions/runs/52891672503). A01–A07 ratificadas sin observaciones. Confirmar PQA bilateral del SHA de cierre con 639 controles por sistema, 222 pruebas de producto, DO115/115 y C01 174/571/0. T07–T08 sin ejecutar, requieren autorización separada. B01–B05 y rendimiento abiertos. Solo fixtures sintéticos en eventual implementación; sin migración real, V4.5, S02.3, AIN-04 ni fusión PR #9.

## Historia

# AIN-S02.2-V4.4 · Auditoría y contrato en espera de R1

Base cd6aa5136ab1820c90f308660e8a460264dd24e1. [Cierre V4.3](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8242428110). Verificar PQA bilateral del SHA documental y [perfil](.github/ain-s02-2-v4-4/profile.json) antes de presentar [A01–A07](continuidad/fuentes/AIN-S02-2-V4-4-R1.md). Leer [contrato candidato](especificacion/ux/AIN-S02_2_V4_4.md). 639 controles históricos, 222 de producto, DO 115/115 y C01 previsto 174/571/7. Registrar respuesta literal y cierre R1 antes de solicitar implementación. B01–B05 y rendimiento abiertos. Sin implementación, migración real, V4.5, S02.3, AIN-04 ni fusión PR #9.

## Historia

# AIN-S02.2-V4.3-IMPL · T05–T06

[Implementación](especificacion/ux/AIN-S02_2_V4_3_IMPL.md) y [perfil](.github/ain-s02-2-v4-3-impl/profile.json). Cotejar el SHA de entrega en Ubuntu y Windows con 639 controles, DO 115/115 y C01 171/562/0. Esperar cierre de implementación. B01–B05 y rendimiento abiertos. Sin migración real, V4.4, S02.3, AIN-04 ni fusión del PR #9.

## Historia

# AIN-S02.2-V4.3-RAT-CIERRE · Enlaces de donantes

Leer [contrato consolidado](especificacion/ux/AIN-S02_2_V4_3_RAT_CIERRE.md), [C01](continuidad/cierres/AIN-S02-2-V4-3-R1.json) y [perfil](.github/ain-s02-2-v4-3-rat-cierre/profile.json). Base 12b56c0ed2b48d032d5f7f1bb83ff96e2f136806. Verificar PQA bilateral de este commit para certificar el cierre de R1 con 625 controles y C01 169/560/0. E01–E07 ratificadas, conservar la condición de E02. T05–T06 sin ejecutar. Esperar autorización de implementación. B01–B05 y rendimiento abiertos. Sin datos reales, migración, V4.4, S02.3, AIN-S04, AIN-04 ni fusión del PR #9.

## Historia

# AIN-S02.2-V4.3 · Auditoría y contrato de enlaces en espera

Base c6922488a4876d4b5fb1aa03a6fb4a8be4fdee65. [Cierre V4.2](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8237396505). Verificar la salida PQA bilateral del commit documental y [perfil](.github/ain-s02-2-v4-3/profile.json) antes de presentar [R1](continuidad/fuentes/AIN-S02-2-V4-3-R1.md). Leer [contrato propuesto](especificacion/ux/AIN-S02_2_V4_3.md). Previsión de 625 controles y C01 169/560/7. Conservar la respuesta antes de continuar. T05–T06 sin ejecutar. B01–B05 y rendimiento abiertos. Sin implementación, importación, migración, V4.4, S02.3, AIN-S04, AIN-04 ni fusión del PR #9.

## Historia

# AIN-S02.2-V4.2-IMPL · T03–T04

Leer [implementación](especificacion/ux/AIN-S02_2_V4_2_IMPL.md), [contrato](especificacion/ux/AIN-S02_2_V4_2_RAT_CIERRE.md) y [perfil](.github/ain-s02-2-v4-2-impl/profile.json). Base 492f94446d9a733daf944eebec09322cb4f4755c. Verificar en el SHA de entrega PQA bilateral de entrada y salida, 625 controles (610 + 15), C01 166/551/0 y DO 115/115. Detenerse aquí tras verificar. B01–B05 abiertas. Sin importación real, migración, V4.3, S02.3, AIN-S04, AIN-04 ni fusión PR #9.

## Historia

# AIN-S02.2-V4.2-RAT-CIERRE · Contrato ratificado, implementación detenida

Leer [contrato consolidado](especificacion/ux/AIN-S02_2_V4_2_RAT_CIERRE.md), [C01](continuidad/cierres/AIN-S02-2-V4-2-R1.json) y [perfil](.github/ain-s02-2-v4-2-rat-cierre/profile.json). Base fc984c1129afa40afe42f707d08481968095c496. Comprobar el PASS bilateral de este commit para certificar el cierre documental de Z01–Z06, 610 controles y C01 165/550/0. No volver a solicitar las seis decisiones. T03–T04 sin ejecutar, requieren autorización separada. B01–B05 abiertas. Sin importación real, migración, V4.3, S02.3, AIN-S04, AIN-04 ni fusión del PR #9.

## Antecedentes históricos

# AIN-S02.2-V4.2 · Espera de ratificación ZIP

Verificar PASS bilateral del SHA de este checkpoint antes de presentar [R1](continuidad/fuentes/AIN-S02-2-V4-2-R1.md). Leer [auditoría y contrato](especificacion/ux/AIN-S02_2_V4_2.md) y [perfil](.github/ain-s02-2-v4-2/profile.json). Base cc542fbbe1450212485494a36614fdc35d7e43e9, [cierre V4.1](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8234810067). Previsión 610 controles, C01 165/550/6. Registrar respuesta literal antes de continuar. T03–T04 sin ejecutar. B01–B05 abiertas. Sin implementación, datos reales, migración, V4.3, S02.3, AIN-S04, AIN-04 ni fusión PR #9.

## Historia conservada

# AIN-S02.2-V4.1-IMPL — implementación candidata, PQA bilateral pendiente

Base certificada `391557963c006abb7c8aee802215e44d2073c756`; [acta](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8232644015). Leer [implementación](especificacion/ux/AIN-S02_2_V4_1_IMPL.md), [contrato](especificacion/ux/AIN-S02_2_V4_1_SEAM.md), [perfil](.github/ain-s02-2-v4-1-impl/profile.json). 610 controles previstos (193 pruebas producto), C01 161/541/0 previsto; B01–B05 abiertas. T01–T02 candidatos. Confirmar PASS bilateral exacto antes del cierre. Sin V4.2, S02.3, AIN-S04, AIN-04, migración/importación real ni fusión PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V4.1-SEAM-RAT-CIERRE — ratificación recibida; certificación pendiente

Base `4fc92d290fe84a3bd60ffa4fcaf1e3fd9ce0507f`, [PQA bilateral de espera](https://github.com/zeldslayer/AIN/actions/runs/52817345702). Leer [ratificación](especificacion/ux/AIN-S02_2_V4_1_SEAM_RAT_CIERRE.md), [contrato SEAM](especificacion/ux/AIN-S02_2_V4_1_SEAM.md), [cierre C01](continuidad/cierres/AIN-S02-2-V4-1-SEAM-R1.json), [perfil sucesor](.github/ain-s02-2-v4-1-seam-rat-cierre/profile.json). SI01–SI03 aprobadas explícitamente, C01 previsto 159/539/0, 603 históricos, B01–B05 abiertas. Solo documentación. No implementación, DDL, migración/importación real, V4.2, S02.3, AIN-S04, AIN-04 ni merge PR #9. Confirmar PASS bilateral exacto y solicitar autorización separada de V4.1-IMPL antes de TDD.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V4.1-SEAM — revisión de frontera previa, pendiente PQA bilateral

Base `6d6b01bc82b707c8df2dba4b6b6df6d59af21591`. Leer [frontera](especificacion/ux/AIN-S02_2_V4_1_SEAM.md), [preguntas prospectivas](continuidad/fuentes/AIN-S02-2-V4-1-SEAM-R1.md), [perfil](.github/ain-s02-2-v4-1-seam/profile.json). Autorización V4.1 registrada; falta ratificación específica de SI01–SI03 según DP07. C01 esperado 158/538/3, 603 controles históricos. B01–B05 abiertas. No implementación, importación real, DDL, migración, V4.2, S02.3, AIN-S04, AIN-04 ni merge PR #9. Confirmar PASS bilateral antes de presentar SI.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V4-PLAN-RAT-CIERRE — ratificación recibida; certificación pendiente

Base `cc41407f7aacdeaf8ad6f6bba6b5e17a78f2fb82`, [PQA bilateral de espera](https://github.com/zeldslayer/AIN/actions/runs/52803954294). Leer [ratificación y alcance](especificacion/ux/AIN-S02_2_V4_PLAN_RAT_CIERRE.md), [contrato V4](especificacion/ux/AIN-S02_2_V4_PLAN.md), [cierre C01](continuidad/cierres/AIN-S02-2-V4-PLAN-R1.json), [perfil sucesor](.github/ain-s02-2-v4-plan-rat-cierre/profile.json). V4-DP01–07 aprobadas explícitamente; C01 previsto 155/533/0, 603 históricos, B01–B05 abiertas. Solo documentación. No implementación, DDL, migración real, V4.1, S02.3, AIN-S04, AIN-04 ni fusión PR #9. Confirmar PQA bilateral exacto antes de autorización separada de V4.1.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V4-PLAN — planificación candidata
Base certificada V3 859c33d021bf2928299c6ff376a17f4ae38a7542; [acta](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8228782656). Leer [plan](especificacion/ux/AIN-S02_2_V4_PLAN.md), [perfil](.github/ain-s02-2-v4-plan/profile.json). 603 controles previstos, 186 producto, C01 154/532/7 previsto; B01–B05 abiertas. Confirmar PASS bilateral exacto antes de ratificar V4-DP01–07. No implementación, migración real, S02.3, AIN-04 ni fusión PR9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V3-CIERRE-F01 — H02 candidato; PQA bilateral pendiente

Base certificada `6ddabc857cb6a6b269d1b96222577049fe2136f6`. [Auditoría H02](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8227920216), [acta](especificacion/ux/AIN-S02_2_V3_CIERRE_F01.md), [perfil](.github/ain-s02-2-v3-cierre-f01/profile.json). 603 controles previstos, 186 pruebas producto, C01 150/522/0 previstos. H01 cerrado, B01–B05 abiertas. Confirmar PASS bilateral exacto y cierre H02 antes de V3-CIERRE-R2. No V4, S02.3, AIN-S04, AIN-04, DDL, migración real ni fusión PR9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V3.5 — T11–T12 candidato, PQA bilateral pendiente

Base `23faf49d7923ee5a1821ac0bfa265d4a050c7e85`, [cierre certificado H01](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8226748156). Leer [acta](especificacion/ux/AIN-S02_2_V3_5.md), [perfil](.github/ain-s02-2-v3-5/profile.json). 597 controles previstos, 180 producto, C01 147/519/0, B01–B05 abiertas. Cinco pruebas nuevas, sin cambio funcional. Confirmar PASS exacto bilateral y cierre T11–T12 antes de auditoría global V3. No V4, S02.3, AIN-S04, AIN-04, DDL, migración real ni fusión PR9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V3.4-F01 — reparación candidata, PQA bilateral pendiente

Base fallida `f810aba8e5326fb69abe487c1d6d41a7cb9ef883`, [bloqueo](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8225654227). Base certificada V3.3 `a78b984dd60d8742de2f65002ac60ae0ab90d9fb`. Leer [acta](especificacion/ux/AIN-S02_2_V3_4_F01.md), [perfil](.github/ain-s02-2-v3-4-f01/profile.json). 592 controles previstos, 175 producto, C01 145/517/0 previsto; B01–B05 abiertas. Confirmar PASS bilateral exacto y cerrar H01/V3.4 antes de siguiente corte. No V3.5, S02.3, AIN-S04, AIN-04, DDL, migración real ni fusión PR9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V3.4 — implementación candidata, PQA bilateral pendiente

Base `a78b984dd60d8742de2f65002ac60ae0ab90d9fb`, [cierre certificado](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8224623198). Leer [acta](especificacion/ux/AIN-S02_2_V3_4.md), [perfil](.github/ain-s02-2-v3-4/profile.json). T08–T10 candidatos; 591 controles previstos, 174 producto, C01 144/516/0 previsto, B01–B05 abiertas. Confirmar PASS bilateral exacto y cerrar V3.4 antes de siguiente corte. No V3.5, S02.3, AIN-S04, AIN-04, DDL, migración real ni fusión PR9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V3.3 — implementación candidata, PQA bilateral pendiente

Base `7ef20d6052bcac4e63b680510a6d0864db98cd31`, [cierre certificado](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8221430290). Leer [acta](especificacion/ux/AIN-S02_2_V3_3.md), [perfil](.github/ain-s02-2-v3-3/profile.json). T06–T07 candidatos; 585 controles previstos, 168 producto, C01 142/514/0 previsto, B01–B05 abiertas. Confirmar PASS bilateral exacto y cerrar V3.3 antes de siguiente corte. No V3.4, S02.3, AIN-S04, AIN-04, DDL, migración real ni fusión PR9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V3.2 — implementación candidata, PQA bilateral pendiente

Base `7786a9ce48a4552e236a024f4ff4322345b0590d`, [cierre certificado](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8220685130). Leer [acta](especificacion/ux/AIN-S02_2_V3_2.md), [perfil](.github/ain-s02-2-v3-2/profile.json). T03–T05 implementados, 581 controles previstos, 164 producto, C01 140/512/0 previsto, B01–B05 abiertas. Confirmar PASS bilateral exacto y cerrar V3.2 antes de siguiente corte. No V3.3, S02.3, AIN-S04, AIN-04, DDL, migración real ni fusión PR9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V3.1-IMPL — implementación candidata, PQA bilateral pendiente

Base `84c31bb6ec164bda218a84c1d35efdac6dc25a92`, [cierre certificado](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8219586889). Leer [acta](especificacion/ux/AIN-S02_2_V3_1_IMPL.md), [contrato SI](especificacion/ux/AIN-S02_2_V3_1_SEAM.md), [perfil](.github/ain-s02-2-v3-1-impl/profile.json). T01–T02 implementados, 575 controles previstos, 158 producto, C01 138/510/0 previsto, B01–B05 abiertas. Confirmar PASS exacto bilateral y cierre V3.1 antes de solicitar siguiente corte. No V3.2, S02.3, AIN-04, DDL, migración real ni fusión PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V3.1-SEAM-RAT-CIERRE — ratificación recibida; certificación pendiente

Base `878723165136f2234289cd63d52259c70c2602e3`, [PASS bilateral de espera](https://github.com/zeldslayer/AIN/actions/runs/52731879236). Leer [cierre candidato](especificacion/ux/AIN-S02_2_V3_1_SEAM_RAT_CIERRE.md), [contrato íntegro](especificacion/ux/AIN-S02_2_V3_1_SEAM.md), [C01](continuidad/cierres/AIN-S02-2-V3-1-SEAM-R1.json) y [perfil](.github/ain-s02-2-v3-1-seam-rat-cierre/profile.json). SI01/SI02 afirmativas; C01 esperado 136/508/0, 568 históricos y B01–B05 abiertas. Verificar PASS bilateral del SHA sucesor antes de V3.1-IMPL (T01–T02 únicamente); no código, DDL, migración real, V3.2–V3.5, S02.3, AIN-S04, AIN-04 ni fusión PR #9 en este cierre.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V3.1 — checkpoint de espera de interfaz (candidato)

Base b90d95d44c6b2a1372ed407d51611e8b6ef1ab1b; [cierre V3 PLAN](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8217609200). Leer [interfaz candidata](especificacion/ux/AIN-S02_2_V3_1_SEAM.md), [plan C01](continuidad/planes/AIN-S02-2-V3-1-SEAM-R1.json), [perfil sucesor](.github/ain-s02-2-v3-1-seam/profile.json). 568 históricos; C01 esperado 135/507/2; no presentar preguntas antes de PASS bilateral. Autorización V3.1 recibida, interfaz exacta y corte SI01/SI02 pendientes. No escribir TDD hasta confirmación. B01–B05 intactas; no V3.2–V3.5, S02.3, AIN-04 ni fusión.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V3-PLAN-RAT-CIERRE — ratificación recibida; certificación pendiente

Base `1659f12bc6beabb3f195d086bf93f793a1f7121a`, [PASS bilateral de espera](https://github.com/zeldslayer/AIN/actions/runs/52663495313). Leer [ratificación y alcance](especificacion/ux/AIN-S02_2_V3_PLAN_RAT_CIERRE.md), [contrato V3](especificacion/ux/AIN-S02_2_V3_PLAN.md), [cierre C01](continuidad/cierres/AIN-S02-2-V3-PLAN-R1.json) y [perfil sucesor](.github/ain-s02-2-v3-plan-rat-cierre/profile.json). V3-DP01–07 ratificadas individualmente; C01 previsto 132/503/0, 568 históricos, B01–B05 abiertas. Solo documentación; no implementación, DDL, migración real, V3.1, S02.3, AIN-S04, AIN-04 ni fusión PR #9. Confirmar PQA bilateral antes de solicitar autorización separada de V3.1.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V3-PLAN — checkpoint de espera candidato (2026-12-29 Lima)

Base exacta 3eb2a0cb17cad64dd47a8c65b06673a87c233a13, árbol 40ef3eeddbebedd16b5c6410010ba82db6585813, [cierre V2 R3](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8206989029) y [adenda V1](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8206996634). PQA bilateral base 568/151, C01 127/492/0. Leer [contrato candidato](especificacion/ux/AIN-S02_2_V3_PLAN.md), [plan C01](continuidad/planes/AIN-S02-2-V3-PLAN-R1.json) y [perfil sucesor](.github/ain-s02-2-v3-plan/profile.json). C01 salida 131/502/7 esperada; siete decisiones NO ratificadas, no presentar hasta PASS bilateral del SHA exacto de espera. V2/H01/H02 cerrados; B01–B05 y deuda V1 preservadas; V3 solo PLAN, no implementación/DDL/migración real/AS, V4, S02.3, AIN-S04, AIN-04 ni fusión PR #9. Main y head PR intactos.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V2-CIERRE-F02-IMPL — candidato H02

Base ratificada `8d6acb4c7a9f9b466ea559190f9fedc65311c27c`, [PASS bilateral](https://github.com/zeldslayer/AIN/actions/runs/52654105273), [cierre ratificación](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8206323785). [Acta F02](especificacion/ux/AIN-S02_2_V2_CIERRE_F02_IMPL.md). 568 previstos, 151 producto, C01 previsto 127/492/0. Local 28/28; confirmación bilateral exacta pendiente. H02 corrección candidata, V2 abierto; B01–B05 intactas. No V3/V4, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9.

--- HISTORIA PRESERVADA ---

# AIN-S02.2-V2-CIERRE-F02-RAT-CIERRE — candidato documental

Base PLAN `b855977ec3e18509cab8fc05557d9daff23be23a`, [PASS bilateral](https://github.com/zeldslayer/AIN/actions/runs/52649034069). F02-DP01–DP04 ratificadas expresamente; [acta](especificacion/ux/AIN-S02_2_V2_CIERRE_F02_RAT_CIERRE.md). 563 históricos; C01 previsto 126/491/0. Confirmar PASS bilateral del SHA sucesor antes de habilitar cierre. H02 y V2 abiertos; B01–B05 intactas. No implementación F02 sin autorización expresa, V3/V4, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9.

--- HISTORIA PRESERVADA ---

# AIN-S02.2-V2-CIERRE-F02-PLAN — candidato documental en espera

Base 53b6b8b2ce6aedf8660b5d456f6c26627cd1f85c; [H01 cerrado](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8204648281), [R2/H02 abierto](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8204851973). [Plan](especificacion/ux/AIN-S02_2_V2_CIERRE_F02_PLAN.md). 563 históricos; C01 previsto 126/491/4, F02-DP01–DP04 pendientes. Antes de presentar el bloque verificar PASS bilateral del SHA exacto. No ratificación, implementación, V2-CIERRE, V3, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9. B01–B05 preservadas.

--- HISTORIA PRESERVADA ---

# AIN-S02.2-V2-CIERRE-F01 — candidato H01

Base 443c504154f81f6415f16bea87b1b3c2bc1036ab; [cierre V2.4](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8202383262); [auditoría V2 pendiente](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8202588006). [Acta F01](especificacion/ux/AIN-S02_2_V2_CIERRE_F01.md). Previstos 563 controles, 146 producto, C01 122/484/0. Solo corrección de frontera; no V2-CIERRE definitivo, V3, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9. B01–B05 preservadas; cierre condicionado al PASS bilateral exacto.

--- HISTORIA PRESERVADA ---

# AIN-S02.2-V2.4 — candidato VT09–VT10

Base cerrada 27e8c9f807d5c4d2fc12c4a0e303351d95d10cb9; [cierre V2.3 560](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8199179633). [Alcance y evidencia](especificacion/ux/AIN-S02_2_V2_4.md). Previstos 562 controles, 145 producto, C01 119/481/0. Sin cambios funcionales, solo fixtures sintéticas. B01–B05 intactas; cierre sujeto a PASS bilateral exacto. No V2-CIERRE, V3, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9.

--- HISTORIA PRESERVADA ---

# AIN-S02.2-V2.3 — candidato VT06–VT08

Base cerrada 18e4db6b91c0f78888ba28529774729233e04104; [cierre V2.2 557](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8198522235). [Implementación y alcance](especificacion/ux/AIN-S02_2_V2_3.md). Previstos 560 controles, 143 producto, C01 117/479/0 (incluye selección de cierre V2.2 indexada desde evidencia externa). Solo datos sintéticos; sin DDL. Cierre sujeto a PASS bilateral del SHA exacto. B01–B05 intactas; no V2.4, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9.

--- HISTORIA PRESERVADA ---

# AIN-S02.2-V2.2 — candidato VT03–VT05

Base cerrada 56a27868fa8f35de4a14b5d7cce66a614975fd8f; [cierre V2.1 554](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8197722652). [Implementación y alcance](especificacion/ux/AIN-S02_2_V2_2.md). Previstos 557 controles, 140 producto, C01 115/477/0. Solo datos sintéticos; sin DDL. Cierre sujeto a PASS bilateral del SHA exacto. B01–B05 intactas; no V2.3, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9.

--- HISTORIA PRESERVADA ---

# AIN-S02.2-V2.1 — candidato VT01–VT02

Base F03 9207d41852783ecaa057fd50fe351cf668ef6b26; [cierre bilateral 552](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8196358901). [Alcance y evidencia V2.1](especificacion/ux/AIN-S02_2_V2_1.md). Previstos 554 controles, 137 producto, C01 114/476/0. Solo fixtures sintéticas, esquema v3 intacto. No cerrar hasta verificar PASS bilateral del SHA exacto; no V2.2, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9. B01–B05 intactas.

# WF-INFRA-01-F03 — candidato de normalización CI

Base F02 5c5e427c07b7d41b655c1d190aeb734004128e07; CI 52577820006 548 PASS bilateral y ausencia de aviso objetivo. [Acta F03](especificacion/ux/WF-INFRA-01-F03-EXEC.md); Python 3.15.3, pip 26.3.1, Qt 6.12.1. 548 históricos + 4, C01 112/474/0 previstos. Cierre únicamente tras PASS bilateral efectivo del SHA sucesor, logs finales y ratificación expresa de reserva C01-PROSPECTIVO (índice retrospectivo). B01–B05, main, PR #9 y código protegidos; no V2.1 ni AIN-04.

--- HISTORIA PRESERVADA ---

# WF-INFRA-01-F02 — candidato de corrección CI

Base certificada 74c401ca792ea9d52ce89d81db596ab2faef3f1b; [dictamen](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8194015404). Autorización F02.1–F02.7 materializada; [acta](especificacion/ux/WF-INFRA-01-F02-EXEC.md). Candidato Node 24 nativo, 544 históricos + 4 controles de política, C01 111/467/0 previstos; cierre solo tras PASS bilateral y ausencia de aviso objetivo en logs. No V2.1 ni fusión PR #9; B01–B05 y main intactos.

--- HISTORIA PRESERVADA ---

# AIN-S02.2-V2-PLAN-RAT-CIERRE — candidato documental (2026-12-29 Lima)

Base de espera 943025760c7c7936e0c42359b390e7dad53b220d, CI 52566729545 PASS bilateral 544, C01 109/459/6. VP01–VP06 ratificadas explícitamente; [cierre](especificacion/ux/AIN-S02_2_V2_PLAN_RAT_CIERRE.md) y [WF-INFRA-01-F02 PLAN](especificacion/ux/WF-INFRA-01-F02-PLAN.md) sin ejecución; C01 previsto 110/460/0. Reserva Node 20 no bloqueante aceptada, preferencia 26.15.1 condicionada a soporte oficial. Cierre definitivo solo tras PASS bilateral de SHA sucesor. No V2.1 ni implementación, DDL, migración real, S02.3, AIN-S04, AIN-04 o fusión PR #9. B01–B05 intactas.

--- HISTORIA PRESERVADA ---

# AIN-S02.2-V2-PLAN — candidato documental (2026-12-29 Lima)

Base V1.4 cerrada: 6bf88bff72e7804cbb9e7514043c0d08bfc74985; CI 52562686202 Ubuntu/Windows PASS 544, C01 107/452/0. [Plan V2](especificacion/ux/AIN-S02_2_V2_PLAN.md); VP01–VP06 pendientes de presentación y ratificación tras PASS bilateral del nuevo SHA; C01 previsto 109/459/6. Autorización literal de PLAN únicamente. No implementación, DDL, migración real, S02.3, AIN-S04, AIN-04 ni fusión PR #9. B01–B05 preservadas.

--- HISTORIA PRESERVADA ---

# AIN-S02.2-V1.4 — candidato aislado

T09–T12 caracterizados en fixtures sintéticas, sin cambio productivo. Leer [acta](especificacion/ux/AIN-S02_2_V1_4.md), [TDD](.github/ain-s02-2-v1-4/TDD.txt), [perfil](.github/ain-s02-2-v1-4/profile.json), [C01](continuidad/cierres/AIN-S02-2-V1-4.json). Base [V1.3 certificada](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8191809533), 540 controles; sucesor previsto 544, C01 107/452/0. Exigir PASS bilateral del SHA exacto antes de cierre. B01–B05 y Catalog/CLI v2 preservados; no V2, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V1.3 — candidato aislado

T06–T08 implementados en fixtures sintéticas. Leer [acta](especificacion/ux/AIN-S02_2_V1_3.md), [TDD](.github/ain-s02-2-v1-3/TDD.txt), [perfil](.github/ain-s02-2-v1-3/profile.json), [C01](continuidad/cierres/AIN-S02-2-V1-3.json). Base [V1.2 certificada](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8191194054), 537 controles; sucesor previsto 540, C01 106/451/0. Exigir PASS bilateral del SHA exacto antes de cierre. B01–B05 y Catalog/CLI v2 preservados; no V1.4, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V1.2 — candidato aislado

T03–T05 implementados en fixtures sintéticas. Leer [acta](especificacion/ux/AIN-S02_2_V1_2.md), [TDD](.github/ain-s02-2-v1-2/TDD.txt), [perfil](.github/ain-s02-2-v1-2/profile.json), [C01](continuidad/cierres/AIN-S02-2-V1-2.json). Base [V1.1 certificada](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8189667646), 534 controles; sucesor previsto 537, C01 105/450/0. Exigir PASS bilateral del SHA exacto antes de cierre. B01–B05 y Catalog/CLI v2 preservados; no V1.3, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-V1.1 — candidato aislado

T01–T02 implementados en BD sintéticas v3. Leer [acta](especificacion/ux/AIN-S02_2_V1_1.md), [TDD](.github/ain-s02-2-v1-1/TDD.txt), [perfil](.github/ain-s02-2-v1-1/profile.json), [C01](continuidad/cierres/AIN-S02-2-V1-1.json). Base [certificada](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8188325701), 532 controles; sucesor previsto 534 y C01 104/449/0. Exigir bilateral PASS del SHA exacto antes del cierre. No V1.2, S02.3, AIN-S04, AIN-04, DDL/migración real ni fusión PR #9; B01–B05 y Catalog/CLI v2 preservados.

## Antecedentes preservados (no operativos)

# AIN-S02.2-F1/F2-PLAN-RAT-CIERRE — candidato documental

FV01–FV06 ratificadas expresamente. Leer [acta](especificacion/ux/AIN-S02_2_F1_F2_PLAN_RAT_CIERRE.md), [plan](especificacion/ux/AIN-S02_2_F1_F2_PLAN.md), [C01](continuidad/cierres/AIN-S02-2-F1-F2-PLAN-R1.json), [perfil](.github/ain-s02-2-f1-f2-plan-rat/profile.json). Base de espera [certificada](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8185818519) con 532 controles, C01 103/448/6; sucesor esperado 532 y C01 103/448/0. Exigir PASS bilateral sobre SHA exacto antes de cerrar. Luego solicitar autorización separada de V1.1 (T01–T02). B01–B05, Catalog/CLI v2 y contratos previos preservados; no implementación, importación, DDL, migración o recuperación real; no S02.3, AIN-S04, AIN-04 ni fusión PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-F1/F2-PLAN — espera prospectiva

Base DDL-01 cerrada (532 controles, C01 101/441/0) por [certificación externa](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8184784582). Leer [plan](especificacion/ux/AIN-S02_2_F1_F2_PLAN.md), [preguntas](continuidad/fuentes/AIN-S02-2-F1-F2-PLAN-R1.md), [C01](continuidad/planes/AIN-S02-2-F1-F2-PLAN-R1.json), [perfil](.github/ain-s02-2-f1-f2-plan/profile.json). FV01–FV06 pendientes; salida esperada C01 103/448/6, 532 históricos. Exigir PQA bilateral sobre SHA exacto antes de presentar/ratificar; autorización solo PLAN. No implementación ni importación, DDL, migración o recuperación real; Catalog/CLI v2 y B01–B05 preservadas; no S02.3, AIN-S04, AIN-04 ni fusión PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-DDL-01 — candidato aislado

Leer [dictamen](especificacion/ux/AIN-S02_2_DDL_01.md), [PQA](.github/ain-s02-2-ddl-01/profile.json), [C01](continuidad/cierres/AIN-S02-2-DDL-01.json). 519 históricos + 13 nuevos = 532 previstos; C01 101/441/0; verificar PASS bilateral del SHA sucesor. Catalog y CLI permanecen v2; CatalogV3 y migración explícita únicamente probados en fixtures. B01–B05, main y PR #9 protegidos. No migración real, importación, S02.3, AIN-S04 ni AIN-04; no fusionar PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-SQLITE-RAT — ratificación documental candidata

PF01–PF06 ratificadas explícitamente. Leer [acta](especificacion/ux/AIN-S02_2_SQLITE_RAT.md), [C01](continuidad/cierres/AIN-S02-2-SQLITE-PF-R1.json) y [perfil](.github/ain-s02-2-sqlite-rat/profile.json). Exigir PASS bilateral de la propuesta (run 52439753201) y SHA sucesor; 519 históricos, C01 esperado 100/440/0. B01–B05, SQLite 2, main y PR #9 protegidos. No DDL, implementación, importación, migración, recuperación real, S02.3, AIN-S04 ni AIN-04; no fusionar PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2 — diseño físico SQLite candidato

RAT-CIERRE bilateral PASS 519 (run 52436068233), C01 98/433/0. Leer [diseño](especificacion/ux/AIN-S02_2_SQLITE_DISENO.md), [preguntas](continuidad/fuentes/AIN-S02-2-SQLITE-PF-R1.md) y [perfil](.github/ain-s02-2-sqlite-design/profile.json). PF01–PF06 pendientes; exigir PASS bilateral sucesor, C01 100/440/6 previsto. SQLite 2 y B01–B05 intactas; sin DDL, implementación, importación, migración o recuperación real; no S02.3, AIN-S04 ni AIN-04; no fusionar PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-RAT-CIERRE — candidato documental (2026-12-28 Lima)

F1/F2/DP06-MIG ratificadas explícitamente. Leer [acta](especificacion/ux/AIN-S02_2_RAT_CIERRE.md), [C01](continuidad/cierres/AIN-S02-2-RAT-PROPUESTA.json) y [PQA](.github/ain-s02-2-rat-cierre/profile.json). Exigir PASS bilateral de la base RAT y del SHA sucesor; 519 históricos; C01 esperado 98/433/0. SQLite 2, B01–B05, main y PR #9 protegidos. No implementación, DDL, S02.3, AIN-S04 ni AIN-04; no fusionar PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-RAT — propuesta pendiente (2026-12-28 Lima)

F01 bilateral PASS 519 (run 52432776634); C01 96/429/0. Leer [propuesta](especificacion/ux/AIN-S02_2_RAT.md), [preguntas](continuidad/fuentes/AIN-S02-2-RAT-PROPUESTA.md) y [perfil](.github/ain-s02-2-rat/profile.json). F1/F2/DP06-MIG no aprobadas; PQA bilateral sucesor obligatorio, C01 esperado 98/433/3. SQLite 2 y reservas B01–B05 vigentes. No implementación, DDL, S02.3, AIN-S04 ni AIN-04; no fusionar PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2-ENTRADA-F01 (2026-12-28 Lima)

Leer [incidente F01](especificacion/ux/AIN-S02_2_ENTRADA_F01.md) y [perfil](.github/ain-s02-2-entrada-f01/profile.json). Entrada original falló por profundidad de alternates Git; F01 preserva 518 controles y añade uno, C01 96/429/0 intacto. Exigir PASS bilateral del SHA F01 antes de cerrar entrada. DP01–DP06, B01–B05, main, PR #9 y SQLite 2 protegidos. No implementación, S02.3, AIN-S04 ni AIN-04; no fusionar PR #9.

## Antecedentes preservados (no operativos)

# AIN-S02.2 — revisión de entrada candidata (2026-12-28 Lima)

Leer [dictamen y fronteras propuestas](especificacion/ux/AIN-S02_2_ENTRADA.md), [contrato](especificacion/ux/AIN-S02_2_ENTRADA_CONTRATO.json), [C01](continuidad/cierres/AIN-S02-2-ENTRADA.json) y [PQA](.github/ain-s02-2-entrada/profile.json). Exigir PASS bilateral del SHA nuevo, 518 históricos, C01 96/429/0. Antes de implementación, ratificar F1/F2 y alcance DDL; preservar B01–B05, SQLite 2 y todos los tickets protegidos; no fusionar PR #9 ni iniciar S02.3, AIN-S04 o AIN-04.

## Antecedentes preservados (no operativos; el estado vigente es el anterior)

# AIN-S02.1-MT01-E07 — complemento de procedencia candidato (2026-12-28 Lima)

Leer [acta y metadatos](especificacion/ux/AIN-S02_1_MT01_E07.md), [C01](continuidad/cierres/AIN-S02-1-MT01-E07.json) y [PQA](.github/ain-s02-1-mt01-e07/profile.json). Cinco respuestas del propietario registradas; no inferir ausencia de assets personalizados. Base MT01 PASS bilateral 518; exigir PASS bilateral del nuevo SHA, C01 95/428/0. B01–B05 vigentes; no iniciar S02.2, implementación, AIN-S04 ni AIN-04 ni fusionar PR #9. Historia intacta.

# AIN-S02.1-MT01 — conciliación documental candidata (2026-12-28 Lima)

Leer [acta](especificacion/ux/AIN-S02_1_MT01.md), matrices y manifiesto allí enlazados, [C01](continuidad/cierres/AIN-S02-1-MT01.json) y [PQA](.github/ain-s02-1-mt01/profile.json). B01/B04 parciales, B02 evidencia raw, B03/B05 abiertas; cinco metadatos pendientes. Exigir PASS bilateral SHA exacto (518 históricos; C01 94/423/0). No iniciar S02.2, implementación, AIN-S04, AIN-04 ni fusionar PR #9. Datos brutos privados; historia intacta.

# AIN-S02.1-RAT-CIERRE — candidato de cierre (2026-12-28 Lima)

DP01–DP06 ratificados expresamente. Leer [acta](especificacion/ux/AIN-S02_1_RAT_CIERRE.md), [cierre C01](continuidad/cierres/AIN-S02-1-DP-R1.json) y [perfil sucesor](.github/ain-s02-1-rat/profile.json). Exigir PQA bilateral del SHA exacto; 518 históricos, C01 93/416/0. B01–B05 conservadas; no iniciar implementación, S02.2, AIN-S04 ni AIN-04 ni fusionar PR #9. Preparación de evidencia ModTools opcional, no inicia etapas posteriores. Historia anterior intacta.

# Estado sucesor — AIN-S02.1 diseño candidato (2026-12-28)
F01 bilateral PASS 518 en 6c3220a8f8a429cd2bfb7c76a20b184e4c42b27f (run 52417829966). S02.1 autorizado únicamente para diseño; seis DP pendientes, preservados CA01–03/05, B01–B05 y 13 ratificaciones. Consultar especificacion/ux/AIN-S02_1_DISENO.md. PQA sucesor requiere replay 518 bilateral e integridad C01 antes de solicitar ratificación. No iniciar implementación, S02.2, AIN-S04 ni AIN-04; no fusionar PR #9. Historia anterior intacta.

# AIN-S02.0-RAT-F01 — candidato de cierre (2026-12-28 Lima)

Leer [acta F01](especificacion/ux/AIN-S02_0_RAT_F01.md), [perfil sucesor](.github/ain-s02-0-rat-f01/profile.json) y [C01 F01](continuidad/cierres/AIN-S02-0-RAT-F01.json). CI bilateral exacto obligatorio; 518 controles previstos, C01 91/409/0. Se conservan las 13 ratificaciones/B01–B05, PR #9 sin fusión y código intacto. No iniciar S02.1, implementación, AIN-S04 ni AIN-04. Si falla, checkpoint parcial, no avanzar.

## Antecedentes preservados (no operativos)

# AIN-S02.0-RAT-CIERRE — candidato documental (2026-12-28 Lima)

Leer [acta](especificacion/ux/AIN-S02_0_RAT_CIERRE.md), [C01](continuidad/cierres/AIN-S02-0-RAT.json) y [perfil](.github/ain-s02-0-rat/profile.json). 13 ratificaciones explícitas; B01–B05 preservadas. C01 esperado 90 lotes/402 registros/0 pendientes; exigir CI bilateral del SHA exacto antes de dar por cerrado RAT. S02.1 requiere autorización posterior de diseño; no implementación, AIN-S04, AIN-04 ni fusión PR #9. main intacto.

## Antecedentes preservados (no operativos)

# AIN-S02.0 — auditoría documental candidata (2026-12-28 Lima)

Base main 0f024e3dd8a489d589397276338ea9222d0119c5; AIN-S01 cerrado, PR #8 integrado, Issue #4 cerrado. Leer [auditoría](especificacion/ux/AIN-S02_0_AUDITORIA.md) y [perfil sucesor](.github/ain-s02-0/profile.json). Solo S02.0 autorizado. C01 esperado 89 lotes/389 registros/0 pendientes; exigir CI bilateral del SHA exacto. Criterios y plan candidatos, no ratificados para implementación; AIN-S02/04 y AIN-04 sin iniciar. No fusionar ni implementar sin aprobación expresa.

## Antecedentes preservados (no operativos)

# AIN-S01.7 — candidato definitivo, 2026-12-28 Lima

Leer [acta](especificacion/ux/AIN-S01_CIERRE.md), [matriz S01.6](.github/ain-s01-6-cierre/MATRIZ_ACEPTACION.json) y [perfil sucesor](.github/ain-s01-7/profile.json). R3 5286ffcb448f05fe376f76c9f61674e46601158b CI 52404829269 bilateral PASS. S01.7 autorizado; C01 esperado 88 lotes/388 registros/0 pendientes. Estado cerrado en árbol candidato condicionado a PQA sucesor Windows/Ubuntu sobre SHA exacto y fusión expresamente autorizada; main e Issue #4 intactos hasta entonces. No iniciar AIN-04 ni dependientes.

## Antecedentes preservados (no operativos)

# AIN-S01.6-CIERRE-R3 — candidato documental (2026-12-28 Lima)
Leer [acta](especificacion/ux/AIN-S01_6_CIERRE.md) y [matriz](.github/ain-s01-6-cierre/MATRIZ_ACEPTACION.json). Base F01 c6493ae2bf84e78bca260106033a60d1ba7d0b2b; verificar PQA sucesor Windows/Ubuntu del SHA exacto antes de declarar S01.6 cerrado. R2 corrigió longitud de ruta Windows; R3 corrige lectura de fixture Git tras run 52403547455; CA01–10 suficientes, 8 PASS y 1 NO_OBSERVABLE_UI, RD01–04 aceptadas. C01 esperado 87/387/0. S01 e Issue #4 abiertos; esperar aprobación puntual S01.7; no integrar main, no iniciar S01.7 ni AIN-04.
 
## Antecedentes preservados (no operativos)
 
# Continuidad S01.6-F01
Candidato: rama ain-s01/s01-6-f01; T04-09 y ocho VM pendientes. Ver .github/ain-s01-6-f01/INFORME.md y VALIDACION_WINDOWS.md. No fusionar ni iniciar S01.7 o AIN-04.

# AIN-S01.6 — checkpoint de espera, auditoría transversal
CI R2 365/365 en Ubuntu y Windows; leer especificacion/ux/AIN-S01_6_AUDITORIA.md y .github/ain-s01-6/VALIDACION_WINDOWS.md. Verificar CI sucesora; T04-09 y VM candidatas pendientes Windows real. Recibir evidencia antes de avanzar; si FAIL, formular correctivo. S01.6 y S01 abiertos, Issue #4 abierto, PR #7 borrador, no S01.7 ni AIN-04 ni fusión.

## Antecedentes preservados (no operativos)

# AIN-S01.5-CIERRE-R2 — candidato documental
Base 9d8cfd4d3a9a53130ab62dd1061dd1289df45013. F01 CI PASS ambas plataformas. Leer especificacion/ux/AIN-S01_5_CIERRE_R2.md; comprobar CI sucesora exacta antes de habilitar cierre. T04-09 manual reservado S01.6, F03 no bloqueante. S01 abierto; no S01.6/AIN-04/PR/fusión/cierre Issue #4.

## Antecedentes preservados (no operativos)

# AIN-S01.5.3-F01 — candidato corrección fixture (2026-12-28 Lima)
Base 8169033308d5aa56aa3d0b147d24e730bb29915e. Leer especificacion/ux/AIN-S01_5_3_F01.md. 108 producto; exigir CI Ubuntu/Windows exacta antes de S01.5-CIERRE. T04-09 manual reservado S01.6. PR #7 borrador, Issue #4 abierto. No S01.6/AIN-04 ni main.

## Antecedentes preservados (no operativos)

# AIN-S01.5.3 — candidato SC03–SC05 (2026-12-28 Lima)
Base 26fe01e9f5243cb23bdfda88b0557136720a48b6. Leer especificacion/ux/AIN-S01_5_3.md; validar PQA-01 sobre SHA exacto Ubuntu/Windows; 107 producto. Esperar autorización puntual S01.5-CIERRE. T04-09 manual reservado S01.6; Issue #4 abierto, PR #7 borrador; no S01.6/AIN-04/PR/fusión.

## Antecedentes preservados (no operativos)

# AIN-S01.5.2 — candidato primera vertical SC01/SC02 (2026-12-28 Lima)
Base RAT 4dc233090c612610c85b25125af9e1b1749bc316. Consultar especificacion/ux/AIN-S01_5_2.md; siete pruebas nuevas, 100 producto. Verificar CI exacta Ubuntu/Windows del perfil sucesor y esperar autorización puntual del propietario antes de S01.5.3. SC03–05 y tres familias pendientes; T04-09 manual S01.6. S01/Issue #4 abiertos, PR #7 borrador sin cambios; no S01.5.3/S01.6/AIN-04/PR/fusión.

## Antecedentes preservados (no operativos)

# AIN-S01.5.1-RAT — ratificación documental (2026-12-28 Lima)
Base d949011a5565d0e43003c0d18667862f00971711. DP01 Sí, DP02 A, DP03 A, DP04 Sí; leer especificacion/ux/AIN-S01_5_RATIFICACION.md y continuidad/cierres/AIN-S01-5-PLAN.json. Verificar PQA-01 del SHA exacto. Esperar autorización puntual S01.5.2; T04-09 reservado S01.6, S01 e Issue #4 abiertos, PR #7 borrador. No S01.5.2, AIN-04, PR ni fusión.

## Antecedentes preservados (no operativos)

# AIN-S01.5.1-F01 — candidato de corrección CI (2026-12-28 Lima)
Base 782dfc2e041c6441f124bbbb207dedf5fd1e81ce. Leer .github/ain-s01-5-f01/README.md y TDD.txt. CI exacta Windows y Ubuntu requerida; mantener cuatro DP pendientes y T04-09 manual S01.6. No S01.5.2/AIN-04/PR/fusión. S01 e Issue #4 abiertos.

## Antecedentes preservados (no operativos)

# AIN-S01.5.1 — auditoría y planificación en espera de DP (2026-12-28 Lima)
Base faca3c637247439d1016910973b94c13003e91cf. Leer especificacion/ux/AIN-S01_5_PLAN.md y continuidad/planes/AIN-S01-5-PLAN.json. Verificar PQA-01 del SHA exacto. Cuatro DP pendientes; no implementación hasta ratificación y autorización puntual posterior. S01.4 cerrado con reserva T04-09 manual S01.6; S01 e Issue #4 abiertos, PR #7 borrador. Sin S01.6/AIN-04/PR/fusión.

## Antecedentes preservados (no operativos)

# AIN-S01.4-CIERRE — cierre documental con reserva (2026-12-28 Lima)
Base 7997459115033d7547cbd9fdb81fd22e22292bd4. Verificar PQA-01 del SHA candidato antes de considerar cierre efectivo. Leer especificacion/ux/AIN-S01_4_CIERRE.md y .github/ain-s01-4-cierre/MATRIZ_T04.json. T04-01–08 PASS; T04-09 pendiente manual S01.6, señal Linux offscreen 1100×711 frente a 1100×650. S01 y Issue #4 abiertos, PR #7 borrador. Esperar autorización expresa para S01.5; no S01.6, AIN-04, PR nuevo ni fusión.

## Antecedentes preservados (no operativos)

# AIN-S01.4.3 — integración de las cinco familias (2026-12-28 Lima)
Base ed974b4642bc30d8f26f1ceefc6e312d17828a98. Autorización puntual T04-01/03/05–08; leer especificacion/ux/AIN-S01_4_3.md. Verificar PQA-01 del SHA exacto; no declarar cierre de S01.4 ni iniciar S01.5, AIN-04 o fusionar. T04-09 manual permanece S01.6. Issue #4 abierto, PR #7 borrador.

## Antecedentes preservados (no operativos)

# AIN-S01.4.2 — primera vertical de UI candidata (2026-12-28 Lima)
Base ratificada 4be2bd2f4b814fd7c3acacb3de65009fca65161c. Autorización puntual T04-02 y T04-04; consultar especificacion/ux/AIN-S01_4_2.md. PQA sucesor sobre SHA exacto; no iniciar S01.4.3, S01.5, AIN-04 ni fusión. S01 y S01.4 abiertos; Issue #4 abierto, PR #7 borrador.

## Antecedentes preservados (no operativos)

# AIN-S01.4 — ratificación documental DP01–DP04 (2026-12-28 Lima)
Base b8d7696251154863d27dd1dbf3d14056b36e057b. DP01 Sí, DP02 A, DP03 A, DP04 Sí. Leer especificacion/ux/AIN-S01_4_RATIFICACION.md y continuidad/cierres/AIN-S01-4-PLAN.json. Verificar PQA-01 del checkpoint exacto. Esperar autorización expresa S01.4.2; no implementación, S01.5, AIN-04, fusión ni cierre Issue #4. PR #7 permanece borrador.

## Antecedentes preservados (no operativos)

# AIN-S01.4.1 — planificación documental y espera DP (2026-12-28 Lima)
Base S01.3-CIERRE 9f003800b40be2a495c2cd0a46ef0a1a12b77147. Consultar especificacion/ux/AIN-S01_4_PLAN.md y continuidad/planes/AIN-S01-4-PLAN.json. Verificar PQA-01 del candidato; 4 DP pendientes no equivalen a aprobación. S01.4.2, S01.5, AIN-04, fusión no autorizados. Issue #4 abierto, PR #7 borrador preservado.

## Antecedentes preservados (no operativos)

# AIN-S01.3-CIERRE — candidato documental (2026-12-28 Lima)
Base 9a907c7a67a1e7bb587181007f77e47262c2c18c; CA08 7/7 casos conciliados dentro de DP01–DP03 (DP02 A). S01.3 cierre documental condicionado a PQA-01/CI del candidato; consultar [informe](especificacion/ux/AIN-S01_3_CIERRE.md) y [.github/ain-s01-3-cierre/README.md](.github/ain-s01-3-cierre/README.md). S01 continúa abierto, PR #7 borrador, Issue #4 abierto; no S01.4 ni AIN-04, no fusión. No nueva implementación.

## Antecedentes preservados (no operativos)

# AIN-S01.3.4 — candidato de ejecución (2026-12-28 Lima)
Base 2fcbe3377d4ce1056f944a812d49ef2dedd14e3b; S01.3.3 CI 4/4 PASS. Autorización puntual de dominio T08-04/05 en continuidad/cierres/AIN-S01-3-4.json. Validación de estados independientes y declaración N/S/W por revisión y contexto/regla sin persistencia ni inferencias. Consultar .github/ain-s01-3-4/README.md; esperar PQA-01 CI exacta. Issue #4 abierto, PR #7 borrador, main intacto; S01.4 y AIN-04 no iniciados. No fusión ni nueva fase sin autorización.

## Antecedentes preservados (no operativos)

# AIN-S01.3.3 — candidato de ejecución (2026-12-28 Lima)
Autorización puntual de dominio CA08, DP01–DP03, base PREP a26598b025508234f9bd9067ccd5b67a5316a3d0, main 8384da7553d05330968fdac4b0363359edbb6fca. VariantDescriptor y VariantDeclarations, siete pruebas nuevas, sin modificación de payload/Catalog/SQLite, estados completos y N/S/W quedan en S01.3.4. Esperar CI push/PR exacta, no fusión ni nueva fase. Issue #4 abierto; consultar .github/ain-s01-3/README.md.

## Antecedentes preservados (no operativos)

# AIN-S01.3 — preparación PQA ratificada (2026-12-28 Lima)

DP01 Sí, DP02 A, DP03 Sí. Base main 8384da7553d05330968fdac4b0363359edbb6fca. Contrato de dominio primero, sin persistencia ni código de producto autorizado. Rama documental ain-s01/s01-3-plan; verificar CI de preparación y pedir autorización separada para implementar CA08. S01.4 y AIN-04 no iniciados; no integrar main. Ver .github/ain-s01-3-plan/README.md y continuidad/cierres/AIN-S01-3-PLAN.json. El gate PREP permite únicamente el overlay documental/infra de esta rama; el perfil de ejecución funcional requiere autorización con inventario exacto y ruta push/PR aparte.

## Antecedentes preservados (no operativos)

# AIN-S01.2-F03 — candidato CI (2026-12-28)

Base F02 a2166fc2989cbf53523bdfec9d8bdb7afd09f5a0. Corrección de enrutamiento PR; CI exacta push y pull_request obligatoria, aceptación separada. 71 pruebas y SQLite 2 intactos; no S01.3, AIN-04 ni fusión. Ver .github/ain-s01-2-f03/README.md y TDD.txt.

## Antecedentes preservados (no operativos)

# AIN-S01.2-F02 — candidato correctivo (2026-12-28)

Base a87ec435381a331e005355a31ce35f03839f8732; H01–H03 corregidos, PR #6 borrador, 7 pruebas nuevas; CI exacta obligatoria y aceptación separada. Sin DDL, S01.3 ni AIN-04. Ver codigo/evidencia/AIN-S01.2-F02.md.

## Antecedentes preservados (no operativos)

# Continuidad — corte candidato AIN-S01.2 (2026-12-28)

Rama `ain-s01/s01-2`, base S01.1 `32a5f8e726762632b0830c2fe8e04b1848368399`, DP01 aprobado (plan prospectivo 99c9c68ae8bf4d50185387348b902374be0a326b). Persistencia aditiva CA02/03/04, SQLite v2 sin DDL; 9 pruebas nuevas PASS local, CI integral requerida. No integrar main, no S01.3 ni AIN-04. Evidencia: `codigo/evidencia/AIN-S01.2.md`. Histórico íntegro a continuación.

# Continuidad — corte candidato AIN-S01.1 (2026-12-28)

Rama `ain-s01/s01-1`, base S01.0 `1475a60d13c725812c01c7912074b2d31f76c315`. Implementado contrato de familias (CA01/05/06, alcance dominio); 6 pruebas TDD locales PASS, PQA/regresión remota exigidas antes del siguiente corte. No se ha integrado en main. S01.2 requiere aprobación; AIN-04 no iniciado. Evidencia: `codigo/evidencia/AIN-S01.1.md`. Histórico íntegro a continuación.

# AIN-S01.0 — preparación de ejecución (candidato, v1.103.4)

Main integrado PR #5 en b3a192d5d834db43a26db4cd9cd06b67527516f3. S01.0 autorizado en alcance preparatorio; producto, grafo y estados intactos. Consultar [base y alcance](especificacion/ux/AIN-S01_0_BASE_EJECUCION.md) y [PQA V3 EXEC](.github/ain-s01-exec/README.md). Esperar CI del SHA exacto y autorización aparte para S01.1; no iniciar S01.1–7 ni AIN-04. No integrar main sin aprobación expresa. F03 preservada.

## Antecedentes preservados (no operativos en este candidato)

# Estado documental candidato — AIN-S01-PREPARACIÓN-CIERRE / v1.103.4

Aprobados el plan S01.0–S01.7 y PQA-01 V3 DOC; autorización exclusiva para PR documental y controles. AIN-S01 permanece not-started/not-authorized para implementación, AIN-04 no iniciado. Main base 4b14d4bc2229e8568bd3cdb4ca4641c985d33415, candidato V3 DOC f4e013ba0104d309c8e1e661ca2812ff278c54b7 íntegro como antecedente. Consultar [contrato y plan](especificacion/ux/AIN-S01_CONTRATO_PLAN.md), [respuesta literal](continuidad/fuentes/AIN-S01-PREPARACION-CIERRE_RESPUESTA.md) y [perfil PR](.github/ain-s01-pr/README.md); [Issue #4](https://github.com/zeldslayer/AIN/issues/4). Esperar comprobación CI del SHA exacto y autorización independiente para fusionar; no ejecutar producto. F03 preservada.

## Antecedentes preservados (no operativos en este candidato)

# Estado documental candidato — AIN-S01 / v1.103.4

AIN-03 cerrado en main (merge PR #3). D01–D03 y S01-CA01–10 ratificados; AIN-S01 no iniciado ni autorizado para implementación. Consultar [contrato y plan](especificacion/ux/AIN-S01_CONTRATO_PLAN.md), [Issue #4](https://github.com/zeldslayer/AIN/issues/4), [PQA-01 Git V3 documental](.github/ain-s01/README.md). Este overlay no cambia versión, grafo, código ni pruebas de producto. Validar la rama y esperar aprobación expresa antes de integrar o iniciar ejecución. AIN-04 no iniciado; F03 preservada.

## Antecedentes preservados (no operativos en este candidato)

# Estado operativo — AIN-03-CIERRE / v1.103.4 (candidato Git)

En esta revisión de cierre, AA01 PASS y AIN-03 aceptado expresamente por el propietario. Cierre documental candidato, pendiente de PQA-01 V2 y fusión expresamente autorizada. En main sigue vigente el estado anterior hasta integrar el PR. AIN-01/02/03 cerrados en el candidato; 61 unidades no iniciadas, 9 agregadores. F03 reserva técnica no bloqueante. AIN-04 y cualquier nueva unidad no autorizados.

- Dictamen y autorización: [AIN-03-CIERRE](codigo/evidencia/AIN03_CIERRE_v1.103.4.md), [Issue #2](https://github.com/zeldslayer/AIN/issues/2).
- Reanudar: validar commit y árbol Git, ejecutar `python -B .github/ain-cierre/gate.py entrada` y `python -B .github/ain-cierre/gate.py salida`; revisar CI Linux/Windows para el SHA exacto. [Perfil V2](.github/ain-cierre/README.md). No fusionar ni empezar otra unidad sin autorización expresa independiente.
- Tracker vigente del candidato: [.scratch/ain-vanilla-edition/revision_ux/INDICE.md](.scratch/ain-vanilla-edition/revision_ux/INDICE.md). El manifiesto ZIP V1 y los archivos protegidos históricos se conservan; el perfil Git V2 toma el commit de main fijado como base.

## Estado anterior preservado (histórico, no operativo)

# RI-11 — estado operativo único (AIN-03 / REV-12-CIERRE / v1.103.4)

REV-12 cerrado formalmente con F03 reserva no bloqueante; 49/49 Windows y Linux, 45/45 documental; 55 aprobaciones manuales acumuladas (31 + 20 + 4), 14 criterios anteriores cubiertos sin doble recuento. AIN-03 continúa abierto. WF-INFRA-01 autorizado como etapa siguiente; no iniciar AIN-04 sin aceptación AIN-03. Leer codigo/evidencia/REV12_CIERRE_v1.103.4.md. Verificar SHA externo y ejecutar python herramientas_documentales/validar_checkpoint_ain03_rev12_cierre.py entrada.

## Antecedentes históricos (no operativos)

# RI-11 — estado operativo único (AIN-03 / REV-12-F02 / v1.103.4)

Candidato F02: corrección de contraste X=0 en planta/frontal. Linux 49/49 producto, 45 documental. Windows v1.103.3 48/48; 51 aprobaciones manuales acumuladas (31 + 20), sin equivalencia automática con los 14 criterios previamente pendientes. F03 reserva técnica no bloqueante. Pendiente Windows v1.103.4 y cuatro VM F02, además de confirmar cobertura de los 14 criterios anteriores. Leer codigo/evidencia/v1.103.4-REV12-F02.md. Verificar SHA externo y ejecutar python herramientas_documentales/validar_checkpoint_ain03_rev12_f02.py entrada. REV-12 y AIN-03 abiertos; secuencia autorizada: estabilización → cierre REV-12 → WF-INFRA-01 → aceptación AIN-03 desde GitHub → tickets posteriores. No saltar puertas, no iniciar AIN-04.

## Antecedentes históricos (no operativos)

# RI-11 — estado operativo único (AIN-03 / REV-12-F01-R3 / v1.103.3)

Candidato R3 con Noto Sans Regular/Bold OFL; 48/48 Linux y 45/45 documental, Windows nativo v1.103.3 y 14 VM pendientes. Windows v1.103.2 con fuentes: 45/46, 12 subcasos fallidos. 31 aprobaciones históricas y F03 preservadas. Leer codigo/evidencia/v1.103.3-REV12-F01-R3.md. Verificar SHA externo, extraer en limpio y ejecutar python herramientas_documentales/validar_checkpoint_ain03_rev12_f01_r3.py entrada. REV-12 y AIN-03 abiertos; AIN-04 no iniciado.

## Antecedentes históricos (no operativos)

# RI-11 — estado operativo único (AIN-03 / REV-12-F01-R2 / v1.103.2)

Candidato correctivo R2: 46/46 Linux, 45/45 documental. v1.103.1 Windows 44/45 (dos subcasos); v1.103.2 Windows y 14 VM pendientes. 31 aprobaciones históricas y F03 preservadas. Leer codigo/evidencia/v1.103.2-REV12-F01-R2.md. Verificar SHA externo, extraer en limpio y ejecutar python herramientas_documentales/validar_checkpoint_ain03_rev12_f01_r2.py entrada. REV-12 y AIN-03 abiertos; AIN-04 no iniciado.

## Antecedentes históricos (no operativos)

# RI-11 — estado operativo único (AIN-03 / REV-12-F01 / v1.103.1)

Candidato correctivo: 45/45 Linux, 45/45 documental; Windows v1.103 43/44, pendiente Windows v1.103.1 45/45 y ocho VM12. 31 manuales históricos y F03 preservados. Leer codigo/evidencia/v1.103.1-REV12-F01.md. Verificar SHA externo, extraer en limpio, ejecutar python herramientas_documentales/validar_checkpoint_ain03_rev12_f01.py entrada. REV-12 y AIN-03 abiertos; AIN-04 no iniciado.

## Antecedentes históricos (no operativos)

# RI-11 — estado operativo único (AIN-03 / REV-12 / v1.103)

Candidato A03.4.1-C implementado, 44/44 Linux, 45/45 documental; pendiente Windows 44/44 y ocho VM de REV-12. 31 manuales históricos y reserva F03 intactos. AIN-03 y REV-12 abiertos, AIN-04 no iniciado. Leer codigo/evidencia/v1.103-REV12.md y continuidad/fuentes/REV-12-VM_PROPUESTA.md. Verificar SHA-256 externo, extraer en limpio y ejecutar python herramientas_documentales/validar_checkpoint_ain03_rev12.py entrada. No cerrar sin evidencias y autorización.

## Antecedentes históricos (no operativos)

# RI-11 — estado operativo único (AIN-03 / REV-11-CIERRE)

WF-UX-08, AIN-01/02, REV-10 y REV-11 cerrados; v1.102.1 estable para REV-11 y F01 por ratificación C01–C07. 31 PASS manuales acumulados; Windows 41/41 (TXT original), Linux 41/41, documental 45/45. F03 reserva técnica no bloqueante, causalidad no resuelta. AIN-03 abierto. Leer codigo/evidencia/REV11_CIERRE_v1.102.1.md. Verificar SHA-256 externo, extraer en carpeta limpia y ejecutar python herramientas_documentales/validar_checkpoint_ain03_rev11_cierre.py entrada. Próxima etapa A03.4.1-C / REV-12 solo con autorización expresa; no iniciada. AIN-04 no iniciado. No repetir ratificaciones.

## Antecedentes históricos (no operativos)

# RI-11 — estado operativo único (AIN-03 / REV-11-F01)

Candidato v1.102.1: corrección visual F01, 41/41 producto Linux, 45/45 documental. 17 PASS históricos REV-10 y 8 PASS manuales v1.102 preservados; VM05 con observación visual. Pendiente aceptación Windows y manual v1.102.1. Leer codigo/evidencia/v1.102.1-REV11-F01.md y ejecutar herramientas_documentales/validar_checkpoint_ain03_rev11_f01.py entrada después de verificar SHA-256 externo. REV-11 y AIN-03 abiertos. F03 no bloqueante; no REV-12 ni AIN-04.

## Antecedentes históricos (no operativos)

# RI-11 — estado operativo único (cierre general WF-UX-08)

## AIN-03 — estado operativo vigente: A03.4.1-B / REV-11

WF-UX-08, AIN-01/02 y REV-10 cerrados; F03 reserva no bloqueante. AIN-03 abierto. Candidato v1.102 implementado mediante TDD (39/39 producto Linux, 45/45 documental), pendiente de aceptación Windows y manual. Leer codigo/evidencia/v1.102-REV11.md. Verificar SHA-256 externo, extraer en carpeta limpia y ejecutar `python herramientas_documentales/validar_checkpoint_ain03_rev11.py entrada`. No iniciar REV-12 ni AIN-04, no cerrar AIN-03. Los 17 PASS manuales históricos no equivalen a aceptación v1.102.

## Antecedentes históricos (no operativos)

## AIN-03 — estado operativo vigente: REV-10-CIERRE

WF-UX-08 cerrado; AIN-01/02 cerrados; AIN-03 abierto. REV-10 cerrado por ratificación C01–C07, v1.101.2 estable. F01, F01-R2, F02 cerrados; F03 reserva técnica no bloqueante (no causa nativa demostrada). 17 PASS manuales acumulados (8+3+6); Windows v1.101.2 dos corridas 35/35 reportadas (transcripción de evidencia, TXT bruto no adjunto); Linux 35/35 y documental 45/45. Leer codigo/evidencia/REV10_CIERRE_v1.101.2.md. Verificar SHA externo, extraer en carpeta limpia y ejecutar `python herramientas_documentales/validar_checkpoint_ain03_rev10_cierre.py entrada`. REV-11, REV-12 y AIN-04 no iniciados; esperar autorización expresa de REV-11. No cerrar AIN-03 ni alterar tickets protegidos.

## Antecedentes históricos (no operativos)

## AIN-03 — estado operativo vigente: REV-10-R2

WF-UX-08 cerrado; AIN-03 abierto. Candidato v1.101.2: F01-R2 y F02 corregidos y verificados en Linux; F03 revisado, diagnóstico Windows pendiente. Previo v1.101.1 Windows: 33 métodos, 11 fallos de aserción (dos métodos afectados). 8 + 3 testimonios manuales históricos conservados; no constituyen aceptación de v1.101.2. Leer codigo/evidencia/v1.101.2-REV10-R2.md. PQA-01: herramientas_documentales/validar_checkpoint_ain03_v11012.py; validar SHA-256, extraer en carpeta nueva y ejecutar desde codigo en Windows (35/35 sin omisiones), repetir manual dirigida. No iniciar REV-11, REV-12 ni AIN-04; no cerrar AIN-03.

## Antecedentes históricos (no operativos)

## AIN-03 — estado operativo vigente: REV-10-F01

WF-UX-08 cerrado; AIN-03 abierto. Candidato v1.101.1 corrige el margen del selector de zona. v1.101 manual 8/8 reportados con defecto F01; Windows v1.101 automatizado sin acreditar. Leer codigo/evidencia/v1.101.1-REV10-F01.md. Usar herramientas_documentales/validar_checkpoint_ain03_v11011.py (perfil nuevo; originales inmutables) para PQA-01. Pendiente Windows v1.101.1 33/33 y comprobación visual específica F01. No iniciar REV-11, REV-12 ni AIN-04; no cerrar AIN-03.

## Antecedentes históricos (no operativos)

## AIN-03 — estado operativo vigente: A03.4.1-A

WF-UX-08 cerrado; AIN-03 reanudado, solo REV-10 autorizado y candidato v1.101 implementado, pendiente de aceptación Windows 32/32 y manual. Leer codigo/evidencia/v1.101-REV10.md. Usar herramientas_documentales/validar_checkpoint_ain03_v1101.py para PQA-01 de esta fase (perfil anexo; original inmutable). No iniciar REV-11/12, AIN-04 ni cerrar AIN-03. El estado siguiente es histórico.

## Antecedentes históricos (no operativos)

WF-UX-08 cerrado exclusivamente en planificación por WF-UX-08-CIERRE. RI-14 y RI-11/13 cerrados documentalmente; RI-06/07 con reservas históricas ratificadas; M04 preservada. SPEC-001 v1.1 definitiva para planificación. 129 obligaciones funcionales vigentes, 0 aceptaciones funcionales de esas obligaciones. 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones intactos. AIN-01/02 cerrados, AIN-03 protegido; ninguna nueva ejecución autorizada.

Reanudar: verificar SHA-256 externo, extraer en carpeta limpia y ejecutar PQA-01 entrada. Leer `especificacion/ux/WF_UX_08_CIERRE.md`, `especificacion/ux/ESTADO_RI.md` y SPEC v1.1. Esperar autorización expresa separada para retomar AIN-03. No repetir planificación ni ratificaciones.

## Antecedentes históricos (no operativos)

# RI-11 — estado operativo único

RI-14 cerrado exclusivamente en lo documental por RI14-CIERRE. Continuidad recuperable y validada. RI-06/07 cerrados con reservas históricas, RI-11 y RI-13 cerrados documentalmente; WF-UX-08 abierto. M04 histórica aceptada. 129/129 reservas levantadas para planificación, 129 obligaciones funcionales vigentes, 0 aceptaciones funcionales. Grafo y autorizaciones intactos (73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos, 5 integraciones); AIN-01/02 cerrados y AIN-03 protegido. Sin nueva implementación.

**Reanudación:** verificar hash externo y extraer ZIP en carpeta limpia; ejecutar PQA-01 entrada y control complementario `python herramientas_documentales/verificar_recuperacion_ri14.py .`. Leer [cierre RI-14](especificacion/ux/RI14_CIERRE.md), [validación histórica](especificacion/ux/RI14_VALIDACION.md) y [publicación RI-13](especificacion/ux/RI13_CIERRE.md). No repetir ratificaciones. Siguiente: evaluar criterios pendientes de WF-UX-08 solo previa autorización; no cerrar WF-UX-08 ni iniciar implementación. Todos los estados de fase y siguientes pasos anteriores son históricos; los requisitos ratificados permanecen vinculantes.

## HISTÓRICO — RI-14 en espera
RI-14 en curso: continuidad documental actualizada; ratificación RI14-CIERRE pendiente. RI-06/07 cerrados con sus reservas históricas, RI-11 y RI-13 cerrados documentalmente; WF-UX-08 abierto. 129/129 reservas levantadas para planificación, 129 obligaciones funcionales vigentes, 0 aceptaciones funcionales. Grafo y autorizaciones intactos (73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos, 5 integraciones); AIN-01/02 cerrados y AIN-03 protegido. Sin nueva implementación.

**Reanudación:** verificar hash externo, extraer ZIP en carpeta limpia y ejecutar PQA-01 entrada. Leer [dictamen RI-14](especificacion/ux/RI14_VALIDACION.md), [propuesta presellada](continuidad/fuentes/RI14_CIERRE_PROPUESTA.md) y [publicación RI-13](especificacion/ux/RI13_CIERRE.md). Incorporar respuesta literal al lote antes de nuevas preguntas. No iniciar evaluación de cierre WF-UX-08 ni implementación sin autorización. Siempre prevalece el estado de este primer bloque; antecedentes históricos debajo.

## HISTÓRICO — estado de cierre RI-13
RI-13 cerrado documentalmente por RI13-CIERRE. Tracker Markdown publicado definitivamente en .scratch/ain-vanilla-edition/revision_ux/INDICE.md (publicación local). P193 validado: 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones preservados. RI-11 cerrado; WF-UX-08 abierto; sin implementación ni cambios de grafo, tickets propietarios o estados de ejecución. Los estados de fase anteriores son históricos. 129 obligaciones funcionales vigentes; cero aceptaciones funcionales. Leer especificacion/ux/RI13_VALIDACION.md.

## HISTÓRICO — cierre RI-11 anterior a RI-13
RI-11/S1.8 cerrado exclusivamente en lo documental por RI11-S18-CIERRE-R2. M04 aceptada como limitación histórica; 129/129 reservas levantadas para planificación, 129 obligaciones vigentes, cero aceptaciones funcionales. WF-UX-08 abierto; RI-13 e implementación no iniciados ni autorizados. 64 unidades ejecutables, 159 bloqueos, 5 integraciones y tickets protegidos sin cambios. No repetir ratificaciones. Todo estado de fase anterior es histórico. Leer especificacion/ux/RI11_G6_01_VIGENTE.json, especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md y especificacion/ux/RI11_CIERRE_DEFINITIVO.md. PQA-01 obligatorio.

# HISTÓRICO — Apuntador anterior — RI11-G4-01 ratificada

123/129 levantadas para planificación (96 P + 27 D); 6 D pendientes (G5: 4; G6: 2). Leer especificacion/ux/RI11_G4_01_VIGENTE.json y RI11_G4_01_RESOLUCION.md. Mantener 129 obligaciones, cero aceptaciones funcionales, 64 ejecutables, 159 bloqueos, 5 integraciones y tickets protegidos. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13 e implementación no iniciados. G5 siguiente, no iniciado; presellar C01 antes de presentar nuevas preguntas y ejecutar PQA-01. G4 C01 recuperado retrospectivamente, no presellado.

## HISTÓRICO — Antecedentes históricos (no vigentes como apuntadores)

# HISTÓRICO — Apuntador anterior — RI11-G2-01 ratificada

121/129 levantadas (96 P + 25 D); 8 D pendientes: G4 2, G5 4, G6 2. Leer especificacion/ux/RI11_G2_01_VIGENTE.json y RI11_G2_01_RESOLUCION.md. 129 obligaciones y cero aceptaciones funcionales. RI-11 abierto; S1.8 no ratificada; G4 siguiente, no iniciado; RI-13 e implementación no iniciados. PQA-01 obligatorio. F-R2 sustituye requisito de modelo/puertas.

## Histórico

# HISTÓRICO — Apuntador anterior — RI11-G2-01 (espera de respuesta)

G2 iniciado solo documentalmente; plan C01 presellado en continuidad/planes/RI11-G2-01.json y propuesta literal en continuidad/fuentes/RI11_G2_01_PROPUESTA.md. Leer especificacion/ux/RI11_G2_01_ESPERA.md. Base ratificada: G1 115/129 levantadas para planificación; 14 D vigentes; ninguna resolución G2 ratificada. Incorporar respuesta literal C01 antes de nuevas preguntas y materializar únicamente lo aprobado. 129 obligaciones y pruebas funcionales, 64 ejecutables, 159 bloqueos, 5 integraciones y tickets protegidos intactos. RI-11 abierto; S1.8 no ratificada; no G4, RI-13 ni implementación. PQA-01 obligatoria. Todo apuntador posterior es histórico.

# HISTÓRICO — Apuntador anterior — RI11-G1-01

RI11-G1-01 A–D ratificada y materializada: 96 P + 19 D = 115/129 levantadas para planificación (89,15 %); G1 4/4, G3 14/14, G7 1/1; 14 D pendientes (G2: 6, G4: 2, G5: 4, G6: 2). Las 129 obligaciones, propietarios, criterios y pruebas de aceptación funcional permanecen vigentes; 0 aceptaciones funcionales. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13, G2 e implementación no iniciados. 64 unidades ejecutables, 159 bloqueos, 5 integraciones y tickets protegidos sin cambio. Registro histórico de ese checkpoint: `especificacion/ux/RI11_G1_01_VIGENTE.json`. Los anteriores apuntadores de estado quedan como antecedentes históricos; no invalidar las disposiciones previas ratificadas.

Leer `especificacion/ux/RI11_G1_01_RESOLUCION.md` y `especificacion/ux/RI11_G1_REGISTRO_24.md`. PQA-01 obligatorio. Próximo grupo G2 (6 D), no iniciado; presellar C01 antes de presentar preguntas. No repetir la aprobación A–D, no iniciar RI-13 ni implementación. Limitación: C01 de G1 registrado retrospectivamente; no se recuperó enunciado íntegro, no declarar presellado ni aceptación funcional.

## HISTÓRICO — Antecedentes históricos — no usar como apuntador vigente

# HISTÓRICO — Apuntador anterior — RI11-G3-03

RI11-G3-03 A–D materializada: 96 P + 15 D = 111/129 levantadas para planificación (86,05 %); G3 14/14, 18 D restantes. 129 obligaciones y aceptación funcional pendiente preservadas. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13 e implementación no iniciados. Registro histórico de ese checkpoint: especificacion/ux/RI11_G3_03_VIGENTE.json. Próximo grupo G1, no iniciado.
Leer especificacion/ux/RI11_G3_03_RESOLUCION.md. PQA-01 obligatorio. No repetir ratificaciones ni extracción R5.

## Histórico (no vigente)

# HISTÓRICO — Estado vigente — RI11-G7-01

96 P y 1 D levantadas; 32 D vigentes; 129 obligaciones preservadas. US-071: reserva D levantada para planificación por RI11-G7-01; obligación y aceptación funcional pendientes de implementación se conservan. Valores nativos editables, cálculo delegado al motor, sin extrapolación entre familias; pruebas cuantitativas omitidas no condicionan cierre de planificación. No afirmar unidades acústicas ni fórmula presupuestaria no verificadas. Registro vigente: especificacion/ux/RI11_G7_01_VIGENTE.json. Siguiente G3 (14 D), RI-11 abierto, RI-13 e implementación no iniciados.

## Histórico (no vigente)

# HISTÓRICO — RI11-RES-03 ratificada — G7 adquisición iniciada

A–D aprobadas; investigación solo lectura, pruebas controladas y auxiliares separados autorizados. Orden G7 → G3 → G1 → G2 → G4 → G5 → G6. US-071 pendiente de evidencia local; protocolo y CSV en especificacion/ux. 96 P levantadas, 33 D vigentes. RI-11 abierto, RI-13 e implementación no iniciados. No modificar SPEC, tracker, grafo ni partidas originales. No repetir ratificación.

## Histórico (no vigente)

# HISTÓRICO — RI-11 — estado vigente RI11-RES-02 ratificado

96 P levantadas documentalmente (24 directas, 6 transversales, 53 residuos, 13 independientes); 33 D vigentes. Las 129 obligaciones, sus propietarios y criterios permanecen vigentes; ninguna aceptación funcional acreditada. R9 histórica preservada; su estado de reservas queda actualizado exclusivamente por RI11-RES-02. Registro individual operativo: `especificacion/ux/RI11_RES_02_VIGENTE.json`. C01: lote RI11-RES-02 A–D aprobadas. RI-11 y WF-UX-08 abiertos; cierre S1.8 diferido. RI-13, juego e implementación no iniciados ni autorizados. SPEC, tracker, grafo, fuentes, tickets protegidos, 159 bloqueos, 5 integraciones y gate de 7 intactos. No repetir ratificaciones. Próxima actuación requiere autorización según alcance.

## Histórico (no vigente ante RI11-RES-02)

# HISTÓRICO — Apuntador anterior — RI-11 opción B / P1 revisado

63/129 revisadas, 33 D y 30 P, 0 levantadas. Leer especificacion/ux/RI11_RES_B_P1_DICTAMEN.md. Siguiente P2 (53), luego P3 (13). RI-11 abierto; preservar SPEC, tracker, C01, 159 bloqueos, 129 reservas, fuentes y tickets protegidos. No iniciar RI-13, juego ni implementación.

## Histórico

# HISTÓRICO — Apuntador anterior — RI-11, opción B / G7 revisado

33/33 D y 33/129 reservas revisadas, 0 levantadas. Ver especificacion/ux/RI11_RES_B_G7_DICTAMEN.md. Siguen 96 P. RI-11 y WF-UX-08 abiertos, cierre S1.8 diferido. Preservar 159 bloqueos, 5 integraciones, gate de 7, 33 D, 96 P, 80 obligaciones, SPEC, tracker, C01, fuentes y tickets protegidos. RI-13, juego e implementación fuera de alcance.

## Histórico (no usar como estado vigente)

# HISTÓRICO — Apuntador anterior — RI-11, opción B / G6 revisado

G3, G1, G5, G2, G4 y G6 revisados. 32/33 D y 32/129 reservas, 0 levantadas. Ver especificacion/ux/RI11_RES_B_G6_DICTAMEN.md. Siguen G7 y 96 P. RI-11 y WF-UX-08 abiertos, cierre S1.8 diferido. Preservar 159 bloqueos, 5 integraciones, gate de 7, 33 D, 96 P, 80 obligaciones, SPEC, tracker, fuentes y tickets protegidos. RI-13, juego e implementación fuera de alcance.

## Histórico (no usar como estado vigente)

# HISTÓRICO — Apuntador anterior — RI-11, opción B / G4 revisado

G3, G1, G5, G2 y G4 revisados. 30/33 D y 30/129 reservas, 0 levantadas. Ver especificacion/ux/RI11_RES_B_G4_DICTAMEN.md. Siguen G6, G7 y 96 P. RI-11 y WF-UX-08 abiertos, cierre S1.8 diferido. Preservar 159 bloqueos, 5 integraciones, gate de 7, 33 D, 96 P, 80 obligaciones, SPEC, tracker, fuentes y tickets protegidos. Mantener RI-13, juego e implementación fuera de alcance.

## Histórico (no usar como estado vigente)

# HISTÓRICO — Apuntador anterior — RI-11, opción B / G3, G1, G5 y G2 revisados

RI11-RES-01 opción B aprobada. G3 (14), G1 (4), G5 (4), G2 (6): 28/33 D, 28/129 reservas revisadas individualmente, 0 levantadas. Consultar especificacion/ux/RI11_RES_B_G2_DICTAMEN.md y matrices/evidencia JSON. Evidencia oficial de Taxi Stand After Dark, asignación final pendiente. Siguiente G4/G6/G7 y 96 P; juego e implementación requieren autorización separada. RI-11 y WF-UX-08 abiertos, cierre S1.8 diferido. Preservar 159 bloqueos, 5 integraciones, gate de 7, 33 D, 96 P, 80 obligaciones, SPEC original y candidata, tracker, fuentes y tickets protegidos. No iniciar RI-13 ni implementación.

## Histórico (no usar como estado vigente)

# HISTÓRICO — Apuntador anterior — RI-11, opción B / G3, G1 y G5 revisados

RI11-RES-01 opción B aprobada. G3 (14), G1 (4), G5 (4): 22/33 D, 22/129 reservas revisadas individualmente, 0 levantadas. Consultar especificacion/ux/RI11_RES_B_G5_DICTAMEN.md y matrices/evidencia JSON. Siguiente G2/G4/G6/G7 y 96 P; juego e implementación requieren autorización separada. RI-11 y WF-UX-08 abiertos, cierre S1.8 diferido. Preservar 159 bloqueos, 5 integraciones, gate de 7, 33 D, 96 P, 80 obligaciones, SPEC original y candidata, tracker, fuentes y tickets protegidos. No iniciar RI-13 ni implementación.

## Histórico (no usar como estado vigente)

# HISTÓRICO — Apuntador anterior — RI-11, opción B / G3 y G1 revisados

RI11-RES-01 opción B aprobada. G3 (14) y G1 (4): 18/33 D y 18/129 reservas revisadas individualmente, 0 levantadas. Consultar especificacion/ux/RI11_RES_B_G1_DICTAMEN.md (incluye precisión de evidencia histórica G3) y matrices/evidencia JSON. Siguiente G5, luego G2/G4/G6/G7 y 96 P; juego e implementación requieren autorización separada. RI-11 y WF-UX-08 abiertos, cierre S1.8 diferido. Preservar 159 bloqueos, 5 integraciones, gate de 7, 33 D, 96 P, 80 obligaciones, SPEC original y candidata, tracker, fuentes y tickets protegidos. No iniciar RI-13 ni implementación.

## Histórico (no usar como estado vigente)

# HISTÓRICO — Apuntador anterior — RI-11, opción B / G3 revisado

RI11-RES-01 aprobado explícitamente (opción B); G3: 14/33 D y 14/129 reservas revisadas individualmente, 0 D levantadas. Consultar especificacion/ux/RI11_RES_B_G3_DICTAMEN.md y evidencia JSON. Siguiente G1/G5 y demás grupos, luego 96 P; autorización separada para juego/implementación. RI-11 y WF-UX-08 abiertos, cierre S1.8 diferido; preservar 159 bloqueos, 5 integraciones, gate de 7, 33 D, 96 P, 80 obligaciones, SPEC original y candidata, tracker, fuentes y tickets protegidos. No iniciar RI-13 ni implementación.

## Histórico (no usar como estado vigente)

# HISTÓRICO — Apuntador anterior — RI-11 abierto, revisión de reservas

RI-11 abierto por instrucción expresa del propietario; S1.8 auditoría documental ejecutada, cierre RI11-S18-CIERRE diferido, no aprobado ni rechazado definitivamente. Revisión exploratoria de reservas en especificacion/ux/RI11_REVISION_RESERVAS_R1.md. C01 RI11-RES-01 pendiente de decisión sobre alcance de revisión; no repetir P/DO ratificadas. SPEC v1.1 candidata, 159 bloqueos, 5 integraciones, gate de 7, 129 reservas R9 (96 P y 33 D), 80 obligaciones, R8/R7.1 intactos. No cerrar RI-11 ni WF-UX-08, no iniciar RI-13 o implementación.

## Histórico (no usar como estado vigente)

# HISTÓRICO — Apuntador anterior — RI-11/S1.8 (espera de resolución)

S1.8 auditoría documental ejecutada, dictamen favorable condicionado al PQA-01 de salida y a decisión expresa RI11-S18-CIERRE. S1.1–S1.7 completadas documentalmente. S1.8 tiene ejecución de auditoría completa, resolución del propietario pendiente; RI-11 y WF-UX-08 siguen abiertos. RI-13 e implementación no iniciados. Leer especificacion/ux/RI11_S1_8_DICTAMEN_FINAL.md; responder únicamente a la propuesta C01 pre-sellada continuidad/fuentes/RI11_S18_PROPUESTA_CIERRE.md. No repetir DO ni P ratificadas. No iniciar RI-13 ni editar SPEC, tracker, grafo o código. Mantener 33 D, R8/R9 y evidencias futuras.

## Historia (no usar como estado vigente)

# HISTÓRICO — Apuntador anterior — RI-11/S1.7

S1.1–S1.7 tratadas documentalmente; S1.7 integra físicamente 80 obligaciones (47+29+4), 129 disposiciones R9 (96 P, 33 D), ocho sustituciones y propietarios existentes en SPEC v1.1 candidata y tracker revisado. Ver especificacion/ux/RI11_S1_7_CONSOLIDACION.md. PQA-01 de salida condiciona el cierre documental de S1.7; C01 RI11-S17 acredita autorización de ejecución, no ratificación global. S1.8 siguiente únicamente con autorización; RI-11 y WF-UX-08 abiertos, RI-13 e implementación no iniciados. SPEC v1.0, fuentes, tickets AIN-01/02/03, 159 bloqueos, 5 integraciones, gate de 7 y 33 D intactos.

## Histórico (no usar como estado vigente)

# HISTÓRICO — Apuntador anterior — S1.6

S1.1–S1.6 tratadas documentalmente; S1.6: ocho reglas aplicadas, 120 verificaciones regla/documento; consultar especificacion/ux/RI11_S1_6_PROPAGACION_VIGENTE.md y especificacion/ux/RI11_S1_6_VERIFICACION_INDIVIDUAL.json. C01 RI11-S16 registra autorización de ejecución, no ratificación de resultados. Cierre condicionado a PQA-01 de salida. Siguiente S1.7 únicamente previa autorización; S1.8 después. RI-11 abierto, RI-13 e implementación no iniciados; SPEC/tracker/grafo/código conservados; 33 D intactas.

## Histórico (no usar como estado vigente)

# HISTÓRICO — Apuntador anterior — RI-11/S1.5

Leer especificacion/ux/RI11_S1_ESTADO.md y RI11_S1_5_DISPOSICION_CONSOLIDADA.md. PQA-01 entrada obligatoria. S1.5 disposición documental 129/129; evidencia funcional pendiente. Próximo S1.6 previa autorización. RI-11 sigue abierto; RI-13 e implementación no iniciados.

## HISTÓRICO — Apuntadores históricos (no utilizar como estado vigente)

# HISTÓRICO — WF-UX-08 — inicio vigente R4.5-E (contraste 95/95; parcial WF-UX-08)

- Antes de trabajar, leer `AGENTS.md`, `PROTOCOLO_CONTINUIDAD.md` y `CONTROL_CALIDAD.md`. Ejecutar desde raíz `python herramientas_documentales/validar_checkpoint.py entrada`. Conservar el ZIP base y su SHA-256 externo para la salida. Sin PASS, detener la fase.
- PQA-01 obligatorio: mantener el registro de cambios, ejecutar regresión y revisar los dos ejes antes de sellar. Ver `especificacion/ux/R4_4c_PUERTA_CALIDAD.md` para el establecimiento y verificación inicial.
- Índice canónico: `especificacion/ux/R4_4_INDICE_COMPLETO.md` (293 IDs); `R4_INDICE_R3.md` es histórico incompleto, 262 filas. JSON cotejado: 301 filas (8 capacidades sin ID).
- Grafo ratificado: `.scratch/ain-vanilla-edition/revision_ux/DEPENDENCIAS.json`. El grafo superior `.scratch/ain-vanilla-edition/DEPENDENCIAS.json` es histórico y `especificacion/ux/PROPUESTA_GRAFO_DEFINITIVO.json` no ratificado.
- R7/R7.1 ratificadas: S06→26A condicionado a C1–C5 no ejecutados; S06→32 completo; S03/19A→26A intactos.
- AIN-01/02 cerrados; AIN-03 protegido, Windows v1.100 pendiente 30/30 y control manual. No implementar ni modificar tickets protegidos.
- WF-UX-08 abierto; SPEC candidata. RI-06/07/11/13 pendientes en sus dimensiones residuales; cobertura documental no equivale a equivalencia normativa ni aceptación de producto.
- Ver `especificacion/ux/R4_4b_AUDITORIA.md` para resultados y disposición de la segunda pasada. R4.5-A/B: 20 de 95 precisiones contrastadas (R3-A completo); consultar `especificacion/ux/R4_5A_CONTRASTE_LITERAL.md` y `especificacion/ux/R4_5B_CONTRASTE_LITERAL.md`. R4.5-C: 32/32 del núcleo vial contrastadas; consultar `especificacion/ux/R4_5C_CONTRASTE_LITERAL.md`. R4.5-D: 22/22 contrastadas; consultar `especificacion/ux/R4_5D_CONTRASTE_LITERAL.md`. R4.5-E: 21/21 de R3-D contrastadas; consultar `especificacion/ux/R4_5E_CONTRASTE_LITERAL.md` y `especificacion/ux/REGISTRO_REVISION_R4_5E.json`. Acumulado 95/95 precisiones únicas, sin discrepancias normativas materiales nuevas identificadas. US-015 solo aclaración externa; R6 prevalece para RC-095; los casos candidatos no adquieren vigencia autónoma. La cobertura no cierra por sí sola R4.5 ni WF-UX-08. RI-06 residual y RI-07/11/13 abiertos. Próximo punto a evaluar, previa autorización: RI-06 residual y disposición de cierre documental integral (no ejecutar todavía). No habilitar fase posterior ni implementación.
- Histórico: `INICIO_R4_4a_HISTORICO.md`, `INICIO_WF_UX_08_HISTORIAL.md`, `HANDOFF_AIN_WF_UX_08.md`. No repetir R3 ni R7/R7.1.

## HISTÓRICO — Continuidad RI-06 (dictamen candidato)
Consultar `especificacion/ux/RI06_DICTAMEN_INDIVIDUAL.md`: 159/159 aristas cotejadas por identidad con R4.4 y grafo, cinco integraciones y siete unidades del gate R5 separadas. 137 contratos mínimos candidatos, 7 precedencias protegidas, 6 bloqueos gráficos R3, 2 bloqueos preservados R7, 6 dependencias directas de aceptación y 1 condición R7.1. RI-06 abierto: falta ratificación y evidencia de suficiencia para cambios de bloqueo. No modificar grafo ni implementar; no repetir inventario. Próximo paso: decidir disposición de los candidatos y delimitar evidencia de suficiencia, sin reabrir R1–R7.1.

## HISTÓRICO — Continuidad RI-06 — suficiencia
Consultar `especificacion/ux/RI06_SUFICIENCIA.md`: 137 candidatas agrupadas por proveedor; evidencia delimitada, suficiencia no acreditada. Propuesta conservadora de mantener condiciones; requiere decisión del propietario para disposición residual. No iniciar implementación ni RI posteriores.

## HISTÓRICO — R8 ratificada — estado vigente
RI-06 cerrado con reserva según RATIFICACION_R8.md, condicionado a PASS de salida. RI-07 iniciado: RI07_TRAZABILIDAD_LITERAL.md contiene primera pasada de 121 IDs; revisar diferencias y equivalencia semántica RC/tickets. RI-11/13 abiertos, WF-UX-08 abierto, SPEC candidata. No iniciar implementación ni alterar grafo o tickets protegidos.

## HISTÓRICO — RI-07 — contraste RC104
Consultar `especificacion/ux/RI07_CONTRASTE_RC104.md`: 104 RC vinculados a propietarios y dictámenes R3 (40 E, 45 P, 19 D), 45 precisiones RC R4.5 enlazadas. No se declara equivalencia de las brechas P ni de los casos D. Próximo paso: disposición de brechas y contraste CV/CP/RI y capacidades sin ID. RI-07 abierto; no iniciar implementación ni RI-11/13.

## HISTÓRICO — RI-07 — contraste residual 76 y disposición RC64
Consultar `especificacion/ux/RI07_CONTRASTE_RESIDUAL76.md` y `especificacion/ux/RI07_DISPOSICION_RC64.md`. Cobertura acumulada 301/301; CV/CP 32 coincidencias literales, P101 36 referencias, ocho capacidades sin ID. Dictámenes residuales 58 E/8 P/10 D; RC 45 P y 19 D preservados. RI-07 abierto: falta contraste integral de precedencia y disposición final de brechas; no iniciar RI-11/13 ni implementación.

## HISTÓRICO — RI-07 — disposición integral candidata
Consultar `especificacion/ux/RI07_DISPOSICION_INTEGRAL.md`. 95 P con ID cotejados por pertenencia exacta con R4.5; S01 P sin ID separado; 129 reservas registradas. RI-07 abierto hasta ratificación R9. RI-11/13 e implementación no iniciados.

## HISTÓRICO — R9 ratificada — RI-11 iniciado (vigente)
RI-07 cerrado con reserva tras PQA-01 salida PASS; ver especificacion/ux/RATIFICACION_R9.md. R8 y R9 complementan SPEC candidata por referencia, sin editarla. RI-11 primera pasada: RI11_CONSOLIDACION_PARCIAL.md; 195 IDs inventariados, contraste focal realizado; falta contraste individual de disposiciones y resolución de discrepancias. RI-13 abierto, no iniciado. WF-UX-08 abierto. No implementar ni modificar tickets/grafo.

## HISTÓRICO — RI-11 — contraste P195 (vigente)
Consultar `especificacion/ux/RI11_CONTRASTE_P195.md`: 195 registros cotejados; 22 bloques literales, 171 líneas idénticas y dos correcciones vigentes coincidentes. Pendiente cobertura operativa y ocho sustituciones en sus ámbitos completos. RI-11 abierto; RI-13 no iniciado; no implementar ni modificar SPEC, grafo o tickets.

## HISTÓRICO — RI-11 — adenda consolidada (vigente)
Consultar `especificacion/ux/RI11_ADENDA_CONSOLIDADA.md`: reúne fuentes P01–P195, R1–R9 y ocho sustituciones sin alterar SPEC. Pendientes: 135 detalles operativos y propagación exhaustiva de ocho sustituciones; RI-11 abierto, RI-13 no iniciado. No implementar.

## HISTÓRICO — RI-11 — checkpoint parcial consolidado (apuntador vigente)
Consultar `especificacion/ux/RI11_ESTADO_CONSOLIDADO.md` y los tres informes allí descritos: RI11_MATRIZ_DO_P.md, RI11_RECONSTRUCCION_SEMANTICA.md y RI11_DICTAMEN_SUFICIENCIA.md. Este estado prevalece sobre los apuntadores históricos anteriores. RI-11 abierto; RI-13 e implementación no iniciados.

## HISTÓRICO — RI-11 — dictamen condicionado (único apuntador vigente)
Leer `especificacion/ux/RI11_ESTADO_CONSOLIDADO.md` y seguir su reanudación. PQA-01 entrada/salida obligatoria. RI-11 abierto: falta evidencia DO literal; 80 disposiciones registradas, no cerradas. No repetir fases o preguntas aprobadas; no editar SPEC, tracker, grafo ni código. RI-13 e implementación no iniciados.

## HISTÓRICO — RI-11 — recuperación DO y registro C01 (vigente)
Consultar especificacion/ux/RI11_ESTADO_CONSOLIDADO.md. Texto DO recuperado de transcripción aportada, 115/115, 10 respuestas, no autenticada; RI-11 pendiente de autorización de cierre con reservas. Antes de nuevos bloques aplicar continuidad/README.md. PQA-01 ampliado C01 obligatorio; RI-13 e implementación no iniciados.

## HISTÓRICO — RI-11/S1 — apuntador vigente
Leer especificacion/ux/RI11_S1_ESTADO.md. Cierre suspendido; continuar conciliación semántica, no repetir inventario.

## HISTÓRICO — RI-11/S1.1 y S1.2 - apuntador vigente unico
Leer especificacion/ux/RI11_S1_ESTADO.md. S1.1 y S1.2 completadas documentalmente; RI-11 abierto; continuar S1.3 previa autorizacion. Los apuntadores anteriores son historicos. No iniciar RI-13 ni implementacion.

## HISTÓRICO — RI-11/S1.3 — apuntador vigente único
Leer especificacion/ux/RI11_S1_ESTADO.md; S1.1–S1.3 completadas documentalmente; siguiente S1.4 previa autorización. No iniciar RI-13 ni implementación.

## HISTÓRICO — RI-11/S1.4 — apuntador vigente único
Leer especificacion/ux/RI11_S1_ESTADO.md. Siguiente S1.5 previa autorización. No iniciar RI-13 ni implementación.

## HISTÓRICO — S1.5 — avance parcial vigente
Registro individual de 129 reservas en RI11_S1_5_DISPOSICION_PARCIAL.md. 30 remisiones, 53 residuos, 29 técnicas, 17 independientes; falta cotejo de suficiencia y disposición definitiva. R9 intacta. No iniciar S1.6, RI-13 ni implementación.

## HISTÓRICO — RI-11 — revisión B P2 (histórico)
33 D, 30 P1 y 53 P2 cotejadas; 13 P3 pendientes. P2 acredita incorporación literal de residuos S1.5, no aceptación funcional. Mantener 129 reservas y RI-11 abierto; no iniciar RI-13 ni implementación. Consultar RI11_RES_B_P2_DICTAMEN.md.

## HISTÓRICO — RI-11 — revisión B P3 (vigente)
33 D, 30 P1, 53 P2 y 13 P3 cotejadas (129/129). P3: 12 incorporaciones literales y US-015 aclaración externa protegida. Mantener 129 reservas hasta disposición formal; siguiente consolidar dictámenes. RI-11 abierto; no iniciar RI-13 ni implementación. Consultar RI11_RES_B_P3_DICTAMEN.md.

## HISTÓRICO — RI-11 — consolidación B (apuntador vigente)
129/129 disposiciones consolidadas; 90 P candidatas a levantamiento, 6 P transversales para ratificación específica y 33 D mantenidas. Consultar especificacion/ux/RI11_RES_B_CONSOLIDACION.md y matriz JSON. Ninguna reserva levantada formalmente. RI-11 abierto; no iniciar RI-13 ni implementación.

## HISTÓRICO — Apuntador anterior — RI11-G3-01
# HISTÓRICO — RI-11 — checkpoint G3 previo a ModTools (vigente)
RI11-G3-01 ratificada. 60 respuestas recopiladas; 14 D de G3 conservadas hasta disposición formal. 97/129 levantadas previamente, 32 D vigentes (14 G3 y 18 restantes). No aceptación funcional. No cambios SPEC, tracker, grafo ni tickets. RI-13 e implementación no iniciados.
Leer RI11_G3_REGISTRO_60.md y fuentes C01 RI11_G3*. Consultar RI11_RES_B_G3_DICTAMEN.md y matriz original para condiciones individuales. Próximo paso autorizado: preparar extracción ModTools de metadata, perfiles, propiedades, texturas, colores, UV Wire y asociaciones Main/LOD; no se ha creado script. Contrastar diferencias Main/LOD y defaults sin inferir origen de valores efectivos. ACI/XYS desconocidos no bloquean exportación. Conservar pruebas funcionales para tickets, sin declararlas realizadas. No repetir preguntas. PQA entrada/salida obligatoria.
Limitación C01: el grilling no se preselló por bloque; recuperación retrospectiva, no autenticada; registro de 60 separado del lote formal de ratificación. No afirmar cumplimiento retrospectivo del presellado.


## HISTÓRICO — Apuntador anterior — RI11-G3-02

RI11-G3-02 A–D ratificada y materializada. 96 P + 11 D levantadas para planificación (107/129, 82,95 %); 22 D vigentes: cuatro G3 (RC-078, RC-075, RC-068, RC-086) y 18 restantes. Las 129 obligaciones, sus propietarios, criterios y pruebas de aceptación se conservan. Ninguna aceptación funcional. RI-11 abierto; S1.8 no ratificada; RI-13 e implementación no iniciados.

Leer especificacion/ux/RI11_G3_02_RESOLUCION.md y especificacion/ux/RI11_G3_02_VIGENTE.json. Los apuntadores anteriores son históricos. Próximo trabajo, previa delimitación: resolver las cuatro reservas G3 mantenidas y las 18 restantes; no repetir ratificaciones ni extracción R5. PQA-01 entrada/salida obligatorio. No iniciar RI-13 ni implementación.


## HISTÓRICO — Apuntador anterior — RI11-G5-01

RI11-G5-01 A-R2, B-R2, C-R2 y D-R2 ratificadas y materializadas. 96 P + 31 D = 127/129 levantadas para planificación (98,45 %). G6: CV-11 y CV-12 pendientes. 129 obligaciones vigentes, 0 aceptaciones funcionales. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; G6, RI-13 e implementación no iniciados. Registro histórico de ese checkpoint: especificacion/ux/RI11_G5_01_VIGENTE.json. Los apuntadores anteriores son históricos. C01 retrospectivo, sin presellado; no repetir preguntas. G6-11/12 interpretados como G5-11/12 según ratificación R2. No pruebas de juego.

## HISTÓRICO — Apuntador anterior — RI11-G6-01

129/129 reservas levantadas para planificación (96 P + 33 D). 129 obligaciones vigentes, ninguna aceptación funcional. Leer especificacion/ux/RI11_G6_01_VIGENTE.json y RI11_G6_01_RESOLUCION.md; prevalecen sobre apuntadores históricos. B05.2-R3 permite velocidad lateral por calzada. RI-11 y WF-UX-08 abiertos; siguiente auditoría integral previa a propuesta de cierre. No iniciar RI-13 ni implementación. C01 retrospectivo sin presellado.
