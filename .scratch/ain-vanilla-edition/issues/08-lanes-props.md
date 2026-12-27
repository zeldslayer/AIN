# 08: Lanes, overlays, props e inspector nativo

**ID:** AIN-08 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-05 — Secciones no zonables, rampas y uniformidad; AIN-06 — Tipologías, superficies, bordillos y Y local; AIN-07 — Biblioteca de piezas, barreras y red auxiliar
**Contrato vinculante:** SPEC-001 §§4.2–4.3,4.5–4.7; WF-05 §§10–11; WF-08; WF-20 §§14,16–19. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Editar roles, lane y overlay de tram+car y lane de props bajo demanda en una sección; visualizar modos, flechas y capas y consultar propiedades nativas sin crear ancho extra.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-046** — Como autor, quiero separar franjas físicas, lanes y overlays, para representar transporte compartido. **CA:** Tram+vehículo pueden superponerse con evidencia sin sumar ancho; capas y roles visibles.
- [ ] **US-047** — Como autor, quiero editar parámetros de lane y categorías, para generar ficha manual exacta. **CA:** Tipo, vehículos, dirección, X, width, VerticalOffset, speed, selectores y Allow Connect cuando documentados; Mixed no inferido.
- [ ] **US-063** — Como autor, quiero añadir lane auxiliar de props bajo demanda, para representar mobiliario real. **CA:** No sumar ancho; múltiples props, X/Y/Z, giro, repetición, flags, lane anfitrión; huella preserva paso útil.
- [ ] **US-068** — Como autor, quiero registrar speed por lane y velocidad real por separado, para no confundir unidades. **CA:** 50 km/h→1.0 nominal; guardar unidad original y conversión exacta; no inferir límite legal de diseño.
- [ ] **US-073** — Como autor, quiero ver flechas grandes y siluetas reconocibles, para identificar funciones y modos. **CA:** Peatón, árbol, bus, coche, tram, trolley, monorail reconocibles sin cajas genéricas; apilar representación tram+vehículo compartida.
- [ ] **US-074** — Como autor, quiero activar/desactivar personas, cotas y overlays de edición, para inspeccionar sin contaminar imágenes. **CA:** Capas de editor no aparecen en PNG CS1; props ordinarios excluidos, distintivos conservados.

## Criterios adicionales ratificados / demo verificable

- [ ] Guardar tipo, vehículos, selectores, flags y Allow Connect acreditados; X/width, offsets y velocidad separados de cota física.
- [ ] Mostrar múltiples props, anfitrión, huella, X/Y/Z, giro/repetición; superposición y lane auxiliar sin sumar W.
- [ ] Mostrar siluetas diferenciables de todos los modos y controles de overlays; AT-08 huérfanos se completa con AIN-09; aislamiento de render nativo se completa con AIN-23/24.

## Escenarios AT a cargo

- [ ] **AT-08** — Lane de props y overlay tram+car. Resultado: Sin aumento W, huella y anfitrión; huérfano retenido y bloquea ficha afectada. Contribuyen AIN-09. La parte integrada posterior se verifica al completar AIN-09 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-05, AT-06, AT-24.

## Dependencia documental / límites
Para enums/flags concretos usar WF-05 y observaciones originales cuando falten; no inventar permisos.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
