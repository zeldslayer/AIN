# Familias, AI y variantes (AIN-S01)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-S01  
Parent: SPEC-001  
Status: closed  
Authorization: owner-accepted-AIN-S01.7-no-new-execution  
Dependencies: AIN-03

## Objective / Scope
Discriminar las cinco familias sin obligar parámetros viales a auxiliares; una identidad AS común. Gate: contratos familia/AI con evidencia.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P54–56 P67 P136 P183. Contratos UX sintetizados, pendientes de cotejo literal. Unidad transversal nueva; no altera 01/02.

## User Stories
Sin US histórica primaria; criterio propio de capacidad en Scope; no se inventan nuevos IDs US.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)


## Precisión semántica vigente — bloque C
Fuentes: P54–56, P65–67; CONTRATO_MODELO_DOMINIO.md y contratos especializados según aplicabilidad.

Obligación: Cinco editores con lógica propia, cuatro divisiones, identidad AS común, familia/AI/shader independientes.

Comprobación propuesta: Seleccionar cada familia y comprobar aplicabilidad de campos sin convertir auxiliar en Road; conservar identidad al navegar.

No autoriza implementación. Las notas históricas de propuesta no invalidan decisiones ratificadas; la evidencia nativa sigue pendiente cuando corresponda.


## WF-UX-08 — R3-A, contraste semántico vigente

E suficiente documentalmente; P precisión; D evidencia nativa; casos candidatos, no ejecutados. RAT-02/03 prevalecen sobre estados históricos P. No ampliar ratificación.

- **— capacidad propia (sin ID nuevo) — P** (P54–56,65,67,136,183). caso de selección de familia no demuestra independencia de equipos de cálculo, división/familia/AI/shader. Caso propuesto: Cambiar familia entre las cinco manteniendo AS; comprobar campos aplicables y lógica por familia; cambiar shader sin reclasificar familia ni AI; no aplicar W/PW/C vial a auxiliares; composición de servicios comunes.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P067 | Scope existente (contribución local) | [Condición P067](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p067) |
| P101 | Scope existente (contribución local) | [Condición P101](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p101) |
| P163 | Scope existente (contribución local) | [Condición P163](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p163) |


## RI-11/S1.3 — complemento de aceptación documental

Complementa Scope y Acceptance Tests existentes exclusivamente en el ámbito de esta unidad. No modifica propietarios, dependencias, gates ni autorización.

- P136: [condición de aceptación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p136).


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-02 (P30 → 03599 y P34–39)** — Flood Walls y Canals son familias independientes de Quays, no Quays terrestres. HW conserva semántica P45 donde aplique; no inferir PW ni evidencia AI. Fences sigue quinto editor por P54. Localizadores del antecedente S1.5/S1.6: 10.
- **S16-03 (US-015/031/032 → P54, P35–46)** — W/HW/PW/C, W=2HW=C+2PW y proyección vial se aplican solo a Roads donde corresponda. Los auxiliares tienen contratos propios; preservar CA histórico, AIN-03 protegido y referencias sin extender alcance. Localizadores del antecedente S1.5/S1.6: 10.
- **S16-04 (P38 → P183 y RAT-01)** — Contrato temprano de familia/AI en S01; curaduría posterior en AIN-18. S02/S05 dependen de S01; 07B/C/D/E de S02/S05. No reasignar CA, no agregar aristas ni ejecutar. Localizadores del antecedente S1.5/S1.6: 10, 16.

### Condiciones de aceptación S1.2–S1.4

- **P067 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Comparar dos familias con el mismo control/servicio compuesto: reutilizar infraestructura, mantener reglas y resultados de cálculo propios del editor; no aplicar fórmulas W/HW/PW/C de Roads a auxiliares. Verificar el contrato de cinco familias sin imponer motor único. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p067).
- **P101 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Reutilizar componentes gráficos comunes entre las cinco familias donde proceda, comprobando que cada una mantiene su motor/reglas geométricas específicos y no se exige un motor común; un cambio de vista de familia no traslada fórmulas viales. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p101).
- **P163 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Recorrer producción de las cinco familias (Roads, Quays, Flood Walls, Canals, Fences) con contratos, lógica y parámetros propios en cada etapa aplicable; componentes/servicios comunes no imponen reglas incompatibles ni fórmulas Road a auxiliares. Preservar datos desconocidos, gates de familia/AI y producción manual. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p163).
- **P136 (S1.3; Scope/Acceptance Tests existentes)** — Registrar Family, AI y Shader independientemente; no deducir automáticamente una propiedad de otra. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_3_CRITERIOS.md#p136).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **Capacidad sin ID S01 — AIN-S01; R9 P, Parcial.** P54–56/P136: conservar cuatro divisiones y cinco editores, contratos familia/AI antes de geometría auxiliar; mantener AI y shader independientes. Comprobar que seleccionar otra familia no reutiliza sus cálculos ni modifica recursos ajenos. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#capacidad-sin-id-s01).


## Ratificación del contrato S01 (2026-12-28)

D01 Sí, D02 A, D03 Sí y S01-CA01–10 aprobados en el [Issue #4](https://github.com/zeldslayer/AIN/issues/4). Véase [contrato y plan](../../../../especificacion/ux/AIN-S01_CONTRATO_PLAN.md). Criterios locales del Scope, sin IDs US/AT nuevos. Estado y autorización permanecen not-started / not-authorized; no iniciar código sin aprobación expresa posterior.

## AIN-S01.7 — cierre integral candidato

Aceptación expresa del propietario; CA01–CA10 en el alcance ratificado y con las reservas RD01–RD04, VM-S01.03 NO_OBSERVABLE_UI y F03 preservadas. Véase [acta](../../../../especificacion/ux/AIN-S01_CIERRE.md). El estado closed del árbol candidato sólo es operativo tras PQA sucesor PASS en ambos sistemas y fusión autorizada. No certifica CS1 ni editores/producción posteriores. AIN-04 no iniciado; no se autorizan dependientes. Los estados de planificación anteriores son históricos.
