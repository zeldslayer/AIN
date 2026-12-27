# Pilares Elevated y Bridge (AIN-12A)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-12A  
Parent: AIN-12  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-09, AIN-S02

## Objective / Scope
Registrar apoyos E/B con bounds, huella, colisión y gálibo separados; no umbral universal.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P150. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/12-apoyos-monorrail.md)

## User Stories
- US-041: Como autor, quiero seleccionar soporte E/B por espacio y contexto, para diseñar puentes y viaductos. **CA:** Central, pareado, pórtico, cabezal y estribo; bounds no prueban huella, colisión ni gálibo; cables/arcos según contexto sin umbral inventado.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-10.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-041
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-12A.
- Historia original: Como autor, quiero seleccionar soporte E/B por espacio y contexto, para diseñar puentes y viaductos.
- CA original: Central, pareado, pórtico, cabezal y estribo; bounds no prueban huella, colisión ni gálibo; cables/arcos según contexto sin umbral inventado.
- Decisiones de contraste: P150.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Distinguir soporte físico de Pillar y Middle Pillar nativos.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-041 — P**. P150 separar soporte físico y campos nativos Pillar/Middle Pillar. Caso propuesto: Registrar central/pareado/pórtico/estribo/cabezal y bounds/huella/colisión/gálibo fuentes separadas; no derivar por ancho ni umbral.

## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P150: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p150).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Condiciones de aceptación S1.2–S1.4

- **P150 (S1.3; Scope/Acceptance Tests existentes)** — Distinguir estructuras físicas de soporte y referencias nativas Pillar/Middle Pillar; no asumir equivalencia automática. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p150).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-041 — AIN-12A; R9 P, Parcial.** P150 incorporada: separar geometría de soporte físico y Pillar/Middle Pillar nativos; conservar configuraciones CA; bounds no certifican huella/colisión/gálibo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-041).

