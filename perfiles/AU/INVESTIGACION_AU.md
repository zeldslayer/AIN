# ARN — Perfil dimensional AU v0.3
Fecha 2026-12-02. Investigación inicial, no ratificación ni validación en CS1. Estándar vinculante v1.3 preservado; N/S/W son propuestas ARN, no categorías de Austroads. Todos los anchos nominales ARN en m a 0.1 por truncamiento; valores originales y coordenadas se preservan. — = no generar automáticamente. O = referencia oficial (guía/criterio de autoridad, no ley universal); P = práctica existente documentada; D = diseño de proyecto (no as-built); A = adaptación/propuesta ARN. Cada fila N/S/W es A incluso cuando coincide con O. LHT: izquierda en sentido de marcha; inversión nativa por comprobar, no duplicar sin necesidad. Parking C; arcenes C (incluso sin sellar); PW mínimo 1.5 Ground/Slope únicamente; PW autopista grava 1.5 cada lado en Ground/Slope (interpretación v1.13 sobre otros niveles, ver CONTEXTO); zoning múltiplos 8 salvo excepción gravel 10/12 ya acordada.

## 1. Fuentes y evidencias
- AU01 O: [Austroads AGRD03-26](https://austroads.gov.au/publications/road-design/agrd03), edición 4.0, 26/06/2026, ficha editorial: modifica tablas urbanas 4.3/4.4 y medianas §4.7; PDF completo aportado por usuario, consultado directamente; véase revisión AU12. [Ed. 3.4 2021](https://austroads.gov.au/publications/road-design/agrd03-ed3.4) supersedida. No atribuir datos de suplementos previos a nueva edición sin comparar.
- AU02 O: [Main Roads WA, suplemento Part 3, D24#960516, 41 pp](https://assets.mainroads.wa.gov.au/download/assets/MRWA%2BSupplement%2Bto%2BAustroads%2BGuide%2Bto%2BRoad%2BDesign%2B-%2BPart%2B3%2B-%2BGeometric%2BDesign/103fb902390f11f1aeedbe72683d0494), figs 1.4/1.5 p16, tablas 4.3/4.4/4.5 pp18–19. Capturas comprobadas. Arterial 3.5 general, 3.0–3.4 lentas con pocos camiones; 3.3 como departure en restricciones; exterior 4.2 pesado; 4.2–4.5 compartido bici; service 3.4–5.5, bus 3.5–4.5, tram 3.3. Freeway 3.5, rampas rango 3.5–4.5, arcenes 3.0 exterior y mediana en figuras, mediana variable. ALR 4+4: 1.5 exterior y 1.0 interior, solo contexto específico de gestión. Rural 2×3.5, arcenes por lado 1–2.5 según PCU/día (no equiparar PCU con AADT).
- AU03 O/P: [Queensland TMR RPDM vol3 Part3 julio 2025](https://www.tmr.qld.gov.au/_/media/busind/techstdpubs/road-planning-and-design/road-planning-and-design-2nd-edition/rpdmsuppvol3part3.pdf), pp8–11, tablas 4.2.6(a/b), 4.3.2; pp71–72 G.4.1(a/b/c). Capturas pp9–10 verificadas. Arterial restringida 3.3–3.5; rutas bus 3.3–3.7; exterior motorway 2.5–3.0 (2.5 restringido, 2.0 no aceptado en ese contexto). Rural 250–400 vpd carril 3.25 arcén 1; 400–1000 carril 3.25 + 1.25 arcén o 3.5 +1; 1000–2000 3.5 +1/1.5; 2000–4000 3.5 +1.5/2. Para >4000 WCLT y ATLM; WCLT de 0.6/0.8/1.0 para 60/70–80/≥90 km/h (entre centros de marcas). G.4.1b a ≥90: B-double 3.25 +1.75; road train tipo 1 3.5 +1.5; tipo 2 3.75 +1.25 (seal 11 m). Apéndice A.2.2 reconoce existentes de bajo volumen con seal <8.5; no medición individual. Rural ciclo prioritario ≥80: arcén sellado 1.5 (<6000 vpd), 2.0 (6000–12000), 2.0 mínimo y 2.5 preferido (>12000), condicionados por barreras/vehículos.
- AU04 O: [Sydney Streets Code 2021](https://www.cityofsydney.nsw.gov.au/-/media/corporate/files/publications/design-codes-technical-specifications/sydney-streets-code.pdf?download=true), figs37/42 pp132/171, §E4.2 p134. Texto accesible, captura fallida. Preferencias máximas locales (no mínimos): local 1 carril/sentido 2.75, parking 2.1; 2 carriles/sentido 2.9, parking 2.2; un sentido 3.0; subarterial principal 3.2, adicional 2.8–2.9, parking 2.3. Acera útil local baja actividad mínimo 1.6 con zona de paso 0.6, preferido 2.3 con zona de paso 0.6; alta actividad mínimo 2.3, preferido 3.2; main street 2.7 mínimo, 3.7–3.9 preferido; centro 3 mínimo, 4+ preferido. Mobiliario local baja actividad 0.6 mínimo, 1.5 preferido. Excepción 1.2 con apartaderos de 1.8; no simular cumplimiento universal.
- AU05 O: [NSW Cycleway Design Toolbox](https://www.transport.nsw.gov.au/system/files/media/documents/2023/Cycleway-Design-Toolbox-Web.pdf), §§3.1.3 p22, 3.2.3 p32, shared path pp50–51. Texto accesible, captura fallida. Pista unidireccional 3.0 preferido, 2.0 hasta 150 ciclistas/h, 1.5 mínimo restringido; bidireccional 4 preferido ruta prioritaria, 3 mínimo recomendado, 2.4 local restringido; 2.0 absoluto bajo uso no prioritario. Buffer junto parking 1.0 (0.5 mediana +0.5 marca); sin parking o mismo sentido se puede considerar 0.4. Shared path 4 deseado, buffer 1.0. No generalizar a carril marcado.
- AU06 D: [Fishermans Bend public transport and active mode link, feasibility report](https://www.vic.gov.au/sites/default/files/2024-12/01-Fishermans-Bend-public-transport-and-active-mode-link-report.pdf), §5 p37 (PDF p40), 2016. Captura verificada. E-class, entre ejes 3.353 normal, 3.8 easy-access stop, 4.0 postes centrales; gálibo respecto a rail cercano 1.420 a estructuras y tráfico opuesto, 0.900 a tráfico mismo sentido. Son distancias de eje/gálibo, no ancho de lane. VRIOGS 005.1 citado indirectamente.
- AU07 O: [Transport Victoria, speed limits](https://transport.vic.gov.au/road-and-active-transport/road-rules-and-safety/speed-limits), zonas típicas y defaults 50 urbano/100 rural; 110 en freeways específicas. [LHT](https://transport.vic.gov.au/road-and-active-transport/road-rules-and-safety/tourists-driving-in-victoria); [hook turns](https://transport.vic.gov.au/road-and-active-transport/road-rules-and-safety/hook-turns); [trams](https://transport.vic.gov.au/road-and-active-transport/road-rules-and-safety/driving-with-trams). Hook turn derecho desde izquierda para liberar tranvías, sin equivalente nativo verificado. Trams compartidos y segregados.
- AU08 D/P: [Sydney Bourke Street cycleway design 08/12/2008](https://meetings.cityofsydney.nsw.gov.au/Data/Planning%20Development%20and%20Transport%20Committee/20081208/Agenda/081208_pdtc_item03_attachmentb.pdf), p4, p17. Calzadas existentes típicas 12.8 y aceras 3.6 por lado (P, no medición de un tramo singular); proyecto propone 2×1.1–1.2 bici, separador 0.4, parking 2×2.0–2.1, circulación 2×2.9; bus 3.1 y bici total 2.2. Plataforma bus 2.4×15. No asumir ejecución ni sumar extremos de rangos arbitrariamente; captura fallida.
- AU09 D: [Norwest Boulevard, Bella Vista, REF agosto 2020](https://www.transport.nsw.gov.au/sites/default/files/media/documents/rww/projects/01documents/norwest-boulevard-bella-vista/norwest-boulevard-bella-vista-ref-aug-2020.pdf), tablas 3-1/3-2 pp29–31. Diseño, no as-built: 70 señalizado/80 proyecto, general 3.3, giro 3.2, bus 3.5, mediana 2.6–7.6 (convención fuente por verificar), shared path 2.5, acera 1.5. Captura fallida.
- AU10 O: [DORAS TS00066 v1.00 24/10/2024](https://standards.transport.nsw.gov.au/search-standard-specific/?id=AST+-+0006256%3A2024), ficha, no tablas consultadas. [Bus Stops TS04951.4](https://standards.transport.nsw.gov.au/search-standard-specific/?id=AST+-+0004461%3A2022), ficha, no tablas consultadas.
- AU11 O/P: [Victoria Planning Scheme 56.06](https://planning-schemes.app.planning.vic.gov.au/Wangaratta/ordinance/56.06), Table C1, extracto indexado: 7–7.5 m calzada con parking bilateral compartido; no modelar como dos lanes más dos parkings de ancho completo. Página dinámica no accesible íntegra.

- AU12 O: Austroads, AGRD03-26, edición 4.0 (junio 2026), PDF aportado por usuario `AGRD03-26_Guide_to_Road_Design_Part_3_Geometric_Design-Sep-2026.pdf`. Páginas impresas = página PDF menos 17. Consulta directa focalizada; detalle y precedencia en sección 11. No redistribuir PDF.

## 2. Carriles nominales propuestos
| Familia | N | S | W | Base / condición |
|---|---:|---:|---:|---|
| Residential | 2.7 | 2.9 | 3.2 | AU04, 2.75→2.7; 3.2 propuesta amplia |
| Local Street | 2.7 | 3.0 | 3.2 | AU04 baja velocidad |
| Collector | 3.0 | 3.2 | 3.5 | AU02/04 |
| Arterial urbana | 3.3 | 3.5 | — | AU12 §4.2.5; 3.2 variante local lenta AU04 |
| Avenue/Boulevard | 3.0 | 3.2 | 3.5 | AU02/04 adaptación |
| Industrial | — | 3.5 | 3.7 | AU02/03 tráfico pesado; no universal |
| Exterior pesado | — | 4.2 | — | AU02 |
| Arterial suburbana | 3.3 | 3.5 | — | AU02/03/09 |
| Rural Local | 3.1 | 3.2 | 3.5 | AU12 tabla 4.5 y AU03; 3.0 solo adaptación histórica/local |
| Rural Collector | 3.2 | 3.5 | 3.7 | AU03 road train 3.75→3.7 |
| Rural Highway | — | 3.5 | — | AU02; variantes road train contextualizadas aparte |
| Freeway/Motorway | — | 3.5 | — | AU02 |
| Freeway restringida | 3.3 | 3.5 | — | AU12 A.1: EDD a 100 km/h; 3.1 a 80 km/h como subtipo aparte |
| Rampa 1 carril | 3.5 | 4.0 | 4.5 | AU02/AU12 rango; AU14 confirma 4.0 en salida típica WA; 3.5/4.5 contextuales pendientes de Part4C nacional, ver §12 |
| Rampa 2 carriles | — | 3.5 | — | AU13 §5.2.2 WA, ver §12; no extrapolar a AU nacional |
| Auxiliary/turn | 3.0 | 3.2 | 3.5 | AU09 |
| Service Road | 3.4 | 3.5 | 4.0 | AU02 rango |

## 3. Laterales
| Componente | N | S | W | Base |
|---|---:|---:|---:|---|
| Acera útil residencial | 1.6 | 2.3 | 2.5 | AU04; N con paso adicional en referencia |
| Acera útil comercial | 2.3 | 2.7 | 3.7 | AU04, 2.3 local actividad media-alta |
| Acera alta demanda | 3.0 | 4.0 | 6.0 | AU04; W propuesta |
| Parking paralelo | 2.1 | 2.2 | 2.3 | AU04; C |
| Parking carga | 2.3 | 2.5 | 3.0 | A provisional |
| Mobiliario | 0.6 | 1.5 | 2.0 | AU04 |
| Arbolado | 1.2 | 1.5 | 2.5 | A provisional, suelo y raíces no simulados |
| Césped | 0.5 | 1.5 | 2.5 | A provisional |
| Fachada | 0.3 | 0.6 | 1.0 | A provisional |
| Bordillo integrado | 0.0 | 0.0 | 0.0 | regla ARN |

## 4. Arcenes y medianas
| Componente | N | S | W | Base |
|---|---:|---:|---:|---|
| Arcén rural local | 1.0 | 1.2 | 1.5 | AU03; 1.25→1.2 |
| Arcén rural arterial | 1.5 | 2.0 | 2.5 | AU02/03 condicionado demanda/bicicleta |
| Arcén exterior motorway QLD | 2.5 | 3.0 | — | AU03; N restringido |
| Arcén exterior WA freeway | — | 3.0 | — | AU02 |
| Arcén interior WA freeway | — | 3.0 | — | AU02 |
| Arcén exterior ALR | — | 1.5 | — | AU02 fig1.4, estático ARN si procede, no gestión dinámica |
| Arcén interior ALR | — | 1.0 | — | AU02 fig1.4 |
| Arcén de rampa | 1.0 | 1.5 | 2.0 | A genérico pendiente Part4C; WA exterior habitual 3.0, interior 0 ordinario solo si condiciones lo permiten (AU13/14), ver §12 |
| PW freeway Ground/Slope | 1.5 | 1.5 | 1.5 | grava, CONTEXTO v1.13; otros niveles sin ese mínimo |
| PW rural | 1.5 | 2.0 | 2.5 | A, no clear zone |
| WCLT separador pintado | 0.6 | 0.8 | 1.0 | AU03 por velocidad 60/70–80/≥90, no N/S/W de carretera |
| Mediana pintada urbana | 0.6 | 1.0 | 2.0 | A |
| Mediana elevada urbana | 1.0 | 1.5 | 2.0 | A |
| Refugio | 1.8 | 2.5 | 3.0 | A |
| Mediana verde | 2.5 | 4.0 | 6.0 | A |
| Mediana freeway neta | 2.0 | 4.0 | 8.0 | A; AU02 variable, no mínimos certificados |
| Barrera compacta | 0.8 | 1.2 | 2.0 | A, no anchura de trabajo certificada |

WCLT es espacio pintado no lane ni TWLTL; ancho fuente entre centros de líneas, aproximación visual ARN. Marcas simples/dobles sin ancho adicional según estándar. Unsealed/single-lane seal de QLD: ancho de formación real 8.0 (sin sellar), 8.7 (3.7 sellado+2.5 sin sellar por lado), 8.0 sellado dos carriles. En ARN no simular encuentros por arcén sin evidencia; posible representación visual con dos lanes en superficie mixta, pendiente de resolver. No extrapolar gravel zoning; las carreteras rurales de acceso pueden ser zonables según reglas existentes, ejemplos de highway no zonables.

## 5. Ciclovías
| Componente | N | S | W | Base |
|---|---:|---:|---:|---|
| Carril marcado unidireccional | 1.5 | 1.8 | 2.0 | A; no transferir mínimos de pista segregada como norma |
| Pista protegida unidireccional (banda) | 2.0 | 2.5 | 3.0 | AU12 §4.9.5; 1.5 reservado a variante restringida NSW AU05 |
| Pista protegida bidireccional (total) | 2.4 | 3.0 | 4.0 | AU05; N restringido |
| Buffer sin parking | 0.4 | 0.6 | 1.0 | AU05; N condicionado |
| Buffer parking | 0.6 | 1.0 | 1.2 | AU05; N adaptación no ideal |
| Separador físico | 0.4 | 0.5 | 0.8 | AU05/08; si dentro del buffer no sumar |
| Shared path | 2.5 | 4.0 | 5.0 | AU05/09; N restringido |
| Buffer shared path | — | 1.0 | 1.5 | AU05 |

Ancho útil puede ser inferior al físico con bordillo/obstáculos. Evitar doble conteo. Pista 2.4=2×1.2; 3=2×1.5; 4=2×2.0. No prometer que ciclistas usen el arcén o compartan bus lane sin confirmar tipo/vehículos permitidos. Mantener ciclovía en mediana solo rectas según estándar.

## 6. Transporte especializado
| Componente | N | S | W | Base |
|---|---:|---:|---:|---|
| Bus lane no adyacente a bordillo | 3.3 | 3.5 | 3.7 | AU12 tabla 4.23; 3.3 solo referencia estatal restringida AU03 |
| BRT independiente | — | 3.5 | 4.0 | A a partir AU02; no estándar BRT confirmado |
| Bus/bici compartido | 3.7 | 4.5 | — | AU12 tabla 4.24: mínimo 3.7/4.0/4.3 a 60/70/80; S propuesta; funcionalidad no verificada |
| Bahía bus | 3.0 | 3.5 | 4.0 | A pendiente TS04951.4 |
| Andén bus | 1.8 | 2.4 | 3.0 | AU08 ejemplo 2.4; N/W A |
| Taxi lane | 3.0 | 3.2 | 3.5 | A |
| Bahía taxi | 2.1 | 2.2 | 2.3 | A de parking AU04 |
| Tranvía integrado, por vía | 3.0 | 3.3 | 3.5 | AU02 3.3; N/W A |
| Tranvía segregado, por vía | 3.3 | 3.5 | 3.8 | A; no confundir entre-ejes AU06 |
| Andén lateral tram | — | 2.5 | 3.5 | A pendiente DSAPT/gálibo |
| Andén central tram | — | 4.0 | 5.0 | A pendiente |

AU06 entre-ejes 3.353/3.8/4.0 originales; conservar como referencia de posición (no ancho nominal). Si dos bandas de 3.3 contiguas, centros separados 3.3, no 3.353; solución deliberada con separación adicional o bandas mayores debe verificarse. No asumir que postes centrales caben solo porque entre-ejes 4.0. Melbourne hook turn, easy-access stop y carril compartido: registrar como candidatos, no prometer comportamiento. Tram integrado no sumar lane vehicular y ferroviario al ancho físico dos veces; DLC/AI/donantes pendientes de WF-05.

## 7. Velocidades
AU07 Victoria: shared 10→0.2; parking/recintos 20→0.4; zona calmada 30→0.6; local señalizada 40→0.8; urbana 50→1.0; arterial 60→1.2, 70→1.4, 80→1.6; rural 80/100→1.6/2.0; freeway 100/110→2.0/2.2. Default no señalizado 50 en área urbana, 100 fuera, Victoria. No asumir límites iguales en todo país ni confundir velocidad proyecto. No se investiga NT 130 en esta sesión.

## 8. Ejemplos geométricos (A; no juego)
C=2(HW−PW); X negativo a izquierda mirando hacia +Z en vista conceptual; no afirmar signo de dirección del editor.
| Sección | W | HW | PW | C | Componentes |
|---|---:|---:|---:|---:|---|
| Residential N |16|8|3.1|9.8|2×2.7 carril, 2×2.2 parking, 2×(2.3 acera+0.8 franja)|
| Residential S |16|8|2.9|10.2|2×2.9 carril, 2×2.2 parking, 2×(2.3+0.6)|
| Residential W |16|8|2.6|10.8|2×3.2 carril, 2×2.2 parking, 2×(2.3+0.3)|
| Rural QLD 250–400 |11.4|5.7|1.5|8.4|2×3.2, 2×1.0 arcenes, 2×1.5 PW; referencia sellada 8.5, ARN 8.4|
| Rural WCLT tipo1 |14.0|7.0|1.5|11.0|2×3.5 carril, 2×1.5 arcén, WCLT1.0, 2×1.5 PW|
| Freeway WA 2+2 |31.0|15.5|1.5|28.0|4×3.5, 4×3.0 arcenes, mediana neta 2.0 propuesta, 2×1.5 PW|
| Freeway WA 3+3 |38.0|19.0|1.5|35.0|6×3.5, 4×3.0, mediana2.0, 2×1.5 PW|
| Freeway WA 4+4 ALR estática |38.0|19.0|1.5|35.0|8×3.5, 2×1.5 exterior, 2×1.0 interior, mediana2.0, 2×1.5 PW|

Residential bilateral parking C, zoning 16; posiciones S ±1.45 carril, ±4.0 parking, ±5.4 franja (entre 5.1 y 5.7), ±6.85 acera (5.7–8). W franja 0.3 es adaptación compacta, no cumple mobiliario AU04 mínimo 0.6 si se pretende mobiliario; dejar libre o elegir mayor módulo. N/S/W no cambia funcionalidad. Rural/Freeway no zonables. WCLT X±2.25 carril, ±4.75 arcén, ±6.25 PW, mediana X0. Freeway 2+2: X±5.75 carril interior, ±9.25 exterior, ±2.5 arcén interior, ±12.5 exterior, ±14.75 PW, mediana X0. ALR estática y 3+3 mismo W por conversión de arcenes; no implementar conversión dinámica ni afirmar compatibilidad. Mediana variable AU02 elegida 2.0 por propuesta compacta, no estándar de barrera. Los anchos de carretera WA publicados como pavement width son C por calzada (no PW del editor).

## 9. LHT y catálogo
No duplicar redes simétricas solo por país. Separar geometría, funcionalidad y visuales según matriz EU; registrar handedness objetivo, modo de inversión nativa pendiente, marcas direccionales, props/señales relativos a sentido y lado, asimetrías, variantes espejo solo si no funcionan nativamente. Transformación geométrica conceptual X→−X si corresponde, no asumir inversión simultánea de direcciones/flags. En LHT arcén exterior izquierdo en sentido de marcha, interior derecho; sobrepaso a derecha. No imponer modelo RHT del mapa a AU sin verificar. Hook turn, gestión dinámica ALR, single-lane seal y 2+1 requieren evidencia nativa; no crear fases de pruebas ni mods obligatorios. 

## 10. Pendientes
Vigencia cruzada suplementos, Part4C rampas, AS2890/1428 y DSAPT accesibilidad, datos de obras ejecutadas con sección medida (Bourke/Norwest son diseños y contexto, no as-built), anchos andenes y barreras, carriles bus/bici, road trains y comportamiento LHT, gravel y single-lane seal. No consultar addons.zip nuevamente: no se necesitan parámetros vanilla nuevos para este paso; contraste funcional posterior. No crear assets ni aplicación. No preguntas HITL imprescindibles. WF-31 cerrado solo investigación inicial; WF-32 refinamiento parcial, abierto para asuntos restantes; WF-02 abierto. Siguiente JP.


## 11. Revisión directa AGRD03-26 (AU12), v0.2 — prevalece sobre cualquier discrepancia anterior

Guía técnica, no ley nacional. NDD ordinario; EDD excepcional con aprobación de autoridad y evaluación de riesgo; no acumular mínimos relacionados (§1.3, apéndice A). Las calles de función place y las municipales conservan fuentes locales (§2.1, 4.2.5). No se modifica estándar ARN v1.3.

| Componente | N | S | W | Evidencia y condición |
|---|---:|---:|---:|---|
| Arterial urbana general | 3.3 | 3.5 | — | 4.2.5; 3.0–3.4 para baja velocidad y pocos camiones (tabla 4.3); 3.2 anterior queda subtipo local |
| Freeway urbana | — | 3.5 | — | tabla 4.4 p52 |
| Freeway urbana EDD 100 km/h | 3.3 | — | — | tabla A.1 p295; 3.2 junto a arcén >=1 excepcional |
| Freeway urbana EDD 80 km/h | 3.1 | — | — | tabla A.1 |
| Rampa | 3.5 | 4.0 | 4.5 | tabla 4.4 rango; elección por nº carriles aún pendiente Part4C |
| Arcén exterior freeway urbana | 2.0 | 3.0 | — | tabla 4.4; 3.0 junto a barrera o >=3 carriles; QLD más restrictivo |
| Arcén interior freeway urbana | 1.0 | 3.0 | — | mismas condiciones; no combinar reducciones libremente |
| Arcén exterior rural dividido | 2.5 | 3.0 | — | tabla 4.6 p54, AADT <20000/>20000 |
| Arcén interior rural dividido | — | 1.0 | — | tabla 4.6 |
| WCLT | 0.6 | 1.0 | — | §4.7.3 pp86–87, 80+ km/h; 0.6–<1.0 EDD; QLD reglas propias |
| Refugio con táctiles y señales | — | 2.5 | 4.0 | tabla 4.15 p79; 4.0 cruce señalizado en dos etapas; 1.8 compacto solo ARN |
| Mediana plantación y drenaje | — | 10.0 | — | tabla 4.15; medianas verdes compactas anteriores siguen adaptación |
| Mediana flexible (envolvente) | 2.2 | 4.0 | 6.2 | tabla 4.15, §4.7.2; S elegido ARN, no certificación barrera |
| Mediana hormigón sin arcén | — | 1.6 | — | tabla 4.15; 0.8 solo contexto restringido lento y recto; no confundir ancho barrera con envolvente |
| Carril bici marcado 60 km/h | 1.2 | 1.5 | 2.5 | tabla 4.19 p115, N/W extremos aceptables |
| Carril bici marcado 80 km/h | 1.8 | 2.0 | 2.7 | tabla 4.19 |
| Ciclovía 100 km/h | 2.0 | 2.5 | 3.0 | tabla 4.19: separación física esencial >80 |
| Bus junto a bordillo 60 km/h | 3.7 | 4.5 | — | tabla 4.23 p126 |
| Bus junto a bordillo 80 km/h | 4.3 | 4.5 | — | tabla 4.23 |
| Bus+bici compartido 60/70/80 | 3.7 | 4.0 | 4.3 | aquí columnas son velocidades, no N/S/W; tabla 4.24 p130 |
| Reserva tranviaria central sin parada | — | 11.6 | — | §4.10.3 p132 |
| Reserva tranviaria central con parada | 12.2 | 12.8 | — | §4.10.3 |
| Mediana residual para parada tranvía | 2.9 | 3.1 | 3.7 | §4.10.3; no equivalente directo a ancho de andén aislado |

### Rural no dividido: tabla 4.5 p53, sección de referencia y adaptación
| AADT | Carriles fuente | Arcén total por lado | Sellado mínimo por lado | Calzada fuente | W ARN con PW adicional 1.5 por lado |
|---|---|---:|---:|---:|---:|
| 1–150 | 1×3.7 | 2.5 | 0 | 8.7 | 11.7 |
| 150–500 | 2×3.1 | 1.5 | 0.5 | 9.2 | 12.2 |
| 500–1000 | 2×3.1 a 3.5 | 1.5 | 0.5 | 9.2–10.0 | 12.2–13.0 |
| 1000–3000 | 2×3.5 | 2.0 | 1.0 | 11.0 | 14.0 |
| >3000 | 2×3.5 | 2.5 | 1.5 | 12.0 | 15.0 |
Arcén total incluye parte sellada: nunca sumar ambos. PW 1.5 rural es elección de ejemplo, no regla fija rural. Single-lane seal <150 AADT nacional vs QLD <250 contextual; W 11.7 es propuesta, no funcionamiento confirmado. Apéndice A.2.2 p295 documenta calzadas existentes comunes 7.9/8.6 m a 150–500 vpd, no caso individual as-built. Rutas pesadas: sellado mínimo 7.0 m cuando designadas o >15% pesados; §4.2.4 p49 cita 3.7 para determinadas combinaciones largas, no todos los camiones.

### Vías de servicio y separadores
Tabla 4.27 p140: un sentido 3.4 residencial/industrial; espacio conjunto bidireccional 4.4 residencial y 5.5 industrial (no ancho individual de carril); parking 1.8/2.5 respectivamente. Tabla 4.28: con parking bilateral residencial un sentido 7.0, dos sentidos 8.0; industrial 8.4/10.5. No forzar lanes independientes de ancho completo en secciones compartidas. Tabla 4.29 p142: separador exterior 2.4 deseable para separación física, 3.5 servicios, 5.0 mínimo para bahía bus; anchura excluye arcenes. Propuesta ARN N/S/W separador 2.4/3.5/5.0 según función, no intercambiables.

### Transporte y accesibilidad
Tabla 4.25 p131 confirma entrevía 3.353 sin postes y 4.0 con postes, gálibo de vía integrada doble 6.6; no confundir con ancho nominal de lane. Plataforma central residual 2.9–3.1, deseable 3.7; separación carril exterior a plataforma 0.7 desde rail exterior. §4.13.1 p144: paso libre 1.2 hacia puertas, maniobra silla 2.070×1.540; conservar valores fuente, no certificar cumplimiento con truncamiento. §4.11.2 p134: resguardo deseable parking/tráfico 0.5 a velocidad de diseño <=60, aumenta por velocidad. Tabla 4.20 p119: conjunto bici+parking deseable 4.2 a 60, 4.5 a 80; no sumar envolvente a componentes. Figura 4.47 y §4.9.5 p112 muestran caso construido Melbourne con pista 2.0; no sustituye levantamientos individuales.

### Ejemplos derivados (mediana neta 2.0 propuesta; no certificación)
| Sección | C | PW | W | HW |
|---|---:|---:|---:|---:|
| Freeway rural 2+2, AADT bajo, arcenes 2.5/1.0 | 23.0 | 1.5 | 26.0 | 13.0 |
| Freeway rural 2+2, AADT alto, arcenes 3.0/1.0 | 24.0 | 1.5 | 27.0 | 13.5 |
| Freeway WA urbana 2+2, arcenes 3.0/3.0 | 28.0 | 1.5 | 31.0 | 15.5 |
| Freeway WA 3+3 / ALR estática 4+4 | 35.0 | 1.5 | 38.0 | 19.0 |

Velocidades: tabla 3.2 p21 confirma típicas freeway 100–110 (algunas 80), arterial 60–80, colectora 50–60, residencial 50, alta actividad 30–40. Speed Limit CS1 sigue señalizada/50; no usar automáticamente velocidad de diseño +10.

Pendientes WF-32: vigencia formal cruzada suplementos, Part4C, AS2890/1428/DSAPT, Part6/6A, mediciones as-built, otros estados y funcionalidad nativa. No se auditó integralmente alineamiento ni se validaron assets. Se revisaron páginas seleccionadas del PDF local mediante extracción de texto y captura visual de tabla 4.4. Investigación directa sin subagente.

## 12. Refinamiento focalizado AU v0.3 (2026-12-03)
Prevalece sobre recomendaciones incompatibles de §§1–11, sin ratificar N/S/W. Se reabrió el ZIP v1.13 y se usó §11 como registro de cotejo anterior; el PDF original AGRD03-26 no está montado ni fue recuperado mediante búsqueda de archivos o descarga oficial. No se repitió el cotejo directo. Fuente nacional Part 3 mantiene edición 4.0; ficha indica cambios en tablas 4.3/4.4 y §4.7. No inferir armonización formal de suplementos basados en 2021. Evidencia externa consultada directamente en esta sesión:

- AU13 O: [WA suplemento Part 4C, D11#308735, agosto 2025](https://assets.mainroads.wa.gov.au/download/assets/MRWA%2BSupplement%2Bto%2BAustroads%2BGuide%2Bto%2BRoad%2BDesign%2B-%2BGuide%2Bto%2BRoad%2BDesign%2B-%2BPart%2B4C%2B-%2BInterchanges/106b8b4a390f11f19afaca5b819d08b7), pp8–9, §§4.3, 5.2.2. Capturas visuales verificadas. Rampa 2 carriles de 3.5 cada uno; arcén izquierdo habitual 3.0 y derecho ausente en regla general; curva R<75 m requiere swept path; barrera concreta offsets mínimos 0.3 (<70 km/h o turn pocket), 0.6 (70–90), 1.0 otros. Para High Wide Load 7.3 entre bordillos y arcén derecho 0.3 adicional; no reducir arcenes para conseguir 7.3 ni interpretar como W ARN.
- AU14 O: [WA plano 201131-0020-5](https://assets.mainroads.wa.gov.au/download/assets/201131-0020-5%2B-%2BGrade%2BSeparated%2BInterchanges%2B-%2BSingle%2BLane%2BExit%2BRamp/1e18c2b6390611f1a25496c713df27c1), rev. 17/08/2023, y [201131-0026-4 loop](https://assets.mainroads.wa.gov.au/download/assets/201131-0026-4%2B-%2BGrade%2BSeparated%2BInterchanges%2B-%2BSingle%2BLane%2BLoop%2BExit%2BRamp/21f3f284390611f1af94023b04e9639f). Capturas visuales completas. Salida típica 4.0 carril +3.0 arcén izquierdo; nota 7/12: 4.0 no apto para R<75 m, dimensionar por trayectoria. Loop: ubicación del arcén normalmente exterior de curva, posible interior si visibilidad requiere; no prometer inversión o transición automática en CS1. Diseño tipo, no as-built. [WA Design Report Guideline](https://www.mainroads.wa.gov.au/technical-commercial/technical-library/road-traffic-engineering/typical-project-processes/design-report-guideline/) tabla de ejemplo 4.2 +2.8 y 2×3.5 sin arcenes; ejemplo de informe, NO nueva regla general, no supera AU13/14.
- AU15 O: [QLD suplemento Part 4C julio 2025](https://www.tmr.qld.gov.au/_/media/busind/techstdpubs/road-planning-and-design/road-planning-and-design-2nd-edition/rpdmsuppvol3part4c.pdf), §5.2.2 p1 (captura verificada): si bordillo semimontable exterior loop, arcén adyacente ≥2.0; transición de arcén izquierdo hacia ancho troncal cuando gore pintado <1.0. No extraer ancho nacional de carril de esta adición. §11 diferencia salidas 1/2 carriles, lane drop, fork; geometría longitudinal y conectividad en WF-05, no generar automáticamente.
- AU16 O: [QLD harmonisation](https://www.tmr.qld.gov.au/business-industry/technical-standards-publications/harmonisation), [RPDM índice](https://www.tmr.qld.gov.au/business-industry/technical-standards-publications/road-planning-and-design-manual-2nd-edition), [FAQ Part 1 2026](https://www.tmr.qld.gov.au/business-industry/technical-standards-publications/road-planning-and-design-manual-2nd-edition/frequently-asked-questions-rpdm-volume-3-part-1), actualización EDD/DE 2026. Suplemento QLD prevalece cuando aplicable. Diseño C/D conserva geometría no evaluada, para evaluada NDD antes de EDD; B/A brownfield puede conservar EDD existente con condiciones de seguridad. No inferir que EDD es permiso general de nuevos assets N. WA AU02 Purpose p8 y proceso EDD p9: precedencia estatal y evaluación de riesgo/aprobación. AU02 fecha emisión 04/06/2026, referencia explícita Part3 2021; AU03 referencias p55 también 2021. Sin circular de adopción formal de ed4.0 consultada.
- AU17 O: [WA Bridge Branch Design Information Manual](https://www.mainroads.wa.gov.au/globalassets/technical-commercial/technical-library/structures-engineering/structure-design/technical-design-guidelines/bridge-branch-design-information-manual.pdf), 3912/02-11, 19/03/2025, §11.6 y tabla 11 (texto accesible; captura fallida): vías rurales distintas de Main Roads/Highways, ancho entre bordillos 4.2 para single lane de bajo volumen (<150 vpd sellado), 7.2 para 150–500, 8.2 para 500–8000; longitud/visibilidad pueden exigir formación completa o 7.2; puente principal usa ancho Ultimate 2040+ de §4.1A, no tabla 11. No aplica a rehabilitación/ensanche existente. No equivale a ancho tablero total. AU13 §4.3 reducciones posibles en estructura >50 m, aprobación caso a caso. Referencias de gálibos/apoyos §4.2 a 3912/02-12; trasladar a WF-38/09. QLD AU03 §10.2 remite a Design Criteria for Bridges and Other Structures. No confundir ausencia de mínimo PW con ausencia de barrera/gálibo.
- AU18 O: [AGRD04C-23 ed2.1](https://austroads.gov.au/publications/road-design/agrd04c), 29/05/2023; ficha e índice accesibles; PDF oficial no accesible. [AGRD06A-26 ed2.2](https://austroads.gov.au/publications/road-design/agrd06a), 02/07/2026, incluye cambios a tabla 2.2 y shared paths; PDF no accesible. [AGRD06-26](https://austroads.gov.au/publications/road-design/agrd06), ficha; [AP-R766-26](https://austroads.gov.au/publications/road-design/ap-r766-26), ficha de resumen de cambios. No afirmar valores nuevos a partir de títulos.
- AU19 O: [DSAPT compilación 13/10/2026](https://www.legislation.gov.au/F2005B01059/2026-10-13/2026-10-13/text/original/epub/OEBPS/document_1/document_1.html), §2.4: ancho libre mínimo de ruta accesible 1200 mm (excepción moving walkway 850 mm, ámbito por tabla); [amendment 2026](https://www.legislation.gov.au/F2026L01002/asmade), no usar texto 2002 sin comprobar vigencia y transitorios. No equivaler a todo andén, vereda urbana ni conformidad de CS1. AS2890.5 on-street parking, AS1428.1 acceso y movilidad: texto no consultado, mantener candidatos municipales/§11, no certificar.

### 12.1 Diferencias estatales y alcance
AU02 tabla 4.4 p19 confirma 3.5 carril y 3.0 arcenes izquierda/mediana, con reducciones locales condicionadas (pilares, ALR gestionado, offsets). Rural WA usa PCU/día y arcenes sellados, no umbrales AADT nacionales. AU03 pp8–9 capturas: arterial restringida 3.3–3.5, ruta bus general 3.3–3.7 (NO carril exclusivo bus), carril <3.3 sujeto al contexto. Motorway urbana exterior 2.5–3.0, 2.0 rechazado como ordinario, 2.5 restringido. QLD interior 1.0 de ejemplo nacional/EDD no aprobación conjunta. Single-lane seal QLD <250 vpd: 3.7–4.5 sellado (no ancho de lane por sentido), 2.5 sin sellar por lado en ejemplo NDD 3.7+5=8.7; no usar intervalo >4.5 y <6.0 para single-lane seal. Alternativas íntegramente no sellada 8.0 y dos carriles sellada 8.0; no inferir ancho individual en ausencia de cotas. Nacional <150 según AU12. Mantener carretera rural single-lane seal como candidato físico, funcionalidad compartida no demostrada. WCLT visual según regla previa, no lane; QLD apéndice G propio, no confundir 0.6/0.8/1.0 contextual con mínimo nacional ordinario. Road trains y MCV requieren itinerario/vehículo; cifras de AU03 anteriores no son universalmente transferibles. No añadir versión LHT por defecto ni asumir comportamiento nativo.

### 12.2 Ejemplos de sección — A, no certificación
Todos Ground, no zonables, PW simétrico 1.5 de ejemplo/regla autopista según CONTEXTO. C = carriles + arcenes + mediana neta cuando corresponda. Rampas asimétricas: desplazamiento del carril dentro de C, no PW asimétrico.
| Candidato | C | PW | W | HW | Condición |
|---|---:|---:|---:|---:|---|
| Freeway AU compacta 2+2 | 22.0 | 1.5 | 25.0 | 12.5 | 4×3.5 +2×2.0+2×1.0+2.0; combinación de mínimos no certificada |
| QLD restringida 2+2 | 23.0 | 1.5 | 26.0 | 13.0 | 4×3.5 +2×2.5+2×1.0+2.0; interior y mediana A |
| QLD exterior 3.0 2+2 | 24.0 | 1.5 | 27.0 | 13.5 | 4×3.5+2×3.0+2×1.0+2.0; interior y mediana A |
| WA urbana 2+2 | 28.0 | 1.5 | 31.0 | 15.5 | 4×3.5+2×3.0+2×3.0+2.0; mediana A |
| WA salida típica 1 carril | 7.0 | 1.5 | 10.0 | 5.0 | 3.0 izquierda+4.0+0 derecha, R≥75 y sin offset extra; LHT |
| WA rampa 2 carriles | 10.0 | 1.5 | 13.0 | 6.5 | 3.0 izquierda+2×3.5+0 derecha, sin offset extra |
| QLD single-lane seal | 8.7 | 1.5 | 11.7 | 5.85 | 2.5+3.7+2.5, PW rural A; HW exacto, no truncar coordenadas |
| WA rural bridge (Bridge) | 8.2 | 0.5 | 9.2 | 4.6 | C entre bordillos tabla 11 contexto 500–8000, 2×3.5+2×0.6 inferido para tramo con condiciones; PW 0.5 ilustrativo, no mínimo ni dato fuente, barreras por diseñar |
HW es derivado exacto; truncamiento nominal no altera sumas/coordenadas. En Bridge/Elevated/Tunnel no exigir PW 1.5; todos los anchos de borde requieren definición por elevación en WF-09. Para rampas no confundir C con ancho de lane, ni imponer 0 derecha junto a barrera. 3.5/4.5 rampa un carril quedan sin asignación automática (part 4C nacional pendiente); 4.0 WA documentado. Carril bus 3.5 de síntesis es candidato contextual, no mínimo nacional junto a bordillo; §11 retiene 3.7/4.5 y bus+bici 3.7/4.0/4.3 por velocidad, pendientes de reconfirmación original. Reserva tranvía 11.6/12.2–12.8 de §11 no sumar como andén individual ni traducir entre-eje a lane.

### 12.3 Disposición de brechas
P1 precedencia/fechas WA-QLD resueltas para uso contextual; armonización formal 2026 no demostrada. P1 rampas WA 1/2 con evidencia suficiente; nacional Part4C y combinación EDD/NDD siguen pendientes de texto; no extrapolar WA a toda AU ni cerrar WF-32. P1 medidas reservadas conservan §11 y fuentes municipales; nuevo cotejo AGRD03-26 y Part6A pendiente; diferencias física/útil y DSAPT no equivalen a norma general de andén. P2 barreras (Part6), AS2890.5/1428.1, guía accesibilidad/transitorios, MCV/road trains, planos as-built, otros estados, puentes especiales y casos históricos: investigar si se usan en catálogo; no inventar valores. X: LHT, hook turn, single-lane seal, ALR, bus-bici y comportamiento de estaciones/nodos/pilares en WF-05/38/09; no nueva fase de pruebas ni CRP. No subagente disponible; consulta directa.

**Adjuntos solicitados, en orden:** 1. AGRD04C-23_Guide_to_Road_Design_Part_4C_Interchanges_Ed2.1.pdf (§§4.3,5.2.2,6.4,11–12); 2. volver a adjuntar AGRD03-26_Guide_to_Road_Design_Part_3_Geometric_Design-Sep-2026.pdf (ed4.0, tablas 4.3/4.4/4.15/4.19/4.23–25 y Ap A); 3. AGRD06A-26 ed2.2 tabla 2.2 y §§4.3,5.1,5.5; 4. AGRD06-26 (barreras) y AS2890.5/AS1428.1 si disponibles y relevantes. No hace falta reenviar los suplementos WA/QLD consultados. Si existe circular de adopción Part3 ed4.0 en WA/QLD o planos acotados de tram stops/road train, adjuntar opcionalmente. No pedir al usuario las fuentes públicas ya consultadas. Mantener WF-32 abierto parcial y WF-02 abierto; JP independiente.

## 13. Cotejo directo de los cuatro manuales Austroads — AU v0.4 (2026-12-03)
Prevalece sobre discrepancias de §§11–12; no ratifica N/S/W. Australia.zip del usuario contiene cuatro PDFs completos, excluidos del traspaso. Consulta local dirigida, extracción de texto y revisión visual de tablas seleccionadas. No auditoría integral de vigencia ni CS1.

### 13.1 Fuentes recuperadas
- AU12 (recuperada): AGRD03-26, ed.4.0 publicada junio 2026 (nombre del archivo Sep-2026); 415 páginas PDF, impresa = PDF−17. Tablas 4.3, 4.4, 4.15, 4.19, 4.23–25, §4.10.3 y apéndice A. La nueva consulta confirma §11; no es una nueva edición por el nombre del archivo.
- AU20: AGRD04C-23, ed.2.1 mayo 2023, 117 páginas; §5.2.2 y tabla 5.1, figura 5.1 pp34–35 impresas (PDF42–43); [ficha](https://austroads.gov.au/publications/road-design/agrd04c).
- AU21: AGRD06A-26 ed.2.2 julio 2026, 130 páginas; tablas 2.1–2.2 p7 (PDF16), 5.1 pp35–36 (PDF44–45), 5.2 p38, 5.3 p39, 5.4–5.5 p41 (PDF47,48,50); [ficha](https://austroads.gov.au/publications/road-design/agrd06a).
- AU22: AGRD06-26 ed.5.0 junio 2026, 285 páginas; §6.5.1 p96, tabla 6.4 p100 (PDF115), figura 6.9 p111 (PDF126), §§6.13 pp122–125; [ficha](https://austroads.gov.au/publications/road-design/agrd06).

### 13.2 Rampas nacionales vs WA (fuente AU20 tabla 5.1)
| Configuración | Número de carriles | Lane | Arcén izq | Arcén der | C | PW Ground | W | HW |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nacional 1 en nariz | 1 | 4.0 | 2.0 | 1.0 | 7.0 | 1.5 | 10.0 | 5.0 |
| Nacional 2 en nariz | 2 | 3.5 | 2.0 | 1.0 | 10.0 | 1.5 | 13.0 | 6.5 |
| Nacional 2 a lo largo, 1 en nariz | 2 | 3.5 | 1.0 | 1.0 | 9.0 | 1.5 | 12.0 | 6.0 |
| Nacional 3 | 3 | 3.5 | 2.0 | 1.0 | 13.5 | 1.5 | 16.5 | 8.25 |
| Nacional 1, curva derecha condicionada por visibilidad | 1 | 4.0 | 1.0 | 2.0 | 7.0 | 1.5 | 10.0 | 5.0 |
| WA típica 1 (AU14) | 1 | 4.0 | 3.0 | 0.0 | 7.0 | 1.5 | 10.0 | 5.0 |
| WA típica 2 (AU13) | 2 | 3.5 | 3.0 | 0.0 | 10.0 | 1.5 | 13.0 | 6.5 |
W/HW/PW derivados ARN, no fuente. Todos no zonables Ground y LHT. Los dos ejemplos WA conservan condiciones de §12, incluyendo offsets y radios; no universalizar. Nacional: arcén izquierdo 3.0 posible en vía de giro de alta velocidad; en curvas, ensanche por trayectoria según vehículo; semimontable exterior loop obliga arcén adyacente ≥2.0. Figura 5.1 redistribuye 2+1 a 1+2 sin variar C por visibilidad; no convertir en regla automática de curva CS1. Part3 tabla 4.4 rango 3.5–4.5 no es asignación N/S/W por nº carriles: 4.0 candidato ordinario 1, 3.5 para múltiples; 3.5/4.5 en un carril quedan contextuales sin asignación automática. Dos casos WA y nacionales tienen E igual pero G distinta por posición de lane. La nariz, convergencia y conexiones son condiciones longitudinales, no promesa nativa. En Elevated/Bridge/Tunnel no imponer PW1.5; conservar arcenes y validar borde/estructura por nivel.

### 13.3 Peatones: dimensión libre y envolvente
AU21 tabla 2.2 p7 (adaptada de Waka Kotahi, referencia de zonas, no ley nacional australiana):
| Contexto | Bordillo fuente | Mobiliario | Paso libre | Frontage | Total fuente |
|---|---:|---:|---:|---:|---:|
| Principal peatonal | 0.15 | 2.5 | 3.0+ | 1.0 | 6.65 |
| Actividad | 0.15 | 1.5 | 2.4 | 0.75 | 4.8 |
| Local cerca escuela / comercial-industrial fuera CBD | 0.15 | 1.5 | 1.8 | 0.45 | 3.9 |
| Colectora / local residencial | 0.15 | 0.9 | 1.8 | 0.15 | 3.0 |
| Existente restringida sin redistribución posible | 0.15 | 0.0 | 1.5 | 0.0 | 1.65 |
Valores fuente exactos; no convertir automáticamente total en PW, ni añadir bordillo independiente en ARN. Truncar componentes nominales una vez, recalcular suma y conservar fuente original, distinguir reserva de bordillo de franja útil; ejemplo residencial candidato PW3.0 = útil 1.8 + mobiliario 0.9 + margen 0.3 integrado (adaptación, no reproducción literal de zonas). Tabla 5.1 pp35–36: paso libre sugerido general 1.5 baja demanda, 1.8 media/paso de dos sillas, 2.4 o más alta; 1.2 es guía para muy bajo volumen, 1.0 absoluto localizado bajo obstáculos (fig 5.2 p37), no anchos ordinarios. Tabla 2.2 y tabla 5.1 describen contexto distinto: no reemplazar acera útil residencial previa 2.5 con 1.8 automáticamente; conservar 2.5 como candidato generoso, no mínimo universal. No certificar AS1428.1.

### 13.4 Caminos y carriles ciclistas (AU21, pp38–41)
| Tipo de camino | Deseable mínimo | Rango contextual mínimo–máximo típico |
|---|---:|---:|
| Ciclista local | 2.5 | 2.0–3.0 |
| Ciclista regional | 3.0 | 2.5–4.0 |
| Ciclista un sentido | 1.5 | según volumen y separación |
| Compartido local | 2.5 | 2.0–3.0 |
| Compartido regional | 3.0 | 2.5–4.0 |
| Compartido recreativo | 3.5 | 3.0–4.0 |
| Separado doble sentido | 4.5 total | bici 2.5 + peatón 2.0 deseables |
| Separado un sentido | 3.0 total | bici 1.5 + peatón 1.5 deseables |
Tabla 5.4 conserva total ≥4.5 aun con bici 2.0–3.0 y peatón ≥1.5; no sumar mínimos para reducir total a 3.5. Tabla 5.5 absoluto 1.2+1.2=2.4, bici 2.0 si sobrepaso dentro del camino bici (o evitar usar peatonal). Holguras adyacentes excluidas de anchos de camino; no confundir caminos off-road con carriles en calzada AU12 tabla 4.19: 60/80/100 km/h deseables 1.5/2.0/2.5; >80 separación física esencial, no simple marcado. Geometría de ciclovía preexistente menor solo si documentada y clasificada según decisión v1.13. No deducir funcionamiento de lane compartido.

### 13.5 Transporte reservado y andenes (AU12)
| Criterio | Fuente | Ancho m |
|---|---|---:|
| Bus no junto a bordillo | 4.23 p126 | 3.5 |
| Bus bordillo 60 km/h | 4.23 | 3.7 mínimo deseable, 4.5 preferido |
| Bus bordillo 80 km/h | 4.23 | 4.3 mínimo deseable, 4.5 preferido |
| Bus en parada, con paso de coches | 4.23 | 5.5 mínimo deseable, 5.7 preferido |
| Bus + parking (envolvente) | 4.23 | 6.7 mínimo deseable, 7.8 preferido |
| Bus+bici compartido 60/70/80 | 4.24 p130 | 3.7/4.0/4.3 |
| Bici separada adyacente a bus 60/70/80 | 4.24 | 1.2/1.5/1.8 |
| Bus + bici separada, total 60/70/80 | 4.24 | 4.2/4.6/5.1 |
| Tranvía integrado, doble ancho entre marcas | 4.25 p131 | 6.6 |
| Reserva central sin parada / con parada | §4.10.3 p132 | 11.6 / 12.2 (12.8 deseable) |
| Andén unilateral físico | §4.10.3 p133 | 2.4 |
| Paso libre longitudinal en andén (referencia de guía) | §4.10.3 p133 | 1.8 |
| Andén isla central | §4.10.3 p133 | 4.5 |
Andén ≥33 m de longitud para articulados referidos en guía. 1.8 libre de guía tranviaria no contradice necesariamente 1.2 de ruta accesible DSAPT §2.4: condiciones distintas, no declarar conformidad jurídica. No sumar 5.7 o 7.8 a carril ordinario; envolventes de usos combinados. Bus+bici condicionado por frecuencia y demanda; no equivaler compartido a dos lanes funcionales. 3.5 bus de síntesis conserva contexto (no universal en borde). 4.25 entrevía 3.353 fuente (3.3 nominal si representa componente, no truncar posición calculada), 4.0 con postes; no lane width. 0.7 resguardo rail/plataforma y 2.9–3.1 residual CBD, deseable 3.7, no sumar de nuevo dentro de reserva total. Plataformas locales exactas y comportamiento paradas pendientes WF-05; no replica de cada estación.

### 13.6 Barreras, medianas y EDD
AU22 tabla 6.4 p100: offset borde lane→cara de barrera (poste en cable; borde inferior en hormigón). NDD mínimo rural alta velocidad ≥80 km/h 3.0 (deseable 4–6), rural lenta 2.5 (3–6), freeway urbana 3.0 (4–6), otras urbanas 1.0 (2.5–3.0); reducciones condicionadas, extremos 0.5 rural/0.3 urbana requieren design exception aprobada. No confundir con ancho físico de barrera, arcén o PW; pueden superponerse al arcén. Working width y deformación dependen del sistema ensayado, contención, obstáculos, geometría; no sumar deflexión al working width si ya incluida. Figura 6.9 p111 muestra protección de obstáculo central con espacio de trabajo; útil para WF-08/38, no dimensiona pilar. §6.5.1 y p96: infraestructura de consecuencias elevadas, como pilar, puede requerir contención superior según riesgo. No adoptar TL como propiedad funcional simulada en CS1. Tabla 4.15 AU12: mediana hormigón 0.8 solo lenta/restringida/recta, 1.6 sin arcenes, flexible 2.2–6.2 como envolvente; no son anchos físicos de barrier ni medianas netas automáticamente. Tabla 4.4 confirma 3.0 adyacente barrera urbana o ≥3 lanes, por tanto freeway compacta C22/W25 §12 solo candidato restringido sin certificación; no mezclar mínimos.
AU12 apéndice A pp294–295: NDD preferido, EDD aprobación escrita, normalmente solo un parámetro, no acumular mínimos/EDD relacionados; no usar si hay problemas de seguridad identificados. EDD freeway 3.3 a 100 km/h, 3.1 a 80, 3.2 junto arcén≥1 bajo condición; 1.0 arcén exterior managed freeway ≤100 con bahías de emergencia, no ordinary ALR ni cumplimiento automático; arcenes 2.5 junto a barrera non-managed según tabla. Arterial baja velocidad/pocos camiones 3.0–3.4 según tabla 4.3; 3.5 general. EDD urbano general 3.0 a velocidad diseño≤70, no reasignar N sin contexto. WA/QLD precedencia previa; armonización formal de suplementos 2021 con ed4.0 no demostrada, conservar reglas de cada jurisdicción y evitar certificación. Rural §11 y single-lane seal se mantienen.

### 13.7 Disposición de brechas y alcance
P1 nacional rampas, Part3, transporte reservado, anchos peatonales/ciclistas y separación barreras resueltos para candidatos; precedencia estatal contextual ya contrastada. Armonización formal pendiente, pero diferida para afirmaciones de cumplimiento jurisdiccional (no necesarias para catálogo conceptual). P2 AS2890.5/AS1428.1, circular WA/QLD adopción formal ed4.0 si existe, mediciones as-built, road trains y otras normas locales, sistemas de barrera específicos y planos de paradas: solo si un subtipo lo requiere. No hace falta reenviar los cuatro PDFs. X LHT, hook turn, single-lane seal, ALR, bus-bici, geometrías de paradas y enlaces, pilares y doubledecker quedan en WF-05/08/09/38; no pruebas nuevas. Se considera suficiente investigación focalizada para cerrar WF-32, no aprobar N/S/W ni cerrar padre WF-02. Sin preguntas HITL nuevas indispensables. Siguiente JP (WF-34). No subagente disponible, revisión directa local; no verificación web nueva de vigencia, no auditoría completa de los cuatro manuales. Tablas 5.1 rampas, 2.2/5.1–5.5 caminos, 4.3/4.4/4.23–25/A.1 y 6.4 comprobadas visualmente; 4.15/4.19 y Ap A general cotejados por extracción textual. Fuentes no redistribuidas.
