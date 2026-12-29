# WF-INFRA-01-F03 — normalización del entorno candidata
2026-12-29 Lima. Base 5c5e427c07b7d41b655c1d190aeb734004128e07, árbol 89c5911576bedcb472f8082881da936931bfe473. [CI F02 bilateral](https://github.com/zeldslayer/AIN/actions/runs/52577820006): 548 controles, 135 pruebas funcionales, C01 111/467/0; ambos logs completos sin aviso Node 20 objetivo. PR #9 abierto borrador; main 0f024e3dd8a489d589397276338ea9222d0119c5.

| ID | Actividad autorizada |
|---|---|
| F03.1 | PQA-01 de entrada y verificación de dependencias. |
| F03.2 | Actualización controlada a Python 3.15.3. |
| F03.3 | Normalización de pip 26.3.1. |
| F03.4 | Registro de versiones efectivas de Python, Qt, SQLite y dependencias. |
| F03.5 | TDD y regresión integral. |
| F03.6 | Code Review, C01 y preservación de los 548 controles. |
| F03.7 | PQA-01 bilateral y cierre de infraestructura. |

F03.1: Python 3.15.3 estable, disponible x64 en Windows y Ubuntu 26.04 según [manifest oficial](https://github.com/actions/python-versions/blob/main/versions-manifest.json); [Python 3.15.3](https://www.python.org/downloads/release/python-3153/), [pip 26.3.1](https://pypi.org/project/pip/26.3.1/), [PySide6 Essentials 6.12.1](https://pypi.org/project/PySide6-Essentials/6.12.1/), [Shiboken6 6.12.1](https://pypi.org/project/shiboken6/6.12.1/). Compatibilidad publicada no sustituye CI real. F02 ejecutó Python 3.12.16 Linux y 3.12.10 Windows por selector flotante.
F03.2–4: pin exacto en workflow activo; pip exacto antes de Qt; informe efectivo y rechazo de discordancias de Python, pip, Qt, bindings, x64, offscreen; SQLite se registra pero no se fuerza (distribuida con Python). No se cambia runtime Node 24, versiones Qt/Noto Sans, imágenes, permisos, pines de acciones, nombres de jobs, ni los 21 workflows históricos. Ruta push F03 específica. No se cambia la configuración de main.
F03.5–7: TDD local de cuatro controles (Python 3.12 local, no certifica versión nueva), repetir íntegramente F02 usando checkout independiente exacto y Python 3.15.3 en cada runner; C01 112/474/0 previsto. Salida 552 controles (548 + 4); exigir ambos jobs success, informe efectivo y ausencia del aviso Node 20 en logs finales antes del cierre. No se inicia V2.1, S02.3, AIN-S04, AIN-04, migración real ni fusión PR #9. B01–B05 protegidas.
[Autorización literal](../../continuidad/fuentes/WF-INFRA-01-F03-EXEC_RESPUESTA.md); [C01](../../continuidad/cierres/WF-INFRA-01-F03-EXEC.json); [TDD](../../.github/wf-infra-01-f03/TDD.txt).

Reserva C01-PROSPECTIVO: las siete filas se presentaron en conversación, sin índice presellado en Git; solicitud de excepción específica al propietario pendiente. El índice y la autorización literales se materializan sin atribuirles fecha de presellado. El PASS automatizado de integridad no resuelve esta reserva; no cerrar hasta ratificación expresa y PASS bilateral. Comprobación de main limitada a SHA y preservación de permisos/jobs; no se actuó sobre reglas de protección, cuya configuración no expone el conector.
