# WF-INFRA-01-F04 — Corrección del límite Windows

Base `e79486274741dea851deaaeedf3c5f05bb4daf1a` árbol `dbe56cca56ca120c450a65b84997dfdfbc55ccc2`. V4.5-RAT-CIERRE documental validado, Ubuntu PASS, Windows cancelado dos veces. [Run 52956160931](https://github.com/zeldslayer/AIN/actions/runs/52956160931) · [Incidencia 1](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8255534575) · [Incidencia 2](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8256971055).

## Mandato y alcance (ratificación explícita)
| ID | Actuación |
|---|---|
| F04.1 | Diagnóstico y documentación del agotamiento temporal. |
| F04.2 | Ajuste focalizado del timeout. |
| F04.3 | Verificación de preservación de los 656 controles. |
| F04.4 | Code Review de la modificación de infraestructura. |
| F04.5 | Ejecución bilateral de PQA-01. |
| F04.6 | Conciliación C01 y verificación del respaldo GitHub. |
| F04.7 | Cierre de F04 y reanudación de V4.5-RAT-CIERRE. |

[Propuesta literal](../../continuidad/fuentes/WF-INFRA-01-F04-EXEC_PROPUESTA.md) · [Mandato literal](../../continuidad/fuentes/WF-INFRA-01-F04-EXEC_RESPUESTA.md) · [Plan C01](../../continuidad/planes/WF-INFRA-01-F04-EXEC.json) · [Cierre C01](../../continuidad/cierres/WF-INFRA-01-F04-EXEC.json). Registro retrospectivo sin afirmar presellado; las siete actuaciones están autorizadas, no todas ejecutadas ni cerradas hasta PQA sucesor.

## F04.1 — Diagnóstico

Windows primer job 163957557849: 11:26:28–11:51:28 UTC; segundo 164019068112: 13:39:36–14:04:36 UTC (25 minutos exactos en ambos). Ambos se cancelan en PQA, KeyboardInterrupt y The operation was canceled. Ubuntu 163957557455 completa 656 y C01 178/581/0. El límite de pqa era 25 min para ambos OS. Hipótesis ordenadas: límite del job (predice cancelación a los 25 min, coincidente dos veces); aumento de duración del replay (compatible, no se perfila código aquí); bloqueo/fallo funcional (no acreditado). No se atribuye a una función concreta ni se certifica rendimiento de producto. La prueba roja verifica la frontera de configuración, no reproduce el runner ni el tiempo de ejecución; el reintento bilateral certificará el comportamiento efectivo.

## F04.2–F04.4 — Corrección y regresión

Timeout Windows 45, Ubuntu 25, expresión matrix.os; nueva ruta push cerrada al repo y rama autorizados. El control `test_policy.py` exige política exacta y la igualdad exacta con la derivada del workflow base que incorpora exclusivamente la ruta y el timeout autorizados (incluye posición de ambas guardas). Se ejecuta en ambos OS tras replay del padre. Preservar los 656 controles (239 producto) y sumar un control de infraestructura: **657 previstos por plataforma**. Las rutas, versiones, dependencias, permisos, triggers históricos y archivos de producto/pruebas quedan intactos. main y PR #9 no se modifican. Registro de revisión en perfil; evidencia RED/GREEN local en `TDD.txt`.

## F04.5–F04.7 — Condición de cierre

PQA sucesor: entrada C01 178/581/0 y salida prevista 179/588/0; DO 115/115. Ejecutar el gate V4.5-RAT-CIERRE sobre el padre exacto por checkout histórico aislado (sin límite interno del job anterior) y el control F04, en Windows y Ubuntu. Verificar ambos logs, tiempos y SHA remoto antes de acreditar cierre F04 y formalizar V4.5-RAT-CIERRE. Si Windows agota 45 min, conservar bloqueo y diagnosticar; no debilitar suite ni afirmar causa funcional. No se abre reserva de rendimiento como resuelta. B01–B05 preservadas. No iniciar V4.5-IMPL, cotejo real, DDL, migración, T12, S02.3, AIN-S04, AIN-04 ni fusionar PR #9.
