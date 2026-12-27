# 14: Alcance P101: coche, bici y lateralidad

**ID:** AIN-14 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-08 — Lanes, overlays, props e inspector nativo
**Contrato vinculante:** SPEC-001 §§4.4–4.5; WF-05/10; RESOLUCION_P101. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Consultar y aplicar reglas de alcance de circulación ordinaria, ciclismo y lado de circulación en candidatos; conservar observación cruda y diagnóstico.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-049** — Como autor, quiero usar carriles ordinarios sin Car Both único, para evitar configuración excluida. **CA:** P101.01 no permitido; caso Pit Lane fuente intacta; 2+1 alternancia longitudinal no reversibilidad temporal.
- [ ] **US-050** — Como autor, quiero diseñar ciclovías bilaterales/centrales/contraflujo, para cubrir configuraciones admisibles. **CA:** Dos lanes unidireccionales para doble sentido; Bicycle Both excluido; mediana sin serpentear dentro del segmento recto o curvo.
- [ ] **US-051** — Como autor, quiero representar coche+bici o bus+bici condicionado, para no ocultar conflictos de velocidad. **CA:** Preferir lane bici separado en franja compartida; bus+bici condiciones no inferidas; no prometer eliminar atascos.
- [ ] **US-052** — Como autor, quiero distinguir marcas ciclistas no funcionales, para evitar falsas prioridades. **CA:** Schutzstreifen funcional y bike box funcional excluidos; parada sobre bici visual con clipping; isla con desvío posterior excluida.
- [ ] **US-057** — Como autor, quiero registrar LHT/RHT como alcance, para no duplicar ni espejar sin evidencia. **CA:** Inversión por mapa, no segmento; no garantizar props/marcas correctos; espejo explícito y comprobable.

## Criterios adicionales ratificados / demo verificable

- [ ] Probar cada fila P101 asignada con estado y condición exactos; caso curva sin serpenteo, Car Both/Bicycle Both excluidos y marcas visuales sin prioridad.
- [ ] LHT/RHT se registra por mapa; espejo explícito con evidencia, sin inferir comportamiento de props/marcas.

## Escenarios AT a cargo

Sin AT primario; probar los CA propios y contribuir a escenarios integrados cuando corresponda.

AT a los que contribuye (sin duplicar propiedad): AT-09, AT-24.

## Filas vinculantes P101 a cargo

| ID | Estado | Regla / límite |
|---|---|---|
| P101.01 | No | Carril único Car Both ordinario excluido. |
| P101.05 | Condicionado | Inversión universal del mapa; no selección por tramo o zona. No inferir inversión correcta de cada prop o marca. |
| P101.06 | Sí | Alternancia longitudinal 2+1 / 1+2; no reversibilidad temporal. |
| P101.11 | Sí | Dos lanes ciclistas unidireccionales contiguos en un lateral. |
| P101.12 | No | Bicycle Both excluido por clipping; emplear dos lanes. |
| P101.13 | Sí | Ciclovía en mediana: sin serpenteo dentro de un segmento, sea recto o curvo. Sustituye interpretación anterior de solo segmentos rectos. |
| P101.14 | Sí | Contraflujo ciclista segregado. |
| P101.15 | Condicionado | Autos y bicicletas pueden compartir lane, con riesgo de atascos por diferencia de velocidad. Preferir lane ciclista propio, desplazado lateralmente en la franja compartida; contraflujo con lane propio. No prometer eliminación del atasco. |
| P101.16 | Condicionado | Carril mixto coche+bici; considerar limitación de 15, sin inferir condiciones adicionales. |
| P101.17 | No | Schutzstreifen funcional no admitido; motos consideradas vehículos. |
| P101.18 | Condicionado | Bus+bici; condiciones exactas no especificadas, no certificar permisos ni comportamiento por asset. |
| P101.19 | No | Bike box funcional no admitido; marca no implica prioridad. |
| P101.20 | Visual | Parada sobre ciclovía con clipping bicicletas/peatones; no anunciar prioridad funcional. |

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
