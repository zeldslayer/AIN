## AIN-S01.2-CIERRE-R2 — BLOQUEADO EN ENTRADA (2026-12-28 Lima)
Base auditada: a2166fc2989cbf53523bdfec9d8bdb7afd09f5a0; main b3a192d5d834db43a26db4cd9cd06b67527516f3; PR #6 abierto, draft, mergeable, no fusionado. Solicitud: «AIN-S01.2-CIERRE-R2 — Revalidación de aceptación posterior a F02 y preparación definitiva del PR #6 para fusión.»
- [Push F02 52318680351](https://github.com/zeldslayer/AIN/actions/runs/52318680351) PASS en Ubuntu/Windows: 71 producto y 62 controles por plataforma, PQA y C01 66/350/0, evidencia anterior preservada.
- [Pull request 52318689112](https://github.com/zeldslayer/AIN/actions/runs/52318689112) FAIL en ambos OS: jobs 161807530231 y 161807530539, 8/10 pruebas V2 fallan por «inventario V2 no exacto»; salida PQA y C01 de ese workflow omitidas por fallo. No declarar aprobación integral ni marcar ready.
- Causa observada: .github/workflows/ain-ci.yml escucha pull_request a main y solo diferencia preparación S01. El PR #6 cae en la ruta AIN-03 V2, ejecutando sus pruebas con ROOT=checkout y HEAD del candidato acumulativo S01 (53 rutas/7 commits respecto de main). V2 exige inventario exacto histórico; el perfil F02 correcto se ejecuta únicamente por push en .github/workflows/ain-s01-2.yml. No es evidencia de defecto nuevo de persistencia; sí bloqueo real de integración. CONTROL_CALIDAD.md §§1,4 y AGENTS.md obligan a detener avance.
- Repositorio privado, tag v1.103.4 58f386cacf07464d3ae6057db85c3256a1298756, main sin cambios, Issue #4 abierto. Ninguna modificación de código, pruebas, rama, DDL, perfil histórico. No se ha efectuado nueva aceptación funcional ni revisión integral posterior al bloqueo.

### Propuesta prospectiva AIN-S01.2-F03 (CI de PR) — requiere autorización
F03.1 Fijar HEAD F02 y main; conservar logs rojos de ambos OS y reproducir selección incorrecta del perfil.
F03.2 Añadir regresión de enrutamiento CI: PR interno a main desde ain-s01/s01-2 usa el sucesor correcto; histórico V2 se ejecuta en su SHA exacto; conservar las rutas ya aprobadas y rechazar rutas no autorizadas/incorrectas.
F03.3 Corregir exclusivamente orquestación CI y perfil sucesor versionado; conservar sin modificación gates históricos y 71 pruebas de producto, DP01, SQLite 2 sin DDL y F02. El gate histórico F02 seguirá verificando su SHA exacto; no ajustar inventarios históricos para aceptar archivos nuevos.
F03.4 Ejecutar PQA entrada/salida, C01 y regresión acumulativa en CI de pull_request y push cuando corresponda; exigir PASS de todos los checks aplicables al nuevo SHA, incluidas pruebas negativas.
F03.5 Revisar dos ejes independientes, registrar red/green, cambios exactos y revisar bases protegidas; preservar evidencias y reservas anteriores.
F03.6 Publicar solo en rama del PR #6, verificar estado y resultados finales; formalizar CI de PR sin omitir controles ni alterar protecciones de main.
F03.7 Retomar CIERRE-R2 solo tras PASS; no fusionar sin autorización explícita, no iniciar S01.3 ni AIN-04.
Registro prospectivo de propuesta en GitHub antes de solicitar ratificación; índice C01 JSON y sello PQA del nuevo lote pendientes de materialización autorizada, no se acredita presellado JSON.
