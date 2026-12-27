# Matriz de familias y curaduría N/S/W (AIN-18)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-18  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-17, AIN-07B, AIN-07C, AIN-07D, AIN-07E

## Objective / Scope
Crear candidatos en cuatro divisiones, evaluar las 36 filas WF-10 y clasificar familias y variantes útiles, con motivo de descarte/diferimiento.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/18-familias.md)

## User Stories
- US-002: Como curador, quiero crear candidatos en las cuatro divisiones Roads, Auxiliary Networks, Props, Decals, para cubrir el alcance ratificado. **CA:** Las 36 filas de la matriz WF-10 son evaluables; piezas BuildingInfo no se fuerzan a PropInfo.
- US-009: Como curador, quiero priorizar Standard y variantes N/W útiles, para evitar producto cartesiano. **CA:** N/S/W contextual con evidencia, no por W total o número de carriles; no tripleta obligatoria.
- US-012: Como curador, quiero registrar candidatos, descartes y diferimientos, para conservar decisiones sin inflar catálogo. **CA:** Motivo visible; catálogo histórico 112 no se importa como aprobado; réplicas exactas JP y nuevas corsie IT diferidas.
- US-013: Como curador, quiero distinguir jerarquía real, clase constructiva y categoría UI, para clasificar sin confundir función y apariencia. **CA:** Avenue no equivale automáticamente a arterial; gravel no es tipo de lane.

## Acceptance Tests
- AT-09: Tabla P101 parametrizada (36 filas) | Estado/condición exactos, exclusiones y mod no nativo; caso ciclovía curva sin serpentear permitido y Bicycle Both excluido.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-002
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-18.
- Historia original: Como curador, quiero crear candidatos en las cuatro divisiones Roads, Auxiliary Networks, Props, Decals, para cubrir el alcance ratificado.
- CA original: Las 36 filas de la matriz WF-10 son evaluables; piezas BuildingInfo no se fuerzan a PropInfo.
- Decisiones de contraste: P54,P55,P56.
- UX candidatas según matriz: UX-17.
- Disposición y criterio propuesto: Crear candidatos de las familias ratificadas con contrato AI propio; no imponer geometría vial a auxiliares.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-009
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-18.
- Historia original: Como curador, quiero priorizar Standard y variantes N/W útiles, para evitar producto cartesiano.
- CA original: N/S/W contextual con evidencia, no por W total o número de carriles; no tripleta obligatoria.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-17.
- Disposición y criterio propuesto: No extender N/S/W a familias sin evidencia.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-012
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-18.
- Historia original: Como curador, quiero registrar candidatos, descartes y diferimientos, para conservar decisiones sin inflar catálogo.
- CA original: Motivo visible; catálogo histórico 112 no se importa como aprobado; réplicas exactas JP y nuevas corsie IT diferidas.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-17.
- Disposición y criterio propuesto: Conservar descartes y diferimientos históricos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-013
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-18.
- Historia original: Como curador, quiero distinguir jerarquía real, clase constructiva y categoría UI, para clasificar sin confundir función y apariencia.
- CA original: Avenue no equivale automáticamente a arterial; gravel no es tipo de lane.
- Decisiones de contraste: P31,P40,P55.
- UX candidatas según matriz: UX-17.
- Disposición y criterio propuesto: Separar clasificación por familia, perfil, función y acabado donde corresponda.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-09
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Tabla P101 parametrizada (36 filas)

- Resultado original: Estado/condición exactos, exclusiones y mod no nativo; caso ciclovía curva sin serpentear permitido y Bicycle Both excluido.

- Propietario primario: AIN-18.

- Decisiones de contraste: P92,P97,P164.

- UX relacionadas (no equivalencia total): UX-41, UX-58.

- US candidatas de matriz: US-090.

- Criterio consolidado: Conservar las 36 filas P101 sin añadir compatibilidad nativa no acreditada.

- Estado: propuesto; sin ejecución.

### RC-017
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-17, bloque 01723, UI-11; P78; -.
- Propietario propuesto: AIN-18; grupo AC-11; US candidatas: US-002, US-009, US-012, US-013; AT candidatos: —.
- Obligación: Búsqueda y filtros de propiedades.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «buscar una propiedad y aplicar filtro», entonces solo aparecen coincidencias aplicables.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.


## Ratificación WF-UX-08-RAT-01
- AIN-13 → AIN-18: integración obligatoria antes de aceptación AIN-32; no bloquea inicio. Verificar interoperabilidad mediante los criterios de ambas unidades y registrar evidencia de revisión exacta.
- AIN-15 → AIN-18: integración obligatoria antes de aceptación AIN-32; no bloquea inicio. Verificar interoperabilidad mediante los criterios de ambas unidades y registrar evidencia de revisión exacta.

### RC-017 — Búsqueda y filtros de propiedades: resolución del bloque B
Ratificación RAT-02/RAT-03 limitada a la disposición comunicada; contraste y caso candidato detallado en `especificacion/ux/BLOQUE_B_RC034.md`. Caso de contraste (detalles adicionales no ratificados): Search and filter applicable properties; no inapplicable match presented as applicable


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **US-002 (P)** — P54–56: cuatro divisiones y contrato AI propio. Comprobación propuesta: Crear candidato por familia ratificada; no forzar BuildingInfo a PropInfo ni módulos Road a auxiliares.
- **US-009 (E)** — P53: N/S/W contextual sin tripleta obligatoria. Comprobación propuesta: Candidato Standard y alternativa útil con evidencia; descartar variante redundante sin regla de ancho universal.
- **US-012 (E)** — P53: motivo de descarte/diferimiento, no importar 112 como aprobados. Comprobación propuesta: Registrar candidatos y diferimientos JP exacto e IT nuevas corsie sin promoverlos.
- **US-013 (P)** — P31/P40/P55: jerarquía real, clase y UI no agotan auxiliares. Comprobación propuesta: Avenue no implica arterial; gravel no es lane; perfil, función y acabado Canal separados.
- **AT-09 (E)** — P101: conservar resolución completa, no reabrir filas. Comprobación propuesta: Evaluar 36 filas con estado/condición, DLC/mod/visual/exclusión; curva mantiene offset, no serpentear; Bicycle Both excluido.
- **RC-017 (E)** — RAT-02/P78: búsqueda y filtros aplicables, algoritmo abierto. Comprobación propuesta: Buscar propiedad por familia; coincidencias no aplicables no se presentan como aplicables.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-04 (P38 → P183 y RAT-01)** — Contrato temprano de familia/AI en S01; curaduría posterior en AIN-18. S02/S05 dependen de S01; 07B/C/D/E de S02/S05. No reasignar CA, no agregar aristas ni ejecutar. Localizadores del antecedente S1.5/S1.6: 7, 10.
- **S16-06 (P101.13 histórica)** — Ciclovía central en mediana: segmento recto o curvo sin serpenteo, conservando offset. La antigua limitación solo rectas no es gate; no acreditar nodos, conexiones ni motor. Localizadores del antecedente S1.5/S1.6: 25, 82, 123.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-002 — AIN-18; R9 P, Parcial.** P54–56: conservar cuatro divisiones, 36 filas WF-10 y contrato familia/AI previo a implementación; BuildingInfo no forzado a PropInfo; no exigir módulos Road a auxiliares. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-002).
- **US-013 — AIN-18; R9 P, Parcial.** P31/P40/P55: mantener jerarquía nativa clase/AI/UI; separar perfil, función y equipamiento Quay, perfil, función y acabado Canal; Avenue no implica arterial, gravel no es lane. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-013).

