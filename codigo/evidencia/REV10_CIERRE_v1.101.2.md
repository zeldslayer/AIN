# REV-10-CIERRE — A03.4.1-A / AIN v1.101.2
Fecha: 2026-12-23. Autoridad: continuidad/fuentes/AIN03_REV10_CIERRE_AUTORIZACION.md. Cierre aprobado C01–C07, sobre base SHA-256 35bf2b9cb31fcef6ea796286d1a14ff1db4f6c5259914969de11a06746878419. Propietario ratifica v1.101.2 estable de REV-10. No es cierre de AIN-03 ni autorización de nuevos trabajos.

## Disposiciones materializadas
| ID | Resolución | Evidencia |
|---|---|---|
| C01 | v1.101.2 estable para REV-10 | 6/6 manual específica; Windows 35/35 dos veces; Linux 35/35 |
| C02 | F01, F01-R2, F02 cerrados | RED/GREEN previos conservados; pruebas dirigidas y regresión Windows ok |
| C03 | F03 reserva técnica no bloqueante | Evaluación inferior; advertencias no silenciadas |
| C04 | 17/17 aprobaciones manuales históricas; 2 corridas Windows | Fuentes identificadas abajo |
| C05 | C01 y continuidad consolidados; PQA entrada PASS; salida exigida antes de publicar | Log entrada anexo; salida externa |
| C06 | Código funcional y suite sin cambios; checkpoint documental definitivo condicionado a PQA salida PASS | Diff exacto, manifiesto y SHA-256 externo |
| C07 | AIN-03 abierto; REV-11, REV-12, AIN-04 no iniciados | Apuntador vigente; tickets sin modificación |

## Evidencias y límite de alcance
- v1.101: continuidad/fuentes/AIN03_V1101_MANUAL_F01.md — 8 PASS históricos con observación de superposición original, sin borrarla.
- v1.101.1: continuidad/fuentes/AIN03_V11011_MANUAL.md — 3 PASS; anterior Windows falló 11 aserciones, fuente original preservada.
- v1.101.2: continuidad/fuentes/AIN03_V11012_MANUAL.md — 6 PASS, literal del propietario.
- Total acumulado **17 aprobaciones manuales** (8 + 3 + 6), no 17 ensayos nuevos de v1.101.2.
- continuidad/fuentes/AIN03_V11012_WINDOWS_TRANSCRIPCION.md — dos corridas del propietario, 35/35 cada una (1.569 s y 1.101 s), sin fallos, errores u omisiones reportados. Población explícita de 35 métodos cotejada con AST de la suite sellada; los dos métodos nuevos y los dos anteriormente afectados constan ok. No se ejecutó Windows desde este entorno ni se comprobó SHA del árbol instalado del propietario.
- No se adjuntó el archivo AIN03-v1101.2-Windows.txt original: se preserva evidencia transcrita de ambas corridas, sin recuento de avisos repetitivos ni acreditar archivo bruto íntegro. El archivo original puede añadirse posteriormente sin alterar esta resolución; no se reclama preservación integral de sus bytes. Fuente original: mensaje de la conversación.
- C01: 7 disposiciones explícitas, plan retrospectivo (no presellado), respuesta literal. No reemplaza autorizaciones históricas.

## Reserva F03 — REV-10-F03
Estado: diferida expresamente, no bloqueante para REV-10; no resuelta causalmente. Avisos: directorio de fuentes ausente; propagateSizeHints(), raise(), grabbing the keyboard; OpenThemeData() invalid handle; QFont::setPointSizeF negativo. Probable interacción backend offscreen/estilos Windows; origen concreto no demostrado. QFont negativo aparece dos veces por corrida en prueba popup. Las pruebas de estilos/fuentes pasan y el propietario validó manualmente legibilidad, scroll y ciclo de selección. No se modifica el código ni el entorno para silenciar avisos; no se declara que estén ausentes. Riesgo residual: comportamiento nativo bajo otros temas, DPI o versiones Qt; no probado universalmente.
Reabrir si aparece recorte, selección incorrecta, bloqueo, fallo automatizado, error de recursos, advertencia asociada a un defecto visible o cambio de plataforma/Qt que afecte criterios. Investigar con log íntegro, versión Python/PySide6, DPI/tema y reproducción mínima. No iniciar correcciones por ruido aislado.

## Control de alcance
No se alteran código, tests, SPEC, grafo, tickets, fuentes históricas ni perfiles originales. PQA entrada ejecutada en Linux Python 3.12.16/PySide6 Essentials 6.12.1: 45/45 documental, 35/35 producto; log anexo. PQA salida reejecuta las mismas pruebas sin relajar mínimos; se publica externo para evitar autorreferencia. Revisión de dos ejes en pasadas separadas propias, sin afirmar revisores independientes. Cierre estable de REV-10 únicamente.
