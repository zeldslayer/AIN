# 15: Alcance P101: transporte, DLC y control

**ID:** AIN-15 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-10 — Adaptación de paradas, vegetación y rodadura; AIN-14 — Alcance P101: coche, bici y lateralidad
**Contrato vinculante:** SPEC-001 §§4.4–4.5; WF-05/10 P100–101; RESOLUCION_P101 íntegra. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Configurar BRT, plataformas bus/tram, acceso peatonal, restricciones y edificios, con dependencias específicas y límites funcionales consultables.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-011** — Como curador, quiero distinguir DLC de autoría, servicio, recurso y ejecución, para publicar requisitos correctos. **CA:** DLC específicos por asset y edificio; desconocido distinto de ninguno; filtro base game solo acreditado.
- [ ] **US-053** — Como autor, quiero crear BRT con plataforma central y sobrepaso separado, para representar configuraciones útiles. **CA:** Acceso peatonal y puertas compatibles; bahía y carril adyacente; no sobrepaso dinámico en mismo lane; COSAC genérico no réplica.
- [ ] **US-054** — Como autor, quiero representar bus/tram/trolley/taxi según permisos, para evitar atribuciones nativas falsas. **CA:** Bus-only nativo, plataforma bus/tram admitida; taxi-only, bus+taxi exclusivo y trolley-only fuera depósito requieren TM:PE.
- [ ] **US-055** — Como autor, quiero registrar acceso peatonal restringido y emergencias, para documentar condiciones DLC. **CA:** Plazas & Promenades con políticas de distrito y variantes de transporte específicas; fuera de zona especial restricciones mediante TM:PE.
- [ ] **US-056** — Como autor, quiero documentar manejos de conexiones y prioridad, para separar geometría y control de tráfico. **CA:** Managed lanes, incorporación selectiva, auxiliar en nodo TM:PE; bus-priority con giro requiere mod+nodos; bahía emergencia funcional no admitida.
- [ ] **US-058** — Como autor, quiero distinguir red y edificio requerido, para no anunciar servicio inexistente. **CA:** Peaje funcional y parada taxi especializada requieren edificio; DLC específico pendiente si no se conoce.

## Criterios adicionales ratificados / demo verificable

- [ ] Probar filas P101 asignadas y conservar estados exactos; la tabla parametrizada completa se verifica en AIN-18, cuando todos los comportamientos requeridos estén disponibles.
- [ ] Distinguir DLC autoría/servicio/recurso/ejecución, mod opcional/esencial, edificio requerido y visual; desconocido no equivale a ninguno.
- [ ] Núcleo sin mods obligatorios; exclusión de función esencial no nativa, sin atribuir automatismos por geometría.

## Escenarios AT a cargo

Sin AT primario; probar los CA propios y contribuir a escenarios integrados cuando corresponda.

AT a los que contribuye (sin duplicar propiedad): AT-09, AT-13, AT-24.

## Filas vinculantes P101 a cargo

| ID | Estado | Regla / límite |
|---|---|---|
| P101.02 | Condicionado | Plazas & Promenades; emergencias pueden circular. No inferir acceso general de coches. |
| P101.03 | TM:PE | Acceso restringido fuera de zona peatonal especial. |
| P101.04 | TM:PE | Restricciones por categoría vehicular. |
| P101.07 | TM:PE | Conexiones de incorporación selectivas con barrera; geometría admisible sin prometer control nativo. |
| P101.08 | TM:PE | Conexiones funcionales de carriles auxiliares en nodos. |
| P101.09 | TM:PE | Managed lanes y conexiones selectivas. |
| P101.10 | No | Bahía de emergencia funcional no admitida. |
| P101.21 | TM:PE | Taxi-only. |
| P101.22 | TM:PE | Bus+taxi exclusivo requiere TM:PE; bus-only nativo. |
| P101.23 | Condicionado | Parada taxi especializada es edificio con DLC, no carretera. Identificar DLC exacto cuando se seleccione edificio; no afirmar dependencia no confirmada. |
| P101.24 | Mod + nodos | Bus-priority con giro de coches requiere manejo de nodos y mod; no dar por resuelto automáticamente. |
| P101.25 | Sí | BRT con plataforma central y acceso peatonal. |
| P101.26 | Sí | Acceso por puertas al lado de plataforma BRT; verificar vehículo concreto si corresponde. |
| P101.27 | Condicionado | Carril/bahía de parada y carril adyacente de sobrepaso; no adelantamiento dinámico en mismo lane ni detección automática de bus detenido. |
| P101.28 | Sí | Plataforma compartida bus/tranvía, incluida parada. |
| P101.29 | TM:PE | Trolebús exclusivo fuera de depósito. |
| P101.31 | Condicionado | Plazas & Promenades: reglas fijas mediante políticas de distrito; buses y tranvías solo en variantes específicas con Bus Lanes o Tram Tracks, sin líneas de bus en calle peatonal simple. Workshop + TM:PE permite control granular según configuración; no prometer en vanilla. Mantener separación entre servicio, emergencia y transporte. |
| P101.32 | Edificio requerido | Peaje funcional necesita edificio; network sola no cobra. |

## Dependencia documental / límites
DLC/edificio y condiciones de candidato concretos solo acreditados por evidencia; solicitar fuente puntual si falta.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
