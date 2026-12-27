# SPEC-001 — tracker activo v1.83

Base inmutable: ARN_Traspaso_v1.74.zip · SPEC-001 v1.0 · 40/40 WF cerrados.

**Estado:** desglose y dependencias aprobados expresamente por el usuario el 2026-12-05; 32 tickets publicados en `.scratch/ain-vanilla-edition/issues/`, con `ready-for-agent` documental y ejecución retenida. No iniciar hasta autorización explícita independiente. El padre SPEC-001 y sus anexos permanecen intactos; sus referencias a /to-tickets pendiente son históricas y quedan superadas por esta continuidad.

**Estado operativo v1.83:** AIN-03 autorizado exclusivamente; cuatro fronteras TDD aprobadas. Primer ciclo de dominio geométrico RED/GREEN completado (test_exact_asymmetric_section). Regresión Linux: 9 aprobadas, 2 omitidas por ausencia de PySide6, 0 fallos. AIN-01/02 cerrados; AIN-03 en curso; 29 sin iniciar. Pendientes restantes ciclos de dominio, edición, catálogo SQLite, Qt, revisión y aceptación Windows. No iniciar AIN-04 ni posteriores. AT integrados pendientes. Este estado prevalece sobre notas históricas.

## Desglose y dependencias directas

| Ticket | Bloqueado por | Entrega observable | US primarias | AT primarios |
|---|---|---|---|---|
| [AIN-01](issues/01-primer-candidato.md) — Primer candidato local y reapertura | Ninguno | Abrir AIN en Windows sin servidor, crear un candidato mínimo de una división, asignar AS permanente, editar metadatos, confirmar revisión y reabrir la misma ficha desde SQLite. Sembrar las cuatro divisiones sin simular sus campos específicos. | 003, 084, 088, 089 | 14 |
| [AIN-02](issues/02-evidencia-medidas.md) — Evidencia y medidas exactas | AIN-01 | En una ficha candidata registrar una fuente, su dimensión original, conversión exacta y adaptación AIN; consultar origen y diagnóstico sin destruir el dato crudo. | 016, 091 | 01 |
| [AIN-03](issues/03-ground-editor.md) — Editar una sección Ground y sus cotas | AIN-02 | Crear una sección vial mínima, editar franjas numéricas en tabla e inspector, seleccionar en frontal/planta sincronizadas y confirmar/reabrir una revisión con cotas derivadas. | 014, 015, 021, 023, 072 | — |
| [AIN-04](issues/04-zonable.md) — Ground zonable, gravel y W8 | AIN-03 | Configurar calles zonables y ver cabida, parking/arcén en C y excepción gravel; conservar los diagnósticos al guardar. | 017, 018, 022, 026 | 02, 03 |
| [AIN-05](issues/05-no-zonable.md) — Secciones no zonables, rampas y uniformidad | AIN-03 | Crear una carretera no zonable, asimétrica o rampa; ver propuestas de ajuste sin modificar carriles automáticamente y detectar anchos vehiculares incompatibles. | 019, 020, 024, 025 | 05 |
| [AIN-06](issues/06-superficies-y.md) — Tipologías, superficies, bordillos y Y local | AIN-03 | Elegir tipología y material de una sección y observar desnivel y separadores reales en las vistas y ficha. | 027, 028, 029, 030 | — |
| [AIN-07](issues/07-biblioteca-auxiliar.md) — Biblioteca de piezas, barreras y red auxiliar | AIN-03 | Crear o referenciar una definición versionada de barrera, colocarla en lateral/centro o como protección peatonal y crear una red auxiliar independiente con sus propias medidas y ficha. | 060, 061, 062, 059 | — |
| [AIN-08](issues/08-lanes-props.md) — Lanes, overlays, props e inspector nativo | AIN-05, AIN-06, AIN-07 | Editar roles, lane y overlay de tram+car y lane de props bajo demanda en una sección; visualizar modos, flechas y capas y consultar propiedades nativas sin crear ancho extra. | 046, 047, 063, 068, 073, 074 | 08 |
| [AIN-09](issues/09-proyeccion.md) — Proyección Ground y PW local por nivel | AIN-08 | Editar C en Ground y comprobar proyección a niveles existentes, con PW local, diff y confirmación de adaptación, roles explícitos y huérfanos conservados. | 031, 032, 033, 064 | 04, 06 |
| [AIN-10](issues/10-adaptaciones.md) — Adaptación de paradas, vegetación y rodadura | AIN-09, AIN-04 | Editar una parada Ground y proyectar derivados con huellas preservadas, transformación dura y pérdida de función stop, manteniendo circulación compatible y superficies por nivel. | 034, 035, 036, 037, 038, 048 | 07 |
| [AIN-11](issues/11-slope-tunnel.md) — Slope automático y ficha Tunnel | AIN-09 | Registrar transición Slope/Tunnel con trinchera, perfil longitudinal referenciado, portales condicionados y datos estructurales separados de función de tránsito. | 039, 040, 044 | — |
| [AIN-12](issues/12-apoyos-monorrail.md) — Apoyos E/B y monorraíl integrado | AIN-09 | Seleccionar apoyo según contexto, representar monorraíl X0 y registrar Doubledecker como soporte opcional sin generar una segunda red. | 041, 042, 043 | 10 |
| [AIN-13](issues/13-extremos.md) — Compatibilidad de extremos y niveles | AIN-10, AIN-11, AIN-12 | Consultar una matriz de extremos por familia y nivel existente, comparar W/PW, continuidad, barreras y apoyos, y registrar evidencia o límite de conexión. | 045 | — |
| [AIN-14](issues/14-p101-car-bici.md) — Alcance P101: coche, bici y lateralidad | AIN-08 | Consultar y aplicar reglas de alcance de circulación ordinaria, ciclismo y lado de circulación en candidatos; conservar observación cruda y diagnóstico. | 049, 050, 051, 052, 057 | — |
| [AIN-15](issues/15-p101-transporte.md) — Alcance P101: transporte, DLC y control | AIN-10, AIN-14 | Configurar BRT, plataformas bus/tram, acceso peatonal, restricciones y edificios, con dependencias específicas y límites funcionales consultables. | 011, 053, 054, 055, 056, 058 | — |
| [AIN-16](issues/16-donantes-economia.md) — Donantes, parámetros AI y economía | AIN-08 | Seleccionar donante por nivel/magnitud y consultar datos crudos, evidencia y objetivo económico con estimación justificada o faltante. | 010, 069, 070, 071 | 13 |
| [AIN-17](issues/17-catalogo-identidad.md) — Identidad descriptiva, regiones y colecciones | AIN-15 | Localizar assets por filtros y membresías, editar códigos/alias y título/description Workshop sin cambiar identidad ni publicación histórica. | 001, 004, 005, 006 | 12 |
| [AIN-18](issues/18-familias.md) — Matriz de familias y curaduría N/S/W | AIN-13, AIN-17 | Crear candidatos en cuatro divisiones, evaluar las 36 filas WF-10 y clasificar familias y variantes útiles, con motivo de descarte/diferimiento. | 002, 009, 012, 013 | 09 |
| [AIN-19](issues/19-recursos-visuales.md) — Recursos nativos, marcas y props fijos | AIN-11 | Editar referencias visuales por pieza y nivel y distinguir árbol dinámico, prop fijo y decal, sin atribuir mecánica ni exigir producción de malla. | 065, 066 | — |
| [AIN-20](issues/20-equivalencia.md) — Comparación D/E/G/F/V y adopción geométrica | AIN-18, AIN-19, AIN-16 | Comparar dos candidatos y reutilizar GeometryRevision acreditada sin fusionar AS por ancho/código ni modificar otros assets al editar. | 007, 008 | 11 |
| [AIN-21](issues/21-fichas.md) — Ficha transversal y ficha manual por tipo | AIN-16, AIN-19, AIN-18 | Consultar dos fichas distintas por revisión y tipo, con geometría, parámetros manuales nativos y diagnósticos aplicables, sin exigir completar un diseño para consultar borrador. | 067 | — |
| [AIN-22](issues/22-vistas-tecnicas.md) — Vistas técnicas independientes y snapshot mínimo | AIN-08 | Exportar frontal y planta de una revisión como PNG/SVG técnico y snapshot mínimo permitido, sin depender del zoom de editor. | 083 | — |
| [AIN-23](issues/23-thumbnail-road.md) — Thumbnail vial nativo | AIN-18, AIN-19, AIN-22 | Generar y previsualizar un thumbnail axonométrico vial 109×100 con semántica común y transparencia; conservar función e identidad gráfica. | 075, 077 | — |
| [AIN-24](issues/24-tooltip-road.md) — Tooltip vial y casos densos | AIN-23 | Generar tooltip vial frontal y planta corta alineada 492×147, comprobar pareja a tamaño nativo y resolver o diagnosticar legibilidad de secciones densas. | 076, 078 | 18, 19 |
| [AIN-25](issues/25-imagenes-no-viales.md) — Imágenes de auxiliares, props y decals | AIN-23 | Generar pareja propia para auxiliar y prop/decal a partir de fuente fiable o manual; ofrecer preset externo opcional para encuadre de objeto largo. | 079, 080, 081 | 20 |
| [AIN-26](issues/26-revisiones-regeneracion.md) — Revisiones, obsolescencia y regeneración selectiva | AIN-20, AIN-21, AIN-24, AIN-25 | Editar metadata, geometría o plantilla, observar qué salidas y criterios quedan obsoletos, regenerar individual/lote y conservar histórico y overrides. | 082, 097 | 21 |
| [AIN-27](issues/27-json.md) — Intercambio y respaldo JSON versionado | AIN-26 | Exportar y reimportar JSON de revisión consistente con referencias, datos y faltantes; rechazar esquema incompatible sin destruir maestro. | 085 | 15 |
| [AIN-28](issues/28-xlsx-csv.md) — Exportación derivada XLSX y CSV | AIN-26 | Exportar desde revisión consistente tablas por entidad y vistas aplanadas identificadas, con origen y diagnósticos, usando openpyxl para XLSX. | 086 | — |
| [AIN-29](issues/29-excel-import.md) — Importación Excel controlada y atómica | AIN-28 | Editar una plantilla autorizada, previsualizar diff de altas/cambios/conflictos y confirmar lote válido; rechazar lote obsoleto o prohibido sin modificación parcial. | 087 | 16 |
| [AIN-30](issues/30-produccion.md) — Diagnóstico, compatibilidad y producción manual | AIN-26 | Guardar borradores, registrar compatibilidad y promover manualmente por seis estados con requisitos por tipo/revisión, comprobar publicación real previa y preservar historial. | 090, 092, 093, 094, 095 | 22, 23 |
| [AIN-31](issues/31-exportacion-lote.md) — Entrega de asset, selección o colección | AIN-27, AIN-29, AIN-30 | Exportar diseño, borrador diagnóstico o paquete publicable de una revisión, selección o colección, con manifiesto reproducible y formatos pertinentes. | 096 | 17 |
| [AIN-32](issues/32-flujo-windows.md) — Flujo completo Windows y cierre de aceptación | AIN-31 | Demostrar flujo local completo desde catálogo a edición, diagnóstico, ficha, exportación y reapertura; verificar todos los AT y criterios de tickets previos, sin certificar assets reales. | — | 24 |

## Orden lógico (no estimaciones de tiempo)

Cada ola contiene tickets con bloqueos en olas anteriores; puede adelantarse cualquiera cuyo conjunto de bloqueos esté satisfecho. No supone agentes simultáneos ni fechas.

- Ola 1: AIN-01.
- Ola 2: AIN-02.
- Ola 3: AIN-03.
- Ola 4: AIN-04, AIN-05, AIN-06, AIN-07.
- Ola 5: AIN-08.
- Ola 6: AIN-09, AIN-14, AIN-16, AIN-22.
- Ola 7: AIN-10, AIN-11, AIN-12.
- Ola 8: AIN-13, AIN-15, AIN-19.
- Ola 9: AIN-17.
- Ola 10: AIN-18.
- Ola 11: AIN-20, AIN-21, AIN-23.
- Ola 12: AIN-24, AIN-25.
- Ola 13: AIN-26.
- Ola 14: AIN-27, AIN-28, AIN-30.
- Ola 15: AIN-29.
- Ola 16: AIN-31.
- Ola 17: AIN-32.

Una cadena máxima por número de tickets (no duración): AIN-01 → AIN-02 → AIN-03 → AIN-05 → AIN-08 → AIN-09 → AIN-10 → AIN-15 → AIN-17 → AIN-18 → AIN-23 → AIN-24 → AIN-26 → AIN-28 → AIN-29 → AIN-31 → AIN-32.

Frontera inicial aprobada: AIN-01 exclusivamente. Ningún ticket está autorizado para ejecución. Las dependencias son técnicas, no orden de prioridad de catálogo.

## Decisiones de descomposición (aprobadas, no cambios de producto)

- Arranque con candidato persistente vertical; las reglas se incorporan con casos de uso y UI, no tickets horizontales de base de datos/render/UI. AIN-32 es cierre de integración/aceptación, no una fase nueva del Asset Editor.
- Se separan dos matrices de 36 filas (WF-10 familias y P101 comportamientos). P101 se implementa donde aporta comportamiento y se verifica completa en AIN-18.
- AT y US tienen un propietario documental único. AT integrados con contribuciones posteriores se completan en esos tickets y se revisan en AIN-32; no marcar como superados por una parte aislada. Las pruebas de cada ticket sí deben ser verificables con su alcance.
- Las interfaces físicas, versiones de dependencias, DDL, algoritmos gráficos y formato de empaquetado no están decididos. El orden y tamaño de tickets es estimación documental sin repo; cualquier ajuste posterior requiere registrar el cambio y conservar IDs/trazabilidad.
- Las fuentes puntuales son gates de datos reales y calibración, no bloquean la lógica comprobable con fixtures sintéticos. No se añade ticket de recolección general, ni catálogo final por lote.

## Aprobación y siguiente paso

Aprobados los 32 tickets y sus dependencias sin cambios. /to-tickets concluido. No confundir aprobación documental con autorización de implementación. Esperar orden expresa; entonces /implement-spec, frontera AIN-01 exclusivamente.

## Adenda v1.77 — implementación exclusivamente AIN-01
El 2026-12-05 el usuario autorizó únicamente AIN-01. Código en `codigo/`, rama local `integration/ain-01`; 1 iniciado, 0 cerrados, 31 sin iniciar y sin autorización. AIN-01: cuatro CA primarios verificados en núcleo sintético, 5 tests aprobados, 1 omitido (Qt ausente), 0 fallos finales; GUI PySide6 escrita, no ejecutada; cierre pendiente de demo Windows. AT-14 contribución local comprobada, integrada pendiente de AIN-27/29/32; ningún AT integral cerrado. DDL mínimo v2, migración v1 sintética con copia previa, payload interno JSON y decimales como texto, arranque Python local sin instalador EXE; detalles en `codigo/README.md` y `codigo/evidencia/REVISION.md`. Sin subagentes disponibles, revisión propia; no certificar GUI ni CS1. SPEC-001, 32 tickets (solo estado/evidencia de AIN-01 cambiado), 49 aristas, 40/40 WF cerrados y fuentes intactos. No avanzar AIN-02 ni otro ticket hasta autorización explícita y cierre de AIN-01.

## Adenda v1.78 — corrección de pruebas AIN-01 (2026-12-09)
Evidencia Windows v1.77 aportada por el usuario: 5/6 ok, incluida GUI Qt offscreen; migración ERROR en limpieza temporal WinError 32, dos conexiones abiertas. Python315 en traceback (versión exacta no confirmada). Se corrigen ambas fixtures SQLite de `codigo/tests/test_catalog.py` con cierre explícito conservando transacciones. Reproducción Linux de dos ResourceWarning antes; después 5 ok, 1 omitido (sin Qt), sin ResourceWarning. Código productivo, DDL y SPEC-001 intactos. Ver `codigo/evidencia/v1.78-windows.md` y logs antes/después. AIN-01 sigue en curso hasta suite 6/6 Windows y demo manual nativa; versiones Python/PySide6/Qt/SQLite/Windows pendientes de registrar. No avanzar AIN-02 ni otros tickets; 1 iniciado, 0 cerrados, 31 sin iniciar; 49 aristas y 40/40 WF cerrados intactos. AT-14 integrado pendiente AIN-27/29/32.

## Adenda v1.79 — cierre AIN-01 (2026-12-09)
El usuario aportó suite corregida Windows 6/6 OK (0.182 s, sin ResourceWarning), arranque gráfico nativo y confirmación explícita de las ocho comprobaciones manuales de creación, edición y reapertura. Entorno reportado: Windows 10 build 19045 AMD64, Python 3.15.3, SQLite 3.53.4, PySide6 6.12.1, Qt 6.12.1. Los avisos Qt de fuentes y propagateSizeHints permanecen, sin fallo observado. Evidencia y alcance en `codigo/evidencia/v1.79-aceptacion.md`. AIN-01 cerrado; 1 iniciado acumulado, 1 cerrado, 0 en curso, 31 sin iniciar. AIN-02 es la única frontera técnicamente disponible, pero no está autorizado ni iniciado; no ejecutar hasta nueva orden expresa. Los 32 tickets, 49 aristas, 97 US, 24 AT, 36 P101 y 40/40 WF cerrados permanecen intactos. AT-14 local satisfecho; AT-14 integrado pendiente AIN-27/29/32; AT-12 y AT-24 no completos. No se modifica código, pruebas, esquema, dependencias instalables ni SPEC-001; no certificación CS1. Esta adenda prevalece sobre estados históricos anteriores.

## Adenda v1.80 — implementación exclusivamente AIN-02 (2026-12-09)
Autorización expresa del usuario recibida para AIN-02. AIN-01 cerrado; AIN-02 en curso; 2 iniciados acumulados, 1 cerrado, 1 en curso, 30 sin iniciar. Rama local `integration/ain-02` desde v1.79. Evidencia por revisión, conversión exacta y adaptación nominal, diagnóstico de submínimo/no conformidad exacta; GUI de medidas escrita. Núcleo y casos de uso: 8 pruebas aprobadas (5 regresión AIN-01 + 3 AIN-02), 2 omitidas por falta de Qt (regresión AIN-01 y AIN-02), 0 fallos. Ver `codigo/evidencia/v1.80-revision.md` y demo en `codigo/README.md`. DDL v2 intacto, extensión opcional de payload interno; no downgrade a v1.79 tras registrar evidencia. No datos regionales reales aprobados ni CS1 certificado. AT-01 local de dominio satisfecho, integrado pendiente AIN-03/32; AT-14 integrado pendiente AIN-27/29/32. No declarar AT-13/24 completos. SPEC-001, otros 31 tickets, 49 aristas y 40/40 WF cerrados intactos. No iniciar AIN-03 ni ningún otro ticket sin autorización expresa independiente; primero revalidar GUI Windows y aceptar AIN-02. Esta adenda prevalece sobre estados históricos.

## Adenda v1.81 — aceptación manual de AIN-02 (2026-12-14)
El usuario confirma expresamente que las seis comprobaciones manuales de AIN-02 son satisfactorias (6/6). Aceptación manual registrada, sin repetición independiente ni capturas adicionales. Revisados el paquete v1.80 y los registros disponibles: no se ha localizado la salida de la suite acumulada Windows de esta versión; el resultado 6/6 Windows v1.79 corresponde a AIN-01 y no sustituye la regresión v1.80. Reejecución Linux v1.81, sin cambios de código: 8 aprobadas, 2 omitidas por PySide6 ausente, 0 fallos/errores. Ver `codigo/evidencia/v1.81-aceptacion-manual.md` y `codigo/evidencia/v1.81-linux.txt`. Gate pendiente: recibir y verificar suite Windows 10/10 sin omisiones ni errores y sin ResourceWarning de SQLite; corregir cualquier defecto exclusivamente AIN-02 antes del cierre. AIN-01 cerrado; AIN-02 en curso (aceptación manual satisfecha, automatizada Windows pendiente); 1 cerrado, 1 en curso, 30 sin iniciar. AT-01 local de dominio satisfecho; integrado pendiente AIN-03/32. AT-14 integrado pendiente AIN-27/29/32; AT-13/24 no completos. No se modifican código, pruebas, DDL, SPEC-001, los otros 31 tickets ni 49 aristas. AIN-03 y demás no autorizados ni iniciados. No certificación CS1 ni conformidad normativa real. Esta adenda prevalece sobre estados históricos.

## Adenda v1.82 — cierre AIN-02
AIN-02 cerrado el 2026-12-15 por aceptación expresa: demo 6/6 y suite Windows 10/10 en 0.321 s, sin skips, fallos ni ResourceWarning. AT-01 local satisfecho; integrado pendiente AIN-03/32. AT-14 integrado pendiente AIN-27/29/32; AT-13/24 no completos. AIN-01 y AIN-02 cerrados; 30 sin iniciar. AIN-03 es la frontera siguiente; el usuario ha pedido continuar tras el cierre, pero todavía no se ha iniciado su implementación. No iniciar AIN-04 ni posteriores. Código y pruebas intactos. Evidencia Windows aportada por el usuario, no ejecución independiente.
