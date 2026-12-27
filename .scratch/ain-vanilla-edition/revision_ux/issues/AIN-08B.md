# Overlays y representación funcional (AIN-08B)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-08B  
Parent: AIN-08  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-08A, AIN-S05

## Objective / Scope
Tram+car superpuesto sin ancho adicional; símbolos reconocibles y capas separadas de render; AT-08 integrado también requiere 08C.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P70 P105–114. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/08-lanes-props.md)

## User Stories
- US-046: Como autor, quiero separar franjas físicas, lanes y overlays, para representar transporte compartido. **CA:** Tram+vehículo pueden superponerse con evidencia sin sumar ancho; capas y roles visibles.
- US-073: Como autor, quiero ver flechas grandes y siluetas reconocibles, para identificar funciones y modos. **CA:** Peatón, árbol, bus, coche, tram, trolley, monorail reconocibles sin cajas genéricas; apilar representación tram+vehículo compartida.
- US-074: Como autor, quiero activar/desactivar personas, cotas y overlays de edición, para inspeccionar sin contaminar imágenes. **CA:** Capas de editor no aparecen en PNG CS1; props ordinarios excluidos, distintivos conservados.

## Acceptance Tests
- AT-08: Lane de props y overlay tram+car | Sin aumento W, huella y anfitrión; huérfano retenido y bloquea ficha afectada.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-046
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-08B.
- Historia original: Como autor, quiero separar franjas físicas, lanes y overlays, para representar transporte compartido.
- CA original: Tram+vehículo pueden superponerse con evidencia sin sumar ancho; capas y roles visibles.
- Decisiones de contraste: P105,P106.
- UX candidatas según matriz: UX-29, UX-36, UX-50, UX-55.
- Disposición y criterio propuesto: Mostrar capas física y funcional independientes; conservar superposición acreditada.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-073
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-08B.
- Historia original: Como autor, quiero ver flechas grandes y siluetas reconocibles, para identificar funciones y modos.
- CA original: Peatón, árbol, bus, coche, tram, trolley, monorail reconocibles sin cajas genéricas; apilar representación tram+vehículo compartida.
- Decisiones de contraste: P112,P113.
- UX candidatas según matriz: UX-04, UX-05, UX-08, UX-09, UX-24.
- Disposición y criterio propuesto: Conservar siluetas reconocibles; paleta semántica vinculada a calzadas sin HEX definitivos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-074
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-08B.
- Historia original: Como autor, quiero activar/desactivar personas, cotas y overlays de edición, para inspeccionar sin contaminar imágenes.
- CA original: Capas de editor no aparecen en PNG CS1; props ordinarios excluidos, distintivos conservados.
- Decisiones de contraste: P105,P106,P110,P111.
- UX candidatas según matriz: UX-04, UX-05, UX-08, UX-09, UX-24.
- Disposición y criterio propuesto: Capas de geometría, función y apariencia independientes; zoom y escala de editor no contaminan exportación.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-08
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Lane de props y overlay tram+car

- Resultado original: Sin aumento W, huella y anfitrión; huérfano retenido y bloquea ficha afectada.

- Propietario primario: AIN-08B.

- Decisiones de contraste: P103,P105,P122,P152.

- UX relacionadas (no equivalencia total): UX-40, UX-50, UX-52.

- US candidatas de matriz: US-046, US-047, US-063, US-068.

- Criterio consolidado: Conservar huella y anfitrión; anclajes coincidentes mantienen identidad y referencia de coordenadas.

- Estado: propuesto; sin ejecución.


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-046 — E**. P105–106 separa franjas, lanes y overlays; superposición acreditada. Caso propuesto: Tram+car con misma huella, W constante; separar capas y roles.
- **US-073 — E**. P112–113 símbolos reconocibles, no cajas; no HEX definitivo. Caso propuesto: Identificar los siete modos/elementos enumerados y apilar tram+vehículo; prueba visual sin colores fijos.
- **US-074 — P**. P105–111 exportación sin contaminación de zoom, precisión/exageración; CA solo capas. Caso propuesto: Alternar overlays, cotas/personas/zoom; PNG CS1 conserva contrato nativo, props distintivos únicamente.
- **AT-08 — E**. P103/105/122/152 integra 08A/08C; ancho, anfitrión y huérfano explícitos. Caso propuesto: Overlay tram+car y prop lane no suman W; huérfano guardable bloquea solo ficha afectada.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-074 — AIN-08B; R9 P, Parcial.** Exportar PNG CS1 sin overlays ni efectos de zoom/exageración/precisión; conservar distintivos y exclusión de props ordinarios según CA. Comparar misma revisión con ajustes visuales distintos sin exigir píxel idéntico. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-074).

