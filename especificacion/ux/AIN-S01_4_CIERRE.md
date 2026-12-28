# AIN-S01.4-CIERRE — suficiencia documental con reserva

Base 7997459115033d7547cbd9fdb81fd22e22292bd4; CI 52349559441 Ubuntu y Windows success. Autoridad: AIN-S01-RATIFICACION_PROPUESTA.md (CA02/05/07), respuesta literal CA01–10, AIN-S01_CONTRATO_PLAN.md, AIN-S01_4_PLAN.md, AIN-S01_4_RATIFICACION.md. DP01 Sí, DP02 A, DP03 A, DP04 Sí; no modificación ni ratificación nueva del diseño.

## Conciliación individual
| Caso | CA | Dictamen | Evidencia / límite |
|---|---|---|---|
| T04-01 | CA07 | PASS | Cuatro divisiones diferenciadas de cinco contratos y neutral en MainWindow; no cinco catálogos. |
| T04-02 | CA07, CA05 | PASS | Roads/Quays: W/HW/PW/C contextual y editor auxiliar no disponible; sin geometría ficticia. |
| T04-03 | CA05 | PASS | Flood Walls/Canals HW semiancho, PW literal; Fences W/HW/PW/C desconocidos, neutral no es familia. |
| T04-04 | CA02 | PASS | AS Road, lookup, división, nombre, código, evidencia, Ground y W se conservan al navegar; guardar explícito al AS real. |
| T04-05 | CA02, CA05 | PASS | Cuatro auxiliares, Props/Decals sin Ground/W vial en ningún contexto; confirmación auxiliar sin PW/C ni reclasificación. |
| T04-06 | CA02 | PASS | Siete fixtures sintéticos, AS distintos, historial y payload incluida ausencia/AI/shader/observación conservados; no-op sin revisión. |
| T04-07 | CA05 | PASS | Creación Ground previa; edición/aplicación/reapertura, W derivado bloqueado, diagnóstico y borrador conservados, guardar desde Canals. |
| T04-08 | CA07 | PASS | Nuevo, apertura y división explícita; contexto inicial familia conocida o neutral/Roads según DP01; confirmar Decal desde Roads sin familia asignada. |
| T04-09 | CA07 | RESERVADO S01.6 | Windows manual 1100×650 y redimensionado: controles sin recorte, textos legibles, selector identificable y navegación sin pérdida. |

Matriz de prueba exacta y extractos CI: .github/ain-s01-4-cierre/MATRIZ_T04.json y EVIDENCIA_CI_ENTRADA.json.

## Dictamen por CA
- CA07: suficiente para cierre documental de UI mínima (T04-01/02/08); aceptación visual pendiente T04-09. Entrada única, no cinco catálogos; navegación avanzada/selección cruzada S05, no realizada.
- CA02: suficiente para S01.4 (T04-04/05/06 y correlación T04-08); API real, AS distintos, historial y confirmación explícita, no mutación transversal. Complementa S01.2, no reabre CA03/04. Los fixtures no son donantes ni prueba nativa.
- CA05: suficiente para aplicabilidad/dispatch (T04-02/03/05/07), complementa S01.1. No fórmula W=2HW=C+2PW auxiliar; no exigir PW/C; no editor auxiliar. D01 Fences permanece desconocido.

## Reserva T04-09
No ejecutada en Windows manual. Comprobación exploratoria local Linux Qt offscreen con create_application/Noto Sans: 1100×650 solicitado, 1100×711 real, mínimo 464×711; alto mínimo 711 en cinco familias, 660 neutral. Riesgo concreto de cabida; no declarar PASS ni corregir fuera de alcance. S01.6: ejecutar Windows real a 1100×650 y redimensionar, registrar tamaño solicitado y efectivo del área cliente, DPI/escala y capturas de los cinco contextos y neutral; verificar textos, controles, selector, accesibilidad y preservación del borrador; fallo si no se alcanza 1100×650 efectivos (1100×711 no sustituye la prueba), recorte, control inaccesible o pérdida de estado. Si falla, diagnóstico/TDD y autorización aplicable. No certificación CS1.

## Suficiencia y frontera
8/8 automatizables PASS, 9/9 conciliados, 1 pendiente manual; no equivale 9/9 PASS ni aceptación global. Cierre S01.4 documental con reserva tras PQA sucesor sobre SHA exacto. S01 continúa abierto. S01.5 y S01.6 requieren autorización; AIN-04, integración, PR nuevo y cierre Issue #4 no autorizados.
