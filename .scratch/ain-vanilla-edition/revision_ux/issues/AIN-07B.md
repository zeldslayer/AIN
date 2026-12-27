# Editor Quays (AIN-07B)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-07B  
Parent: AIN-07  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-S02, AIN-S05, AIN-07A

## Objective / Scope
Crear sección Quay con contrato propio; Half Width/Corner Radius según observación, no PW ni fórmula vial; validar AI y Bridge shader antes de inferencias.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P54 P56 P104 P163. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/07-biblioteca-auxiliar.md)

## User Stories
- US-062: Como autor, quiero diseñar redes auxiliares de barreras, vallas, muros o pantallas, para publicar complementos independientes. **CA:** Un nivel, W<8 admisible, PW y modularidad vial no aplican; sin rangos nuevos inventados.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.
Contribuye a AT-03.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-062
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-07B.
- Historia original: Como autor, quiero diseñar redes auxiliares de barreras, vallas, muros o pantallas, para publicar complementos independientes.
- CA original: Un nivel, W<8 admisible, PW y modularidad vial no aplican; sin rangos nuevos inventados.
- Decisiones de contraste: P29,P34,P35,P39,P54,P55.
- UX candidatas según matriz: UX-69.
- Disposición y criterio propuesto: Incorporar familias auxiliares con contratos propios; no universalizar un nivel o W<8 a nuevas familias sin evidencia.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.


## Precisión semántica vigente — bloque C
Fuentes: P29–33, P39, P43–46, P50; CONTRATO_MODELO_DOMINIO.md y contratos especializados según aplicabilidad.

Obligación: Quay: perfil, función y equipamiento separados; Half Width como Corner Radius; PW conservado sin cálculo. Circulación peatonal/ciclista condicionada; equipamiento industrial contemplado.

Comprobación propuesta: Editar perfil y equipamiento independientemente; comprobar que PW no altera geometría y que circulación no acreditada queda pendiente.

No autoriza implementación. Las notas históricas de propuesta no invalidan decisiones ratificadas; la evidencia nativa sigue pendiente cuando corresponda.


## Contraste R3-C — precisión documental (no autoriza ejecución)

Fuente: `../../../../especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md`. Las obligaciones ratificadas prevalecen sobre notas históricas de propuesta; los casos siguientes no son pruebas ejecutadas. E/P/D según informe R3-C.

- **US-062 (P)** — P29–33/P39/P43–46/P50/P54: CA genérico no sustituye contrato Quay. Comprobación propuesta: Separar perfil, función y equipamiento; HW como Corner Radius, PW raw no calculado; circulación peatonal/ciclista condicionada, industrial contemplado; Bridge referencia.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P163 | Scope existente (contribución local) | [Condición P163](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p163) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-02 (P30 → 03599 y P34–39)** — Flood Walls y Canals son familias independientes de Quays, no Quays terrestres. HW conserva semántica P45 donde aplique; no inferir PW ni evidencia AI. Fences sigue quinto editor por P54. Localizadores del antecedente S1.5/S1.6: 10.
- **S16-03 (US-015/031/032 → P54, P35–46)** — W/HW/PW/C, W=2HW=C+2PW y proyección vial se aplican solo a Roads donde corresponda. Los auxiliares tienen contratos propios; preservar CA histórico, AIN-03 protegido y referencias sin extender alcance. Localizadores del antecedente S1.5/S1.6: 10, 19.
- **S16-04 (P38 → P183 y RAT-01)** — Contrato temprano de familia/AI en S01; curaduría posterior en AIN-18. S02/S05 dependen de S01; 07B/C/D/E de S02/S05. No reasignar CA, no agregar aristas ni ejecutar. Localizadores del antecedente S1.5/S1.6: 7, 10.

### Condiciones de aceptación S1.2–S1.4

- **P163 (S1.2; Scope existente (L9–10; colaboración de alcance).)** — Recorrer producción de las cinco familias (Roads, Quays, Flood Walls, Canals, Fences) con contratos, lógica y parámetros propios en cada etapa aplicable; componentes/servicios comunes no imponen reglas incompatibles ni fórmulas Road a auxiliares. Preservar datos desconocidos, gates de familia/AI y producción manual. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p163).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-062 — AIN-07B; R9 P, Parcial.** P29–33/P39/P43–46/P50/P54: Quay independiente; perfil/función/equipamiento (industrial incluido), peatón/bici condicionado; HW Corner Radius, PW raw sin cálculo salvo evidencia, Bridge referencia no exclusiva. No universalizar restricción W o nivel. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-062).

