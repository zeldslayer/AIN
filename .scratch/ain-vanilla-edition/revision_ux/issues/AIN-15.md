# Alcance P101: transporte, DLC y control (AIN-15)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-15  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-10, AIN-14

## Objective / Scope
Configurar BRT, plataformas bus/tram, acceso peatonal, restricciones y edificios, con dependencias específicas y límites funcionales consultables.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/15-p101-transporte.md)

## User Stories
- US-011: Como curador, quiero distinguir DLC de autoría, servicio, recurso y ejecución, para publicar requisitos correctos. **CA:** DLC específicos por asset y edificio; desconocido distinto de ninguno; filtro base game solo acreditado.
- US-053: Como autor, quiero crear BRT con plataforma central y sobrepaso separado, para representar configuraciones útiles. **CA:** Acceso peatonal y puertas compatibles; bahía y carril adyacente; no sobrepaso dinámico en mismo lane; COSAC genérico no réplica. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.
- US-054: Como autor, quiero representar bus/tram/trolley/taxi según permisos, para evitar atribuciones nativas falsas. **CA:** Bus-only nativo, plataforma bus/tram admitida; taxi-only, bus+taxi exclusivo y trolley-only fuera depósito requieren TM:PE.
- US-055: Como autor, quiero registrar acceso peatonal restringido y emergencias, para documentar condiciones DLC. **CA:** Plazas & Promenades con políticas de distrito y variantes de transporte específicas; fuera de zona especial restricciones mediante TM:PE.
- US-056: Como autor, quiero documentar manejos de conexiones y prioridad, para separar geometría y control de tráfico. **CA:** Managed lanes, incorporación selectiva, auxiliar en nodo TM:PE; bus-priority con giro requiere mod+nodos; bahía emergencia funcional no admitida.
- US-058: Como autor, quiero distinguir red y edificio requerido, para no anunciar servicio inexistente. **CA:** Peaje funcional y parada taxi especializada requieren edificio; DLC específico pendiente si no se conoce.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.

## Filas históricas P101
P101.02, P101.03, P101.04, P101.07, P101.08, P101.09, P101.10, P101.21, P101.22, P101.23, P101.24, P101.25, P101.26, P101.27, P101.28, P101.29, P101.31, P101.32. Aplicar condiciones exactas de RESOLUCION_P101.md; no son decisiones UX.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-011
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como curador, quiero distinguir DLC de autoría, servicio, recurso y ejecución, para publicar requisitos correctos.
- CA original: DLC específicos por asset y edificio; desconocido distinto de ninguno; filtro base game solo acreditado.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar distinción de dependencias; complementar inventario en producción.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-053
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como autor, quiero crear BRT con plataforma central y sobrepaso separado, para representar configuraciones útiles.
- CA original: Acceso peatonal y puertas compatibles; bahía y carril adyacente; no sobrepaso dinámico en mismo lane; COSAC genérico no réplica. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar BRT genérico y sobrepaso separado.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-054
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como autor, quiero representar bus/tram/trolley/taxi según permisos, para evitar atribuciones nativas falsas.
- CA original: Bus-only nativo, plataforma bus/tram admitida; taxi-only, bus+taxi exclusivo y trolley-only fuera depósito requieren TM:PE.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar permisos y dependencias mod acreditadas.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-055
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como autor, quiero registrar acceso peatonal restringido y emergencias, para documentar condiciones DLC.
- CA original: Plazas & Promenades con políticas de distrito y variantes de transporte específicas; fuera de zona especial restricciones mediante TM:PE.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar condiciones DLC y distrito.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-056
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como autor, quiero documentar manejos de conexiones y prioridad, para separar geometría y control de tráfico.
- CA original: Managed lanes, incorporación selectiva, auxiliar en nodo TM:PE; bus-priority con giro requiere mod+nodos; bahía emergencia funcional no admitida.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar distinción geometría/control y dependencias mod.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-058
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-15.
- Historia original: Como autor, quiero distinguir red y edificio requerido, para no anunciar servicio inexistente.
- CA original: Peaje funcional y parada taxi especializada requieren edificio; DLC específico pendiente si no se conoce.
- Decisiones de contraste: P26,P27.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Diseñar Embedded Buildings independientemente de su asignación a Networks; conservar dependencias de servicio.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### P101.02
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.02 del anexo; conservar condición, exclusión y evidencia.

### P101.03
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.03 del anexo; conservar condición, exclusión y evidencia.

### P101.04
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.04 del anexo; conservar condición, exclusión y evidencia.

### P101.07
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.07 del anexo; conservar condición, exclusión y evidencia.

### P101.08
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.08 del anexo; conservar condición, exclusión y evidencia.

### P101.09
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.09 del anexo; conservar condición, exclusión y evidencia.

### P101.10
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.10 del anexo; conservar condición, exclusión y evidencia.

### P101.21
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.21 del anexo; conservar condición, exclusión y evidencia.

### P101.22
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.22 del anexo; conservar condición, exclusión y evidencia.

### P101.23
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.23 del anexo; conservar condición, exclusión y evidencia.

### P101.24
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.24 del anexo; conservar condición, exclusión y evidencia.

### P101.25
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.25 del anexo; conservar condición, exclusión y evidencia.

### P101.26
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.26 del anexo; conservar condición, exclusión y evidencia.

### P101.27
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.27 del anexo; conservar condición, exclusión y evidencia.

### P101.28
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.28 del anexo; conservar condición, exclusión y evidencia.

### P101.29
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.29 del anexo; conservar condición, exclusión y evidencia.

### P101.31
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.31 del anexo; conservar condición, exclusión y evidencia.

### P101.32
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.32 del anexo; conservar condición, exclusión y evidencia.


## Ratificación WF-UX-08-RAT-01
- AIN-15 → AIN-18: integración obligatoria antes de aceptación AIN-32; no bloquea inicio. Verificar interoperabilidad mediante los criterios de ambas unidades y registrar evidencia de revisión exacta.


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-011 — E**. P53 DLC autoría/servicio/recurso/ejecución por asset/edificio, desconocido distinto de ninguno. Caso propuesto: Registrar requisito y evidencia; filtro base game solo acreditado.
- **US-053 — E**. P101.25–27 BRT genérico plataforma/puertas/peatón/adelantamiento separado. Caso propuesto: Bahía y carril adyacente; no adelantamiento dinámico en mismo lane. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.
- **US-054 — E**. P101.21/22/28/29 bus-only nativo y exclusividades mod. Caso propuesto: Distinguir plataforma común bus/tram, taxi-only, bus+taxi exclusivo y trolley-only fuera depósito.
- **US-055 — P**. P101.02/31 exige variantes concretas Bus Lanes/Tram Tracks y emergencia, no acceso general. Caso propuesto: Caso calle peatonal simple sin líneas bus; caso variante autorizada, distrito/políticas/DLC; fuera TM:PE.
- **US-056 — E**. P101.07–10/24 control selectivo TM:PE y nodos, bahía emergencia no admitida. Caso propuesto: Geometría dibujable no equivale a control de tráfico funcional.
- **US-058 — P**. P27 independencia Embedded Buildings no explícita en CA red/edificio. Caso propuesto: Registrar edificio independiente, luego asignación a red; peaje/taxi necesita edificio, DLC exacto desconocido si no acreditado.
- **P101.02 — D**. Plazas & Promenades emergencia condicionada, no coches generales. Caso propuesto: Registrar DLC/distrito/variante y distinguir emergencia de circulación general.
- **P101.03 — E**. restricción fuera zona peatonal especial TM:PE. Caso propuesto: Marcar dependencia mod y no atribuir al núcleo vanilla.
- **P101.04 — E**. restricciones por categoría requieren TM:PE. Caso propuesto: Mostrar requisito por función, no afirmar permiso por forma de lane.
- **P101.07 — E**. incorporación selectiva con barrera requiere TM:PE para control. Caso propuesto: Geometría admisible; conexión selectiva registrada como dependencia.
- **P101.08 — E**. conexión funcional de auxiliar en nodo requiere TM:PE. Caso propuesto: Separar lane auxiliar de control del nodo.
- **P101.09 — E**. managed lanes y conexiones selectivas TM:PE. Caso propuesto: Registrar limitación explícita, no clasificar función como nativa.
- **P101.10 — E**. bahía emergencia funcional excluida. Caso propuesto: No promover a candidato funcional ni generar por defecto.
- **P101.21 — E**. Taxi-only TM:PE. Caso propuesto: Identificar función y dependencia.
- **P101.22 — E**. bus+taxi exclusivo TM:PE; bus-only nativo. Caso propuesto: Comparar ambos candidatos distinguiendo dependencia sin extrapolar.
- **P101.23 — D**. parada taxi especializada edificio DLC exacto por identificar. Caso propuesto: Registrar edificio requerido y DLC desconocido hasta selección acreditada.
- **P101.24 — E**. Bus-priority con giro mod+nodos. Caso propuesto: Documentar geometría y control por separado.
- **P101.25 — E**. BRT plataforma central con acceso peatonal. Caso propuesto: Comprobar representación de plataforma y acceso, no prueba circulación.
- **P101.26 — D**. puertas lado plataforma, por vehículo concreto. Caso propuesto: Comparar vehículo documentado con lado de acceso; no inferir todos. **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.
- **P101.27 — E**. carril/bahía y sobrepaso adyacente, no adelantamiento dinámico. Caso propuesto: Dos lanes separados y función limitada.
- **P101.28 — E**. plataforma compartida bus/tram incluida parada. Caso propuesto: Registrar ambos modos y stop Ground, sin sumar ancho por duplicado.
- **P101.29 — E**. trolebús exclusivo fuera depósito requiere TM:PE. Caso propuesto: Distinguir depósito vs red ordinaria.
- **P101.31 — P**. US-055 debe distinguir política de distrito, simple vs Bus Lanes/Tram Tracks, servicio/emergencia/transporte. Caso propuesto: Registrar variante específica; fuera configuración vanilla no prometer granularidad sin TM:PE.
- **P101.32 — E**. peaje funcional requiere edificio; network no cobra sola. Caso propuesto: Candidato red sin edificio no promocionado como peaje funcional.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-055 — AIN-15; R9 P, Independiente.** P101.02/31: separar política distrital, calle simple y variantes Bus Lanes/Tram Tracks; servicio/emergencia/transporte distintos; no generalizar acceso ni control granular vanilla. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-055).
- **US-058 — AIN-15; R9 P, Independiente.** P27/P101.23/32: edificio requerido para peaje funcional y parada taxi especializada; diseño/producción del Embedded Building independiente de asignación a red; DLC específico solo acreditado. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-058).
- **P101.02 — AIN-15; R9 D, Independiente.** Regla condicionada Plazas & Promenades; evidencia futura identificar DLC, política de distrito/variante y observar permiso emergencia frente a coche general; sin prueba no certificar caso concreto. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10102).
- **P101.23 — AIN-15; R9 D, Independiente.** Parada taxi especializada es edificio DLC, no carretera; evidencia de edificio identificado, DLC y asignación correspondiente antes de declarar dependencia; DLC exacto pendiente. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10123).
- **P101.26 — AIN-15; R9 D, Independiente.** Acceso por puertas al lado de plataforma BRT; acreditar modelo concreto de vehículo, orientación y lado de puerta/acceso; no inferir compatibilidad de todos. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10126). **HISTÓRICO en la restricción sustituida; criterio operativo:** RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.
- **P101.31 — AIN-15; R9 P, Independiente.** Reglas fijas de distrito y variantes Bus Lanes/Tram Tracks; sin bus en calle peatonal simple; Workshop + TM:PE solo control granular según configuración, no vanilla; separar servicio/emergencia/transporte. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10131).



## Complemento RI-11 — propagación final ratificada

### Propagación RI-11 — P101.02

RI11-G2-01/C; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: Verificar variante, política, categorías y circulación.. Propietario, dependencias y aceptación funcional sin cambios.

### Propagación RI-11 — P101.23

RI11-G2-01/E; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: Identificar edificio, revisión, asignación y prueba funcional.. Propietario, dependencias y aceptación funcional sin cambios.

### Propagación RI-11 — P101.26

RI11-G2-01/F-R2; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: Verificar configuración de carriles, paradas, conectividad peatonal y embarque/desembarque; sin requisito de modelo o puertas.. Propietario, dependencias y aceptación funcional sin cambios.

RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.
