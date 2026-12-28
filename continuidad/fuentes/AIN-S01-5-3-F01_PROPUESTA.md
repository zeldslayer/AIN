# AIN-S01.5-CIERRE — checkpoint parcial bloqueado

Fecha 2026-12-28 Lima. Base exacta 8169033308d5aa56aa3d0b147d24e730bb29915e, árbol d5fc030150d12a32420d5253228b56969d7c1600, rama ain-s01/s01-5-3. Autorización literal de auditoría: “## **Siguiente etapa**\n\n**AIN-S01.5-CIERRE — Auditoría integral de aceptación de CA06 y CA09, conciliación de SC01–SC05 y T05-01–T05-10**”. No equivale a autorización de alterar las pruebas protegidas ni de iniciar S01.6.

## PQA-01 entrada y evidencia

CI [52373160266](https://github.com/zeldslayer/AIN/actions/runs/52373160266) sobre SHA exacto: Ubuntu PASS 337 (107 producto, 217 históricos, 13 sucesores; entrada/salida PASS, C01 80/372/0→81/373/0). Windows job 161994331417: FAIL, PQA entrada PASS; replay histórico y C01 80/372/0 PASS; producto 107 ejecutadas, 106 ok y un ERROR en teardown. No ejecutó PQA salida ni controles sucesores del candidato. No duplicar los conteos de pruebas. Repo privado; main 8384da7553d05330968fdac4b0363359edbb6fca intacto, Issue #4 abierto, PR #7 borrador. T04-09 manual S01.6 y F03 histórica preservados.

## H01 — bloqueo de recurso SQLite en prueba sintética

Fuente: [log Windows](https://github.com/zeldslayer/AIN/actions/runs/52373160266/job/161994331417). Extracto señal (sin ruta absoluta):
```
test_five_assets_historical_queries_preserve_real_publication_references ... ERROR
PermissionError: [WinError 32] The process cannot access the file because it is being used by another process: ...synthetic.sqlite3
Ran 107 tests in 10.298s
FAILED (errors=1)
```
La prueba `codigo/tests/test_s01_5_3.py` (blob ebdf1a851d8174fbe86f5f472164faddddfa7551) abre `with sqlite3.connect(self.path) as db:` al sembrar referencias de publicación. El contexto de Connection confirma/revierte, no cierra. Catalog usa su propio __exit__ que cierra la conexión. Hipótesis principal: conexión de siembra abierta; alternativas (bloqueo ajeno o Catalog no cerrado) no confirmadas; el probe aísla la primera causa. La señal Windows exacta es la del runner, no se reproduce WinError 32 en Linux. Probe temporal Linux: después de salir de context manager transaccional, `db.execute('SELECT 1')` funciona (RED, conexión abierta). Usando closing más contexto transaccional anidado, ejecutar SQL tras salir levanta ProgrammingError "Cannot operate on a closed database." (GREEN del probe, no de la prueba corregida); las filas confirmadas son [(1,), (2,)]. Suite focalizada original Linux siete pruebas PASS, sin modificar archivos de producto o pruebas. No se ha ejecutado corrección Windows.

## Conciliación preliminar (no aceptación formal)

Autoridad: [plan](AIN-S01_5_PLAN.md), [ratificación](AIN-S01_5_RATIFICACION.md), [S01.5.3](AIN-S01_5_3.md). Cobertura automática informada y cotejada con identidades de prueba; la revisión integral de aceptación queda bloqueada por PQA-01.
| T05 | CA | SC | Evidencia / disposición |
|---|---|---|---|
| 01 | 06 | 01/02 | Cinco contratos, cuatro divisiones y neutral/invalid; PASS pruebas correspondientes Windows y Ubuntu |
| 02 | 06 | 02 | Road/Quay, HW/PW/W/C; PASS |
| 03 | 06 | 02 | Flood Walls/Canals/Fences, aislamiento; PASS |
| 04 | 06/09 | 01/02 | Ground real en contexto Roads, no reclasificación; PASS caso focalizado, revalidación integrada pendiente H01 |
| 05 | 09 | 01/03/05 | Cinco AS, históricos y publicación real; ERROR teardown Windows, pendiente H01 |
| 06 | 09 | 03 | Estados declarados y ausencia histórica; PASS |
| 07 | 09 | 03 | Observaciones None/vacío/ausencia/conflictos, gate no certificante; PASS |
| 08 | 06/09 | 04 | Variantes/N/S/W explícitos y revisión real exacta; PASS |
| 09 | 09 | 05 | Producción manual futura y destinos; PASS |
| 10 | 06/09 | 01–05 | Alternancia, preservación y publicación; ERROR teardown Windows, pendiente H01 |

No afirmar que fallaron aserciones funcionales: el error observado es de liberación de recursos. CA06 y CA09 no ratificadas formalmente; S01.5-CIERRE bloqueado. Este archivo constituye registro parcial de auditoría, no nuevo perfil PASS ni cierre C01; el C01 histórico permanece intacto.

## Propuesta puntual AIN-S01.5.3-F01 (no autorizada todavía)

- F01.1 Fijar base exacta y conservar log rojo Windows; verificar reproducción y causalidad.
- F01.2 TDD en fixture existente, añadir prueba de cierre efectivo de conexión y conservación de transacción en la frontera real de SQLite.
- F01.3 Corrección mínima en test: contextlib.closing y contexto transaccional explícito, o equivalente try/finally; ni DDL ni cambio funcional.
- F01.4 Preservar las 107 identidades, todas las aserciones, fixtures de publicación no vacíos y el blob histórico. No skip ni ignore_cleanup_errors ni gc.collect como sustituto de close.
- F01.5 Revisar estándares/especificación, C01 y nuevo perfil PQA-01 que preserve evidencia roja histórica (no exigir que el candidato fallido pase Windows en replay; controlar su delta exacto y reproducir último ancestro verde). 
- F01.6 Regresión integral y CI Windows/Ubuntu del SHA sucesor; demostrar cierre/commit y PQA entrada/salida, sin reservas nuevas de prueba.
- F01.7 Registrar resultados, checkpoint y reanudar formalmente S01.5-CIERRE sólo tras PASS; no S01.6, AIN-04, modificar PR #7, fusionar main ni cerrar Issue #4.

Estado: F01 pendiente de aprobación específica del propietario. Este registro no modifica la rama candidata, código, pruebas, historia ni los perfiles existentes.
