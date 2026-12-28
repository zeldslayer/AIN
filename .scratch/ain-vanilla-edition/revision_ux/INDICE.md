# Tracker revisado — 73 registros / 64 unidades

> **Candidato AIN-S01.7 (estado condicionado):** 4 cerrados (AIN-01/02/03/S01), 60 no iniciados, 9 agregadores; 159 bloqueos y 5 integraciones sin cambio. CA01–CA10 aceptados con reservas delimitadas. Pendiente PQA sucesor bilateral y autorización separada de fusión. Issue #4 abierto; AIN-04 no iniciado y bloqueado por S04. Los balances anteriores son historia. [Acta](../../../especificacion/ux/AIN-S01_CIERRE.md).

> **Antecedente histórico del candidato AIN-03-CIERRE:** AIN-01/02/03 cerrados; 61 unidades no iniciadas, 9 agregadores. AA01 PASS y aceptación expresa del propietario. Pendiente PQA-01 V2 e integración autorizada. No iniciar AIN-04 ni otra unidad. Los balances anteriores son históricos de planificación; los 159 bloqueos estructurales permanecen intactos.

> **Antecedente histórico de planificación (no operativo):** WF-UX-08 cerrado exclusivamente en planificación por WF-UX-08-CIERRE. RI-14 y RI-11/13 cerrados documentalmente; RI-06/07 con reservas históricas ratificadas; M04 preservada. SPEC-001 v1.1 definitiva para planificación. 129 obligaciones funcionales vigentes, 0 aceptaciones funcionales de esas obligaciones. 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones intactos. AIN-01/02 cerrados, AIN-03 protegido; ninguna nueva ejecución autorizada. Consultar `INICIO_SIGUIENTE_CHAT.md` (desde raíz). Los estados de fase anteriores son históricos; las obligaciones no sustituidas permanecen vigentes.

> RI-14: cerrado documentalmente por RI14-CIERRE; estado operativo en `INICIO_SIGUIENTE_CHAT.md` (desde raíz). RI-11 y RI-13 cerrados; las cláusulas de estado de fase anteriores son históricas. Sin cambios de criterios funcionales ni autorización.

Vigencia G6 y cierre documental RI-11: consultar [propagación final](../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md) y [registro vigente G6](../../../especificacion/ux/RI11_G6_01_VIGENTE.json). Grafo ratificado R1–R5; cierre documental y autorización de ejecución independientes. Los nueve padres no son ejecutables. Balance histórico: 2 cerrados, 1 en curso, 61 no iniciados.

| Unidad | Título | Bloqueos | Estado |
|---|---|---|---|
| [AIN-01](issues/AIN-01.md) | Primer candidato local y reapertura | — | closed |
| [AIN-02](issues/AIN-02.md) | Evidencia y medidas exactas | AIN-01 | closed |
| [AIN-03](issues/AIN-03.md) | Editar una sección Ground y sus cotas | AIN-02 | closed |
| [AIN-04](issues/AIN-04.md) | Ground zonable, gravel y W8 | AIN-03, AIN-S01, AIN-S04 | not-started |
| [AIN-05](issues/AIN-05.md) | Secciones no zonables, rampas y uniformidad | AIN-03, AIN-S01, AIN-S04 | not-started |
| [AIN-06](issues/AIN-06.md) | Tipologías, superficies, bordillos y Y local | AIN-03, AIN-S01 | not-started |
| [AIN-07](issues/AIN-07.md) | Biblioteca de piezas, barreras y red auxiliar | — | aggregate_non_executable |
| [AIN-08](issues/AIN-08.md) | Lanes, overlays, props e inspector nativo | — | aggregate_non_executable |
| [AIN-09](issues/AIN-09.md) | Proyección Ground y PW local por nivel | AIN-08A, AIN-08C, AIN-S04 | not-started |
| [AIN-10](issues/AIN-10.md) | Adaptación de paradas, vegetación y rodadura | AIN-09, AIN-04 | not-started |
| [AIN-11](issues/AIN-11.md) | Slope automático y ficha Tunnel | AIN-09 | not-started |
| [AIN-12](issues/AIN-12.md) | Apoyos E/B y monorraíl integrado | — | aggregate_non_executable |
| [AIN-13](issues/AIN-13.md) | Compatibilidad de extremos y niveles | AIN-10, AIN-11, AIN-12A, AIN-12B, AIN-12C | not-started |
| [AIN-14](issues/AIN-14.md) | Alcance P101: coche, bici y lateralidad | AIN-08A | not-started |
| [AIN-15](issues/AIN-15.md) | Alcance P101: transporte, DLC y control | AIN-10, AIN-14 | not-started |
| [AIN-16](issues/AIN-16.md) | Donantes, parámetros AI y economía | AIN-S02, AIN-08A | not-started |
| [AIN-17](issues/AIN-17.md) | Identidad descriptiva, regiones y colecciones | AIN-S01 | not-started |
| [AIN-18](issues/AIN-18.md) | Matriz de familias y curaduría N/S/W | AIN-17, AIN-07B, AIN-07C, AIN-07D, AIN-07E | not-started |
| [AIN-19](issues/AIN-19.md) | Recursos nativos, marcas y props fijos | — | aggregate_non_executable |
| [AIN-20](issues/AIN-20.md) | Comparación D/E/G/F/V y adopción geométrica | AIN-18, AIN-19F, AIN-16 | not-started |
| [AIN-21](issues/AIN-21.md) | Ficha transversal y ficha manual por tipo | — | aggregate_non_executable |
| [AIN-22](issues/AIN-22.md) | Vistas técnicas independientes y snapshot mínimo | — | aggregate_non_executable |
| [AIN-23](issues/AIN-23.md) | Thumbnail vial nativo | AIN-22A, AIN-19F, AIN-17 | not-started |
| [AIN-24](issues/AIN-24.md) | Tooltip vial y casos densos | AIN-23 | not-started |
| [AIN-25](issues/AIN-25.md) | Imágenes de auxiliares, props y decals | — | aggregate_non_executable |
| [AIN-26](issues/AIN-26.md) | Revisiones, obsolescencia y regeneración selectiva | — | aggregate_non_executable |
| [AIN-27](issues/AIN-27.md) | Intercambio y respaldo JSON versionado | AIN-26A, AIN-S02 | not-started |
| [AIN-28](issues/AIN-28.md) | Exportación derivada XLSX y CSV | AIN-26A, AIN-21A | not-started |
| [AIN-29](issues/AIN-29.md) | Importación Excel controlada y atómica | AIN-28, AIN-S03 | not-started |
| [AIN-30](issues/AIN-30.md) | Diagnóstico, compatibilidad y producción manual | — | aggregate_non_executable |
| [AIN-31](issues/AIN-31.md) | Entrega de asset, selección o colección | AIN-27, AIN-29, AIN-30C, AIN-20, AIN-22C, AIN-26C | not-started |
| [AIN-32](issues/AIN-32.md) | Flujo completo Windows y cierre de aceptación | AIN-31, AIN-18, AIN-08D, AIN-12B, AIN-19G, AIN-S06 | not-started |
| [AIN-S01](issues/AIN-S01.md) | Familias, AI y variantes | AIN-03 | closed |
| [AIN-S02](issues/AIN-S02.md) | Diccionario nativo y flags | AIN-S01 | not-started |
| [AIN-S03](issues/AIN-S03.md) | Edición, transacciones y Undo/Redo | AIN-03 | not-started |
| [AIN-S04](issues/AIN-S04.md) | Diagnósticos contextualizados | AIN-S02 | not-started |
| [AIN-S05](issues/AIN-S05.md) | Workspace y componentes visuales | AIN-S01, AIN-S03, AIN-S04 | not-started |
| [AIN-S06](issues/AIN-S06.md) | Preferencias y recuperación | AIN-S03, AIN-S05 | not-started |
| [AIN-07A](issues/AIN-07A.md) | Biblioteca de componentes y barreras | AIN-S01 | not-started |
| [AIN-07B](issues/AIN-07B.md) | Editor Quays | AIN-S02, AIN-S05, AIN-07A | not-started |
| [AIN-07C](issues/AIN-07C.md) | Editor Flood Walls | AIN-S02, AIN-S05, AIN-07A | not-started |
| [AIN-07D](issues/AIN-07D.md) | Editor Canals | AIN-S02, AIN-S05, AIN-07A | not-started |
| [AIN-07E](issues/AIN-07E.md) | Editor Fences | AIN-S02, AIN-S05, AIN-07A | not-started |
| [AIN-08A](issues/AIN-08A.md) | Lanes y geometría funcional | AIN-05, AIN-06, AIN-07A, AIN-S02, AIN-S03 | not-started |
| [AIN-08B](issues/AIN-08B.md) | Overlays y representación funcional | AIN-08A, AIN-S05 | not-started |
| [AIN-08C](issues/AIN-08C.md) | Lane props y condiciones | AIN-08A, AIN-S02, AIN-07A | not-started |
| [AIN-08D](issues/AIN-08D.md) | Inspector contextual | AIN-08A, AIN-S05, AIN-S02 | not-started |
| [AIN-12A](issues/AIN-12A.md) | Pilares Elevated y Bridge | AIN-09, AIN-S02 | not-started |
| [AIN-12B](issues/AIN-12B.md) | Monorraíl y estructuras | AIN-12A | not-started |
| [AIN-12C](issues/AIN-12C.md) | Double Length y Double Decker | AIN-12A, AIN-S02 | not-started |
| [AIN-19A](issues/AIN-19A.md) | Biblioteca de recursos versionados | AIN-S01, AIN-S02 | not-started |
| [AIN-19B](issues/AIN-19B.md) | Segment Definitions | AIN-19A, AIN-S02 | not-started |
| [AIN-19C](issues/AIN-19C.md) | Node Definitions | AIN-19A, AIN-S02 | not-started |
| [AIN-19D](issues/AIN-19D.md) | Shader y Texture Profiles | AIN-19A, AIN-S02 | not-started |
| [AIN-19E](issues/AIN-19E.md) | Vertex Paint y LOD | AIN-19D | not-started |
| [AIN-19F](issues/AIN-19F.md) | Markings y recursos visuales | AIN-19A, AIN-19D, AIN-08C | not-started |
| [AIN-19G](issues/AIN-19G.md) | Integridad y dependencias de recursos | AIN-19B, AIN-19C, AIN-19D, AIN-19E, AIN-19F | not-started |
| [AIN-21A](issues/AIN-21A.md) | Fichas por familia | AIN-S01, AIN-S02, AIN-16, AIN-08D | not-started |
| [AIN-21B](issues/AIN-21B.md) | Panel manual Asset Editor | AIN-21A, AIN-19G, AIN-S04 | not-started |
| [AIN-22A](issues/AIN-22A.md) | Vistas técnicas viales | AIN-S05, AIN-08B, AIN-06 | not-started |
| [AIN-22B](issues/AIN-22B.md) | Vistas técnicas auxiliares | AIN-S05, AIN-07B, AIN-07C, AIN-07D, AIN-07E | not-started |
| [AIN-22C](issues/AIN-22C.md) | Exportación gráfica y snapshot | AIN-22A, AIN-22B | not-started |
| [AIN-25A](issues/AIN-25A.md) | Imágenes Quays | AIN-23, AIN-07B | not-started |
| [AIN-25B](issues/AIN-25B.md) | Imágenes Flood Walls | AIN-23, AIN-07C | not-started |
| [AIN-25C](issues/AIN-25C.md) | Imágenes Canals | AIN-23, AIN-07D | not-started |
| [AIN-25D](issues/AIN-25D.md) | Imágenes Fences | AIN-23, AIN-07E | not-started |
| [AIN-25E](issues/AIN-25E.md) | Imágenes Props y Decals | AIN-23, AIN-19A | not-started |
| [AIN-26A](issues/AIN-26A.md) | Revisiones y dependencias | AIN-S03, AIN-S06, AIN-19A | not-started |
| [AIN-26B](issues/AIN-26B.md) | Obsolescencia selectiva | AIN-26A, AIN-S04 | not-started |
| [AIN-26C](issues/AIN-26C.md) | Regeneración selectiva | AIN-26B, AIN-24, AIN-25A, AIN-25B, AIN-25C, AIN-25D, AIN-25E | not-started |
| [AIN-30A](issues/AIN-30A.md) | Preparación y estados de producción | AIN-S04, AIN-21B, AIN-26B | not-started |
| [AIN-30B](issues/AIN-30B.md) | Verificación manual CS1 | AIN-30A | not-started |
| [AIN-30C](issues/AIN-30C.md) | Compatibilidad y autorización de entrega | AIN-30B, AIN-26C | not-started |

## Orden topológico (no cronograma ni autorización)

AIN-01 → AIN-02 → AIN-03 → AIN-S03 → AIN-S01 → AIN-17 → AIN-06 → AIN-S02 → AIN-07A → AIN-S04 → AIN-19A → AIN-05 → AIN-04 → AIN-S05 → AIN-19B → AIN-19C → AIN-19D → AIN-08A → AIN-07E → AIN-07C → AIN-S06 → AIN-07B → AIN-07D → AIN-19E → AIN-16 → AIN-08D → AIN-08B → AIN-08C → AIN-14 → AIN-26A → AIN-18 → AIN-22B → AIN-21A → AIN-22A → AIN-19F → AIN-09 → AIN-26B → AIN-27 → AIN-28 → AIN-22C → AIN-23 → AIN-20 → AIN-19G → AIN-11 → AIN-12A → AIN-10 → AIN-29 → AIN-25B → AIN-25A → AIN-25C → AIN-25D → AIN-25E → AIN-24 → AIN-21B → AIN-12C → AIN-12B → AIN-15 → AIN-26C → AIN-30A → AIN-13 → AIN-30B → AIN-30C → AIN-31 → AIN-32

Integración obligatoria: consultar DEPENDENCIAS.json (integration_dependencies e integration_gate_AIN_32).

## Actualización vigente — RAT-03
WF-UX-08-RAT-03: «Apruebo las 26 resoluciones restantes y R6. Continúa con el bloque C». Ratifica las disposiciones comunicadas, no detalles adicionales no presentados ni ejecución. R6: AIN-26A propietario principal RC-095; S05 soporte UI; 25E integración Props/Decals; 23 y auxiliares proveedores. Sin aristas nuevas.
Las indicaciones anteriores de ratificación pendiente son históricas. Los 34 RC P tienen resolución aprobada en el alcance comunicado; evidencia nativa sigue condicionada.

## Actualización residual — checkpoint R2
RI-06: registro de 159 bloqueos y cinco integraciones en `especificacion/ux/RI06_REGISTRO_RESIDUAL.md`; 47 contratos transitivos particularizados. Necesidad de bloqueo completo aún no demostrada; R3 se conserva. RI-07: 293/293 IDs presentes en propietario, rutas de matriz corregidas, equivalencia semántica aún parcial. RI-11: precedencia y R1–R6 conservadas; SPEC candidata. RI-05: cinco editores separados documentalmente, sin certificación integral de fronteras. RI-13: tracker publicado y ratificado, cierre integral pendiente. No nueva decisión material identificada que requiera ratificación inmediata. No implementación.


## Checkpoint R3-A/B — avance vigente

R2 local comprobado: 368 hashes y CRC. R3-A compatible con R2 (tickets y grafo idénticos al consolidado utilizado en R3-A). Se incorporan los informes `especificacion/ux/AIN_WF-UX-08_R3A_Contraste_Transversal.md` y `especificacion/ux/AIN_WF-UX-08_R3B_Contraste_Nucleo_Vial.md` y precisiones en 22 tickets no protegidos. R3-A: 31 primarios (8 E, 20 P, 3 D) y capacidad S01; R3-B: 116 primarios (71 E, 32 P, 13 D). Total 147/293 criterios primarios; 79 E, 52 P, 16 D. Los P tienen casos precisados candidatos; D requiere evidencia por contexto. No se certifica producto. RI-06: 84/159 bloqueos con entrega mínima contrastada, cinco de cinco integraciones analizadas. No se demuestra cierre íntegro de proveedores; R7 candidata S06→26A sin ratificación ni cambio de grafo. RI-05/07/11/13 siguen parciales. P122 eje Z vertical prevalece sin migración de código; P101 rutas corrigidas en núcleo vial. US-048 evidencia contextual pendiente. RI-15 sin nueva autorización.

Siguiente: R3-C inventario/biblioteca/recursos/catálogo/fichas y auxiliares (AIN-07A–E,16,17,18,19A–G,20,21A–B); después R3-D vistas, revisión, render, intercambio, producción y cierre. Cotejar propietarios e interfaces aún no revisadas, no repetir R3-A/B. AIN-01/02/03 protegidos: contraste externo final sin editar ni ejecutar. No cerrar WF-UX-08 ni SPEC candidata sin auditoría residual y aprobación.


## RI-11/S1.7 — índice operativo de aceptación

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

- **S16-04 (P38 → P183 y RAT-01)** — Contrato temprano de familia/AI en S01; curaduría posterior en AIN-18. S02/S05 dependen de S01; 07B/C/D/E de S02/S05. No reasignar CA, no agregar aristas ni ejecutar. Localizadores del antecedente S1.5/S1.6: 24, 39, 40, 43, 92.
- **S16-07 (164 → RAT-01 R1–R5, R7/R7.1 y R8)** — Grafo vigente: 159 bloqueos, cinco integraciones obligatorias y siete unidades gate. 164 es histórico. Preservar 137 candidatos R8, evidencia de suficiencia y C1–C5 pendientes; no cambiar grafo ni iniciar ejecución. Localizadores del antecedente S1.5/S1.6: 92, 97.

| Unidad | Obligaciones P | Reservas R9 P/D | Sustituciones |
|---|---|---|---|
| [AIN-03](issues/AIN-03.md) | — | US-015 (P) | S16-03 |
| [AIN-05](issues/AIN-05.md) | P074, P142 | US-019 (P), US-025 (P), RC-042 (P), RC-092 (P) | — |
| [AIN-06](issues/AIN-06.md) | P122 | US-028 (P), US-029 (P) | S16-01 |
| [AIN-09](issues/AIN-09.md) | P075, P115 | US-033 (P), RC-032 (P), RC-056 (P), RC-084 (P) | S16-03 |
| [AIN-10](issues/AIN-10.md) | — | US-038 (D), US-048 (D) | S16-08 |
| [AIN-11](issues/AIN-11.md) | P122 | US-040 (P) | S16-01 |
| [AIN-13](issues/AIN-13.md) | — | US-045 (P) | — |
| [AIN-14](issues/AIN-14.md) | — | US-051 (P), US-057 (P), P101.16 (P), P101.17 (P), P101.18 (D) | S16-06 |
| [AIN-15](issues/AIN-15.md) | — | US-055 (P), US-058 (P), P101.02 (D), P101.23 (D), P101.26 (D), P101.31 (P) | — |
| [AIN-16](issues/AIN-16.md) | P089 | US-010 (P), US-071 (D) | — |
| [AIN-17](issues/AIN-17.md) | P058, P078, P184 | US-001 (P), US-004 (P), US-005 (P), US-006 (P), AT-12 (P), RC-047 (P), RC-048 (P) | — |
| [AIN-18](issues/AIN-18.md) | — | US-002 (P), US-013 (P) | S16-04, S16-06 |
| [AIN-23](issues/AIN-23.md) | P116, P118, P117, P132 | US-077 (P), RC-097 (P), CV-11 (D) | — |
| [AIN-24](issues/AIN-24.md) | P116, P118, P117, P132 | AT-18 (P), AT-19 (P), CV-12 (D) | — |
| [AIN-27](issues/AIN-27.md) | — | US-085 (P) | — |
| [AIN-31](issues/AIN-31.md) | — | US-096 (P), AT-17 (P) | — |
| [AIN-32](issues/AIN-32.md) | — | AT-24 (P) | — |
| [AIN-S01](issues/AIN-S01.md) | P067, P101, P163, P136 | Capacidad sin ID S01 (P) | S16-02, S16-03, S16-04 |
| [AIN-S02](issues/AIN-S02.md) | P068, P069, P085, P086, P087, P092, P097, P088, P089, P090, P091, P093, P094, P095, P096, P153 | RC-001 (P), RC-025 (P), RC-038 (P), RC-062 (D), RC-096 (P) | S16-04 |
| [AIN-S03](issues/AIN-S03.md) | P072, P073, P142 | RC-010 (P), RC-011 (P), RC-045 (P), RC-090 (P) | — |
| [AIN-S04](issues/AIN-S04.md) | P069, P076, P092, P097, P114 | RC-014 (P), RC-041 (P), RC-046 (P), RC-066 (D), RC-076 (D), RC-104 (P) | — |
| [AIN-S05](issues/AIN-S05.md) | P065, P066, P067, P069, P070, P071, P101, P106, P109, P110, P111, P113, P114, P123, P124, P125, P126, P127, P128, P129, P130, P132 | RC-004 (P), RC-005 (P), RC-008 (P), RC-009 (P), RC-024 (P) | S16-04 |
| [AIN-S06](issues/AIN-S06.md) | P079, P080 | RC-020 (P), RC-021 (P), RC-026 (P) | — |
| [AIN-07A](issues/AIN-07A.md) | P077, P113 | US-060 (P), RC-035 (P) | S16-02 |
| [AIN-07B](issues/AIN-07B.md) | P163 | US-062 (P) | S16-02, S16-03, S16-04 |
| [AIN-07C](issues/AIN-07C.md) | P163 | — | S16-02, S16-03, S16-04 |
| [AIN-07D](issues/AIN-07D.md) | P163 | — | S16-02, S16-03, S16-04 |
| [AIN-07E](issues/AIN-07E.md) | P163 | Capacidad sin ID 07E (D) | S16-03, S16-04 |
| [AIN-08A](issues/AIN-08A.md) | — | US-047 (P), RC-029 (P), RC-036 (P), RC-055 (D) | — |
| [AIN-08B](issues/AIN-08B.md) | — | US-074 (P) | — |
| [AIN-08C](issues/AIN-08C.md) | P077, P103, P122, P152, P153 | US-063 (P), RC-031 (P), RC-040 (P), RC-053 (P) | S16-01 |
| [AIN-08D](issues/AIN-08D.md) | P122 | RC-023 (P), RC-049 (P), RC-051 (P), RC-054 (P), RC-061 (D), RC-065 (D), RC-071 (D), RC-078 (D), RC-079 (D) | S16-01 |
| [AIN-12A](issues/AIN-12A.md) | P150 | US-041 (P) | — |
| [AIN-12B](issues/AIN-12B.md) | P150 | — | — |
| [AIN-12C](issues/AIN-12C.md) | P150, P151 | US-043 (D) | — |
| [AIN-19A](issues/AIN-19A.md) | P077, P148, P154, P156 | RC-080 (P), RC-103 (P) | — |
| [AIN-19B](issues/AIN-19B.md) | P139, P140, P142 | CP-04 (P) | — |
| [AIN-19C](issues/AIN-19C.md) | P140, P142 | — | — |
| [AIN-19D](issues/AIN-19D.md) | P143, P148, P136, P147, P164 | RC-063 (D), RC-068 (D), RC-074 (D), RC-075 (D), RC-086 (D), CP-06 (P) | S16-05 |
| [AIN-19E](issues/AIN-19E.md) | P139, P140, P148, P149, P147, P164 | RC-081 (D), RC-085 (D), RC-087 (P) | — |
| [AIN-19F](issues/AIN-19F.md) | P103, P122, P146, P152 | US-066 (P), RC-039 (P) | S16-05 |
| [AIN-19G](issues/AIN-19G.md) | P159, P154, P156 | RC-088 (D), CP-11 (P) | S16-05 |
| [AIN-21A](issues/AIN-21A.md) | P103, P122, P137, P093 | US-067 (P) | S16-01 |
| [AIN-21B](issues/AIN-21B.md) | P067, P081, P085, P101, P158, P163 | — | S16-03 |
| [AIN-22A](issues/AIN-22A.md) | P070, P071, P072, P100, P103, P104, P105, P106, P107, P108, P110, P111, P122, P137, P115, P117 | RC-006 (P), RC-059 (P), RC-073 (D), RC-083 (D) | S16-01 |
| [AIN-22B](issues/AIN-22B.md) | P067, P101, P103, P104, P118 | CV-14 (P) | S16-02, S16-03 |
| [AIN-22C](issues/AIN-22C.md) | P122, P117, P130 | US-083 (P) | S16-01 |
| [AIN-25A](issues/AIN-25A.md) | P118 | US-079 (P) | S16-02 |
| [AIN-25B](issues/AIN-25B.md) | P118 | Capacidad sin ID 25B (D) | S16-02 |
| [AIN-25C](issues/AIN-25C.md) | P118 | Capacidad sin ID 25C (D) | S16-02 |
| [AIN-25D](issues/AIN-25D.md) | P118 | Capacidad sin ID 25D (D) | — |
| [AIN-25E](issues/AIN-25E.md) | — | AT-20 (P) | — |
| [AIN-26A](issues/AIN-26A.md) | P073, P135 | US-097 (P), RC-095 (P) | — |
| [AIN-26C](issues/AIN-26C.md) | — | US-082 (P) | — |
| [AIN-30A](issues/AIN-30A.md) | P159 | US-090 (P), US-093 (P) | — |
| [AIN-30B](issues/AIN-30B.md) | P159 | — | — |
| [AIN-30C](issues/AIN-30C.md) | P159 | US-092 (P) | — |

### Aclaración externa protegida — AIN-03

- **S16-03 (US-015/031/032 → P54, P35–46)** — W/HW/PW/C, W=2HW=C+2PW y proyección vial se aplican solo a Roads donde corresponda. Los auxiliares tienen contratos propios; preservar CA histórico, AIN-03 protegido y referencias sin extender alcance. Localizadores del antecedente S1.5/S1.6: 20.
- **US-015 — AIN-03; R9 P, Independiente.** P54: aclaración externa W/HW/PW/C solo Roads correspondiente; AIN-03 inalterado, v1.100 Windows 30/30 y control manual pendientes; no añadir CA ni extender fórmulas. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Aclaración externa; AIN-03 protegido. [Disposición y evidencia](../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-015).

No añade CA ni autoridad ni altera el ticket protegido; no modifica los checks 30/30 ni el control manual. Las demás unidades sin entrada no reciben cambios.

Nota de conteo S1.7: 164 como cantidad de bloqueos es historico; 159 bloqueos + 5 integraciones = 164 relaciones totales vigentes, sin modificar aristas.


## RI11-G3-02 — actualización documental

RI11-G3-02 A–D ratificada y materializada. 96 P + 11 D levantadas para planificación (107/129, 82,95 %); 22 D vigentes: cuatro G3 (RC-078, RC-075, RC-068, RC-086) y 18 restantes. Las 129 obligaciones, sus propietarios, criterios y pruebas de aceptación se conservan. Ninguna aceptación funcional. RI-11 abierto; S1.8 no ratificada; RI-13 e implementación no iniciados.

Complementos solo en AIN-08D, AIN-19D, AIN-19E, AIN-19G y AIN-22A; sin cambios de estados de ejecución ni dependencias. [Resolución](../../../especificacion/ux/RI11_G3_02_RESOLUCION.md).


## Apuntador histórico RI11-G3-03

RI11-G3-03 A–D materializada: 96 P + 15 D = 111/129 levantadas para planificación (86,05 %); G3 14/14, 18 D restantes. 129 obligaciones y aceptación funcional pendiente preservadas. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13 e implementación no iniciados. Registro histórico de ese checkpoint: especificacion/ux/RI11_G3_03_VIGENTE.json. Próximo grupo G1, no iniciado.


## Apuntador histórico — RI11-G1-01

RI11-G1-01 A–D ratificada y materializada: 96 P + 19 D = 115/129 levantadas para planificación (89,15 %); G1 4/4, G3 14/14, G7 1/1; 14 D pendientes (G2: 6, G4: 2, G5: 4, G6: 2). Las 129 obligaciones, propietarios, criterios y pruebas de aceptación funcional permanecen vigentes; 0 aceptaciones funcionales. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13, G2 e implementación no iniciados. 64 unidades ejecutables, 159 bloqueos, 5 integraciones y tickets protegidos sin cambio. Registro histórico de ese checkpoint: `especificacion/ux/RI11_G1_01_VIGENTE.json`. Los anteriores apuntadores de estado quedan como antecedentes históricos; no invalidar las disposiciones previas ratificadas.

[Resolución](../../../especificacion/ux/RI11_G1_01_RESOLUCION.md). Próximo grupo G2, no iniciado; C01 y PQA-01 obligatorios.


## RI-11 — estado operativo único (G6)

129/129 reservas levantadas exclusivamente para planificación; 129 obligaciones y cero aceptaciones funcionales. Todos los conteos y próximos grupos anteriores son históricos. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13 e implementación no iniciados. [Registro vigente G6](../../../especificacion/ux/RI11_G6_01_VIGENTE.json) · [Propagación final](../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md). La propagación alcanza exactamente los 14 casos ratificados G2/G4/G5/G6, sin cambio de estados de ejecución, grafo ni aceptación.

RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.

RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.

## HISTÓRICO — Estado S1.8 R2
M04 aceptada; consultar `especificacion/ux/RI11_S18_R2_DICTAMEN.md`. RI-11 abierto hasta ratificación RI11-S18-CIERRE-R2. Sin cambios de alcance ni estados de ejecución.

## Estado operativo definitivo RI11-S18-CIERRE-R2
RI-11/S1.8 cerrado exclusivamente en lo documental por RI11-S18-CIERRE-R2. M04 aceptada como limitación histórica; 129/129 reservas levantadas para planificación, 129 obligaciones vigentes, cero aceptaciones funcionales. WF-UX-08 abierto; RI-13 e implementación no iniciados ni autorizados. 64 unidades ejecutables, 159 bloqueos, 5 integraciones y tickets protegidos sin cambios. No repetir ratificaciones. Todo estado de fase anterior es histórico.


## RI-13 — estado operativo
RI-13 cerrado documentalmente por RI13-CIERRE. Tracker Markdown publicado definitivamente en .scratch/ain-vanilla-edition/revision_ux/INDICE.md (publicación local). P193 validado: 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones preservados. RI-11 cerrado; WF-UX-08 abierto; sin implementación ni cambios de grafo, tickets propietarios o estados de ejecución. Los estados de fase anteriores son históricos. 129 obligaciones funcionales vigentes; cero aceptaciones funcionales.
