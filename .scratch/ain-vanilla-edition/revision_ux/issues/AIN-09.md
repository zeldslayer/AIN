# Proyección Ground y PW local por nivel (AIN-09)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-09  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-08A, AIN-08C, AIN-S04

## Objective / Scope
Editar C en Ground y comprobar proyección a niveles existentes, con PW local, diff y confirmación de adaptación, roles explícitos y huérfanos conservados.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/09-proyeccion.md)

## User Stories
- US-031: Como autor, quiero editar C exclusivamente en Ground, para mantener coherencia por elevación. **CA:** En Roads aplicables, cambio de C se proyecta automáticamente a niveles existentes del mismo asset; C bloqueada allí; no crear niveles nuevos.
- US-032: Como autor, quiero ajustar PW local simétrico y previsualizar adaptación, para preservar diferencias por nivel. **CA:** En Roads aplicables, PW>0 en todos; G/S≥1.5, autopista G/S=1.5; E/B/T sin mínimo numérico adicional; W=C+2PW recalculado.
- US-033: Como autor, quiero conservar parámetros compartidos por rol explícito, para evitar copias erróneas. **CA:** No emparejar por índice; campos consultados WF-05 compartidos; offsets, AI, speed, flags y props no se heredan por esa sola regla.
- US-064: Como autor, quiero resolver huérfanos tras cambios Ground, para no perder configuraciones locales. **CA:** Conservar pendiente de reasignación/eliminación explícita; impedir ficha final afectada hasta resolver.

## Acceptance Tests
- AT-04: PW E/B/T=0 y PW E/B/T positivo inferior a 1.5 | Cero error; positivo no error por mínimo de G/S, sin afirmar conexión.
- AT-06: Cambio C Ground con E/B existentes, PW local diferente | C y X coherentes; W local recalculado; no crear S/T ni tocar otro AS; diff PW explícito.
Contribuye a AT-08.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.

## Filas históricas P101
P101.35. Aplicar condiciones exactas de RESOLUCION_P101.md; no son decisiones UX.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-031
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-09.
- Historia original: Como autor, quiero editar C exclusivamente en Ground, para mantener coherencia por elevación.
- CA original: Cambio de C se proyecta automáticamente a niveles existentes del mismo asset; C bloqueada allí; no crear niveles nuevos.
- Decisiones de contraste: P54,P75.
- UX candidatas según matriz: UX-13, UX-32, UX-43, UX-56, UX-84.
- Disposición y criterio propuesto: Limitar propagación de C a niveles existentes del mismo asset vial; comparación visual posterior.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-032
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-09.
- Historia original: Como autor, quiero ajustar PW local simétrico y previsualizar adaptación, para preservar diferencias por nivel.
- CA original: PW>0 en todos; G/S≥1.5, autopista G/S=1.5; E/B/T sin mínimo numérico adicional; W=C+2PW recalculado.
- Decisiones de contraste: P54,P46,P75.
- UX candidatas según matriz: UX-13, UX-32, UX-43, UX-56, UX-84.
- Disposición y criterio propuesto: Limitar PW y ecuación a Roads; PW no interviene en cálculos de Quays/Flood Walls/Canals salvo evidencia.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-033
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-09.
- Historia original: Como autor, quiero conservar parámetros compartidos por rol explícito, para evitar copias erróneas.
- CA original: No emparejar por índice; campos consultados WF-05 compartidos; offsets, AI, speed, flags y props no se heredan por esa sola regla.
- Decisiones de contraste: P75,P115.
- UX candidatas según matriz: UX-13, UX-32, UX-43, UX-56, UX-84.
- Disposición y criterio propuesto: Mostrar parámetros compartidos y excepciones por elevación sin emparejar por índice.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-064
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-09.
- Historia original: Como autor, quiero resolver huérfanos tras cambios Ground, para no perder configuraciones locales.
- CA original: Conservar pendiente de reasignación/eliminación explícita; impedir ficha final afectada hasta resolver.
- Decisiones de contraste: P75,P115.
- UX candidatas según matriz: UX-13, UX-32, UX-43, UX-56, UX-84.
- Disposición y criterio propuesto: Mostrar excepción local y reasignación explícita en comparación de elevaciones.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-04
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: PW E/B/T=0 y PW E/B/T positivo inferior a 1.5

- Resultado original: Cero error; positivo no error por mínimo de G/S, sin afirmar conexión.

- Propietario primario: AIN-09.

- Decisiones de contraste: P46,P54,P75.

- UX relacionadas (no equivalencia total): UX-43, UX-84.

- US candidatas de matriz: US-031, US-032, US-033, US-064.

- Criterio consolidado: Limitar PW a Roads y elevaciones aplicables; no imponer mínimo G/S ni inferir conexión.

- Estado: propuesto; sin ejecución.

### AT-06
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Cambio C Ground con E/B existentes, PW local diferente

- Resultado original: C y X coherentes; W local recalculado; no crear S/T ni tocar otro AS; diff PW explícito.

- Propietario primario: AIN-09.

- Decisiones de contraste: P75,P115.

- UX relacionadas (no equivalencia total): UX-13, UX-32, UX-43, UX-56, UX-84.

- US candidatas de matriz: US-031, US-032, US-033, US-064.

- Criterio consolidado: Comparar cotas y excepciones locales entre elevaciones; no crear niveles ni propagar a otro AS.

- Estado: propuesto; sin ejecución.

### RC-013
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-13, bloque 01723, UI-08; P75, P115; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Comparación visual entre elevaciones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar dos elevaciones», entonces se muestran diferencias sin sobrescribir excepciones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-032
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-32, bloque 01856, UI-08; P75, P93; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Configuración global y excepciones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «cambiar configuración global con excepción local», entonces la excepción se conserva.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### RC-043
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-43, bloque 02034, UI-08; P75, P97; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Selección de elevaciones aplicables.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «seleccionar elevaciones aplicables», entonces no se crean configuraciones en niveles no aplicables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-056
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-56, bloque 02237, UI-08; P75, P115; CV01.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Comparación de dimensiones entre elevaciones.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «comparar cotas de dos elevaciones», entonces se muestran diferencias con unidades comunes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.

### RC-084
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-84, bloque 03020, UI-08; P75, P93, P136; CV14.
- Propietario propuesto: AIN-09; grupo AC-08; US candidatas: US-031, US-032, US-033, US-064; AT candidatos: —.
- Obligación: Configuración de superficies por elevación.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «configurar superficie en una elevación», entonces se conserva configuración de otras elevaciones.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

### P101.35
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.35 del anexo; conservar condición, exclusión y evidencia.

### RC-032 — Configuración global y excepciones: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Change shared setting; applicable local exception retained; show resulting difference

### RC-084 — Configuración de superficies por elevación: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Change applicable local surface; preserve other levels except explicitly required projection


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-031 — E**. P54/75 C en Ground solo Roads y niveles existentes. Caso propuesto: Editar C Ground, proyectar E/B existentes, no crear S/T ni tocar otro AS.
- **US-032 — E**. P46/54/75 PW local simétrico y W=C+2PW solo Road. Caso propuesto: G/S mínimo 1.5 y autopista G/S=1.5; E/B/T positivo sin mínimo adicional; diff explícito.
- **US-033 — P**. P75/115 casos necesitan correspondencia explícita de roles y excepciones, no índices. Caso propuesto: Reordenar lanes, preservar campos WF-05 compartidos por rol; offsets/AI/speed/flags/props no heredados solo por regla.
- **US-064 — E**. P75/115 conservar huérfano sin borrar y limitar bloqueo. Caso propuesto: Retirar anfitrión, mantener huérfano hasta reasignar/eliminar expresamente; impedir ficha afectada.
- **AT-04 — E**. P46/54/75 PW E/B/T cero error, positivo bajo 1.5 no por ese mínimo. Caso propuesto: Probar ambos valores y no certificar transición.
- **AT-06 — E**. P75/115 cambio C y PW local, W recalculado y diff. Caso propuesto: E/B existentes coherentes; otros AS/S/T intactos; no cambios locales ocultos.
- **RC-013 — E**. comparación entre elevaciones conserva excepciones P75. Caso propuesto: Vista de diferencias local/global, sin sobrescribir.
- **RC-032 — P**. RAT-03 excepción local no concede override global entre familias. Caso propuesto: Cambiar configuración compartida aplicable, conservar excepción válida y diff; no aplicar a auxiliar.
- **RC-043 — E**. niveles aplicables no creados automáticamente. Caso propuesto: Seleccionar conjunto existente, comprobar que nivel no aplicable sigue ausente.
- **RC-056 — P**. comparar unidades comunes no explicita referencia y cotas locales. Caso propuesto: Comparar C/PW/W por nivel y referencia, distinguir cambio proyectado de excepción local.
- **RC-084 — P**. RAT-03 superficie local no equivale independencia universal. Caso propuesto: Ajustar superficie aplicable y conservar demás salvo proyección explícita; mostrar evidencia/limitación.
- **P101.35 — E**. PW positivo E/B/T, sin mínimo nuevo ni garantía transición W/PW distintos. Caso propuesto: AT-04 y compatibilidad extremo por candidato; cero error, positivo no certificado.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P075 | RC-013, RC-056, US-033, RC-032 | [Condición P075](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p075) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P115: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p115).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-03 (US-015/031/032 → P54, P35–46)** — W/HW/PW/C, W=2HW=C+2PW y proyección vial se aplican solo a Roads donde corresponda. Los auxiliares tienen contratos propios; preservar CA histórico, AIN-03 protegido y referencias sin extender alcance. Localizadores del antecedente S1.5/S1.6: 19, 20, 186, 187.

### Condiciones de aceptación S1.2–S1.4

- **P075 (S1.2; RC-013 (R4_4_INDICE_COMPLETO.md:87), RC-056 (R4_4_INDICE_COMPLETO.md:90), US-033 (R4_4_INDICE_COMPLETO.md:83), RC-032 (R4_4_INDICE_COMPLETO.md:88).)** — Comparar Ground, Elevated, Bridge, Slope y Tunnel existentes con C compartido cuando corresponde, PW local, referencias, correspondencia explícita de roles (no por índices) y excepciones explícitas; diferenciar cambios proyectados y locales. La comparación no edita, elimina huérfanos ni sobrescribe excepciones; toda adaptación sigue reglas de proyección y confirmación vigentes, sin extender excepciones a otra familia. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p075).
- **P115 (S1.3; Scope/Acceptance Tests existentes)** — Comparar elevaciones mostrando diferencias mediante estados visuales según aplicabilidad; conservar proyección y datos originales. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p115).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-033 — AIN-09; R9 P, Total.** Roles, excepciones y comparación sin edición explícitos en P075; P115 conserva obligación visual adicional. P115 complementa visualización; preservar excepciones y roles; no algoritmo obligatorio. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-033).
- **RC-032 — AIN-09; R9 P, Total.** Excepciones locales y reglas de proyección, sin trasladar a otra familia. Excepción aplicable, no override universal. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-032).
- **RC-056 — AIN-09; R9 P, Total.** C/PW/referencia local y comparación no mutante. No extender C/PW/W a auxiliares. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-056).
- **RC-084 — AIN-09; R9 P, Parcial.** RAT-03: editar superficie local aplicable preservando otros niveles salvo proyección exigida; mostrar referencia/exceptuación por rol; no garantizar independencia universal. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#rc-084).

