# Regeneración selectiva (AIN-26C)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-26C  
Parent: AIN-26  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-26B, AIN-24, AIN-25A, AIN-25B, AIN-25C, AIN-25D, AIN-25E

## Objective / Scope
Preview y regeneración selectiva individual/lote; override excepcional trazable, tamaño nativo.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P119 P161. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/26-revisiones-regeneracion.md)

## User Stories
- US-082: Como autor, quiero previsualizar y regenerar imágenes individuales o por lotes, para mantener salidas vigentes. **CA:** Preview a tamaño nativo, revisión de plantilla/fuente/asset, aviso de obsolescencia y override excepcional trazable.
Contribuye a US-097.

## Acceptance Tests
- AT-21: Editar título sin efecto geométrico y cambiar geometría/plantilla | Invalidar solo salidas/criterios afectados, conservar revisión publicada y overrides trazables.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-082
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-26C.
- Historia original: Como autor, quiero previsualizar y regenerar imágenes individuales o por lotes, para mantener salidas vigentes.
- CA original: Preview a tamaño nativo, revisión de plantilla/fuente/asset, aviso de obsolescencia y override excepcional trazable.
- Decisiones de contraste: P119,P161.
- UX candidatas según matriz: UX-18, UX-98, UX-102.
- Disposición y criterio propuesto: Comparar revisiones y regenerar selectivamente salidas obsoletas; conservar override trazable.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### AT-21
Fuente: `../../../../especificacion/ux/COTEJO_AT_024.md` (P101: anexo histórico).

- Caso original: Editar título sin efecto geométrico y cambiar geometría/plantilla

- Resultado original: Invalidar solo salidas/criterios afectados, conservar revisión publicada y overrides trazables.

- Propietario primario: AIN-26C.

- Decisiones de contraste: P119,P135,P160–P161.

- UX relacionadas (no equivalencia total): UX-18, UX-98, UX-102.

- US candidatas de matriz: US-082, US-097.

- Criterio consolidado: Invalidar solo recursos/verificaciones dependientes; conservar revisión publicada y comparar revisiones identificadas.

- Estado: propuesto; sin ejecución.

### RC-098
Fuente: `../../../../especificacion/ux/REQUISITOS_COMPLEMENTARIOS_RC104.md` (P101: anexo histórico).

- Origen: UX-98, bloque 03123, UI-12; P119, P161; CP15.
- Propietario propuesto: AIN-26C; grupo AC-26; US candidatas: US-082, US-097; AT candidatos: —.
- Obligación: Regeneración selectiva de recursos.
- Aceptación propuesta: Dado un candidato o recurso de contexto aplicable con estado inicial registrado, cuando se realiza la acción «modificar recurso dependiente», entonces se identifica qué regenerar sin invalidar recursos independientes.
- Control negativo: conservar identidad y datos ajenos a la operación; no presentar como verificado un resultado sin evidencia.
- Estado: C; respaldo conceptual; pendiente auditoría del ticket.


## Contraste R3-D — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3D_Contraste_Vistas_Publicacion_Produccion.md`. E/P/D según informe R3-D, casos candidatos no ejecutados; ratificaciones vigentes prevalecen.

- **US-082 (P)** — P119/P161: regeneración individual/lote solo dependientes, override trazable. Comprobación propuesta: Preview 109×100/492×147 con revisión de modelo/plantilla/fuente; regenerar obsoleto, conservar override excepcional y registro.
- **AT-21 (E)** — P119/P135/P160–161: cambio título vs geometría vs plantilla. Comprobación propuesta: Invalidar salidas/criterios dependientes según contenido; publicada intacta y override rastreable.
- **RC-098 (E)** — P119/P161: regeneración selectiva y dependencia. Comprobación propuesta: Modificar recurso, identificar solo salidas relacionadas; conservar otros archivos/versiones.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-082 — AIN-26C; R9 P, Independiente.** P119/P161: regeneración individual/lote de dependientes exclusivamente; preservar referencias no afectadas y override excepcional versionado/trazable; preview no es regeneración y no imponer algoritmo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-082).

