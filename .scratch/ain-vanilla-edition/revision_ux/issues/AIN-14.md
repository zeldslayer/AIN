# Alcance P101: coche, bici y lateralidad (AIN-14)
> Vigencia S1.7: aplicar el complemento normativo al final de este ticket; textos de CA original y casos históricos no prevalecen sobre sustituciones expresas.

ID: AIN-14  
Parent: SPEC-001  
Status: not-started  
Authorization: not-authorized  
Dependencies: AIN-08A

## Objective / Scope
Consultar y aplicar reglas de alcance de circulación ordinaria, ciclismo y lado de circulación en candidatos; conservar observación cruda y diagnóstico.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
SPEC-001 v1.0; adenda UX si aplicable. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/14-p101-car-bici.md)

## User Stories
- US-049: Como autor, quiero usar carriles ordinarios sin Car Both único, para evitar configuración excluida. **CA:** P101.01 no permitido; caso Pit Lane fuente intacta; 2+1 alternancia longitudinal no reversibilidad temporal.
- US-050: Como autor, quiero diseñar ciclovías bilaterales/centrales/contraflujo, para cubrir configuraciones admisibles. **CA:** Dos lanes unidireccionales para doble sentido; Bicycle Both excluido; mediana sin serpentear dentro del segmento recto o curvo.
- US-051: Como autor, quiero representar coche+bici o bus+bici condicionado, para no ocultar conflictos de velocidad. **CA:** Preferir lane bici separado en franja compartida; bus+bici condiciones no inferidas; no prometer eliminar atascos.
- US-052: Como autor, quiero distinguir marcas ciclistas no funcionales, para evitar falsas prioridades. **CA:** Schutzstreifen funcional y bike box funcional excluidos; parada sobre bici visual con clipping; isla con desvío posterior excluida.
- US-057: Como autor, quiero registrar LHT/RHT como alcance, para no duplicar ni espejar sin evidencia. **CA:** Inversión por mapa, no segmento; no garantizar props/marcas correctos; espejo explícito y comprobable.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Evidencia de contrato y donantes aplicables antes de fijar comportamiento; probar dominio/aplicación/persistencia/UI/integración según frontera de la capacidad. Registrar RED/GREEN y regresiones cuando se autorice. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.

## Filas históricas P101
P101.01, P101.05, P101.06, P101.11, P101.12, P101.13, P101.14, P101.15, P101.16, P101.17, P101.18, P101.19, P101.20. Aplicar condiciones exactas de RESOLUCION_P101.md; no son decisiones UX.


## Incorporación documental WF-UX-08 (propuesta, no autorización)

### US-049
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-14.
- Historia original: Como autor, quiero usar carriles ordinarios sin Car Both único, para evitar configuración excluida.
- CA original: P101.01 no permitido; caso Pit Lane fuente intacta; 2+1 alternancia longitudinal no reversibilidad temporal.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar exclusión Car Both y distinción temporal.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-050
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-14.
- Historia original: Como autor, quiero diseñar ciclovías bilaterales/centrales/contraflujo, para cubrir configuraciones admisibles.
- CA original: Dos lanes unidireccionales para doble sentido; Bicycle Both excluido; mediana sin serpentear dentro del segmento recto o curvo.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar Bicycle Both excluido y trazado de mediana.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-051
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-14.
- Historia original: Como autor, quiero representar coche+bici o bus+bici condicionado, para no ocultar conflictos de velocidad.
- CA original: Preferir lane bici separado en franja compartida; bus+bici condiciones no inferidas; no prometer eliminar atascos.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar condiciones de uso compartido sin promesas de tráfico.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-052
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-14.
- Historia original: Como autor, quiero distinguir marcas ciclistas no funcionales, para evitar falsas prioridades.
- CA original: Schutzstreifen funcional y bike box funcional excluidos; parada sobre bici visual con clipping; isla con desvío posterior excluida.
- Decisiones de contraste: P53.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Conservar distinción marca visual y función.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### US-057
Fuente: `../../../../especificacion/ux/COTEJO_US_097.md` (P101: anexo histórico).

- Propietario histórico en revisión UX: AIN-14.
- Historia original: Como autor, quiero registrar LHT/RHT como alcance, para no duplicar ni espejar sin evidencia.
- CA original: Inversión por mapa, no segmento; no garantizar props/marcas correctos; espejo explícito y comprobable.
- Decisiones de contraste: P25,P142.
- UX candidatas según matriz: sin enlace histórico directo.
- Disposición y criterio propuesto: Driving Side independiente; distinguir inversión funcional, reflexión física, mesh y orientación nativa.
- Vigencia: conservar historia y CA originales salvo corrección explícita anterior; las ampliaciones no son autorización de ejecución.

### P101.01
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.01 del anexo; conservar condición, exclusión y evidencia.

### P101.05
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.05 del anexo; conservar condición, exclusión y evidencia.

### P101.06
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.06 del anexo; conservar condición, exclusión y evidencia.

### P101.11
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.11 del anexo; conservar condición, exclusión y evidencia.

### P101.12
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.12 del anexo; conservar condición, exclusión y evidencia.

### P101.13
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.13 del anexo; conservar condición, exclusión y evidencia.

### P101.14
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.14 del anexo; conservar condición, exclusión y evidencia.

### P101.15
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.15 del anexo; conservar condición, exclusión y evidencia.

### P101.16
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.16 del anexo; conservar condición, exclusión y evidencia.

### P101.17
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.17 del anexo; conservar condición, exclusión y evidencia.

### P101.18
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.18 del anexo; conservar condición, exclusión y evidencia.

### P101.19
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.19 del anexo; conservar condición, exclusión y evidencia.

### P101.20
Fuente: `../../../../catalogo/RESOLUCION_P101.md` (P101: anexo histórico).

Aplicar literalmente fila P101.20 del anexo; conservar condición, exclusión y evidencia.


## WF-UX-08 — R3-B, contraste semántico vigente

Los textos históricos se conservan; las correcciones P122, P101 y RAT-03 gobiernan. E suficiente documentalmente; P precisión; D evidencia nativa. Casos analíticos candidatos, no ejecutados; no nueva autorización.

- **US-049 — E**. P101.01/06 ordinario Car Both excluido, alternancia longitudinal no temporal. Caso propuesto: Preservar Pit Lane fuente; distinguir 2+1 de reversión temporal.
- **US-050 — E**. P101.11–14 dos unidireccionales y mediana sin serpenteo recto o curvo. Caso propuesto: Verificar doble lateral, central y contraflujo segregado; no Bicycle Both.
- **US-051 — P**. P101.15/16 exige conservar limitación 15 como consideración, fuente/unidad no inventadas. Caso propuesto: Separar lane bici preferido, mixto condicionado con constancia de riesgo; bus+bici no acreditado por defecto.
- **US-052 — E**. P101.17/19/20 marca visual no función; clipping explicado. Caso propuesto: No prioridad por bike box ni Schutzstreifen funcional; parada sobre bici visual y sin promesa de prioridad.
- **US-057 — P**. P25/142 separan Driving Side, reflexión física, inversión funcional, mesh y orientación nativa. Caso propuesto: Registrar LHT/RHT por mapa, no por tramo; verificar explícitamente espejo y no garantizar marca/prop.
- **P101.01 — E**. exclusión ordinaria Car Both ya refleja US-049. Caso propuesto: Rechazar candidato ordinario de lane único Both, preservar donante.
- **P101.05 — E**. inversión por mapa no por tramo, sin garantía prop/marca. Caso propuesto: Cambiar contexto Driving Side y registrar componentes que requieren comprobación.
- **P101.06 — E**. alternancia 2+1/1+2 longitudinal no reversibilidad temporal. Caso propuesto: Dos secciones longitudinales, no prometer control dinámico de dirección.
- **P101.11 — E**. dos lanes unidireccionales contiguos en un lateral. Caso propuesto: Registrar ambos sentidos separados físicamente/funcionalmente.
- **P101.12 — E**. Bicycle Both excluido por clipping. Caso propuesto: Proponer dos lanes unidireccionales, no certificar Both.
- **P101.13 — E**. offset transversal constante sin serpenteo recto o curvo; sustituye solo recta. Caso propuesto: Comparar trayectoria de mediana en recta y curva sin desvío dentro segmento.
- **P101.14 — E**. contraflujo segregado. Caso propuesto: Identificar lane ciclista propio y dirección opuesta.
- **P101.15 — E**. coche+bici condicionado, preferir lane propio en franja y contraflujo propio. Caso propuesto: Registrar riesgo atasco por velocidades distintas, no garantizar solución.
- **P101.16 — P**. considerar limitación 15; US-051 no la menciona; unidad/condición solo si acreditada. Caso propuesto: Registrar consideración literal y fuente sin convertirla en regla universal.
- **P101.17 — P**. US-052 excluye Schutzstreifen funcional pero no conserva motos como vehículos. Caso propuesto: Marcar exclusión y conservar clasificación de motos; marca no habilita prioridad.
- **P101.18 — D**. bus+bici condiciones exactas no especificadas. Caso propuesto: Registrar compatibilidad como pendiente por asset, no inferir permisos.
- **P101.19 — E**. bike box funcional no admitido. Caso propuesto: Marca opcional visual no prueba prioridad.
- **P101.20 — E**. parada sobre ciclovía visual con clipping. Caso propuesto: Advertir cruce bici/peatón y no anunciar prioridad funcional.


## RI-11/S1.7 — complemento normativo consolidado

Las condiciones se aplican solo al criterio/Scope del propietario ya existente; los escenarios analíticos no adquieren autoridad independiente. No se acredita ejecución, se conservan gates, obligaciones originales, R8/R9 y 33 D. Las sustituciones prevalecen solo en el ámbito explícito; los textos incompatibles anteriores son antecedentes, no CA operativos.

### Sustituciones aplicables

- **S16-06 (P101.13 histórica)** — Ciclovía central en mediana: segmento recto o curvo sin serpenteo, conservando offset. La antigua limitación solo rectas no es gate; no acreditar nodos, conexiones ni motor. Localizadores del antecedente S1.5/S1.6: 20, 53, 120, 163, 172.

### Disposiciones R9 — obligaciones y evidencia pendiente

- **US-051 — AIN-14; R9 P, Independiente.** P101.15/16/18: preferir lane ciclista propio, riesgo de atasco mixto; conservar referencia literal a limitación del caso 15 sin inventar magnitud ni unidad; bus+bici condicionado. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-051).
- **US-057 — AIN-14; R9 P, Parcial.** P25/P101.05: Driving Side del mapa independiente de las cuatro operaciones P142; conservar espejo explícito; no afirmar inversión de props/marcas ni selección por tramo. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#us-057).
- **P101.16 — AIN-14; R9 P, Independiente.** Conservar literalmente «considerar limitación de 15» y remitir a caso 15 coche+bici; riesgo atasco y preferencia lane propio; no convertir 15 en umbral ni inventar unidad. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10116).
- **P101.17 — AIN-14; R9 P, Independiente.** Schutzstreifen funcional excluido; motos consideradas vehículos. No atribuir prioridad a una marca ni deducir función nativa de representación. **Estado:** Residuo documental dispuesto como obligación vigente, sin certificación funcional. Obligación original vigente; caso no autónomo. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10117).
- **P101.18 — AIN-14; R9 D, Independiente.** Bus+bici condicionado; evidencia por prefab/lane, categoría de usuarios, entorno y comportamiento observado; condiciones exactas desconocidas, no prometer permiso. **Estado:** Evidencia técnica delimitada, pendiente de ejecución; preservar desconocidos. Conservar obligación aplicable; no afirmar comportamiento sin evidencia. [Disposición y evidencia](../../../../especificacion/ux/RI11_S1_5_DISPOSICION_CONSOLIDADA.md#p10118).



## Complemento RI-11 — propagación final ratificada

### Propagación RI-11 — P101.18

RI11-G2-01/D; levantamiento exclusivo para planificación. Aplicar íntegramente la disposición del caso homónimo en [propagación final](../../../../especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md).

Evidencia residual: Verificar categorías, tipos, geometría y circulación; compartido condicionado.. Propietario, dependencias y aceptación funcional sin cambios.
