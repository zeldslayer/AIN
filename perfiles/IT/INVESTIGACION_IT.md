# ARN-IT — Perfil dimensional v0.4 — refinamiento focalizado
**Actualización de alcance v1.23: §13 prevalece sobre pendientes históricos; propuesta dimensional sin ratificar.**
Fecha: 2026-12-02. Investigación, no ratificación de catálogo. RHT. Autoridad: ../../CONTEXTO.md (reglas v1.3). Ticket WF-28.

## Método
Fuente en m salvo plano de Florencia en cm. Truncar anchos nominales a 0.1 m (3.75→3.7, 3.25→3.2, 2.75→2.7, 1.25→1.2, 1.75→1.7). Mantener originales, conversión exacta y sumas/X/HW/PW derivados sin truncar. No certificar mínimos reales reducidos. N/S/W son propuestas ARN, no categorías legales italianas; — = no generar automáticamente, P = propuesta sin respaldo específico suficiente. No equiparar velocidad de proyecto y límite legal. Parking C, PW autopista 1.5 m grava por lado (también rampas como interpretación provisional), mediana neta excluye arcenes, TWLTL visual, zoning bilateral 8n salvo gravel 10/12 confirmado por usuario sin extrapolación. N/S/W de componente no implica 3 variantes de sección si carril no cambia. Bordillo integrado, no sumar marcas ni envolventes dos veces.

## Fuentes primarias (consulta 2026-12-02)
- IT01 MIT DM 5/11/2001 n.6792, anexo, §§3.4.2, 3.4.6–8, 3.5, tabla 3.4.a pp. impresas 21–23 (PDF índices 26–28, capturas verificadas), §4.3.1. https://www.mit.gov.it/nfsmitgov/files/media/normativa/2017-09/decreto_ministeriale_protocollo_6792_del_5-11-2001.pdf . Ámbito obra nueva con modificación IT02, no todos los cascos históricos.
- IT02 MIT DM 22/04/2004 n.67/S, modificación arts.2–3: https://www.mit.gov.it/normativa/decreto-ministeriale-protocollo-67s-del-22042004 . Ficha con fecha de emisión inconsistente (2014 vs título 2004); corroboración ministerial en nota técnica rev05 2025, p.21 https://www.mit.gov.it/nfsmitgov/files/media/documentazione/2025-12/NOTA_Tecnico_Controlli_rev05.pdf#page=21 (extracto de búsqueda, no revisión íntegra). Obra existente: criterios de referencia, no trasladar automáticamente obligación de obra nueva.
- IT03 DM 19/04/2006, anexo §4.7.3 tabla 9, p.31; §4.5.2 tabla 6 p.26. https://www.mit.gov.it/nfsmitgov/files/media/normativa/2016-02/Decreto_Ministeriale_19-04-2006_all_1.pdf . Texto de tablas accesible; intento captura fallido.
- IT04 DM 30/11/1999 n.557, arts.6–7, publicación 26/09/2000: https://www.gazzettaufficiale.it/atto/vediMenuHTML?atto.codiceRedazionale=000G0315&atto.dataPubblicazioneGazzetta=2000-09-26&tipoSerie=serie_generale&tipoVigenza=originario ; art.7 https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.codiceRedazionale=000G0315&art.dataPubblicazioneGazzetta=2000-09-26&art.flagTipoArticolo=0&art.idArticolo=7&art.idGruppo=2&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.progressivo=0&art.versione=1 . Norma de pistas, no extrapolar a todas las tipologías recientes de ciclismo.
- IT05 D.Lgs. 285/1992 art.142, texto consultado en Normattiva https://www.normattiva.it/atto/caricaDettaglioAtto?atto.articolo.numero=142&atto.codiceRedazionale=092G0306&atto.dataPubblicazioneGazzetta=1992-05-18 y ACI https://aci.gov.it/codice-della-strada/art-142/ . Excepciones señalizadas, vehículo y clima.
- IT06 Comune Milano, Linee guida Spazio pubblico, 2021 aprox., pp.94–95, tipologías 10–15 m, caso via Crema enero 2021; https://www.comune.milano.it/documents/20118/1528135/Linee%20guida%20Spazio%20pubblico.pdf/8a2daf86-e5a5-02f7-1224-8d0468652f0c#page=49 . Guía local, texto accesible, captura fallida. No confundir esquema de tipología con medición exacta de la calle.
- IT07 Comune Milano PA7 Trotto, plano 2D.03, Stato di fatto, secciones A-A', E-E', G-G'; https://www.comune.milano.it/es/documents/20118/5819718/2D.03_SF%2B-%2BSezioni%2Bstradali.pdf/ec7af3b1-4b37-c377-fbfb-634b1da254bf?t=1771270871669#page=1 . Inventario de proyecto, fecha exacta del levantamiento no verificada, extracción textual, captura fallida.
- IT08 Comune Firenze, plano FL32-PD-INU-SZ008-0C, secciones tipo 15/16 Viale Europa, https://mobilita.comune.fi.it/export/sites/mobilita/materiali/15_04_02_05_FL32-PD-INU-SZ008-0C.pdf#page=1 . Proyecto, no as-built; extracción textual, captura fallida; no sumar cotas anidadas de plano sin inspección gráfica. Plataforma doble 630 cm, entrevía 320 cm; banda vial 350 cm, bici 250 cm, parking 200 cm, separación 50 cm en tipo 15.
- IT09 Tram Bologna, FAQ sede tranviaria, https://www.trambologna.it/faq/come-sara-la-sede-tranviaria/ . Proyecto de plataforma elevada 5–7 cm; no implica valor universal ni prueba de operación.

## 1. Clasificación y dimensiones originales IT01 tabla 3.4.a
| Tipo | Contexto ARN aproximado | Vp km/h | Carril m | Arcén izq m | Arcén der m | Mediana neta m |
|---|---|---|---:|---:|---:|---:|
| A extraurbana | Motorway | 90–140 | 3.75 | 0.70 | 3.00* | 2.60 |
| A urbana | Motorway urbana | 80–140 | 3.75 | 0.70 | 3.00* | 1.80 |
| B | Expressway | 70–120 | 3.75 | 0.50 | 1.75 | 2.50 |
| C1 | Rural Highway alto tráfico | 60–100 | 3.75 | — | 1.50 | — |
| C2 | Rural Highway bajo tráfico | 60–100 | 3.50 | — | 1.25 | — |
| D | Urban Arterial dividida | 50–80 | 3.25 | 0.50 | 1.00 | 1.80 |
| E | Collector urbana | 40–60 | 3.00 | — | 0.50 | — |
| F1 | Local rural alto tráfico | 40–100 | 3.50 | — | 1.00 | — |
| F2 | Local rural bajo tráfico | 40–100 | 3.25 | — | 1.00 | — |
| F urbana | Local urbana | 25–60 | 2.75 | — | 0.50 | — |

* Emergencia de 3.00 o banchina 2.50 si no hay carril de emergencia; no sumar. En calzada bidireccional no dividida, arcén derecho se repite por lado. A/B/D mínimo dos carriles por sentido en principal. D/E con un carril por sentido y bus: 3.50; §3.4.2 tráfico pesado/TP específico 3.50 mínimo. E margen interno 0.50 de señalización horizontal, no necesariamente mediana física. A/B/D margine interno = mediana neta + 2 arcenes interiores; no sumar ambos conceptos. Servicio A rural/B 3.50, A urbana 3.00, D 2.75 (ver tabla y notas); independiente de la red principal. Una vía unidireccional de un carril en las filas marcadas ** exige carril+bandas ≥5.50 m, aumentando carril hasta 3.75 y luego banda derecha; no aplicar a toda calle histórica. §3.5 admite locales especiales residenciales, agrícolas, forestales ajustadas a contexto.

## 2. Propuestas ARN — carriles (m)
| Familia/contexto | N | S | W | Evidencia / condición |
|---|---:|---:|---:|---|
| Residential 20–30 | 2.7 | 3.0 | 3.2 | IT01 F urbana 2.75, §3.5; S/W P |
| Local Street 30–50 | 2.7 | 3.0 | 3.2 | IT01 F/E; W P |
| Collector 30–50 | 3.0 | 3.2 | 3.5 | IT01 E 3.00; S P; W pesados |
| Arterial urbana 50–70 | 3.0 | 3.2 | 3.5 | IT01 D 3.25; N solo no D estricta; W pesados |
| Avenue/Boulevard 30–50 | 3.0 | 3.2 | 3.5 | P analogía E/D |
| Industrial 30–50 | — | 3.5 | 3.7 | IT01 §3.4.2; W P |
| Suburban arterial 50–80 | 3.2 | 3.5 | 3.7 | P, D/C; no denominar B si difiere |
| Rural Local 40–90 | 3.0 | 3.2 | 3.5 | IT01 F2/F1; N P especial baja demanda |
| Rural Collector 50–90 | 3.2 | 3.5 | 3.7 | IT01 F2/F1/C1, W P |
| Rural Highway C1 | — | 3.7 | — | IT01 fijo |
| Rural Highway C2 | — | 3.5 | — | IT01 fijo |
| Motorway A / Expressway B | — | 3.7 | — | IT01 3.75; variantes urbanas por mediana, no N/S/W |
| Motorway histórica restringida | — | — | — | pendiente evidencia concreta |
| Ramp unidireccional 1 carril | — | 4.0 | — | IT03 tabla 9 |
| Ramp unidireccional 2 carriles | — | 3.5 | — | IT03 tabla 9 |
| Ramp bidireccional | — | 3.5 | — | IT03 tabla 9 por carril |
| Auxiliary ingreso/salida A/B | — | 3.7 | — | IT03 3.75 |
| Auxiliary ingreso/salida D | — | 3.2 | — | IT03 3.25 |
| Auxiliary giro urbano | 3.0 | 3.2 | 3.5 | P, no confundir con ramal |
| Service Road | 2.7 | 3.0 | 3.5 | IT01 servicio D/A urbana/A rural y B; clase determina |
| Shared/Pedestrian acceso restringido | 2.7 | 3.0 | 3.5 | P banda acceso, funcionalidad pendiente |

TWLTL no típico demostrado: no generar por defecto. Rotondas IT03 tabla 6: corona un carril 6 m (D≥40), 7 m (25–40), 7–8 m (14–25), entradas 3.5/6 m para 1/2 carriles, salida 4/4.5 m; anchos corona no equivalen automáticamente a ancho de lane recto. Reservar al ticket de geometría especial y comportamiento de nodos.

## 3. Laterales (m)
| Componente | N | S | W | Evidencia/condición |
|---|---:|---:|---:|---|
| Acera útil residencial | 1.5 | 2.0 | 2.5 | IT01 §3.4.6 1.50 neto césped/arbolado/contención; ARN libre; S/W P |
| Acera útil comercial | 2.0 | 2.5 | 3.5 | IT01 paso 2.00 con ocupaciones importantes; S/W P |
| Acera alta demanda | 3.0 | 4.0 | 6.0 | P |
| Parking paralelo | 2.0 | 2.2 | 2.5 | IT01 §3.4.7 franja 2.00; S/W P; IT07 2.00/2.10 observado |
| Parking compacto excepcional | — | 1.8 | — | IT01 excepción de ancho de plaza, no reducir franja general por defecto; P adaptación |
| Parking carga | 2.2 | 2.5 | 3.0 | P |
| Mobiliario | 0.6 | 1.0 | 1.5 | P |
| Arbolado | 1.2 | 1.5 | 2.0 | P, IT06 separación tronco 3 m propiedad/1 m bordillo; verificar espacio efectivo |
| Césped | 0.5 | 1.0 | 2.0 | P |
| Fachada | 0.4 | 0.6 | 0.9 | P, no mínimo italiano demostrado |
| Bordillo integrado | 0.0 | 0.0 | 0.0 | ARN |

IT01 §3.4.7 plazas longitudinales 5.00 m de largo; batería 5.00 m de profundidad, 45° 4.80 m; registrar como referencia, no crear lanes funcionales fuera del núcleo. Acera 1.5 no certifica accesibilidad integral (pendiente DPR 503/1996 y DM 236/1989 y normativa local). No copiar anchos de aceras estrechas existentes como mínimo de obra nueva. Sosta separada de red principal cuando corresponde; servicio independiente.

## 4. Arcenes, bermas, medianas (m)
| Componente | N | S | W | Evidencia/condición |
|---|---:|---:|---:|---|
| Arcén exterior A | — | 3.0 | — | IT01 emergencia; alternativa 2.5 sin emergencia |
| Arcén interior A | — | 0.7 | — | IT01 |
| Arcén exterior B | — | 1.7 | — | IT01 1.75 |
| Arcén interior B | — | 0.5 | — | IT01 |
| Arcén C1 | — | 1.5 | — | IT01 |
| Arcén C2 | — | 1.2 | — | IT01 1.25 |
| Arcén F1/F2 | — | 1.0 | — | IT01 |
| Arcén exterior D | — | 1.0 | — | IT01 |
| Arcén interior D | — | 0.5 | — | IT01 |
| Banda urbana E/F | — | 0.5 | — | IT01, C; no doble sumar con carril |
| Arcén rampa unidireccional | — | 1.0 | — | IT03 ambos lados |
| Arcén rampa bidireccional | — | 1.0 | — | IT03 por lado exterior |
| Arcén incorporación A / B / D | — | 2.5 / 1.7 / 1.0 | — | IT03 por clase, no variantes N/S/W |
| PW autopista | 1.5 | 1.5 | 1.5 | ARN grava |
| PW rural convencional | 1.5 | 2.0 | 2.5 | P ARN, no margen exterior real equivalente |
| Mediana A extraurbana | — | 2.6 | — | IT01 |
| Mediana A urbana | — | 1.8 | — | IT01 |
| Mediana B | — | 2.5 | — | IT01 |
| Mediana D | — | 1.8 | — | IT01 |
| Separación pintada urbana | 0.5 | 1.0 | 1.5 | IT01 E 0.50 marcado; S/W P |
| Mediana elevada urbana | 1.0 | 1.5 | 2.0 | P (1.8 D específico) |
| Mediana refugio | 1.8 | 2.5 | 3.0 | P, no mínimo italiano verificado |
| Mediana verde | 2.0 | 4.0 | 6.0 | P |
| Boulevard peatonal | 6.0 | 10.0 | 12.0 | P |
| Barrera compacta envolvente | 0.8 | 1.2 | 2.0 | P visual; no ancho de trabajo certificado |

## 5. Ciclovías (m)
| Componente | N | S | W | Evidencia/condición |
|---|---:|---:|---:|---|
| Pista unidireccional física | 1.5 | 1.8 | 2.0 | IT04 art.7 mínimo incluye marcas; S/W P |
| Pista unidireccional protegida | 1.5 | 2.0 | 2.5 | IT04; S/W P, IT08 2.00/2.50 sin asegurar dirección |
| Pista bidireccional física total | 2.5 | 3.0 | 3.5 | IT04 2×1.25=2.50; S/W P |
| Paso excepcional restringido | — | 1.0 | — | IT04 tramo corto señalizado, no asset ordinario |
| Separador infranqueable | 0.5 | 0.7 | 1.0 | IT04 mínimo 0.50; S/W P |
| Buffer pintado | 0.3 | 0.5 | 0.7 | P, no sustituto del separador obligatorio de pista propia |
| Buffer junto a parking | 0.5 | 0.9 | 1.2 | IT08 separación 0.50; no confirmar función door-zone; S/W P |
| Separación bici/peatón | 0.3 | 0.5 | 0.8 | P |
| Senda ciclopeatonal | 2.5 | 3.0 | 4.0 | P, no mínimo universal IT04 |

Para dos carriles contiguos de 1.25 m no truncar a 1.2 y afirmar 2.50: como un solo componente total 2.5 con dos lanes de 1.25 derivados no sería compatible con ancho nominal de lane a un decimal; una adaptación de dos lanes de 1.2 suma 2.4 (inferior al mínimo real); 1.3+1.3 (2.6) sería una dimensión de diseño elegida deliberadamente, NO redondeo. Dejar 2.5 como referencia/objetivo físico, no publicar una sección con dos lanes exactos hasta resolver contrato de datos WF-19; si un único lane bidireccional nativo viable, ancho 2.5, por comprobar. No inventar separador para rellenar. Separar ancho útil de ancho físico, marcas incluidas no se suman de nuevo. Art.6: no pistas en A/B principales, usar servicio; C/D pistas propias salvo casos protegidos en acera; E/F según contexto. Tipologías de reforma 2024 pendientes de verificación.

## 6. Transporte especializado (m)
| Componente | N | S | W | Evidencia/condición |
|---|---:|---:|---:|---|
| Bus dedicado | — | 3.5 | 4.0 | IT01 §3.4.2, IT06 mínimo 3.5 local; W P |
| Bus central/BRT | — | 3.5 | 4.0 | P, no mínimo BRT específico |
| Bus-bici compartido | — | — | — | no evidencia suficiente/natividad pendiente |
| Taxi exclusivo | 3.0 | 3.2 | 3.5 | P |
| Bahía taxi | 2.0 | 2.2 | 2.5 | P analogía parking |
| Andén bus | 1.8 | 2.5 | 3.0 | P, verificar accesibilidad |
| Tranvía integrado por vía | 3.0 | 3.2 | 3.5 | P, IT08 6.30 doble; no confundir entrevía con carril |
| Tranvía segregado por vía | 3.0 | 3.2 | 3.5 | P; 2×3.2=6.4 propuesta, no copiar 6.30 literalmente |
| Andén lateral tranvía | — | 2.5 | 3.5 | P |
| Andén central tranvía | — | 4.0 | 5.0 | P |

IT08 plataforma doble 6.30 m y ejes 3.20 m, no garantiza dos lanes de 3.15 ni que el vehículo ocupe eso. IT09 plataforma marcia-tram 0.05–0.07 m elevada, conservar offset fuente (regla truncamiento es ancho, no altura). No prometer mezcla bus/tram/vehículos; DLC/flags/AI por verificar WF-05.

## 7. Velocidades
IT05 art.142: A 130 (editor 2.6); B 110 (2.2); C/F rural 90 (1.8); urbano 50 (1.0), hasta 70 (1.4) señalizado si apto. Zona 30 (0.6) o 20 (0.4) solo contexto y señalización, no regla nacional general. Posible 150 (3.0) en A con requisitos y señal específica, no se ha comprobado implantación efectiva; no generar por defecto. Lluvia, clase de vehículo y restricciones especiales: no afirmar simulación nativa. Vp no es límite. No atribuir rendimiento de motor a equivalencia nominal.

## 8. Práctica documentada
IT07 E-E' Via Palatino: acera 2.65 + parking 2.00 + banda/corsia 4.65 + zona parking-verde variable + banda/corsia 4.60 + parking 2.00 + acera 2.90 m. No inferir ancho total ni carriles individuales en espacio variable. G-G' Via degli Aldobrandini: 3.40 + 2.10 + 4.50 + 3.70 + 1.95 = 15.65 m; parking 3.70 no asumir paralelo. A-A' Piazzale dello Sport: acera 2.20, circulación+bandas 6.80, acera 1.20, circulación+bandas 4.20, acera 1.05, parking variable. Evidencia de asimetría, no estándar de accesibilidad. IT06 ejemplos tipológicos via Crema 2021 (foto; no atribuir cotas esquemáticas a levantamiento). IT08 proyecto Viale Europa: plataforma doble 6.30, bici 2.50, parking 2.00, carril 3.50; separar cota interior y envolvente. No se verificó ejecución. Faltan casos de casco histórico y autopistas existentes.

## 9. Ejemplos geométricos ARN (no assets validados)
| Sección | Componentes de izquierda a derecha (m) | W | HW | PW | C |
|---|---|---:|---:|---:|---:|
| Residencial N | PW 2.8, parking 2.0, banda 0.5, carril 2.7, carril 2.7, banda 0.5, parking 2.0, PW 2.8 | 16 | 8 | 2.8 | 10.4 |
| Residencial S | PW 2.5, parking 2.0, banda 0.5, carril 3.0, carril 3.0, banda 0.5, parking 2.0, PW 2.5 | 16 | 8 | 2.5 | 11.0 |
| Residencial W | PW 2.3, parking 2.0, banda 0.5, carril 3.2, carril 3.2, banda 0.5, parking 2.0, PW 2.3 | 16 | 8 | 2.3 | 11.4 |
| A extraurbana 2+2 | 1.5,3.0,3.7,3.7,0.7,2.6,0.7,3.7,3.7,3.0,1.5 | 27.8 | 13.9 | 1.5 | 24.8 |
| A urbana 2+2 | 1.5,3.0,3.7,3.7,0.7,1.8,0.7,3.7,3.7,3.0,1.5 | 27.0 | 13.5 | 1.5 | 24.0 |
| B 2+2 | 1.5,1.7,3.7,3.7,0.5,2.5,0.5,3.7,3.7,1.7,1.5 | 24.7 | 12.35 | 1.5 | 21.7 |
| C1 1+1 | 1.5,1.5,3.7,3.7,1.5,1.5 | 13.4 | 6.7 | 1.5 | 10.4 |
| C2 1+1 | 1.5,1.2,3.5,3.5,1.2,1.5 | 12.4 | 6.2 | 1.5 | 9.4 |
| Rampa A 1 carril | 1.5,1.0,4.0,1.0,1.5 | 9.0 | 4.5 | 1.5 | 6.0 |

Residencial: acera útil 2.0 en PW y franja restante 0.8/0.5/0.3; banda pavimentada 0.5 junto a circulación se conserva explícita como propuesta, no se afirma posición normativa del parking. X (S): carriles ±1.5, bandas ±3.25, parking ±4.5, acera exterior ±7.0 y franja ±5.75. Autostrada A extraurbana: X mediana 0, arcén interior ±1.65, carriles interior ±3.85 y exterior ±7.55, emergencia ±10.9, PW ±13.15. Los ejemplos rurales y A/B/rampa son no zonables; C1/C2 zonables solo ajustando al módulo y contexto, no publicar duplicados sin utilidad. Los anchos totales son adaptaciones con PW ARN, no ancho completo de dominio vial real. Barreras contenidas en mediana sin sumar dos veces. No se consultó addons.zip de nuevo: no se trata de parámetros donante.

## 10. Pendientes
Refinar reglamentos de accesibilidad, calles históricas, BRT/andenes, medidas de protección, vías ciclistas tras reformas, casos existentes fuera de Milán, alcance vigente completo de DM 557/1999. Resolver representación bidireccional 2.5 y jerarquía de componentes/lanes mediante WF-19 y WF-05. Propuestas no ratificadas. Capturas fallidas señaladas, evidencia textual accesible. Sin ejecución de CS1.

## 11. Refinamiento focalizado v1.18 (2026-12-03)
Prevalece sobre las interpretaciones de §§1–10 cuando discrepen; dimensiones fuente iniciales conservadas. No ratificación N/S/W, no auditoría legal completa.

### 11.1 Fuentes y acceso
- IT01: MIT DM 6792/2001, https://www.mit.gov.it/nfsmitgov/files/media/normativa/2017-09/decreto_ministeriale_protocollo_6792_del_5-11-2001.pdf . Recotejo visual PDF índices 23–24 y 26–28 (impresas 18–19,21–23), tabla 3.4.a, §§3.4.2/6–8 y 3.5.
- IT02b: GU 147, 25/06/2004, DM 22/04/2004 arts.1–4, https://www.gazzettaufficiale.it/eli/gu/2004/06/25/147/sg/pdf#page=33 . Texto arts.1–4 y captura índice 32 verificada. Ficha MIT correcta https://www.mit.gov.it/normativa/decreto-ministeriale-numero-67s-del-22042004 ; resuelve fecha anómala de IT02.
- IT10: DPR 503/1996 arts.4–6,9–10, https://cslp.mit.gov.it/sites/default/files/DPR%20503%20del%201996_0.pdf ; texto y capturas índices 2–3. IT11: DM 236/1989 §8.2.1, https://normativa.itc.cnr.it/index.php/decreto-ministeriale-14-giugno-1989-n-236/ ; extracto indexado, apertura directa fallida; corroboración texto https://www.arpnet.it/cad/ali/newali/leggi-n/decretim/dm236-89.htm y https://www.gazzettaufficiale.it/eli/id/1989/06/23/089G0298/sg (ficha oficial). No auditoría de normativa local.
- IT04: art.7 reabierto en GU (URL §fuentes iniciales), texto íntegro confirmado.
- IT12: Ley 177/2024 art.15, GU 280 29/11/2024, https://www.gazzettaufficiale.it/eli/gu/2024/11/29/280/sg/pdf#page=16 ; texto, captura índice 15 (impresa 14) verificada. Entrada en vigor 14/12/2024: https://www.mit.gov.it/node/20207 . Decreto técnico previsto por art.15.2 no localizado en búsqueda focalizada; no afirmar inexistencia.
- IT13: expediente 448, https://www.camera.it/Leg19/142 (en examen, plazo dictamen 12/01/2027); dossier TR0264 vol.2 https://documenti.camera.it/leg19/dossier/pdf/TR0264vol2.pdf#page=195 arts.267–268, captura índice 194, impresa 193. Proyecto, NO norma vigente; umbral propuesto 1.30 no adoptar como ancho mínimo.
- IT14: Comune Genova, Assi di Forza Val Bisagno, E21D03D13WAIF0005008D, rev.D mayo 2022, secciones B41–B44, https://www2.comune.genova.it/sites/default/files/upload/0383_e21d03d13waif0005008d.pdf ; captura índice 0 verificada. Proyecto definitivo de red filoviaria, no as-built, regulación modificable. Descripción del proyecto https://siti.comune.genova.it/pnrr/interventi/sistemi-assi-di-forza-il-trasporto-pubblico-locale-nel-comune-di-genova .
- IT15: Comune Torino, variante 285 acceso Falchera, relación §p.2 https://servizi.comune.torino.it/consiglio/prg/intranet/display_testi.php?doc=A-P201303052%3A98417#page=2 ; anexo de secciones p.44 https://servizi.comune.torino.it/consiglio/prg/documenti1/atti/allegati/201303052_3.pdf#page=44 ; texto accesible, capturas fallidas. No usar gráfico como cotejado.
- IT16: Comune Firenze, Via del Gignoro, FL322-PD-INU-SZ013-0B, tipo 25/26 existente/proyecto, https://mobilita.comune.fi.it/export/sites/mobilita/materiali/18_03_02_13_366_FL322-PD-INU-SZ013-0B_signed.pdf ; texto extraído, captura fallida, no sumar cotas anidadas ni confirmar andenes por texto solo.
- IT17: Comune Bologna, Piazza Aldrovandi https://www.comune.bologna.it/novita/comunicati-stampa/piazza-aldrovandi-piu-vivibile-con-aree-pedonali-nuova-illuminazione-e-piu-verde ; evidencia cualitativa de portico/mercado/calzada/pedana y reorganización; no cotas. IT18: DM 21/06/2004 barreras https://www.gazzettaufficiale.it/eli/id/2004/08/05/04A07850/sg y DM 28/06/2011 https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticoloDefault/originario?atto.codiceRedazionale=11A12873&atto.dataPubblicazioneGazzetta=2011-10-06&atto.tipoProvvedimento=DECRETO ; fichas/extractos, no revisión de anexos ni sistemas individuales.

### 11.2 Obra nueva, existente y F/E
IT02b modifica arts.2–3 de IT01: nuevos tramos sujetos a norma con derogación prevista; existente referencia para adecuación, no licencia genérica de estrechar. IT01 §3.5 permite locales especiales, incluidas residenciales adaptadas a edificación/peatones; no extrapolar a todas F. Tab.3.4.a confirma F urbana 2.75, E 3.00, banchina derecha 0.50 ambas; E margen interno 0.50 señalización, no mediana física automáticamente. Nota **: unidireccional de un carril solo filas marcadas, C carril+bandas ≥5.50, incremento hasta 3.75 y resto en derecha. W mínimo ARN 8.50 con PW1.5×2 en superficie; W8 zonable no satisface; W16 o ancho libre si no zonable y justificado. F bilateral 2×2.75+2×0.5=6.5 original, ARN C6.4; E 2×3.0+2×0.5+0.5 de margen marcado si representado como franja independiente =7.5; no contar marcas dos veces. No modificar ejemplos residenciales §9; E estricta se diferencia de ellos. A urbana servicio también nota * (bus 3.50 con un carril/sentido). IT01 §3.4.2: buses dedicados o mixtos cerca de aceras, en vías multicalzada en laterales; BRT central A contextual, no estándar IT01. §3.4.8 parada fuera de carreggiata; no equiparar parada con toda la sección ni norma general de servicio existente.

### 11.3 Accesibilidad
IT10 art.4 remite a IT11 §§4.2.1/2 y 8.2.1/2 para itinerario accesible público; IT11 0.90 y ensanchamientos cada 10 m (condiciones de maniobra, pendiente y pavimento); no sustituye 1.50 de acera de carretera nueva IT01 ni demuestra ancho útil universal. IT01 §3.4.6 1.50 neto césped/arbolado/contención, 2.00 paso en ocupaciones importantes. ARN útil libre de obstáculos. IT10 art.5 desnivel ≤0.15 m (altura, no truncar); art.6 islas accesibles; art.10 estacionamiento reservado longitudinal 6.0 m de longitud, ancho plaza ordinaria; no inferir comportamiento de parking. No declarar acera accesible solo por ancho. Guardar ancho físico/útil/obstáculos, cotas verticales y ensanchamiento localizado.

### 11.4 Ciclo 1999/2024/2026
IT04 art.7: 1.50 incluye marcas, 1.25 cada una si contiguas mismo/opuesto sentido total 2.50, 1.00 excepción localizada señalizada, adecuar si tres o más ruedas; separador infranqueable motor/pista propia ≥0.50 separado. IT12 art.15 modifica CdS arts.2/3/7/40/143/145/148/182: E-bis prioridad ciclo y ≤30, corsia ciclabile derecha potencialmente mixta solo si no se puede introducir pista, contraflujo exclusivo ciclo en vía unidireccional ≤30 solo si no cabe pista, zona ciclabile ≤30 y moderación, zona di attestamento nodo semaforizado con 1 lane/sentido y ≤50 bajo condiciones; elimina art.7 i-ter anterior (no inferir bus+bici de 2020) y art.182.9-ter. Distancia adelantamiento 1.5 cuando condiciones permiten no buffer físico. Art.15.2 remite detalle/señales a decreto técnico no localizado; no crear ancho prescriptivo para corsia nueva. IT13 proyecto 448 sigue en examen a fecha consulta: arts.267/268 prevén nuevo decreto técnico; 1.30 propuesto no mínimo aplicable. Mantener vigencia etiquetada; actualizar al publicarse si material.

Pista 2.50: fuente 2×1.25, truncamiento P13 de lanes individuales 2×1.2=2.4 (submínimo, no conformidad ni ordinaria nueva); diseño A preferido 2×1.3=2.6, explícitamente elegido, NO redondeo ni ratificación. Separador 0.5 adicional cuando propio (2.6+0.5=3.1 lado motor). Si un lane bidir 2.5 es nativo y cumple contrato, evaluar WF-05/19; no descomponer en dos 1.25 nominales ni usar separador ficticio. Alternativa 2.4 solo contextual/adaptada, no estándar. P1 evidencia agregado resuelta; elección de representación X no bloquea circularmente WF-02. Ciclo compartido no duplicar envolvente; pintar no garantiza prioridad. No usar umbral proyecto 1.30 como justificación del candidato 2.6.

### 11.5 Casos fuera de Milán y candidatos
IT14 (visual): B41 izq→der 3.40 TPL reservado +4.50 privado +4.31 mixto TPL/privado +2.10 parking, C parcial original 14.31, ARN 14.3, aceras sin cotas. B42 3.40 reservado +3.60 privado +3.30 mixto =10.30; B43 3.80+3.80 mixto =7.60; B44 3.50+3.59 mixto =7.09, ARN 7.0, zona mixta acera/sosta no acotada, no convertirla automáticamente en lane parking. Ejemplos proyecto existente restringido; 3.4/3.3 no mínimo nuevo ni BRT universal. No confundir filobús con bus o tranvía (DLC/AI WF-05).
| Candidato | C (m) | W | HW | PW/lado | condición |
|---|---:|---:|---:|---:|---|
| B42 inspirado, asimétrico | 10.3 | 16 | 8 | 2.85 | PW derivado, composición lateral pendiente; dirección y lanes nativos no confirmados |
| B43 inspirado, 1+1 mixto | 7.6 | 16 | 8 | 4.2 | 2×3.8, PW candidato 2.0 acera+2.2 franja por lado |
| F local sin parking | 6.4 | 16 | 8 | 4.8 | 2×2.7+2×0.5, PW candidato 2.0 acera+2.8 lateral; adaptación no cumplimiento exacto |
B42 W16 es aritmética de envolvente, no sección final pues PW2.85 no se descompone exactamente en anchos nominales a décima; no redondear PW ni inventar componente de 0.05. Buscar ajuste deliberado documentado si se selecciona. Todos Ground/Slope, zonables candidatos, sin ratificación. B43: X lanes ±1.9, C límites ±3.8, PW hasta ±8. No deducir equivalencia con BRT; para mixto bus+privado no lane adicional. IT15 relación Torino 2×3.50, banchina 0.50, acera 1.50, pista 2.50 oeste; texto sección rampa agregado 14.58, tablero 13.30; captura fallida, no proponer desglose del tablero ni inferir ancho por lado. PW por nivel intacto. IT16 Firenze texto tipo 26 sede doble 6.20 y entre-ejes 3.20, carriles 2.80, bici 2.55, tipo 25 paradas 2.50; solo localizadores provisionales hasta gráfico, no suma ni norma. IT17 casco histórico cualitativo, sin nuevos anchos; conservar casos de Milán y no inventar sección histórica. IT18 barreras: distinguir ancho físico, deflexión, working width y clase; 0.8/1.2/2.0 siguen A visuales, no certificados. BRT genérico 3.5/4.0 A, no exactitud estaciones; Genova no acredita BRT ni ancho andén.

### 11.6 Disposición de brechas y adjuntos
P1 nueva/existente y F/E suficientes; accesibilidad base resuelta, no certificación; agregado ciclo y distinción 2024 resueltos, detalle de nuevas corsie y señalización no localizado: no publicar como norma ni adoptar anchos nuevos; pendiente disposición expresa de alcance (núcleo pistas DM557 vs extender nuevas corsie). IT13 seguimiento solo si cambia norma. P2 histórico con planos acotados, estaciones BRT/LRT y barreras específicas contextual o pendiente si subtipo; no bloquear núcleo por auditoría exhaustiva. X representación 2.50, contraflujo, nodos y TPL/privado en WF-05/19/03/08; sin pruebas.
Adjuntos útiles: P1 decreto técnico de art.15.2 Ley177/2024 si existe publicación oficial (no adjuntar proyecto 448 como vigente); DM236 completo oficial si disponible para cotejo; P2 planos Torino IT15/Firenze IT16 originales para visual, planos acotados centro histórico y estaciones (Genova u otro corredor), fichas barreras con working width si se seleccionan. No exigir documentos ya accesibles IT01/02/04/10/12/14. WF-29 abierto avanzado solo por alcance residual P1; WF-02 abierto. DE siguiente independiente; JP residual intacto. No fuentes originales/CRP/app en paquete.

## 12. Adjuntos y disposición normativa v1.19 (2026-12-03)
Prevalece sobre §11 en estado de acceso y decreto técnico; no cambia las cotas de calzada ni ratifica N/S/W.

### 12.1 Fuentes y control de acceso
- IT11a: `Italia.zip/DM236_1989.pdf`, 6 páginas, reproducción Bosetti & Gatti impresa desde Firefox, no edición oficial; §§4.2.1/2, 8.2.1–3, PDF p.5 cotejada visualmente. El texto termina indicando omisión del anexo; no atribuirle integridad de anexos. Identidad oficial https://www.gazzettaufficiale.it/eli/id/1989/06/23/089G0298/sg ; texto corroborado por IT11 y ficha https://www.normattiva.it/atto/caricaDettaglioAtto?atto.codiceRedazionale=089G0298&atto.dataPubblicazioneGazzetta=1989-06-23&tipoDettaglio=vigente . No confundir ámbito edilicio del DM con aplicación pública por remisión DPR503 art.4.
- IT12a: `Italia.zip/Legge 25 novembre 2024.pdf`, 9 páginas, impresión de Gazzetta Ufficiale del art.1 y notas (conducción bajo alcohol/drogas); p.1 visual verificada, no incluye art.15. IT12 art.15 recuperado directamente en HTML oficial: https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.codiceRedazionale=24G00199&art.dataPubblicazioneGazzetta=2024-11-29&art.flagTipoArticolo=0&art.idArticolo=15&art.idGruppo=5&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.progressivo=0&art.versione=1 .
- IT19: Presidencia del Consejo de Ministros, registro oficial de provvedimenti attuativi, ficha 8299 https://www.programmagoverno.gov.it/it/dettaglio-provvedimento/?id=8299 ; consulta 03/12/2026: art.15.2 Ley177/2024, vencimiento 12/02/2025, Adozione = Non adottato; sin fecha adopción/publicación. Es estado registrado al consultar, no predicción de vigencia futura.
- IT20: MIT Decreto Directorial 233 del 12/06/2025, https://www.mit.gov.it/nfsmitgov/files/media/normativa/2025-07/DD%20233%20del%2012-06-2025_0.pdf ; pp.1–2 PDF texto y capturas cotejadas. Cita nota MIT prot.11745 21/05/2025 (nota no consultada independientemente). Confirma no adopción entonces y que las pistas de art.3.1.39 CdS y pistas en carril reservado art.140.7 DPR495/1992 siguen realizables mientras se expide el decreto; DM557/1999 regula esas categorías. No es el decreto de desarrollo ni una fuente de nuevos anchos.

### 12.2 Accesibilidad: original y consecuencias ARN
| Parámetro | Original IT11a §8.2 | Consecuencia propuesta (no ratificada) |
|---|---|---|
| Itinerario libre | ≥0.90 m; maniobra en plano cada 10 m (§8.2.1) | No reemplaza acera nueva IT01 ≥1.50; tratamiento longitudinal |
| Giro ortogonal | 1.70 m a cada lado desde vértice exterior, plano sin interrupción | Nodo, no ancho continuo |
| Pendiente longitudinal | normalmente ≤5%; superiores según §8.1.11 | No confundir pendiente del peatón con clase Slope ni certificar terreno |
| Descanso | profundidad ≥1.50 m cada 15 m al 5%, intervalo reducido hasta 10 m al 8% | Elemento localizado, no lane |
| Pendiente transversal | ≤1% | Parámetro geométrico, no ancho |
| Desnivel óptimo adyacente | 2.5 cm (0.025 m) | Cota vertical original, no truncar; distinto de máximo 0.15 m de DPR503 |
| Conexión a calzada/acceso | rampa breve ≤15% para desnivel ≤15 cm | Caso localizado, no pendiente general |
| Gálibo peatonal | ≥2.10 m libre de obstáculos | Referencia visual y de componentes; no prueba CS1 |
| Pavimento | juntas <5 mm; resaltes ≤2 mm; rejillas no dejan pasar esfera 2 cm | Cotas de detalle/material, no imponer P13 a alturas ni texturas |
| Plaza reservada en áreas de estacionamiento (§8.2.3) | ≥3.20 m de ancho, 1 por cada 50 o fracción | No confundir con plaza longitudinal DPR503 art.10 (6.0 m longitud, ancho ordinario); no convertir automáticamente en lane de parking |

Conservar pendiente, cota vertical, ancho útil libre, ancho nominal y elementos localizados como magnitudes distintas. El 0.90 m no justifica PW menor ni accesibilidad universal. No se aprueba una nueva regla de mínimos. Sin certificación ni validación nativa.

### 12.3 Ciclo: disposición de la evidencia
IT12 art.15 y IT19 resuelven la incertidumbre de localización: decreto de art.15.2 registrado no adoptado. IT20 delimita su ámbito frente a pistas tradicionales. Pista propia y pista sobre carril reservado pueden seguir fundamentándose en IT04; no generalizar 1.5/2.5 de IT04 a nueva corsia potencialmente compartida 12-bis. Contraflujo 12-ter solo ciclo opuesto, ≤30 km/h y cuando no cabe pista; zona de espera semaforizada con una lane por sentido y ≤50 cuando hay pista lateral o corsia; E-bis/zona ≤30. Detalle geométrico y señalización no demostrados para las categorías nuevas; no crear ancho normativo ni asumir lane dedicado. Candidato A 2.6 para dos lanes de pista permanece no ratificado; 2.50 fuente, 2.4 truncado submínimo. X WF-05/19. No aplicar borrador 448 como norma ni atribuir nuevas medidas a IT20.

### 12.4 Disposición residual y siguientes pasos
P1 de investigación documental (estado y ámbito del decreto) resuelto; recomendación: usar pistas tradicionales como base IT y diferir nuevas corsie de geometría no acreditada, sin excluirlas definitivamente. No se exige nuevo adjunto: el propio registro gubernamental acredita el estado. Mantener WF-29 abierto residual hasta disposición explícita de alcance de subfamilias nuevas, junto a JP cuando se revise WF-02; no solicitar confirmación repetitiva ahora ni retirar dependencia por silencio. Histórico/andenes/barreras P2 según selección, documentos solo si se requieren réplicas específicas. DE WF-27 independiente siguiente. Investigación directa sobre tracker Markdown local, sin subagentes disponibles; no CRP, app, Excel ni fuentes originales en traspaso. No cambiar P13, PW Ground/Slope, Doubledecker WF-38, parking C, ni N/S/W.

## 13. Disposición expresa de alcance — v1.23 (2026-12-03)
El usuario acepta expresamente diferir las nuevas corsie ciclabili, manteniendo las pistas convencionales IT. DM 557/1999 sustenta pistas tradicionales; IT19/IT20 documentan el estado del desarrollo técnico en v1.19. No transferir dimensiones de pista reservada a corsia potencialmente compartida. Reincorporar dimensionamiento específico con desarrollo técnico acreditado; no exigir nuevos adjuntos ahora. No exclusión definitiva. Representación 2.50 m agregado vs 2×1.3 m A en WF-05/19, sin ratificar N/S/W.
WF-29 cerrado como investigación focalizada. No se modifican cifras ni fuentes anteriores. Las limitaciones históricas de evidencia se conservan.
