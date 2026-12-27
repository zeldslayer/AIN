# SPEC-001 — AIN Vanilla Edition · especificación de producto v1.0

> **Estado vigente:** WF-UX-08 cerrado exclusivamente en planificación por WF-UX-08-CIERRE. RI-14 y RI-11/13 cerrados documentalmente; RI-06/07 con reservas históricas ratificadas; M04 preservada. SPEC-001 v1.1 definitiva para planificación. 129 obligaciones funcionales vigentes, 0 aceptaciones funcionales de esas obligaciones. 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones intactos. AIN-01/02 cerrados, AIN-03 protegido; ninguna nueva ejecución autorizada. Consultar `INICIO_SIGUIENTE_CHAT.md` (desde raíz). Los estados de fase anteriores son históricos; las obligaciones no sustituidas permanecen vigentes.

> RI-14: cerrado documentalmente por RI14-CIERRE; estado operativo en `INICIO_SIGUIENTE_CHAT.md` (desde raíz). RI-11 y RI-13 cerrados; las cláusulas de estado de fase anteriores son históricas. Sin cambios de criterios funcionales ni autorización.
Label: ready-for-agent
Estado vigente: SPEC v1.1 consolidada documentalmente en RI-11; G6 consolidado; cierre S1.8 ratificado. Consultar [propagación final](../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md) y [registro vigente G6](../especificacion/ux/RI11_G6_01_VIGENTE.json). Ejecución de implementación retenida por instrucción expresa del usuario.
Tracker: Markdown local; no repo externo configurado.
Base: v1.73, Wayfinder 40/40 cerrado.

## Entregable histórico v1.0
[Especificación de producto](../especificacion/AIN_SPEC_v1.0.md) (97 historias con CA; 24 escenarios AT), [trazabilidad y dependencias](../especificacion/TRAZABILIDAD.md). Los anexos ratificados permanecen vinculantes conforme autoridad de CONTEXTO.

## Criterio de salida de /to-spec
Requisitos, decisiones, límites de módulos, aceptación, exclusiones y dependencias documentados. No se aprueban dimensiones de candidatos, DDL, imágenes finales ni validación de juego. No se generó código, catálogo final, CRP ni una nueva fase de pruebas del editor. Las fronteras de prueba consolidan WF-20 §18.3; su concreción no se sometió a nueva ratificación porque se pidió síntesis sin entrevista. No se altera ninguna decisión WF.

## Próxima acción histórica (no vigente)
/to-tickets: dividir en tracer bullets con bloqueos y CA trazables. No implementar hasta instrucción explícita. Esta etiqueta es preparación documental y no autorización de ejecución.


## Entregables vigentes S1.7

- [SPEC-001 v1.1 candidata](../especificacion/AIN_SPEC_v1.1.md#16-consolidación-vigente-ri-11s17).
- [Tracker ratificado consolidado](../.scratch/ain-vanilla-edition/revision_ux/INDICE.md).
- SPEC-001 v1.0 sigue intacta como antecedente normativo en lo no modificado. RI-11 abierto; S1.8 última auditoría y resolución del propietario, no iniciada. RI-13 e implementación no iniciados. No se modifica etiqueta histórica ni se declara nueva autorización.


## Actualización RI11-G3-02

RI11-G3-02 A–D ratificada y materializada. 96 P + 11 D levantadas para planificación (107/129, 82,95 %); 22 D vigentes: cuatro G3 (RC-078, RC-075, RC-068, RC-086) y 18 restantes. Las 129 obligaciones, sus propietarios, criterios y pruebas de aceptación se conservan. Ninguna aceptación funcional. RI-11 abierto; S1.8 no ratificada; RI-13 e implementación no iniciados.

[Complemento de SPEC v1.1](../especificacion/AIN_SPEC_v1.1.md#actualización-ratificada-ri11-g3-02-prevalece-únicamente-en-las-disposiciones-g3-indicadas) · [Resolución](../especificacion/ux/RI11_G3_02_RESOLUCION.md).


## RI11-G3-03 — complemento operativo ratificado

RI11-G3-03 A–D materializada: 96 P + 15 D = 111/129 levantadas para planificación (86,05 %); G3 14/14, 18 D restantes. 129 obligaciones y aceptación funcional pendiente preservadas. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13 e implementación no iniciados. Registro histórico de ese checkpoint: especificacion/ux/RI11_G3_03_VIGENTE.json. Próximo grupo G1, no iniciado.

### RI11-G3-03/A — RC-078
Procedencia: explícito, ausente, automático (proceso conocido), predeterminado (acreditado), desconocido. AIN conoce la procedencia de recursos que administra; origen nativo desconocido permitido. No inferir por nombre, contenido, apariencia o slot.

Se conserva íntegra la condición original y la prueba funcional del ticket propietario.

### RI11-G3-03/B — RC-075
Preservar ausencia de mapas opcionales; no generar sustitutos automáticamente. _d sin sustituto, advertencia si falta excepto Wire; _a blanco, _n RGB 128/128/255, _s/_p/_r negro como referencias de autoría/visualización, no defaults nativos; _c no utilizado. Conservar recursos explícitos y desconocidos sin inferencia.

Se conserva íntegra la condición original y la prueba funcional del ticket propietario.

### RI11-G3-03/C — RC-068
Matriz literal G3-17 (orden _d,_a,_n,_s,_p,_r,_c): Basic S S P N S S N; Bridge, Rail y Fence S S S S S S N; Wire N N N N N N N. S compatible, P parcial, N no utilizado. Advertencias contextuales, no bloqueos por desconocidos; Main/LOD independientes; donantes nativos no rechazados por divergencia de receta. Pruebas positivas y negativas preservadas.

Se conserva íntegra la condición original y la prueba funcional del ticket propietario.

### RI11-G3-03/D — RC-086
Main máximo 2048×2048; LOD 512×512; potencia de dos; Main rectangular permitido, LOD rectangular advertencia y cuadrado recomendado. Orientativas Main 512/1024/2048, LOD 64/128/256. Excesos generan advertencias, no bloqueos por supuestos límites del motor. Conservar dimensiones originales de donantes nativos.

Se conserva íntegra la condición original y la prueba funcional del ticket propietario.

No se acredita comportamiento interno nuevo ni aceptación funcional. C01 retrospectivo, sin presellado independiente. Antecedentes G3-02 conservados como históricos.


## RI11-G1-01 — complemento ratificado (prevalece solo en los cuatro casos G1)

RI11-G1-01 A–D ratificada y materializada: 96 P + 19 D = 115/129 levantadas para planificación (89,15 %); G1 4/4, G3 14/14, G7 1/1; 14 D pendientes (G2: 6, G4: 2, G5: 4, G6: 2). Las 129 obligaciones, propietarios, criterios y pruebas de aceptación funcional permanecen vigentes; 0 aceptaciones funcionales. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13, G2 e implementación no iniciados. 64 unidades ejecutables, 159 bloqueos, 5 integraciones y tickets protegidos sin cambio. Registro histórico de ese checkpoint: `especificacion/ux/RI11_G1_01_VIGENTE.json`. Los anteriores apuntadores de estado quedan como antecedentes históricos; no invalidar las disposiciones previas ratificadas.

[Resolución](../especificacion/ux/RI11_G1_01_RESOLUCION.md) · [Registro vigente](../especificacion/ux/RI11_G1_01_VIGENTE.json).


## RI-11 — estado operativo único (G6)

129/129 reservas levantadas exclusivamente para planificación; 129 obligaciones y cero aceptaciones funcionales. Todos los conteos y próximos grupos anteriores son históricos. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13 e implementación no iniciados. [Registro vigente G6](../especificacion/ux/RI11_G6_01_VIGENTE.json) · [Propagación final](../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md). La propagación alcanza exactamente los 14 casos ratificados G2/G4/G5/G6, sin cambio de estados de ejecución, grafo ni aceptación.

RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.

RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.

## HISTÓRICO — Estado S1.8 R2
M04 aceptada; consultar `especificacion/ux/RI11_S18_R2_DICTAMEN.md`. RI-11 abierto hasta ratificación RI11-S18-CIERRE-R2. Sin cambios de alcance ni estados de ejecución.

## Estado operativo definitivo RI11-S18-CIERRE-R2
RI-11/S1.8 cerrado exclusivamente en lo documental por RI11-S18-CIERRE-R2. M04 aceptada como limitación histórica; 129/129 reservas levantadas para planificación, 129 obligaciones vigentes, cero aceptaciones funcionales. WF-UX-08 abierto; RI-13 e implementación no iniciados ni autorizados. 64 unidades ejecutables, 159 bloqueos, 5 integraciones y tickets protegidos sin cambios. No repetir ratificaciones. Todo estado de fase anterior es histórico.
