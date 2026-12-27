# RI11-G2-01 — checkpoint de espera

Base G1: 63df2f60e6d1a84f09fdaf73e7148843e00903ac8120bf3dff38d5b2cdbde1d2. G2 iniciado exclusivamente para resolución documental. 115/129 levantadas; 14 D vigentes (6 G2, 2 G4, 4 G5, 2 G6). Cero nuevas disposiciones ratificadas; 129 obligaciones y pruebas funcionales intactas. RI-11 abierto; S1.8 no ratificada; RI-13 e implementación no iniciados.

Fuentes: RI11_RES_B_G2_DICTAMEN.md, RI11_RES_B_G2_MATRIZ.json, RI11_RES_B_G2_EVIDENCIA.json, nativo/INVESTIGACION_WF05.md §§10–11, catalogo/RESOLUCION_P101.md, fuentes_ux/PropertiesC.txt; addons.zip del paquete idéntico al adjunto del proyecto. Sin capturas originales CS07/08, ni nueva prueba de juego.

## Condiciones originales preservadas

### RC-055 — AIN-08A
Combinación de lane, sentido principal/excepción y usuarios, prefab/AI y observación de soporte nativo; distinguir permiso documentado de representación, no invertir mesh.
Evidencia previa: Master_v2 L91: Twoway Bus Only Expressway Connection, index89 RoadAI. Lanes L561–562 idx1/2 TransportVehicle Car Forward; L565 idx5 Vehicle Car Backward. Búsqueda determinista de RoadAI con Vehicle/Car exacto en un único F/B y otro Vehicle o TransportVehicle opuesto produce un caso. Small 3 Lane 1 Way Road with Bike L1263–1266 y 3 lane 1 Way Road with Bus lane L823–825 tienen mismo sentido. PropertiesC 59–65 y WF05 §10.1 distinguen categoría de tipo. P101.14–15 permiten contraflujo ciclista segregado como alcance.
Límite: Donante con sentidos raw diferenciados acreditado, pero ni Vehicle/Car implica tráfico general ni TransportVehicle implica usuarios concretos. No se demuestra contraflujo funcional de bici ni inversión de mesh.
Evidencia funcional pendiente: Export de selectores con categorías concretas por lane y AI/build, sentido principal funcional y excepción, contexto LHT/RHT, prueba de circulación/permiso y que representación no muta mesh.

### US-048 — AIN-10
Medium Road Tram: identificar prefab y lane, captura de Stop Offset/Center Platform y raw si disponible; cotejar 2/3 0/true y 10 0/false como antecedentes candidatos, no generalizar ni heredar paradas.
Evidencia previa: Master_v2 L275 idx273 Medium Road Tram RoadAI y enlaces E/B/S/T. Lanes L1382–1383 idx2/3 peatonales X−0,8/+0,8, W1, StopType Tram, idx10 L1390 Vehicle Tram X+3,1 W3, StopType None. WF05 §11 conserva CS08 0/true para 2/3 y CS07 0/false para 10, sin capturas originales en ZIP. Cuatro variantes E/B/S/T sin StopType distinto de None en volcado.
Límite: Identidad y StopType corroborados; Stop Offset/Center Platform no exportados. Confirmaciones históricas válidas en alcance, no nuevas capturas; reservar evidencia por lane y revisión.
Evidencia funcional pendiente: Capturas originales o export versionado de StopOffset/CenterPlatform de esos lanes, revisión y nivel; no extender 0/true a otros ni paradas a E/B/S/T.

### P101.02 — AIN-15
Regla condicionada Plazas & Promenades; evidencia futura identificar DLC, política de distrito/variante y observar permiso emergencia frente a coche general; sin prueba no certificar caso concreto.
Evidencia previa: Resolución P101.02/31. G2-W02 confirma acceso peatonal/ciclista y excepción emergencia, no coches ordinarios; puntos de servicio para mayoría de vehículos de carga/servicio. Small Pedestrian Street 01 (master L596, lanes 3314–3321) AI PedestrianZoneRoadAI y VehicleType Car; variante bus-only L632 RoadAI, lanes 3602–3607. WF05 §10.1 documenta categorías CS07 del lane4 bus-only. G2-W03 documenta variante tranvía con DLC doble.
Límite: Alcance general y DLC Plazas & Promenades respaldados oficialmente; VehicleType Car no contradice permiso restringido; None DLC raw no prueba ausencia. Política, configuración concreta y circulación observada no acreditadas.
Evidencia funcional pendiente: Identificar variante, DLC, área y política, categorías y prueba comparativa emergencia vs coche ordinario, dejando servicios y transporte como contextos separados.

### P101.18 — AIN-14
Bus+bici condicionado; evidencia por prefab/lane, categoría de usuarios, entorno y comportamiento observado; condiciones exactas desconocidas, no prometer permiso.
Evidencia previa: Resolución P101.18 condicionada. WF05 §10.1 CS07 Small 4 Lane Road with Bus Lanes lane4 (L421) TransportVehicle/Car; selector Mixed incluye Bicycle entre categorías visibles, no prueba permiso. Large Wide Tram Road Bikes Bus L1873–1878 separa Bicycle de Tram/TransportVehicle Car que comparten posición; G2-W03 confirma combinación de tipos en carretera, no mismo lane bus+bici.
Límite: Ningún VehicleType en TSV contiene Bus, por tanto búsqueda literal no puede excluir combinación por categoría. Donante con vías de bici y bus no acredita uso del mismo lane ni exclusión tráfico general.
Evidencia funcional pendiente: Capturas de categorías completas por lane, AI/revisión, separación o coincidencia real de geometría, condiciones y circulación Bus/Bicycle vs coche general.

### P101.23 — AIN-15
Parada taxi especializada es edificio DLC, no carretera; evidencia de edificio identificado, DLC y asignación correspondiente antes de declarar dependencia; DLC exacto pendiente.
Evidencia previa: Resolución P101.23 y P100 distinguen embedded building y DLC específico. G2-W01 anuncia Taxi Stand y Taxi Depot como contenido After Dark. Export de redes no contiene edificios; los prefabs Taxiway son aeronáuticos, no parada taxi.
Límite: Identificación de contenido y DLC de referencia acreditada documentalmente: Taxi Stand de After Dark. Falta identificador de edificio seleccionado, revisión, asignación a candidato AIN y dependencias específicas. No declarar D levantada.
Evidencia funcional pendiente: Identificar prefab concreto de edificio, fuente de DLC y revisión; asociación/ubicación a candidato y evidencia de que es parada funcional no parking/road.

### P101.26 — AIN-15
Acceso por puertas al lado de plataforma BRT; acreditar modelo concreto de vehículo, orientación y lado de puerta/acceso; no inferir compatibilidad de todos.
Evidencia previa: Resolución P101.25–26 permite plataforma BRT central y puertas del lado adecuado. WF05 §11 demuestra separación conceptual de plataforma peatonal/tram y lane vehicular sin probar funcionamiento BRT. Export solo NetInfo/Lanes/LaneProps, no catálogo de modelos de bus, puertas ni lado de acceso. G2-W03 documenta vehículos por capacidad, no orientación de puertas.
Límite: Regla de diseño ratificada, no prueba de compatibilidad de modelo. StopType Car no acredita lado ni acceso de pasajero, posición de lane tampoco.
Evidencia funcional pendiente: Identificar modelo bus concreto, revisión, LHT/RHT, orientación/posición de puertas y andén, evidencia de embarque/desembarque correcto, ruta peatonal.

## Propuesta pendiente de ratificación

RI11-G2-01/A — RC-055: ¿Ratificas configurar sentido principal y excepciones por carril, separando Direction/FinalDirection, tipos y categorías de vehículos, y representación geométrica? Mantener el contraflujo ciclista en lane propio, preservar datos del donante y no invertir la malla por la sola dirección del carril; verificar permiso y circulación, incluidos contextos LHT/RHT, en AIN-08A. Recomiendo levantar D para planificación.
RI11-G2-01/B — US-048: ¿Ratificas tratar Medium Road Tram Ground lanes 2/3 (Stop Offset 0, Center Platform true) y lane 10 (0, false) como antecedentes contextuales, sin generalizarlos? Paradas configurables solo en Ground; no heredar a E/B/S/T. Conservar valores raw importados, documentar diferencias y no imputar campos ausentes; verificar evidencia por prefab/lane en AIN-10. Recomiendo levantar D para planificación.
RI11-G2-01/C — P101.02: ¿Ratificas que la calle peatonal de Plazas & Promenades permite la excepción de emergencia, pero no acceso general de automóviles; transporte únicamente en variantes específicas y servicios/política distrital tratados por separado? Mantener comprobación de variante, política, categorías y circulación en AIN-15, sin extrapolar TM:PE a vanilla. Recomiendo levantar D para planificación.
RI11-G2-01/D — P101.18: ¿Ratificas admitir bus+bicicleta en un mismo carril únicamente como combinación condicionada a soporte acreditado, sin equipararlo a coexistencia de carriles separados ni prometer permiso por categoría visible? Si no hay evidencia, preferir carriles separados y conservar el compartido como no verificado; AIN-14 debe verificar categorías, tipos, geometría y circulación. Recomiendo levantar D para planificación con esta condición; si conoces las condiciones nativas exactas, indícalas.
RI11-G2-01/E — P101.23: ¿Ratificas registrar Taxi Stand de After Dark como referencia de DLC para la parada especializada, tratada como edificio independiente de la carretera, sin convertirlo en dependencia universal de redes con taxis? AIN-15 conservará identificación del edificio concreto, revisión, asignación y prueba funcional como aceptación pendiente. Recomiendo levantar D para planificación.
RI11-G2-01/F — P101.26: ¿Ratificas que una plataforma central BRT exige compatibilidad entre lado de puertas del vehículo, orientación del carril, andén y acceso peatonal, sin presuponer puertas bilaterales ni inversión automática en LHT? Permitir planificación de la configuración sin certificar compatibilidad de modelos desconocidos; AIN-15 verificará modelo, embarque/desembarque y ruta peatonal. Recomiendo levantar D para planificación; si conoces donantes o modelos compatibles, indícalos.

Cada aprobación permitirá levantar D exclusivamente para planificación; mantener condiciones originales y pruebas en propietario. Si respuestas parciales, conservar los casos restantes. No iniciar G4 ni modificar SPEC, tracker, grafo, tickets o código antes de materializar ratificación.
