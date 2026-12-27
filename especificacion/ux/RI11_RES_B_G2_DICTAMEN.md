# RI-11 — opción B / G2: carriles, paradas, DLC y acceso

RI-11 ABIERTO; C01 RI11-RES-01 aprobado; no cierre, RI-13, juego ni implementación. Base G3/G1/G5 cba86c192a800212546d0da11dc9372f79ff900e17aaf2ecc8a63b560522947d.

## Resultado

G2 6/6 contrastadas; 28/33 D y 28/129 reservas revisadas individualmente (21,71 %). 0 D levantadas; quedan 5 D y 96 P por revisar en opción B. 33 D y 96 P permanecen vigentes. P101.23 tiene nueva evidencia positiva del DLC de referencia, no de la asignación final.

## Evidencia comprobada

- addons.zip idéntico al adjunto del proyecto: 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7. 761 prefabs, 4.385 lanes. Se cotejan 14 donantes, 119 lanes; recuento por prefab exacto. 761 DLC None raw, no prueba de ausencia; 4.385 Direction=FinalDirection, no prueba de inversión por mapa.
- Scan acotado de sentido opuesto produce 1 donante (index89). No acredita universalidad ni permiso. VehicleType no contiene Bus; no confundir categorías y tipos. Lane 4 del Small 4 Lane Road with Bus Lanes es TransportVehicle/Car; las categorías parciales CS07 no se convierten en máscara efectiva.
- Medium Road Tram: lanes 2/3 StopType Tram, 10 None; E/B/S/T de esa familia sin StopType diferente de None. Exportación no contiene StopOffset, CenterPlatform, ni categorías. CS07/CS08 se citan únicamente según WF05 §§10–11; no se han recuperado bytes de capturas. P164 preserva incertidumbre.
- Fuentes primarias externas registradas con fecha, URL, localizador y paráfrasis acotada en RI11_RES_B_G2_EVIDENCIA.json: G2-W01 Taxi Stand After Dark (anuncio 2015); G2-W02 reglas generales peatonales/emergencia (diario 2022); G2-W03 variantes tram/bus/bici y DLC. No prueban operación específica del candidato ni autorizan implementar.
- Fuentes normativas locales: catalogo/RESOLUCION_P101.md, catalogo/PENDIENTES_P101.md (preguntas históricas), nativo/INVESTIGACION_WF05.md §§10–11, PropertiesC L55–69, RI11_S1_5_DISPOSICION_CONSOLIDADA.md.

## Dictamen individual

### RC-055 — AIN-08A
- Condición vigente: Combinación de lane, sentido principal/excepción y usuarios, prefab/AI y observación de soporte nativo; distinguir permiso documentado de representación, no invertir mesh.
- Evidencia: Master_v2 L91: Twoway Bus Only Expressway Connection, index89 RoadAI. Lanes L561–562 idx1/2 TransportVehicle Car Forward; L565 idx5 Vehicle Car Backward. Búsqueda determinista de RoadAI con Vehicle/Car exacto en un único F/B y otro Vehicle o TransportVehicle opuesto produce un caso. Small 3 Lane 1 Way Road with Bike L1263–1266 y 3 lane 1 Way Road with Bus lane L823–825 tienen mismo sentido. PropertiesC 59–65 y WF05 §10.1 distinguen categoría de tipo. P101.14–15 permiten contraflujo ciclista segregado como alcance.
- Dictamen: Donante con sentidos raw diferenciados acreditado, pero ni Vehicle/Car implica tráfico general ni TransportVehicle implica usuarios concretos. No se demuestra contraflujo funcional de bici ni inversión de mesh.
- Evidencia faltante: Export de selectores con categorías concretas por lane y AI/build, sentido principal funcional y excepción, contexto LHT/RHT, prueba de circulación/permiso y que representación no muta mesh.
- Recomendación: Mantener dirección funcional por lane separada de permisos y geometría, sin deducir sentido principal por nombre o categoría ausente.
- Disposición: mantener D y propietario; sin nueva decisión normativa.

### US-048 — AIN-10
- Condición vigente: Medium Road Tram: identificar prefab y lane, captura de Stop Offset/Center Platform y raw si disponible; cotejar 2/3 0/true y 10 0/false como antecedentes candidatos, no generalizar ni heredar paradas.
- Evidencia: Master_v2 L275 idx273 Medium Road Tram RoadAI y enlaces E/B/S/T. Lanes L1382–1383 idx2/3 peatonales X−0,8/+0,8, W1, StopType Tram, idx10 L1390 Vehicle Tram X+3,1 W3, StopType None. WF05 §11 conserva CS08 0/true para 2/3 y CS07 0/false para 10, sin capturas originales en ZIP. Cuatro variantes E/B/S/T sin StopType distinto de None en volcado.
- Dictamen: Identidad y StopType corroborados; Stop Offset/Center Platform no exportados. Confirmaciones históricas válidas en alcance, no nuevas capturas; reservar evidencia por lane y revisión.
- Evidencia faltante: Capturas originales o export versionado de StopOffset/CenterPlatform de esos lanes, revisión y nivel; no extender 0/true a otros ni paradas a E/B/S/T.
- Recomendación: No equiparar ausencia exportada con false o cero; mantener regla ratificada de paradas Ground y datos contextualizados.
- Disposición: mantener D y propietario; sin nueva decisión normativa.

### P101.02 — AIN-15
- Condición vigente: Regla condicionada Plazas & Promenades; evidencia futura identificar DLC, política de distrito/variante y observar permiso emergencia frente a coche general; sin prueba no certificar caso concreto.
- Evidencia: Resolución P101.02/31. G2-W02 confirma acceso peatonal/ciclista y excepción emergencia, no coches ordinarios; puntos de servicio para mayoría de vehículos de carga/servicio. Small Pedestrian Street 01 (master L596, lanes 3314–3321) AI PedestrianZoneRoadAI y VehicleType Car; variante bus-only L632 RoadAI, lanes 3602–3607. WF05 §10.1 documenta categorías CS07 del lane4 bus-only. G2-W03 documenta variante tranvía con DLC doble.
- Dictamen: Alcance general y DLC Plazas & Promenades respaldados oficialmente; VehicleType Car no contradice permiso restringido; None DLC raw no prueba ausencia. Política, configuración concreta y circulación observada no acreditadas.
- Evidencia faltante: Identificar variante, DLC, área y política, categorías y prueba comparativa emergencia vs coche ordinario, dejando servicios y transporte como contextos separados.
- Recomendación: No prometer acceso general ni extrapolar permiso del lane especial a todas las calles.
- Disposición: mantener D y propietario; sin nueva decisión normativa.

### P101.18 — AIN-14
- Condición vigente: Bus+bici condicionado; evidencia por prefab/lane, categoría de usuarios, entorno y comportamiento observado; condiciones exactas desconocidas, no prometer permiso.
- Evidencia: Resolución P101.18 condicionada. WF05 §10.1 CS07 Small 4 Lane Road with Bus Lanes lane4 (L421) TransportVehicle/Car; selector Mixed incluye Bicycle entre categorías visibles, no prueba permiso. Large Wide Tram Road Bikes Bus L1873–1878 separa Bicycle de Tram/TransportVehicle Car que comparten posición; G2-W03 confirma combinación de tipos en carretera, no mismo lane bus+bici.
- Dictamen: Ningún VehicleType en TSV contiene Bus, por tanto búsqueda literal no puede excluir combinación por categoría. Donante con vías de bici y bus no acredita uso del mismo lane ni exclusión tráfico general.
- Evidencia faltante: Capturas de categorías completas por lane, AI/revisión, separación o coincidencia real de geometría, condiciones y circulación Bus/Bicycle vs coche general.
- Recomendación: Conservar condicionado, no convertir convivencia en mismo prefab en permiso compartido.
- Disposición: mantener D y propietario; sin nueva decisión normativa.

### P101.23 — AIN-15
- Condición vigente: Parada taxi especializada es edificio DLC, no carretera; evidencia de edificio identificado, DLC y asignación correspondiente antes de declarar dependencia; DLC exacto pendiente.
- Evidencia: Resolución P101.23 y P100 distinguen embedded building y DLC específico. G2-W01 anuncia Taxi Stand y Taxi Depot como contenido After Dark. Export de redes no contiene edificios; los prefabs Taxiway son aeronáuticos, no parada taxi.
- Dictamen: Identificación de contenido y DLC de referencia acreditada documentalmente: Taxi Stand de After Dark. Falta identificador de edificio seleccionado, revisión, asignación a candidato AIN y dependencias específicas. No declarar D levantada.
- Evidencia faltante: Identificar prefab concreto de edificio, fuente de DLC y revisión; asociación/ubicación a candidato y evidencia de que es parada funcional no parking/road.
- Recomendación: No mantener el DLC general como desconocido: registrar After Dark como referencia oficial; dependencia final sigue pendiente según edificio. No introducir modificación normativa en esta ronda.
- Disposición: mantener D y propietario; sin nueva decisión normativa.

### P101.26 — AIN-15
- Condición vigente: Acceso por puertas al lado de plataforma BRT; acreditar modelo concreto de vehículo, orientación y lado de puerta/acceso; no inferir compatibilidad de todos.
- Evidencia: Resolución P101.25–26 permite plataforma BRT central y puertas del lado adecuado. WF05 §11 demuestra separación conceptual de plataforma peatonal/tram y lane vehicular sin probar funcionamiento BRT. Export solo NetInfo/Lanes/LaneProps, no catálogo de modelos de bus, puertas ni lado de acceso. G2-W03 documenta vehículos por capacidad, no orientación de puertas.
- Dictamen: Regla de diseño ratificada, no prueba de compatibilidad de modelo. StopType Car no acredita lado ni acceso de pasajero, posición de lane tampoco.
- Evidencia faltante: Identificar modelo bus concreto, revisión, LHT/RHT, orientación/posición de puertas y andén, evidencia de embarque/desembarque correcto, ruta peatonal.
- Recomendación: No universalizar acceso en ambos lados ni asumir simetría de vehículo o inversión automática de puertas.
- Disposición: mantener D y propietario; sin nueva decisión normativa.

## Continuidad

Siguiente G4 (2 D), G6 (2 D), G7 (1 D), luego 96 P. Orden operativo, no dependencia normativa. No iniciar juego/implementación; RI-11 y WF-UX-08 abiertos.
