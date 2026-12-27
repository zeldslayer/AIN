# Perfil US — investigación dimensional v0.4
Fecha: 2026-12-03 (investigación inicial 2026-12-02). La sección 8 prevalece sobre brechas y propuestas previas. Estado: propuesta de investigación operativa, no aprobación HITL ni certificación normativa/CS1. Autoridad: ../../CONTEXTO.md. RHT. Ticket padre: ../../tickets/WF-02.md.

## Método y alcance
Se separan N (criterio de organismo con ámbito definido), G (guía), P (práctica documentada), A (adaptación ARN), V (donante vanilla), ? (pendiente). N/S/W de las tablas significa Narrow/Standard/Wide, no la categoría de evidencia N. Todas las cifras de las tres columnas ARN son propuestas, en metros. En fuentes, ft = pie internacional (0.3048 m exacto), in = 0.0254 m, mph = 1.609344 km/h. Conservar unidad original y conversión exacta. Todos los anchos nominales ARN de componentes truncados a 0.1 m sin redondear (P13). Las cifras de evidencia no se truncan; no afirmar cumplimiento de mínimos reales cuando la adaptación los reduce. Cuando la propuesta está expresada en pies, convertir desde los pies exactos. Cuando está expresada en metros (p.ej. PW) su origen es ARN. No se han creado CRP ni probado el editor.

**[Seguro]** 23 CFR 625.4 incorpora Green Book 2018, 7.ª ed., y Interstate Standards 2016 para ámbitos federales aplicables; no es una obligación uniforme para calles municipales. El texto comercial completo de AASHTO no se abrió; FHWA reproduce criterios de edición 2011 y contextualiza 2018. No atribuir a 2018 cifras leídas de 2011. NACTO y manuales locales orientan el diseño urbano; no son ley federal. PROWAG 2023 es guía federal de accesibilidad con adopciones específicas (DOT: nuevas/paradas modificadas, diciembre 2024; GSA: julio 2024). No presentar todo PROWAG como exigible universalmente. Las velocidades siguientes son rangos de uso ARN, no límites legales ni equivalentes de velocidad de diseño; la velocidad nominal editor = km/h / 50. La clase funcional, acceso y velocidad de diseño real se guardan aparte de speed de juego.

## Fuentes consultadas (localizador por sección/tabla, HTML salvo ficha editorial)
| ID | Organismo, edición/fecha y localizador | URL | Alcance |
|---|---|---|---|
| US01 | AASHTO, Green Book 7th, 2018, ficha GDHS-7 | https://store.transportation.org/Item/PublicationDetail/4126 | Existencia y edición; texto comercial no consultado |
| US02 | FHWA, regla 3 enero 2022, Design Standards for Highways | https://www.fhwa.dot.gov/programadmin/rrr2021.cfm | Adopción Green Book 2018 NHS |
| US03 | 23 CFR 625.4, edición 2025, párrafo d(1) | https://www.govinfo.gov/content/pkg/CFR-2025-title23-vol1/xhtml/CFR-2025-title23-vol1-chapI.html | Incorporación Interstate 2016 y Green Book 2018 |
| US04 | FHWA, Self-Enforcing Roadways, FHWA-HRT-17-098, enero 2018, cap. 3, tablas 13–14 (citan AASHTO 2011 tabla 7-3) | https://www.fhwa.dot.gov/publications/research/safety/17098/004.cfm | Rural y velocidad/volumen, no tabla 2018 |
| US05 | FHWA, 23rd Conditions & Performance, cap. 4, Exhibit 4-17, datos 2014 | https://www.fhwa.dot.gov/policy/23cpr/chap4.cfm | Distribución observada, no datos actuales |
| US06 | FHWA, Narrow Lanes Primer, FHWA-HOP-16-060, 2016, cap. 2, Lane Width y tabla 4 | https://ops.fhwa.dot.gov/publications/fhwahop16060/ch2.htm | Excepciones freeway, arcenes y criterios |
| US07 | FHWA, mismo informe, cap. 3, casos US-2 y Miami | https://ops-dr.fhwa.dot.gov/publications/fhwahop16060/ch3.htm | Práctica implementada histórica |
| US08 | NACTO, Urban Street Design Guide (2013), Lane Width | https://nacto.org/publication/urban-street-design-guide/street-design-elements/lane-width/ | Urbano, parking y camiones |
| US09 | NYC DOT Street Design Manual, web, Geometry > Lanes | https://www.nycstreetdesign.info/index.php/geometry/lanes | Guía local, versión web sin fecha identificada |
| US10 | Seattle Streets Illustrated, web, Roadway Width, tabla Lane width for arterials | https://streetsillustrated.seattle.gov/design-standards/roadway-construction/roadway-width/ | Criterios locales por uso |
| US11 | NYC DOT, Pedestrian Mobility Plan, tabla Sidewalk Width | https://home4.nyc.gov/html/dot/html/pedestrians/pedestrian-mobility.shtml | Objetivos aspiracionales por corredor |
| US12 | Seattle Streets Illustrated, §3.2 Sidewalks, figura J | https://streetsillustrated.seattle.gov/design-standards/sidewalks/ | Franja de mobiliario/paisaje |
| US13 | US Access Board, PROWAG 2023, R302.2–R302.3, R309 | https://www.access-board.gov/prowag/technical.html | Ancho libre y accesibilidad |
| US14 | US Access Board, 18 dic. 2024, adopción DOT | https://www.access-board.gov/news/2024/12/18/dot-adopts-access-board-s-public-right-of-way-accessibility-guidelines-into-enforceable-standards/ | Ámbito de exigibilidad DOT |
| US15 | NACTO Urban Bikeway Design Guide, 3.ª ed. 2025, Constrained Bike Lanes, Dimensions | https://nacto.org/publication/urban-bikeway-design-guide/designing-bikeways-for-all-ages-and-abilities/bikeways-on-low-speed-low-volume-streets/constrained-bike-lanes/ | Carriles simples y buffer |
| US16 | NACTO misma edición, Designing Protected Bike Lanes, Unidirectional Protected Bike Lane Widths | https://nacto.org/publication/urban-bikeway-design-guide/designing-bikeways-for-all-ages-and-abilities/protected-bike-lanes/designing-protected-bike-lanes/ | Ancho marcado, útil, separador |
| US17 | NACTO misma edición, Separating Protected Bike Lanes, Parking, Low Barriers, Raised | https://nacto.org/publication/urban-bikeway-design-guide/designing-bikeways-for-all-ages-and-abilities/protected-bike-lanes/separating-protected-bike-lanes/ | Holguras y bicis elevadas |
| US18 | NACTO misma edición, Paths, Shared Use Paths | https://nacto.org/publication/urban-bikeway-design-guide/designing-bikeways-for-all-ages-and-abilities/paths/ | Sendero compartido |
| US19 | NACTO Transit Street Design Guide (2016), Vehicle Widths & Buffers | https://nacto.org/publication/transit-street-design-guide/transit-lanes-transitways/lane-design-controls/vehicle-widths-buffers/ | Bus y rail por vehículo |
| US20 | NACTO Urban Street Design Guide (2013), Dedicated Median Bus Lanes | https://nacto.org/publication/urban-street-design-guide/street-design-elements/transit-streets/dedicated-median-bus-lanes/ | Bus central |
| US21 | NACTO Transit Street Design Guide, In-Street Boarding Island Stop | https://nacto.org/publication/transit-street-design-guide/stations-stops/stop-configurations/in-street-boarding-island-stop/ | Isla de embarque |
| US22 | NACTO Urban Street Design Guide, Pedestrian Safety Islands | https://nacto.org/publication/urban-street-design-guide/intersection-design-elements/crosswalks-and-crossings/pedestrian-safety-islands/ | Refugios |
| US23 | TxDOT Roadway Design Manual, web §15.7.5 tabla 15-4 | https://www.txdot.gov/manuals/des/rdw/chapter-15-grade-separations-and-interchanges-/15-7-ramps---direct-connectors-/15-7-5-lane-and-shoulder-widths--.html | Rampas y conectores; ámbito Texas |
| US24 | TxDOT RDM web §4.10.15, tabla 4-22 | https://www.txdot.gov/content/txdotoms/us/en/manuals/des/rdw/chapter-4--basic-design-criteria/4-10-cross-sectional-elements/4-10-15-medians.html | Medianas, TWLTL; comprobar convención de hombros |
| US25 | TxDOT RDM web §4.10.7 | https://www.txdot.gov/content/txdotoms/us/en/manuals/des/rdw/chapter-4--basic-design-criteria/4-10-cross-sectional-elements/4-10-7-clear-zone.html | Clear zone no equivale PW |
| US26 | FHWA, Traffic Data for Highway Engineering, §5-2a y auxiliary lanes | https://www.fhwa.dot.gov/policyinformation/pubs/traffic-data-applications-highlights/traffic-data-for-highway-engineering.cfm | Auxiliares, giro central |
| US27 | TxDOT RDM web §6.1, §7.1.3 | https://www.txdot.gov/content/txdotoms/us/en/manuals/des/rdw/chapter-6--collectors--4r-/6-1-design-considerations.html ; https://www.txdot.gov/content/txdotoms/us/en/manuals/des/rdw/chapter-7--arterials--4r-/7-1-design-considerations/7-1-3-design-speed.html | Velocidad de diseño, contexto |
| US28 | Iowa DOT Design Manual §1C-1, tablas de rehabilitación | https://iowadot.gov/design-manual/chapter-1-general-information/1c-1-selecting-design-criteria | Contraste estatal; no estándar universal de obra nueva |
| US29 | NYC DOT, anuncio Ninth Avenue 2026 | https://www.nyc.gov/html/dot/html/pr2026/9th-ave-redesign.shtml | Rediseño anunciado; no prueba de ejecución |
| US30 | NACTO Urban Street Design Guide, Sidewalk Zones | https://nacto.org/publication/urban-street-design-guide/street-design-elements/sidewalks/sidewalk-zones/ | Separación zonas de acera |
| US31 | TxDOT RDM web §8.2 | https://www.txdot.gov/manuals/des/rdw/chapter-8--freeways--4r-/8-2-rural-design-elements.html | Medianas rurales, práctica típica reportada |
| US32 | TxDOT RDM web §5.1.6 | https://www.txdot.gov/content/txdotoms/us/en/manuals/des/rdw/chapter-5--local-roads--4r-/5-1-design-considerations/5-1-6-travel-lane-width-and-number-of-lanes.html | Local rural y urbano |

Las páginas web sin edición explícita se registran como versión consultada 2026-12-02; no se presume edición impresa. Las tablas siguientes son síntesis propias, no reproducción de tablas de terceros.

## 1. Carriles de vehículos
N/S/W por carril, no por sección total. «—» = no ofrecer automáticamente; no es cero. Velocidad nominal juego sugerida por contexto, no una transcripción de norma. En cada sección, los carriles pesados pueden tener distinto ancho al resto.

| ID | Función / contexto | Speed km/h | Evidencia original (ft) | Narrow m | Standard m | Wide m | Condición |
|---|---|---|---|---:|---:|---:|---|
| US-L01 | Residencial/local baja velocidad | 20–40 | G US04/08/09: 9–12 local; 10 típico urbano | 2.7 | 3.0 | 3.3 | 9 ft solo tráfico ligero y lento |
| US-L02 | Local urbana de acceso mixto | 30–50 | G US09/10: 10 normal; 11–12 pesado | 3.0 | 3.3 | 3.6 | Wide si demanda pesada |
| US-L03 | Collector urbano | 40–50 | G US05/10: 10–12 | 3.0 | 3.3 | 3.6 | Preferir 10–11 salvo justificación |
| US-L04 | Arterial urbana / avenue / boulevard, interior | 40–60 | G US08/09: 10, 11 para ruta pesada; US05 10–12 | 3.0 | 3.3 | 3.6 | Wide no predeterminado en centro urbano |
| US-L05 | Arterial, carril exterior pesado | 40–60 | G US09/10: 11–12 | — | 3.3 | 3.6 | No forzar 10 ft como carril pesado |
| US-L06 | Industrial / freight | 30–60 | G US10: 11 through, 12 junto a bordillo industrial | — | 3.3 | 3.6 | Evaluar maniobra y giros aparte |
| US-L07 | Suburban arterial / expressway con accesos | 60–80 | G US05: 10–12; US27 contexto | 3.3 | 3.6 | — | 11 solo velocidad/contexto compatibles |
| US-L08 | Rural local baja demanda | 30–70 | G US04/32: 9–12 según velocidad y ADT | 2.7 | 3.3 | 3.6 | 9 solo extremo lento y bajo volumen; 10 ft opción intermedia |
| US-L09 | Rural collector | 50–80 | G US05: 10–12; US27 | 3.0 | 3.3 | 3.6 | 10 solo baja velocidad/demanda |
| US-L10 | Rural arterial / highway | 65–100 | G US04 tabla 13: 11–12 | 3.3 | 3.6 | — | 11 solo condiciones compatibles; a 60 mph, 12 en tabla histórica |
| US-L11 | Freeway/Interstate normal | 80–120 | N/G US03/05/06: 12 | — | 3.6 | — | No rebajar por módulo; 4 m vanilla no es valor normativo |
| US-L12 | Freeway urbana restringida / managed | 60–100 | P US07: 11 en US-2; G US06 excepciones | 3.3 | 3.6 | — | Familia/flag excepción, no estándar Interstate |
| US-L13 | Ramp unidireccional de un carril | 30–70 | N local US23: 14 sin bordillo | — | 4.2 | — | Radio/vehículo pueden exigir más; 22 ft curbed no generalizar |
| US-L14 | Ramp/direct connector dos carriles | 50–90 | N local US23: 12 por carril | — | 3.6 | — | Arcenes diferenciados |
| US-L15 | Giro dedicado / auxiliar urbano | 20–50 | G US10/26: 10–11, auxiliar al menos 10 | 3.0 | 3.3 | 3.6 | Auxiliar freeway igual al through; no aplicar N urbano |
| US-L16 | TWLTL (representación visual de giro central bidireccional) | 30–65 | G US26 10–16; N local US24 tabla 4-22 11–14 a ≤40 mph | 3.3 | 3.6 | 4.2 | C; marcas visuales, sin lane vehicular funcional; a 45–50 mph TxDOT mínimo real 12 ft |
| US-L17 | Servicio / frontage road | 30–65 | A desde US-L02/03/07 | 3.0 | 3.3 | 3.6 | Independiente de la red principal; contexto decide |
| US-L18 | Alley / shared street, corredor libre total | 10–20 | A; falta manual local y acceso emergencia | 3.0 | 4.0 | 5.5 | No es ancho por carril ni aprobación de acceso bomberos; valores previos conservados |
| US-L19 | Taxi exclusivo | 20–50 | A desde carril urbano US09/10 | 3.0 | 3.3 | — | Diferenciar parada/parking; comportamiento y DLC pendientes |

US-L08 ofrece 10 ft (ARN 3.0 m) como opción adicional contextual; no crear cuarta etiqueta. US-L16 representa visualmente una función real; no implementar lane funcional ni contabilizar capacidad de giro. Para circulación mixta tranvía/auto, usar el mayor de ambos requisitos, no sumar carriles superpuestos.

### Práctica comprobada frente a diseño recomendado
- [P, US05] Inventario 2014: ≥12 ft en 95.2% de millas Interstate rurales y 98.0% urbanas; colectoras urbanas: 52% ≥12, 19.4% de 11, 21.1% de 10 y 7.6% ≤9 (redondeo fuente). Esto justifica variantes de colectora, no una media nacional vigente.
- [P, US07] US-2 Trestle, Washington: dos carriles de 12 ft pasaron a 11 ft, arcén izquierdo 4→2 ft, arcén derecho pasó a zona auxiliar/arcén 14 ft. Apertura de uso de arcén en 2009. ARN representa solo secciones estáticas, no simula la activación horaria.
- [G, US09/10] NYC y Seattle describen 10 ft como calle urbana típica y ensanchan rutas pesadas. Son criterios locales, no mediciones de cada calle. [G, US11] NYC diferencia 5 ft de walk lane en calle base y 20 ft en corredor global. [G, US31] TxDOT informa medianas rurales usuales de 50–100 ft. [P pendiente] Ninth Avenue 2026 anuncia ampliación ciclista 5→9 ft y más espacio peatonal; no se verificó obra completada. Falta levantamiento dimensional de calle histórica concreta: no confundir propuesta de alley con evidencia observada.

## 2. PW urbano, parking en C, aceras y franjas
Anchos por lado a menos que se indique lo contrario; aparcamiento dentro de C en diseño ARN. No todos los componentes deben crecer juntos.

| ID | Componente | Evidencia (unidad original) | Narrow m | Standard m | Wide m | Zona/condición |
|---|---|---|---:|---:|---:|---|
| US-P01 | Acera útil residencial | G US30 5 ft; US11 base 5 ft | 1.6 | 1.8 | 2.4 | PW; 1.6 adaptación que supera 5 ft |
| US-P02 | Acera útil comercial / collector | G US11 walk lane 8–12 ft | 1.8 | 2.4 | 3.6 | PW, N solo bajo flujo |
| US-P03 | Acera útil centro de alta demanda | G US11 walk lane 12–20 ft | 3.6 | 4.5 | 6.0 | PW; considerar fachada/amenities aparte |
| US-P04 | Ruta peatonal accesible excepcional | N según adopción US13 R302.2: 48 in (1220 mm), passing 60 in (1525 mm) | 1.5 | 1.6 | — | No igualar PW mínimo a accesibilidad; 1.5 es adaptación ARN inferior a 60 in/1525 mm; no exime de passing en diseño real |
| US-P05 | Parking paralelo automóvil | G US08 7–9 ft; US09 8 típico, 6 restringido | 2.1 | 2.4 | 2.7 | C; 1.8 solo excepción local/compacta, no default |
| US-P06 | Carga / flex zone industrial | G US10 8 mínimo arterial, 9 industrial recomendado; US08 hasta 15 ft carga | 2.4 | 2.7 | 3.6 | C, comportamiento carga pendiente |
| US-P07 | Franja mobiliario sin árboles | G US11 furnishing 2–5 ft | 0.6 | 0.9 | 1.5 | PW, no invadir ancho útil |
| US-P08 | Franja arbolada/planting strip | G US12 6 ft; US11 furnishing 3–5 | 1.5 | 1.8 | 2.4 | PW; N no Seattle estándar; revisar especie/prop |
| US-P09 | Franja césped ornamental | A desde US11/12 | 0.6 | 1.2 | 1.8 | PW; sin árbol por defecto |
| US-P10 | Franja fachada libre/terraza | A desde zonas US30 | 0.3 | 0.9 | 1.8 | PW opcional; no sumar paso útil dos veces |
| US-P11 | Bordillo | A regla vigente | 0.0 | 0.0 | 0.0 | Integrado visualmente, no ancho adicional |
| US-P12 | Sendero compartido peatonal/bici (total) | G US18 ≥10 ft a demanda baja | 3.0 | 3.6 | 4.8 | Sección física única; dos lanes coincidentes solo si editor lo admite |
| US-P13 | Calle peatonal / promenade (corredor útil total) | A desde US-P03/12; no norma nacional | 3.6 | 4.8 | 6.0 | Familia propia; W/PW se resuelve en WF-06/07 |

PROWAG: R302.3 requiere lugares de cruce/adelantamiento a intervalos ≤200 ft cuando ruta libre <60 in; no inferir que el modelo de juego los implementa. Acera física = espacio peatonal más zonas no transitables si se modelan como un solo grupo; lane peatonal = espacio útil. Mobiliario, césped y parking son componentes distintos. El mínimo de PW 1.5 m es una regla ARN; con acera útil de 1.6 m el PW debe ser al menos 1.6 m incluso sin otros componentes.

## 3. Arcenes, bermas, medianas y separadores
| ID | Componente | Evidencia original | Narrow m | Standard m | Wide m | Zona/condición |
|---|---|---|---:|---:|---:|---|
| US-S01 | Arcén rural local/collector | G US04, A extrapolación para local; 4–8 ft arterial | 0.6 | 1.2 | 1.8 | C; no norma local universal |
| US-S02 | Arcén arterial rural | G US04 tabla 14: 4/6/8 ft según ADT | 1.2 | 1.8 | 2.4 | C; >2000 vpd 8 ft en tabla 2011 |
| US-S03 | Arcén exterior Interstate normal | G US06: 10 ft paved; 12 para camiones según criterio | — | 3.0 | 3.6 | C; N no rutinario |
| US-S04 | Arcén interior freeway 2 carriles/sentido | G US06 tabla 4: 4 ft típico de cuatro carriles | — | 1.2 | 3.0 | C; confirmar criterio concreto por tipo y volumen |
| US-S05 | Arcén interior freeway ≥3 carriles/sentido | G US06 tabla 4: 10 ft recomendado, 12 según camiones | — | 3.0 | 3.6 | C; no aplicar 4 ft automáticamente |
| US-S06 | Arcén reducido freeway restringida, interior | P US07 2 ft | 0.6 | 1.2 | — | C; excepción documentada |
| US-S07 | Arcén reducido freeway restringida, exterior | G/P US06/07 | 1.2 | 2.4 | 3.0 | C; <10 ft no diseño normal Interstate |
| US-S08 | Arcén interior ramp | N local US23 2 o 4 ft | 0.6 | 1.2 | — | C; estructura requiere revisar nota tabla 15-4 |
| US-S09 | Arcén exterior ramp | N local US23 6–8 ft; conector 8 | 1.8 | 2.4 | — | C; direct connector 8 |
| US-S10 | Berma técnica exterior de autopista (PW) | A, V Highway PW 2 m; G US25 clear zone mucho mayor | 1.5 | 1.5 | 1.5 | Criterio ARN fijo: grava, PW simétrico; no equivale clear zone, ROW ni arcén; rural no autopista conserva regla general |
| US-M01 | Mediana pintada / flush (sin giro) | G US24 flush 4–16 ft | 1.2 | 2.4 | 3.6 | C; marcas simples/dobles sin componente ancho propio |
| US-M02 | Separador elevado no refugio | N local US24 divisor 2 ft mínimo | 0.6 | 1.2 | 1.8 | C; sin acceso peatonal |
| US-M03 | Refugio peatonal (ancho físico transversal) | G US22 6 ft, preferido 8–10; US13 ancho libre cruce aparte | 1.8 | 2.4 | 3.0 | C; no garantía de cruce accesible solo por ancho |
| US-M04 | Mediana verde urbana / boulevard | G US24 elevada 4–36 ft | 2.4 | 4.8 | 7.3 | C; arbolado según espacio; no implica giro |
| US-M05 | Mediana con barrera (envolvente física) | A, no norma de barrera verificada | 0.8 | 1.2 | 2.0 | C; incluye cuerpo y holgura propia; arcenes aparte; revisar deflexión en WF-08 |
| US-M06 | Mediana rural deprimida | N local US24 48–76 ft, US31 común 50–100 ft | — | — | — | Dimensión real 14.630–23.165 m de referencia; convención incluye o no arcenes por verificar; preferir redes separadas cuando W exceda 64 |
| US-M07 | Mediana rural verde compacta con barrera | A, no equivalencia a deprimida sin barrera | 3.0 | 6.0 | 10.0 | C; sólo con justificación; no afirmar seguridad real |
| US-M08 | Separador lateral a service road | A desde US-M04 | 1.5 | 3.0 | 6.0 | Espacio entre redes independientes, no lane integrado |

En autopistas el límite de recuperación puede ser 30 ft (9.144 m) o superior según velocidad/pendiente/ADT (US25); no se traduce a PW fijo de 1.5 m por lado en autopistas. La mediana real puede medirse entre bordes de carriles y contar hombros internos; en ARN US-Mxx es componente central **neto**, excluir los arcenes cuando se sumen. Por eso US-M06 queda sin N/S/W netos hasta verificar sección y convención. Curb, barrera, clear zone y berma no son equivalentes. Geometría visual no certifica seguridad.

## 4. Ciclovías y separadores
Regla: zona C o PW o mediana C (esta última solo recta). Ancho de carril físico = ancho Lane Width; ancho rideable puede ser distinto por holgura no transitable. No sumar buffer utilizable y rideable dos veces. Preferir diseño protegido con mayor velocidad o tráfico; los rangos de velocidad son contextos orientativos, no habilitación automática.

| ID | Componente | Evidencia original | Narrow m | Standard m | Wide m | Condición |
|---|---|---|---:|---:|---:|---|
| US-B01 | Bike lane convencional 1 sentido | G US15 4 ft min, 6–7 preferido | 1.2 | 1.8 | — | N restringida, sin parking adyacente salvo condiciones; wide migrar a buffered |
| US-B02 | Bike lane con buffer pintado | G US15 4–6 ft + buffer | 1.2 | 1.5 | 1.8 | Separador aparte; N restringida |
| US-B03 | Buffer pintado lado tráfico | G US15 2–4 ft típico | 0.6 | 0.9 | 1.2 | C o PW; 1 ft solo doble buffer específico |
| US-B04 | Buffer lado estacionamiento | G US15/16/17 3 ft recomendado/requerido según tipología | — | 0.9 | 1.5 | No reducir por módulo; no es rideable por apertura puertas |
| US-B05 | Protected 1 sentido: ancho útil objetivo | G US16 6.5–7 mínimo; 8–12.5 preferido | 2.1 | 2.4 | 3.8 | Objetivo útil, no carril + buffer sumados; carril físico depende de bordes y holguras |
| US-B06 | Protected 1 sentido: componente carril físico inicial | A desde US16 tabla: lane 5–9 ft, buffer aparte; no garantizar útil | 2.1 | 2.7 | 3.8 | Verificar rideable ≥ US-B05 del caso; puede requerir ampliar por bordillos o barreras |
| US-B07 | Buffer protegido con separador físico | G US17 2–3 ft bajo, ≥3 si >25 mph | 0.6 | 0.9 | 1.5 | Incluye huella barrera y holguras, no doble conteo; N solo lento sin parking |
| US-B08 | Ciclovía elevada bidireccional útil (total) | G US17 mínimo 8 ft, preferido ≥13 | 2.4 | 3.9 | 4.8 | N restringida; dos lanes en total, uno por sentido si aplicable (ver §8.4); no usar como cada lane |
| US-B09 | Ciclovía elevada unidireccional útil | G US17 ≥7 ft, preferido 8–12.5 | 2.1 | 2.4 | 3.8 | Separador y holguras aparte |
| US-B10 | Contraflow convencional 1 sentido | G US15 4 ft mínimo, 6–7 preferido | 1.2 | 1.8 | — | Baja velocidad y contexto; parking obliga buffer adecuado |
| US-B11 | Ciclovía bidireccional no protegida (total) | G US15 mínimo absoluto 9 ft corto; preferido ≥13 | 2.7 | 3.9 | 4.8 | N excepcional, protección según contexto; no convertir en carril bidireccional nativo sin verificación |
| US-B12 | Separación bici/acera (zona no transitable) | G US17 2 ft superficies no preparadas | — | 0.6 | 0.9 | Opcional según diseño; no invadir espacio útil |

Ejemplo bike protegida: carril físico 2.7, franja separadora 0.9; si borde de acera excluye 0.15 m y separador ocupa/impone holgura íntegramente en su propia franja, ancho útil calculado 2.55 m, suficiente para objetivo ARN Standard 2.4 m. No truncar el resultado de comprobación geométrica. Si separación/holgura invade carril, recalcular. Los objetivos útiles no son componentes adicionales. Los diseños bidireccionales protegidos a nivel calle requieren revisar sus dimensiones específicas antes de catálogo; no trasladar sin más la referencia elevada.

## 5. Transporte público y especializado
| ID | Función | Evidencia original | Narrow m | Standard m | Wide m | Condición |
|---|---|---|---:|---:|---:|---|---|
| US-T01 | Bus lane offset | G US19 10–11 ft | 3.0 | 3.3 | — | C; baja velocidad, no junto a bordillo |
| US-T02 | Bus lane curbside | G US19 11–12 ft | — | 3.3 | 3.6 | C; preferir no estrechar por módulo |
| US-T03 | Bus/BRT mediana por sentido | G US19/20 11–12 ft; 11 mínimo guía central | — | 3.3 | 3.6 | C; isla separada |
| US-T04 | BRT independiente | A desde US-T03 | — | 3.3 | 3.6 | C; seguridad y comportamiento pendientes |
| US-T05 | Tranvía en calle por vía | G US19 10–11 ft según vehículo; V 3 m | 3.0 | 3.3 | — | C; envelope, curva y catenaria pendientes; no igualar vía a trocha |
| US-T06 | Tranvía segregado por vía | A desde US19/V, ancho adicional potencial | 3.0 | 3.3 | 3.6 | C; verificar vehículo, separación de vías y DLC |
| US-T07 | Plataforma lateral/central bus | G US21 8 ft área embarque, 9 con baranda | — | 2.4 | 3.0 | PW o C; si baranda mínimo 2.7 (adaptación, no mínimo normativo exacto); altura/longitud según vehículo |
| US-T08 | Plataforma tram/LRT | A desde US21; geometría rail específica pendiente | — | 2.7 | 3.6 | No adoptar como estándar ferroviario; altura y gap dependen del material rodante |
| US-T09 | Taxi parada/bahía | A desde US-P05/06; adaptación especializada truncada | 2.1 | 2.4 | 2.7 | C; no es carril taxi en movimiento |

Peajes/aeropuerto/zonas peatonales son familias separadas. Carril de peaje, acceso restringido, ancho de vía guiada especializada (monorriel/trolebús), plataforma ferroviaria no urbana, ángulos/curvas y gálibos: pendientes de fuentes y donante específico, no imponer N/S/W sin fundamento. Cualquier ancho de carril de trolebús puede partir del perfil bus solo si vehículo y catenaria compatibles. DLC no inferido de nombre o `m_dlcRequired=None`.

## 6. Adaptación CS1: comprobaciones ilustrativas (no catálogo aprobado)
- Residencial dos sentidos con parking bilateral y acera: W=16; carriles N/S/W 2.7/3.0/3.3 m, parking 2.4 m (8 ft originales), acera 1.8 m (6 ft originales). C=2×(carril+parking); PW=8−carril−parking. N/S/W: C=10.2/10.8/11.4; PW=2.9/2.6/2.3; resto lateral=1.1/0.8/0.5. Standard: X carriles ±1.5; parking ±4.2; acera ±6.3; resto hasta borde ±8. Parking ocupa [3.0,5.4] y espejo dentro de C. Ejemplo matemático; no validación en juego.
- Freeway 2+2 dividida: carriles 3.6, arcenes exteriores 3.0 e interiores 1.2; mediana barrera neta 1.2 y PW fijo 1.5 por lado: W=4×3.6+2×3.0+2×1.2+1.2+3.0=27.0 m; HW=13.5, C=24.0. No zonable. Barrera provisional, no certificación.
- Freeway 4+4: carriles 3.6, arcenes interiores/exteriores 3.0, mediana neta hipotética 23.0 y PW 1.5 por lado: W=28.8+12.0+23.0+3.0=66.8 m >64. No equivalencia directa a mediana TxDOT. Usar redes independientes o mediana compacta justificada.
- En 8 m zonable con PW mínimo 1.5, C máximo 5 m: dos carriles ARN de 2.7 suman 5.4 y no caben. Gravel zonable: W físico=10 m y W efectivo de zoning=12 m según usuario; W físico=W_zoning−2. No extrapolar otros módulos efectivos ni autorizar lanes fuera de HW.
- Ejemplo no zonable Highway vanilla W=22, 3×4 m, PW=2, C=18, sobran 6 m de C fuera de lanes vehiculares. No inferir que todo el sobrante es arcén asfaltado sin inspección de malla. No cambiar el donante.

Velocidad: 30/40/50/60/80/100/120 km/h → 0.6/0.8/1.0/1.2/1.6/2.0/2.4 en editor (regla vigente), no confirmación de señal en juego o límites legales de estados. Para perfil US con señal mph, guardar mph original y conversión; no imponer redondeo a decenas. No se ha aprobado convención visual mph vs velocidad nominal.

## 7. Decisión de investigación y límites
[Probable] adoptable como base de trabajo: perfiles por función y contexto, conservar 10–11 ft urbano y 12 ft freeway; ancho N/S/W opcional en filas de valor fijo; excepciones explícitas, componentes independientes. P13/P14 resueltas: todos los anchos nominales truncados a 0.1 m y gravel físico 2 m menor que zoning efectivo; la clasificación de casos continúa como propuesta hasta WF-12. No se cierran las regiones restantes. Pendientes relevantes: texto AASHTO íntegro y notas de rampas; sección y dimensiones netas de medianas rurales; medidas de barreras específicas y clearances, callejones/históricas reales, plataformas/vehículos especiales; práctica urbana construida más granular (no confundir manual con inventario); representación visual TWLTL y compatibilidad nativa taxi, BRT y ciclovía; DLC; decisión de publicación y reglas de aplicabilidad. Se conservaron los acuerdos no sustituidos por las correcciones v1.2–v1.3.

## 8. Refinamiento focalizado WF-22 — v1.21 (2026-12-03)
### 8.1 Fuentes primarias complementarias y acceso
Consulta directa en sesión, sin subagente ni auditoría integral. US23/24/31 reabiertos; US16/17 reabiertos; US02 y FHWA Interstate 2016 corroborados. No se accedió al texto comercial AASHTO completo. Los manuales de estado/municipio no son normas federales.

| ID | Fuente y localizador | URL | Alcance / acceso |
|---|---|---|---|
| US33 | TxDOT RDM web, tabla 8-1, §§8.1.6–9, figura 8-3 | https://www.txdot.gov/manuals/des/rdw/chapter-8--freeways--4r-/8-1-design-considerations.html | Texto y figura 8-3 verificados visualmente; ejemplo y objetivos, no cumplimiento nacional |
| US34 | FHWA HPMS Field Manual, capítulo 4 datos Item 37 Median Width, fig.4.49; Items 38/39 shoulder | https://www.fhwa.dot.gov/Policyinformation/hpms/fieldmanual/page05.cfm | Definición de inventario, incluye arcenes interiores y mide horizontalmente |
| US35 | TxDOT RDM §17.3.1 | https://www.txdot.gov/content/txdotoms/us/en/manuals/des/rdw/chapter-17-roadside-safety-design-and-roadside-saf/17-3-longitudinal-barriers/17-3-1-types-of-barriers.html | Rigidez, deflexión, MGS |
| US36 | TxDOT RDM §4.10.8 | https://www.txdot.gov/content/txdotoms/us/en/manuals/des/rdw/chapter-4--basic-design-criteria/4-10-cross-sectional-elements/4-10-8-lateral-offset.html | Distancias laterales con puntos de referencia distintos |
| US37 | Seattle Streets Illustrated §§2.15/2.16, gráficos Neighborhood Yield 40 ft y Commercial Alley | https://streetsillustrated.seattle.gov/street-type-standards/neighborhood-yield/ ; https://streetsillustrated.seattle.gov/street-type-standards/commercial-alley/ | Figuras originales HTML abiertas y cotejadas visualmente; guías locales |
| US38 | Portland TRN-8.06, revisada/vigente 28/01/2022, §III.E.2.a/d, pp.14–15 impresas (PDF índices 17–18), §III.K.2.d pp.27–28 (índice 30) | https://www.portland.gov/transportation/documents/trn-806-private-rights-ways-streets-alleys-shared-courts-common-greens-and/download | Texto y capturas pp.14,15,27 verificados. Vías privadas, no calle pública general |
| US39 | FHWA MUTCD 11th ed Revision 1, diciembre 2025, efectiva 05/03/2026; página de edición y señales R2-1 | https://mutcd.fhwa.dot.gov/kno_11th_Editionr1.htm ; https://mutcd.fhwa.dot.gov/kno-shs_2024-release-status/index.htm | Ficha oficial actual, no auditoría de manual completo; WF-03 |
| US40 | TxDOT US271/Loop485 audiencia 20/05/2021, diap.7–8 | https://ftp.txdot.gov/pub/txdot/get-involved/tyl/us271/052021-presentation-script.pdf | Proyecto, no as-built. Texto recuperado, captura fallida; no usar para decidir si 76 ft incluye arcenes |
| US41 | TxDOT Armstrong 0042-05-033, junio 2026, PDF p.97 SSCB 42 in Type 1 | https://ftp.txdot.gov/plans/State-Let-Construction/2026/06%20June/06%20Plans/Armstrong%200042-05-033.pdf | Extracción textual de cotas; captura fallida; no afirmar cotejo gráfico ni cumplimiento estructural |
| US42 | FHWA, 2016 Interstate Standards, 2018; Green Book regla 2022 | https://www.fhwa.dot.gov/design/standards/181105.cfm ; https://www.fhwa.dot.gov/programadmin/rrr2021.cfm | Incorporación federal, no tabla de diseño íntegra |

### 8.2 Clase, tronco y medianas
US33 tabla 8-1/§8.1.7: 12 ft carril=3.6576→3.6. Objetivo exterior 12 ft→3.6; interior 2+2 8 ft=2.4384→2.4; 3+3 o más 12 ft→3.6. Mínimos explícitos 2+2 exterior 10 ft=3.048→3.0, interior 4 ft=1.2192→1.2. No aplicar objetivo a toda vía estadounidense. US-S04 agrega 2.4 como objetivo estatal; US-S03/05 conservar alternativas contextualizadas. US-L11 12 ft; 11 ft sólo excepción/restricción documentada. No usar arcén para etiquetar N/S/W. US33 §8.1.8: auxiliar igual o mayor que adyacente; 10 ft arcén, 6 ft caso de weaving LOS A/B, no regla general.

US34 item Median Width incluye arcenes internos; US33 fig.8-3 dibuja cota urbana 24–30 ft entre bordes interiores de carriles, con zona central de 4 ft típica y arcenes dentro. US24 §4.10.15: deprimida 48–76 ft (48 mínimo de referencia sin barrera continua; 76 deseable según contexto), urbana flush 24–30, no universal. US31 rango rural 50–100 ft; no asumir cota neta si no se define. M_neta_original=M_agregada_original−arcén_i−arcén_d **si y sólo si** la fuente incluye arcenes. Restar en pies antes de convertir; P13 a cada componente, no truncar sumas. US40 proyecto rural US271 indica 76 ft y arcenes interiores 4 ft; captura no recuperada, convención del plano no confirmada; no se utiliza como prueba de cota neta.

| Agregada ft | Arcenes internos ft/lado | Neta ft | Exacta m | Neta ARN m |
|---:|---:|---:|---:|---:|
|24|8|8|2.4384|2.4|
|30|12|6|1.8288|1.8|
|48|4|40|12.192|12.1|
|76|4|68|20.7264|20.7|
|76|12|52|15.8496|15.8|

US-M06 queda dimensionable por condición, no tres variantes ratificadas. Ejemplos A no zonables Ground/Slope, PW1.5 cada lado, sin certificar sección real:

| Configuración | Lane por sentido | Arcén exterior / interior por lado | M neta | C | W | HW |
|---|---|---|---:|---:|---:|---:|
| Freeway urbana 2+2 | 2×3.6 | 3.6 / 2.4 | 2.4 |28.8|31.8|15.9|
| Freeway urbana 3+3 | 3×3.6 | 3.6 / 3.6 | 1.8 |37.8|40.8|20.4|
| Highway rural 2+2 | 2×3.6 | 3.0 / 1.2 |20.7|43.5|46.5|23.25|
| Freeway rural 4+4 | 4×3.6 | 3.6 / 3.6 |15.8|59.0|62.0|31.0|

Ejemplo antiguo W66.8 en §6 sólo hipótesis de mediana neta 23 m; no equivale a agregado de 76 ft. Si excede W64 o requiere alineamientos independientes, dos networks. No usar PW como clear zone. Barrera dentro de envolvente central cuando proceda, sin garantía de espacio de trabajo, WF-08.

### 8.3 Rampas y conectores (US23, tabla 15-4)
Notas cotejadas: arcén interior roadway 2 o 4 ft; si barrera longitudinal, al menos 4 ft desde borde lane; estructuras 4 ft desde borde a cara nominal de rail. Exterior rampa sin bordillo 6–8 ft, conector 8 ft. Lane único 14 ft=4.2672→4.2; multicarril 12 ft=3.6576→3.6 (permitido en rampas múltiples). Fila curbed 22 ft=6.7056→6.7, sin arcenes listados: no interpretarla como ancho de cada lane funcional. Registrar contexto, no transferir a todo US ni confundir con giro auxiliar. A Ground/Slope, PW1.5 cada lado, no zonables:

| Configuración | Interior | Lane(s) | Exterior | C | W | HW |
|---|---:|---|---:|---:|---:|---:|
| Rampa 1 sin barrera |0.6|4.2|1.8|6.6|9.6|4.8|
| Conector directo 1, arcén 4 ft fuente |1.2|4.2|2.4|7.8|10.8|5.4|
| Conector directo 2, arcén 4 ft fuente |1.2|2×3.6|2.4|10.8|13.8|6.9|

Los arcenes no contienen cuerpo de barrera. Si se agrega barrera ajustar envolvente y no sumar holgura ya contenida en arcén. En Elevated/Bridge/Tunnel determinar PW, barandas y offsets según sección; no imponer mínimo Ground/Slope. US-L13/14 y US-S08/09 prevalencia de las notas.

### 8.4 Bicicleta protegida bidireccional a nivel calle
US16 NACTO 3.ª ed. 2025, Contraflow and Two-Way Protected Bike Lanes > Dimensions: 13 ft=3.9624→3.9 agregado recomendado, 8 ft=2.4384→2.4 absoluto sólo tramo corto excepcional. Nueva fila US-B13, no igualar a US-B08 elevada ni US-B11 no protegida (9 ft excepcional). No 3.9 por sentido. Se corrige la redacción US-B08: dos lanes en total (uno por sentido), o alternativa nativa por comprobar, nunca dos por sentido por defecto. Guardar ancho agregado original y útil calculado. Si dos lanes independientes: 13/2=6.5 ft=1.9812→1.9 cada uno (3.8 total, no redondear a 3.9); A deliberada 2.0×2=4.0 sin holguras; para objetivo útil conservador de 13 ft junto a bordillo, 2.1×2=4.2, menos 6 in=0.1524 →4.0476 útil si resto de resguardos está en buffer y no hay gutter. No confundir 4.2 física con 4.0476 útil. US17 parking buffer ≥3 ft=0.9144→0.9 (A 1.0 para no bajar), no contar apertura de puerta como útil; resguardo a bordillo no transitable; gutter adicional si existe. Separador bajo y holgura contenidos en buffer según tipo; no sumar dos veces. NACTO recomienda 2–3 ft buffer de barrera baja, ≥3 ft si velocidad puede superar 25 mph, no regla global. Marcas amarillas discontinuas entre sentidos según US16; WF-03/05, conflictos de nodos no resueltos.

Ejemplo A W16 zonable sin parking: PW2.4 + dos lanes auto de 3.0 + buffer 1.0 + dos lanes bici de 2.1 + PW2.4 =16.0, C11.2, HW8. Carriles asimétricos en C, bici hacia un solo borde; ancho útil 4.0476 según supuestos anteriores. Si agregar parking unilateral 7 ft→2.1 C pasa a 13.3, PW1.35 no permitido Ground/Slope; W24 candidato o rediseñar composición; parking sólo C. No ampliar lanes sólo para llenar W.

### 8.5 Acceso estrecho, shared court y alley
US37 Seattle Neighborhood Yield: un espacio de paso 11 ft=3.3528→3.3 compartido por sentidos, NO dos carriles de 3.3. Figura 40 ft: 6 ft peatonal+5 ft verde+11 ft paso+7 ft flex unilateral+5 ft verde+6 ft peatonal. ROW 40 ft=12.192, no W directo; si flex usado íntegramente para parking, C=3.3+2.1=5.4, W16 PW5.3 simétrico, zona lateral por lado 1.8 útil +1.5 verde +2.0 remanente; comportamiento de paso alternado no validado. Figura Commercial Alley: 20 ft=6.096→6.0 corredor, gálibo 26 ft=7.9248, no ancho por lane.
US38 Portland privado (no calle pública): alley calzada mínima 16 ft=4.8768→4.8, sin acera segregada; ampliación si emergencia/giros. Shared court mejora física mínima 16 ft=4.8768→4.8; corredor libre 12 ft=3.6576→3.6 (<9 lotes), 15 ft=4.572→4.5 (≥9 lotes); velocidad de diseño ≤10 mph, no confundir con speed editor. Diseño compartido a nivel, sin duplicar espacio peatonal/vehicular; emergencia requiere aprobación; no asfalto en shared court según §III.K.2. US-L18 dividir en acceso privado, alley comercial y shared court, anteriores 3/4/5.5 no presentar como ancho normativo universal; mantener hipótesis hasta selección de casos. A alley no zonable W8 con C4.9 elegida deliberadamente para superar 16 ft exactos y PW1.55 por lado (derivado, no truncado), no certificar emergencia; o C4.8 truncado, PW1.6, submínimo fuente. Shared court W8 con C4.9 pavimentado y corredor libre 3.6 o 4.5 integrado, no sumar corredor adicional, viabilidad nativa pendiente. No aplicar excepción gravel.

### 8.6 Barreras, señales y transporte
US35: barrera rígida anclada deflexión esperada 0 a <1 ft bajo impacto TL-3 de referencia; semirrígida 24–60 in (0.6096–1.524 m), no equivalen a ancho físico ni anchura de trabajo; MGS altura 31±1 in (0.7874±0.0254 m) cota vertical. US36 offset 1 ft=0.3048→0.3 desde borde de circulación a pie de barrera y 1.5 ft=0.4572→0.4 desde cara bordillo a obstáculo (referencias distintas). No sumar con arcén si ya contenido; no usar offset general en vez de mínimo específico de rampa. US41 SSCB 42 in altura=1.0668, base 24 in=0.6096→0.6, coronación 8 in=0.2032→0.2; cotejo textual únicamente, contextual, sin certificación. Anchura de trabajo, anclajes, transición, terminales, barreras flexibles por dispositivo WF-08 y caso P2. MUTCD actual Rev1 dic2025 efectiva 05/03/2026 US39, señal R2-1 en mph; contrato visual WF-03. Guardar señal original mph y km/h exacto, speed editor=mph×1.609344/50 (ejemplo 65 mph=104.60736 km/h→2.0921472), no redondear a decenas; señal y velocidad nativa aún no ratificadas. US40 texto de proyecto urbano incluye 16 ft TWLTL (4.8768→4.8; no lane funcional), no es verificación as-built. Transporte/terminales específicos mantienen US-Txx como candidatos; andenes y terminales, sistemas específicos P2 por subtipo. No reabrir BRT genérico ni desvío ciclista posterior excluido por usuario.

### 8.7 Disposición de brechas
- P1 clase/rampas: suficiente con texto estatal primario y alcance explícito federal; no acceso AASHTO íntegro, no atribuir tabla 2018. Mediana neta: suficiente mediante figura TxDOT y convención FHWA, sin extrapolar a documentos ambiguos. Ciclo protegido bidir: suficiente US16/17; acceso estrecho: suficiente US37/38, no as-built ni emergencia. No ratificar N/S/W, no prometer funcionamiento de lanes.
- P2 históricos y as-built, terminales/peajes/andenes, modelos barreras y textos AASHTO completos para certificación o especialización. Documentos opcionales si usuario los tiene: AASHTO Green Book 7th 2018 e Interstate Standards 2016, planos de calle histórica con cotas/as-built, manual de operador transit/terminal y ficha de barrera seleccionada. No exigir compra ni adjuntos para núcleo.
- X WF-05 shared/yield/ciclo/TWLTL/transportes, WF-03 marcas mph, WF-08 componentes y barreras, WF-19 datos; WF-09 por elevación. No nuevos bloqueos circulares. Cerrar WF-22 como investigación focalizada suficiente, análogo a DE/AU, no exclusión de especializaciones ni ratificación; WF-02 abierto por ES y JP/IT residuales. Investigación directa, sin subagente ni CS1. Capturas US40/41 fallidas; no declarar cotejo visual.
