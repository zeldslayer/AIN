# Precedencia normativa — SPEC-001 v1.1

> **Estado vigente:** WF-UX-08 cerrado exclusivamente en planificación por WF-UX-08-CIERRE. RI-14 y RI-11/13 cerrados documentalmente; RI-06/07 con reservas históricas ratificadas; M04 preservada. SPEC-001 v1.1 definitiva para planificación. 129 obligaciones funcionales vigentes, 0 aceptaciones funcionales de esas obligaciones. 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones intactos. AIN-01/02 cerrados, AIN-03 protegido; ninguna nueva ejecución autorizada. Consultar `INICIO_SIGUIENTE_CHAT.md` (desde raíz). Los estados de fase anteriores son históricos; las obligaciones no sustituidas permanecen vigentes.

> RI-14: cerrado documentalmente por RI14-CIERRE; estado operativo exclusivamente en `INICIO_SIGUIENTE_CHAT.md` (ruta desde raíz). RI-11 y RI-13 cerrados documentalmente; WF-UX-08 abierto. Los estados de fase, próximos pasos y apuntadores anteriores que siguen son históricos; no reabren decisiones ni habilitan ejecución. Conservar los requisitos normativos no sustituidos.

1. Las respuestas literales y correcciones expresas del usuario gobiernan sobre síntesis y propuestas incompatibles. Una decisión posterior solo sustituye la anterior en el ámbito explícitamente modificado.
2. SPEC v1.0 y resoluciones WF históricas siguen vigentes en lo no modificado. P01–P195 de WF-UX son un espacio de IDs distinto de P históricas y P101.01–36 del catálogo.
3. Los contratos de familia delimitan aplicabilidad; no trasladar fórmulas viales ni semántica nativa entre AI sin evidencia.
4. RAT-01 gobierna el grafo, no autoriza ejecución. AIN-01/02 cerrados y AIN-03 protegido; P195 exige autorización expresa por nueva unidad.
5. US/AT históricos conservan identidad. Las ampliaciones analíticas, RC y casos CV/CP propuestos no adquieren autoridad por inclusión. C significa respaldo conceptual, P detalle pendiente, D evidencia nativa pendiente.
6. Ante conflicto no resuelto, preservar ambas fuentes y suspender únicamente la obligación afectada; desconocido no equivale a cero ni a prohibición.


## RI-11/S1.6 — aplicación normativa vigente

Aplicar exclusivamente en el ámbito indicado; las formulaciones históricas incompatibles no son criterios operativos. Registro individual: `especificacion/ux/RI11_S1_6_PROPAGACION_VIGENTE.md`. No sustituye la consolidación S1.7 ni acredita pruebas de producto.

- **S16-01 (P12/P102 → P122, 05166):** X transversal, Y longitudinal, Z vertical; XZ sección, XY planta, YZ perfil. En referencias geométricas históricas Y0 significa Z0; conservar magnitudes, no convertir offsets nativos, raw XYZ, ejes OBJ ni código. No acreditar aceptación geométrica.
- **S16-02 (P30 → 03599 y P34–39):** Flood Walls y Canals son familias independientes de Quays, no Quays terrestres. HW conserva semántica P45 donde aplique; no inferir PW ni evidencia AI. Fences sigue quinto editor por P54.
- **S16-03 (US-015/031/032 → P54, P35–46):** W/HW/PW/C, W=2HW=C+2PW y proyección vial se aplican solo a Roads donde corresponda. Los auxiliares tienen contratos propios; preservar CA histórico, AIN-03 protegido y referencias sin extender alcance.
- **S16-04 (P38 → P183 y RAT-01):** Contrato temprano de familia/AI en S01; curaduría posterior en AIN-18. S02/S05 dependen de S01; 07B/C/D/E de S02/S05. No reasignar CA, no agregar aristas ni ejecutar.
- **S16-05 (P144/P157 → 05490):** En meshes Networks no exigir _c ni _i ni emitir diagnóstico por su ausencia. No extrapolar a Props/Buildings; conservar inventarios contextuales y reservas P164 por shader/canales y Vertex Paint.
- **S16-06 (P101.13 histórica):** Ciclovía central en mediana: segmento recto o curvo sin serpenteo, conservando offset. La antigua limitación solo rectas no es gate; no acreditar nodos, conexiones ni motor.
- **S16-07 (164 → RAT-01 R1–R5, R7/R7.1 y R8):** Grafo vigente: 159 bloqueos, cinco integraciones obligatorias y siete unidades gate. 164 es histórico. Preservar 137 candidatos R8, evidencia de suficiencia y C1–C5 pendientes; no cambiar grafo ni iniciar ejecución.
- **S16-08 (US-048 → P164 y cotejo contextual):** Center Platform: lanes 2/3 0/true (confirmación textual CS08) y lane 10 0/false (captura CS07) son observaciones contextuales; no nueva captura ni prueba. Export WF05 sin campo; ausencia ≠ false. Sin universalizar soporte, sin heredar paradas; Ground activo según regla previa y cotejo por prefab/lane pendiente.


## RI-11 — estado operativo único (G6)

129/129 reservas levantadas exclusivamente para planificación; 129 obligaciones y cero aceptaciones funcionales. Todos los conteos y próximos grupos anteriores son históricos. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13 e implementación no iniciados. [Registro vigente G6](ux/RI11_G6_01_VIGENTE.json) · [Propagación final](ux/RI11_PROPAGACION_FINAL_G2_G6.md). La propagación alcanza exactamente los 14 casos ratificados G2/G4/G5/G6, sin cambio de estados de ejecución, grafo ni aceptación.

RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.

RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.
