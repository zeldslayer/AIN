# Tipologías, superficies, bordillos y Y local (AIN-06)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-06  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-03, AIN-S01

## Objective / Scope
Elegir tipología y material de una sección y observar desnivel y separadores reales en las vistas y ficha.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P102 P122; Z vertical; no cambiar código ahora. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/06-superficies-y.md)

## User Stories
- US-027: Como autor, quiero seleccionar tipología con bordillo, autopista, gravel o pavimentada sin bordillo, para separar sección y superficie. **CA:** Material y tipología independientes de zoning/familia; PW fijo autopista solo donde aplica.
- US-028: Como autor, quiero ver bordillos y alturas físicas, para entender el desnivel real. **CA:** h ordinaria fija 0.15; acera/mediana elevada Z0, calzada/parking/mediana pintada −0.15; bici Z0; no convertir a VerticalOffset nativo.
- US-029: Como autor, quiero distinguir superficie sin bordillo y gravel, para mantener representación correcta. **CA:** Autopista y pavimentada sin bordillo base Z0; gravel superficie completa Z0, dos carriles ordinarios; >2 documentado.
- US-030: Como autor, quiero usar separadores ciclistas y medianas físicas o pintadas, para representar su función real. **CA:** Separador físico ocupa ancho; mediana pintada no lane; marca lineal no aumenta W.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-027
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-06.
- Historia original: Como autor, quiero seleccionar tipología con bordillo, autopista, gravel o pavimentada sin bordillo, para separar sección y superficie.
- CA original: Material y tipología independientes de zoning/familia; PW fijo autopista solo donde aplica.
- Decisiones de contraste: P54.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar tipologías viales y ámbito PW.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-028
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-06.
- Historia original: Como autor, quiero ver bordillos y alturas físicas, para entender el desnivel real.
- CA original: h ordinaria fija 0.15; acera/mediana elevada Y0, calzada/parking/mediana pintada −0.15; bici Y0; no convertir a VerticalOffset nativo.
- Decisiones de contraste: P122.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Sustituir Y vertical por Z vertical en CA; conservar alturas y VerticalOffset separado.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-029
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-06.
- Historia original: Como autor, quiero distinguir superficie sin bordillo y gravel, para mantener representación correcta.
- CA original: Autopista y pavimentada sin bordillo base Y0; gravel superficie completa Y0, dos carriles ordinarios; >2 documentado.
- Decisiones de contraste: P122.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Sustituir Y0 por Z0 en CA; conservar superficies y excepciones.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-030
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-06.
- Historia original: Como autor, quiero usar separadores ciclistas y medianas físicas o pintadas, para representar su función real.
- CA original: Separador físico ocupa ancho; mediana pintada no lane; marca lineal no aumenta W.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar ocupación física y marcas sin doble conteo.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.


## Ratificación WF-UX-08-RAT-01
- AIN-S04 → AIN-06: integración obligatoria antes de aceptación AIN-32; no bloquea inicio. Verificar interoperabilidad mediante los criterios de ambas unidades y registrar evidencia de revisión exacta.


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-027 — E**. P54 separa tipología, material, familia y zoning; PW autopista solo aplicable. Caso propuesto: Seleccionar bordillo/gravel/autopista/sin bordillo; material y zoning independientes.
- **US-028 — P**. CA Y vertical es histórico, sustituido por P122; altura física no es VerticalOffset nativo. Caso propuesto: Bordillo ordinario 0.15 m, acera/mediana elevada Z0, calzada/parking/mediana pintada Z−0.15, bici Z0; preservar campo nativo.
- **US-029 — P**. mismo conflicto de eje P122. Caso propuesto: Autopista y sin bordillo Z0, gravel superficie Z0; dos lanes ordinarios, >2 documentado; sin migrar offsets.
- **US-030 — E**. P53 separador físico ocupa ancho, pintado/marca no añade lane ni W. Caso propuesto: Comparar ancho físico y representación de separador pintado sin duplicar W.

## RI-11/S1.2 — complemento de aceptación documental vigente

Se incorporan por referencia normativa las condiciones individuales indicadas del anexo [RI11_S1_2_CRITERIOS.md](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md). Aplicar la parte correspondiente al criterio o Scope de esta unidad; no sustituir el criterio original, reasignar propietarios ni incorporar criterios ajenos. No se autoriza implementación ni se declara prueba ejecutada. Mantener estados, dependencias y gates vigentes.

| Obligación ratificada | Criterio propio complementado (o alcance existente) | Condición y control de aceptación |
|---|---|---|
| P122 | US-028, US-029 | [Condición P122](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122) |



## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-01 (P12/P102 → P122, 05166)** — X transversal, Y longitudinal, Z vertical; XZ sección, XY planta, YZ perfil. En referencias geométricas históricas Y0 significa Z0; conservar magnitudes, no convertir offsets nativos, raw XYZ, ejes OBJ ni código. No acreditar aceptación geométrica. Localizadores del antecedente S1.5/S1.6: 16, 49, 60, 63, 87, 88.

### Condiciones de aceptación S1.2–S1.4

- **P122 (S1.2; US-028 (R4_4_INDICE_COMPLETO.md:53), US-029 (R4_4_INDICE_COMPLETO.md:54).)** — Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige. [Fuente y ratificación](../../../../especificacion/ux/RI11_S1_2_CRITERIOS.md#p122).

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-028 — AIN-06; R9 P, Total.** Ejes sustituidos y altura física distinta de VerticalOffset. P122 prevalece; no migrar raw ni reinterpretar VerticalOffset. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-028).
- **US-029 — AIN-06; R9 P, Total.** Ejes y plano vigente, sin migrar raw. P122 prevalece; no universalizar número de lanes. **Estado:** Remisión documental; prueba futura del criterio existente. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-029).

