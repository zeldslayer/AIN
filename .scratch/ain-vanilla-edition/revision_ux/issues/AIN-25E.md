# Imágenes Props y Decals (AIN-25E)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-25E  
Parent: AIN-25  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-23, AIN-19A

## Objective / Scope
Pareja Props/Decals con encuadre completo y origen intacto; preset Blender externo opcional.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P117–119. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/25-imagenes-no-viales.md)

## User Stories
- US-080: Como autor, quiero generar imágenes de props y decals desde referencias, para mantener apariencia real. **CA:** Imagen/malla/material/patrón/silueta fiable o entrada manual; desconocido no inventado; pareja por asset publicable.
- US-081: Como autor, quiero usar preset Blender externo opcional, para encuadrar objetos largos sin alterar origen. **CA:** Encuadre por extremos proyectados visibles y proporción de salida; poste, brazo y cabezales completos; origen/escala/transform intactos.

## Acceptance Tests
- AT-20: Auxiliar, señal/decal, brazo largo de semáforo | Plantilla pertinente, fuente conocida o pendiente, encuadre sin recorte/deformación/origen alterado; no W vial inventado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-080
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-25E.
- Historia original: Como autor, quiero generar imágenes de props y decals desde referencias, para mantener apariencia real.
- CA original: Imagen/malla/material/patrón/silueta fiable o entrada manual; desconocido no inventado; pareja por asset publicable.
- Decisiones de contraste: P53.
- UX candidatas según matriz: UX-95.
- Disposición y criterio propuesto: Conservar referencias fiables y ausencia explícita de apariencia desconocida.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-081
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-25E.
- Historia original: Como autor, quiero usar preset Blender externo opcional, para encuadrar objetos largos sin alterar origen.
- CA original: Encuadre por extremos proyectados visibles y proporción de salida; poste, brazo y cabezales completos; origen/escala/transform intactos.
- Decisiones de contraste: P134,P138.
- UX candidatas según matriz: UX-95.
- Disposición y criterio propuesto: Conservar preset externo sin transformar origen ni modelado automático.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-20
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Auxiliar, señal/decal, brazo largo de semáforo

- Resultado original: Plantilla pertinente, fuente conocida o pendiente, encuadre sin recorte/deformación/origen alterado; no W vial inventado.

- Propietario primario: AIN-25E.

- Decisiones de contraste: P29–P54,P116–P119.

- UX relacionadas (no equivalencia total): UX-69, UX-80, UX-94.

- US candidatas de matriz: US-062, US-075, US-077.

- Criterio consolidado: Seleccionar plantilla por familia; conservar encuadre, origen y desconocidos sin inventar W vial.

- Estado: propuesto; sin ejecución.

### RC-095
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-95, bloque 03123, UI-16; P117, P119; CV11,CV12.
- Propietario propuesto: AIN-25E; grupo AC-25; US candidatas: US-080, US-081; AT candidatos: —.
- Obligación: Vista previa simultánea de recursos gráficos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «abrir vistas previas de recursos», entonces se identifican simultáneamente sus referencias.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: P; detalle sujeto a contraste y ratificación material.

R6 vigente: RC-095 es responsabilidad principal de AIN-26A; esta unidad conserva integración específica Props/Decals. El propietario anterior arriba es histórico.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-080 (E)** — P53: imagen/malla/patrón/silueta fiable o entrada manual. Comprobación propuesta: Señal/decal con referencia y versión, desconocido no inventado; pareja de asset publicable.
- **US-081 (E)** — P134/P138: preset Blender externo opcional y no modelado automático. Comprobación propuesta: Encuadrar extremos proyectados, poste/brazo/cabezales completos; origen, escala y transform intactos.
- **AT-20 (P)** — P29–54/P116–119: caso transversal no certifica todos auxiliares. Comprobación propuesta: Auxiliar, señal/decal y brazo largo: plantilla pertinente, fuente conocida o pendiente, no recorte/deformación/W vial inventado.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **AT-20 — AIN-25E; R9 P, Parcial.** Conservar AT original auxiliar, señal/decal y brazo largo; plantilla aplicable, fuente conocida/pendiente y encuadre sin recorte/deformación/origen alterado; no inventar W vial ni convertir integración en certificación de familias. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#at-20).

