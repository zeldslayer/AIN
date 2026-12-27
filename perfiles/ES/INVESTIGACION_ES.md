# ARN-ES — Investigación dimensional v0.2 (refinamiento WF-25)
Fecha 2026-12-02. Ticket Perfil dimensional ES (WF-24). Estado: propuesta investigada, no catálogo ratificado. Aplica CONTEXTO v1.3 (sin cambios de reglas en esta sesión).

## Método y fuentes primarias
Todas las referencias ES están en metros; conservar valores originales y truncar solo anchos nominales de diseño a 0.1 m. N/S/W es una clasificación ARN, no normativa. «—» = no se propone variante; no es 0. Velocidad de proyecto (Vp) y límite de circulación no son equivalentes. Fuente de práctica histórica no implica frecuencia actual. Consulta 2026-12-02.

- ES01 Norma 3.1-IC Trazado, Orden FOM/273/2016, BOE 4-3-2016, §§7.3.1–7.3.2, tabla 7.1, páginas BOE 17734–17736; glosario 17870–17871. Texto y tabla comprobados directamente: https://boe.es/boe/dias/2016/03/04/pdfs/BOE-A-2016-2217.pdf ; ámbito carreteras estatales, no todas las calles municipales. Norma de 1999 derogada. El Reglamento General de Carreteras fue renovado por RD 899/2025 (https://boe.es/buscar/act.php?id=BOE-A-2025-20206); no se ha hecho auditoría jurídica exhaustiva de disposiciones complementarias.
- ES02 Madrid, Instrucción de Vía Pública, diciembre 2000, ficha 4.2, pp. 3, 7–8, 11–13, 15–17, cuadros 3.2.1, 4.2.1.1/2, 5.2, 6.2, 7.2.1, 8.2. https://www.madrid.es/UnidadesDescentralizadas/UDCUrbanismo/PGOUM/InstruccionViaPublica/Ficheros/fic4.2.pdf . Referencia municipal histórica de diseño, no norma nacional; accesibilidad contrastada con ES03; no trasladar velocidades de referencia de 2000 a límites actuales.
- ES03 Orden TMA/851/2021, arts. 5 y 22 (texto consolidado): https://boe.es/buscar/act.php?id=BOE-A-2021-13488 . Paso libre accesible 1.80 m, altura 2.20 m; isleta refugio longitud en sentido de marcha >=1.80 m; necesaria si cruce supera 14 m, sujeta a condiciones del artículo. No certificar accesibilidad por ancho solamente.
- ES04 Ministerio de Transportes, Guía de recomendaciones para el diseño de infraestructura ciclista (2023), resumen técnico Conceptos y dimensiones fundamentales, 18-07-2024, pp. 3, 6–9, 12, tablas 1,4–9 y figuras 4–6: https://cdn.transportes.gob.es/portal-web-transportes/carreteras/normativa_tecnica/22_infraestructura-ciclista/%2870%29-2024-07-18-conceptos-y-dimensiones-de-guia-diseno-infraestructura-ciclista.pdf . Recomendación técnica, no ley universal; movilidad cotidiana, no ciclismo deportivo. Guía completa: https://publicaciones.transportes.gob.es/guia-de-recomendaciones-para-el-diseno-de-infraestructura-ciclista . Se verificó resumen directamente, no la totalidad del manual.
- ES05 Madrid, Plan Director de Movilidad Ciclista, análisis itinerario SO6, fichas A (febrero 2008) y J (27-03-2008), páginas PDF 1 y 11: https://www.madrid.es/UnidadesDescentralizadas/UrbanismoyVivienda/Urbanismo/PlanDirectorMovilidad/Analisis/5-4-Zona-SO/Ficheros/IT6SO.pdf . Inventario observado histórico, distinguir sección existente de la propuesta.
- ES06 Reglamento General de Circulación, RD 1428/2003, arts. 48, 50, consolidado: https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514 . Límites genéricos, excepciones señalizadas y por vehículo.
- ES07 Zaragoza, anteproyecto tranvía Este–Oeste, marzo 2019, anejo 5, §2.4.4 y 2.5, pp. 12–14: https://www.zaragoza.es/contenidos/tranvia/anteproyecto/FM1854-D5-AX-05-Trazado_y_Paradas.pdf . Anteproyecto, no obra ejecutada ni regla nacional; texto accesible, captura del PDF falló. 

## 1. Carriles vehiculares
Todos los valores de N/S/W son propuestas. Fuente original y contexto en última columna; valores intermedios son interpolaciones de diseño, no frecuencias medidas.

| Familia | N | S | W | Evidencia / condición |
|---|---:|---:|---:|---|
| Residential | 2.7 | 3.0 | 3.2 | ES02 acceso residencial 2.75 mínimo/3.00 recomendado; W adaptación. 20–30 km/h |
| Local Street | 2.7 | 3.0 | 3.5 | ES02 acceso/colectora residencial; N solo acceso restringido/bajo tráfico; 30 |
| Collector | 3.0 | 3.2 | 3.5 | ES02 3.00/3.50; S intermedio, 30–50 |
| Arterial urbana | 3.0 | 3.2 | 3.5 | ES02 urbana/distrital 3.00/3.50; N sin pesados predominantes; 30–50 |
| Avenue / Boulevard | 3.0 | 3.2 | 3.5 | ES02 urbana/distrital; S adaptación, 30–50 |
| Industrial | 3.2 | 3.5 | 3.7 | ES02 3.25/3.75, N restringido, S intermedio; 30–50 |
| Arterial suburbana | 3.2 | 3.5 | — | ES01 multicarril 40–50 Vp 3.25–3.50; ES02 urbana 80 3.25/3.50 (referencia histórica) |
| Rural Local | 3.0 | 3.2 | 3.5 | ES01 convencional Vp40–50 3.00–3.50; 3.2 intermedio |
| Rural Collector | 3.0 | 3.2 | 3.5 | ES01 convencional Vp40–50; a Vp60+ usar 3.5 |
| Rural Highway | — | 3.5 | — | ES01 convencional Vp60–100 |
| Autopista / Autovía | — | 3.5 | — | ES01 Vp80–140; no forzar variantes |
| Autovía urbana restringida | 3.2 | 3.5 | — | ES01 §7.3.1 permite reducción justificada con menor velocidad; 3.2 propuesta, no mínimo textual |
| Ramp un carril | — | 4.0 | — | ES01 tabla 7.1, recta; curva exige sobreancho según geometría |
| Ramp dos carriles | — | 3.5 | — | ES01 tabla 7.1 |
| Auxiliary urbano | 3.0 | 3.2 | 3.5 | ES02 analogía carril general; no trasladar a enlaces rápidos |
| Service Road | 3.0 | 3.2 | 3.5 | ES01 servicio 40–50 Vp; 3.5 para Vp60–90; si un solo carril estatal, 4.0 |

TWLTL no es un rasgo típico demostrado en ES: no generar familia regional por defecto. Si se solicita, reutilizar componente visual US, nunca lane funcional. Carriles adicionales estatales: 3.5 como propuesta de base, no inferir geometría de transición ni nodos. Calles compartidas y peatonales de acceso restringido: ancho de banda de acceso propuesto 3.0/3.2/3.5, no duplicar circulación con lane peatonal superpuesto como certeza funcional. Callejón histórico, sin acera accesible: caso especial, pendiente de referencias; no forzar debajo de W=8.

## 2. Aceras y laterales
| Componente | N | S | W | Evidencia / alcance |
|---|---:|---:|---:|---|
| Acera útil residencial | 1.8 | 2.0 | 2.5 | ES03 mínimo accesible; S/W propuesta |
| Acera útil comercial | 1.8 | 2.5 | 3.5 | ES03; ES02 demanda peatonal; S/W propuesta |
| Acera alta demanda | 3.0 | 4.0 | 6.0 | propuesta; demanda específica, no mínimo legal |
| Acera total residencial | 2.5 | 3.0 | 4.0 | ES02 acceso 2.50/3.00; W propuesta; envolvente no sumable |
| Acera total arterial | 4.0 | 6.0 | 8.0 | ES02 urbana/distrital 4.00/6.00; W propuesta; envolvente |
| Parking paralelo | 2.0 | 2.2 | 2.5 | ES02 2.00/2.25; W propuesta; C |
| Parking carga | 2.2 | 2.5 | 3.0 | propuesta; verificar vehículo y longitud, C |
| Mobiliario | 0.6 | 1.0 | 1.5 | propuesta según bandas ES02, no gálibo universal |
| Arbolado | 1.2 | 1.5 | 2.0 | ES05 J 1.20 observado; S/W propuesta, alcorque/árbol por verificar |
| Césped | 0.5 | 1.0 | 2.0 | propuesta visual |
| Fachada | 0.4 | 0.6 | 0.9 | ES02 bandas 0.45 (muro), 0.60 (fachada), 0.90 (escaparate); no sumarlas automáticamente si ya integradas |
| Bordillo integrado | 0.0 | 0.0 | 0.0 | regla ARN; altura/offset en ficha posterior |

ES02 también indica estacionamiento batería 4.50/5.00 y ángulo 4.00/5.50. Registrar como referencia, fuera del núcleo funcional (no crear lane nativo de batería sin evidencia). ES02 restringe parking en nuevos tramos de red principal; no prohibición universal de parking arterial existente. PW puede contener acera útil, arbolado, mobiliario; no confundir total físico con ancho libre. En módulos ARN compactos, indicar adaptación si acera total < referencia local aunque libre >=1.8.

## 3. Carreteras estatales: matriz de evidencia ES01 (original en m)
| Clase / Vp km/h | Carril | Arcén interior/izquierdo | Exterior/derecho | Berma mínima |
|---|---:|---:|---:|---:|
| Autopista/autovía 100–140 | 3.50 | 1.00 / 1.50 | 2.50 | 1.00 |
| Autopista/autovía 80–90 | 3.50 | 1.00 | 2.50 | 1.00 |
| Multicarril 100 | 3.50 | 1.00 / 1.50 | 2.50 | 1.00 |
| Multicarril 80–90 | 3.50 | 1.00 | 2.50 | 1.00 |
| Multicarril 60–70 | 3.50 | 0.50 / 1.00 | 1.50 / 2.50 | 1.00 |
| Multicarril 40–50 | 3.25–3.50 | 0.50 / 1.00 | 1.00 / 1.50 | 0.50 |
| Convencional 100 | 3.50 | 2.50 por lado | 2.50 | 1.00 |
| Convencional 80–90 | 3.50 | 1.50 por lado | 1.50 | 1.00 |
| Convencional 60–70 | 3.50 | 1.00 / 1.50 | 1.00 / 1.50 | 0.75 |
| Convencional 40–50 | 3.00–3.50 | 0.50 / 1.00 | 0.50 / 1.00 | 0.50 |
| Colectora-distribuidora/ramal 1 sentido 100 | 3.50 | 1.50 | 2.50 | 1.00 |
| Colectora-distribuidora/ramal 1 sentido 60–90 | 3.50 | 1.00 / 1.50 | 2.50 | 1.00 |
| Colectora-distribuidora/ramal 1 sentido 40–50 | 3.50 | 0.50 / 1.00 | 1.50 / 2.50 | 1.00 |
| Ramal 2 sentidos 60–100 | 3.50 | 2.50 por lado | 2.50 | 1.00 |
| Ramal 2 sentidos 40–50 | 3.50 | 1.50 / 2.50 | 1.50 / 2.50 | 1.00 |
| Servicio 1 sentido 80–90 | 3.50 | 1.00 | 1.50 | 1.00 |
| Servicio 1 sentido 60–70 | 3.50 | 1.00 | 1.00 / 1.50 | 0.75 |
| Servicio 1 sentido 40–50 | 3.00–3.50 | 0.50 / 1.00 | 1.00 | 0.50 |
| Servicio 2 sentidos 80–90 | 3.50 | 1.50 por lado | 1.50 | 1.00 |
| Servicio 2 sentidos 60–70 | 3.50 | 1.00 / 1.50 | 1.00 / 1.50 | 0.75 |
| Servicio 2 sentidos 40–50 | 3.00–3.50 | 0.50 / 1.00 | 0.50 / 1.00 | 0.50 |

Un carril único en ramal, colectora-distribuidora, servicio o lateral: 4.00 en recta según nota tabla 7.1; en curva 3.50 más sobreancho con mínimo 4.00. Para Vp>=100 y barrera adosada continuadamente al borde de plataforma se exige arcén interior 1.50; no inferir condición de carriles por sentido. Arcén derecho del ramal >= el de vía de salida y >=1.50 (ver §7.3.1). Excepciones por terreno/IMD y visibilidad no son default.

## 4. Arcenes, bermas y medianas: propuestas ARN
| Componente | N | S | W | Base/condición |
|---|---:|---:|---:|---|
| Arcén convencional Vp40–50 | 0.5 | 1.0 | — | ES01 |
| Arcén convencional Vp60–70 | 1.0 | 1.5 | — | ES01 |
| Arcén convencional Vp80–90 | — | 1.5 | — | ES01 |
| Arcén convencional Vp100 | — | 2.5 | — | ES01 |
| Arcén exterior autovía | — | 2.5 | — | ES01; 2.0 restringido urbano sería adaptación, no normal |
| Arcén interior autovía | — | 1.0 | 1.5 | ES01; S no vale para barrera adosada continua Vp>=100 |
| Arcén interior ramal lento | 0.5 | 1.0 | — | ES01 Vp40–50 |
| Arcén exterior ramal lento | — | 1.5 | 2.5 | ES01, respetar vía origen |
| Arcén urbano rápido exterior | 0.6 | 1.0 | 2.0 | ES02 depende clase; N resto urbana, W V80 histórico; no obligatorio en calle residencial |
| PW autopista/rampa técnica | 1.5 | 1.5 | 1.5 | regla ARN, grava; ES01 mínimo real 1.00 en autovía |
| PW rural convencional sin acera | 1.5 | 2.0 | 2.5 | propuesta ARN, mínimo del juego/proyecto, no berma normativa real (0.50/0.75/1.00) |
| Mediana pintada | 0.5 | 1.0 | 1.5 | propuesta visual, sin refugio |
| Mediana elevada urbana sin refugio | 1.0 | 1.5 | 2.0 | ES02 no metropolitana 1.50 mínima, N solo adaptación |
| Mediana con refugio | 1.8 | 2.5 | 3.0 | ES03 1.80 en sentido de marcha, ES02 3.00 recomendada; comprobar orientación de cruce |
| Mediana verde urbana | 1.5 | 3.0 | 6.0 | ES02 no metro 1.50, metro urbano 3.00/6.00; asociar función, no universal |
| Mediana paseo / boulevard | 6.0 | 10.0 | 12.0 | ES02 tránsito peatonal 6.00/10.00; W propuesta |
| Mediana neta autovía sin ampliación | 2.0 | 3.0 | 4.0 | ES01 2.00 o ancho de trabajo mayor; S/W propuesta; excluye arcenes |
| Mediana neta con reserva ampliación | — | 10.0 | 12.0 | ES01 10.00 mínimo; W propuesta |
| Envolvente barrera compacta | 0.8 | 1.2 | 2.0 | adaptación visual ARN; no mediana normativa ni certificación de contención |

ES01 define plataforma como calzada + arcenes; mediana entre plataformas. No duplicar arcenes al sumar mediana neta. Anchura de trabajo real del sistema de contención depende del modelo, no de la anchura visual. No certificar zona libre lateral ni gálibos, drenaje, curvas o visibilidad. N/S/W de componentes pueden combinarse con un único ancho de carril; no etiquetar por eso tres variantes globales N/S/W.

## 5. Ciclovías
| Componente | N | S | W | Base/condición |
|---|---:|---:|---:|---|
| Banda unidireccional | 1.4 | 1.8 | 2.0 | ES04 mínimo 1.40 + resguardos; ES02 recomendación 2.00; S propuesta |
| Banda bidireccional | 2.6 | 3.0 | 3.5 | ES04 2.60 + resguardos, ES02 3.00; W propuesta |
| Unidireccional puntual restringida | 1.0 | — | — | ES04 excepcional; no generalizar a segmento entero |
| Bidireccional puntual restringida | 2.2 | — | — | ES04 excepcional; no generalizar |
| Separación calzada (uni, 1 carril junto a bici) | 0.3 | 0.5 | 0.7 | ES04 tabla 4, ampliar si separador + resguardos necesita más |
| Separación calzada (uni, >1 carril junto a bici) | 0.5 | 0.7 | 1.0 | ES04 tabla 4, S/W propuesta |
| Separación calzada (bidi) | 0.7 | 0.9 | 1.2 | ES04 tabla 5; S/W propuesta |
| Resguardo bordillo | 0.1 | — | — | ES04 0.15 → 0.1 truncado; adaptación inferior al mínimo de guía |
| Resguardo elemento bajo <=15cm | — | 0.1 | — | ES04 tabla 8 |
| Resguardo elemento puntual alto | — | 0.3 | — | ES04 tabla 8 |
| Resguardo elemento continuo alto | — | 0.4 | — | ES04 tabla 8 |
| Buffer frente parking paralelo | 0.7 | 0.9 | 1.2 | ES04 tabla 9; N solo excepcional, W propuesta |
| Separación física bici/peatón a cota acera | 0.8 | 1.0 | 1.5 | ES04 §1.3, excepcional si sin alternativa |
| Pista bici independiente | — | 3.0 | 4.0 | ES04 tabla 6, 2.50 solo puntual excepcional; añadir resguardos |
| Senda ciclopeatonal sin bandas | — | 5.0 | 6.0 | ES04 tabla 7; resguardos adicionales |
| Senda ciclopeatonal segregada | — | 5.0 | 6.0 | ES04 3.00 bici + 2.00 peatón; añadir resguardos |

Banda de circulación nominal no incluye resguardos; separar componentes, no duplicar anchura del separador físico ya incluido en buffer. Si resguardo 0.15 se trunca, marcar adaptación; alternativa de diseño independiente 0.2 si se requiere superar referencia (no redondear). Ejemplo: 0.1 + 1.8 + 0.5 = 2.4 m; la banda funcional es 1.8 m en esta simplificación. Separadores físicos concretos sujetos a ticket de props; no garantizar lane ciclista compartido con automóviles o bus, ni bidireccional en un único lane: revisar WF-05. Ciclovía en mediana solo recta según CONTEXTO; en PW/C según diseño, parking siempre C. Las líneas sin ancho independiente en ARN son simplificación respecto a ES04 (marcas se contabilizan fuera de banda de circulación). 

## 6. Transporte especializado
| Componente | N | S | W | Base/condición |
|---|---:|---:|---:|---|
| Bus sin separación física | 3.2 | 3.5 | 4.0 | ES02 3.25/4.00; S adaptación |
| Bus con separación física | 3.7 | 4.0 | — | ES02 3.75/4.00, separación adicional si necesaria |
| Bus central / BRT segregado | 3.7 | 4.0 | — | analogía ES02; plataforma y estaciones por separado |
| Bus-bici compartido | — | 4.5 | — | ES02 4.00/4.50; no asumir funcionamiento nativo, solo si WF-05 permite |
| Taxi exclusivo | 3.0 | 3.2 | 3.5 | analogía urbano, no norma específica |
| Bahía taxi | 2.0 | 2.2 | 2.5 | analogía parking; C; capacidad nativa pendiente |
| Andén bus | 1.8 | 2.5 | 3.0 | propuesta, ES03 paso libre no sustituye requisitos de parada |
| Tranvía en calzada | 3.0 | 3.5 | — | propuesta, ES07 caja 2.65 m y gálibos, no ancho de vía férrea |
| Tranvía segregado (banda por vía) | 3.0 | 3.5 | 4.0 | propuesta; intereje ES07 usual 3.5 lateral/4.0 poste central; no confundir intereje con banda |
| Andén tranvía lateral | — | 2.8 | 3.5 | ES07 mínimo útil 2.8; W propuesta |
| Andén tranvía central | — | 4.0 | 5.0 | ES07 mínimo útil 4.0; W propuesta |

ES07 ancho ferroviario 1.435, caja 2.65: datos fuente, no truncar parámetros de referencia ni ancho técnico de vías del modelo sin justificación. No adoptar 2.6 como caja física del vehículo real. Interejes en recta de tabla 6: 3.4 lateral/3.8 central; valores normalmente empleados por el anteproyecto 3.5/4.0. Curvas requieren gálibo mayor. Andén central 4.0 requiere intereje 6.8 según anteproyecto. Plataforma con césped/catenaria, DLC y posibilidad de parada a verificar según donante. No crear tranvías sin DLC necesario. Bus/VAO: solo visual si el motor no puede aplicar ocupación mínima. No inventar parámetros AI.

## 7. Práctica medida, no estándar
ES05 A Cava de San Miguel/Cuchilleros (entre Mayor y Puerta Cerrada, 2008): sección dibujada 9.50 = acera 2.25 + carril 3.25 + acera 4.00. Ancho total informado en tramo 9.25–11.50. Un sentido, sin parking; no es estándar residencial. ES05 J Antonio de Leyva (Jacinto Verdaguer–Tomás Meabe, 2008): 19.80 = 4.50 + 2.10 parking + 3.35 carril + 4.40 bus + 2.20 parking + 3.25 acera; arbolado 1.20 en cada lado. Asimetría histórica. La propuesta dibujada en fichas no es evidencia de ejecución. No son estadísticas nacionales ni mediciones actuales; conservar origen y distinguir adaptación a W modular. Barcelona no se pudo verificar en esta sesión; no usar valores atribuidos a ella. Madrid es base urbana inicial, no universal.

## 8. Velocidad nominal de juego (propuesta)
ES06 art.50: plataforma única 20, un carril por sentido 30, dos o más 50; carriles reservados excluidos del cómputo; autoridades pueden señalizar excepciones. Art.48 turismos 90 convencional y 120 autovía/autopista; excepción convencional físicamente separada hasta 100 cuando titular lo fije; vehículos pesados distintos. No usar Vp140 como límite. Propuestas de speed nominal: 20→0.4, 30→0.6, 40→0.8, 50→1.0, 60→1.2, 80→1.6, 90→1.8, 100→2.0, 120→2.4. Ficha lane específica; no validar velocidad simulada real. Rampas 40–60 como elección ARN según geometría y señalización, no límite universal.

## 9. Ejemplos geométricos (no assets)
Residencial 16 m, dos carriles + dos parking 2.2, W=16 HW=8. N/S/W carril 2.7/3.0/3.2 → C=9.8/10.4/10.8, PW=3.1/2.8/2.6. Con acera útil 1.8 restante por lado=1.3/1.0/0.8. S, desde X=-8: acera útil 1.8, franja 1.0, parking 2.2, carril 3.0, espejo; centros carriles ±1.5, parking ±4.1, franja ±5.7, acera ±7.1. PW total puede ser menor que objetivo Madrid 3.0, aún cumple geometría ARN; no afirmar accesibilidad completa.

Autovía 2+2 Vp100+ con barrera adosada: C=4×3.5+2×2.5+2×1.5+2.0=24.0; PW=1.5; W=27.0; HW=13.5. Secuencia desde -13.5: grava1.5/arcén2.5/carril3.5/carril3.5/arcén1.5/mediana2.0/arcén1.5/carril3.5/carril3.5/arcén2.5/grava1.5. X carriles ±4.25 y ±7.75; arcenes interiores ±1.75 y exteriores ±10.75. Berma exterior ±12.75. Mediana 2.0 condicionada al sistema de contención real. No zonable. No N/W de carril.

Bici protegida bilateral 24 m: C = 2×3.2 + 2×2.2 + 2×(1.8+0.9+0.1)=16.4; PW=3.8; HW=12; acera útil 2.5 + franja 1.3. Secuencia desde borde: acera/franja, resguardo 0.1, bici1.8, buffer0.9, parking2.2, carril3.2, espejo. No duplicar resguardo y buffer ni certificar mínimo 0.15 de bordillo.

## 10. Compatibilidad y decisiones pendientes
Comparar US/ES: Residential S 3.0, parking N 2.0 (ES) vs 2.1 (US), arterial S 3.2 vs 3.3, autopista 3.5 vs 3.6, ramp 4.0 vs 4.2. Compartir geometrías completas idénticas, no solo carriles. Marcas, señalización, lado de conducción y props pueden exigir variantes visuales. No se modifica US; no generar perfil europeo único antes de DE/IT. Se usó contraste vanilla existente, no nueva extracción de addons.zip (no necesaria para esta investigación). Ningún asset probado, CRP ni app. Pendientes: más evidencia urbana de otras ciudades, calles históricas y secciones especiales, barreras/medianas con datos de fabricante, tranvía/BRT/estaciones y funcionamiento nativo. El ticket regional padre sigue abierto. No nueva consulta HITL imprescindible.

## 11. Refinamiento focalizado ES v0.2 — 2026-12-03
Prevalece sobre las brechas y propuestas discordantes de §§1–10; no modifica CONTEXTO. N/S/W siguen sin ratificar. No se certifica diseño vial real ni comportamiento CS1.

### 11.1 Fuentes y alcance
- ES01 reabierta, Norma 3.1-IC, BOE pp.17734–17736, tabla 7.1 y §§7.3.1–2: https://boe.es/boe/dias/2016/03/04/pdfs/BOE-A-2016-2217.pdf (capturas índices 77–79 verificadas).
- ES03 reabierta, arts.5,14,20,22,36,38 de TMA/851/2021: https://www.boe.es/buscar/act.php?id=BOE-A-2021-13488 . El consolidado muestra cambios de RD707/2026 arts.32/47 con entrada 02/01/2027; no anticiparlos. Arts.5 y 22 conservan 1.80 libre y 2.20 alto; refugio 1.80 en dirección de marcha, cruce >14 exige refugio, no equivalencia automática con mediana.
- ES04 resumen ministerial julio 2024 reabierto, tablas 4,5,8,9,12,13, figs.4–6,9,11–13,19–20: https://cdn.transportes.gob.es/portal-web-transportes/carreteras/normativa_tecnica/22_infraestructura-ciclista/(70)-2024-07-18-conceptos-y-dimensiones-de-guia-diseno-infraestructura-ciclista.pdf . Capturas pp.6,7,12,16,17,20,21 verificadas. Recomendaciones, no obligación universal ni manual completo cotejado.
- ES08 Bilbao, nota municipal de finalización de Juan Ajuriaguerra: https://www.bilbao.eus/cs/Satellite?c=BIO_Noticia_FA&cid=1279239035832&language=es&pageid=3000005580&pagename=Bilbaonet%2FBIO_Noticia_FA%2FBIO_Noticia (extracto indexado oficial; apertura fallida): carril reducido de 4 a 3 m, acera ampliada en torno a 1 m. Obra comunicada, no levantamiento.
- ES09 València, aprobación de proyecto Pérez Galdós/Giorgeta, nota 03/10/2024: https://www.valencia.es/cas/actualidad/-/content/aprobaci%C3%B3n-proyecto-p%C3%A9rez-gald%C3%B3s ; 3.0 privado, 3.20 EMT/taxi, 2.50 bici bidir, jardineras 1.16×1.16/alcorques 1.60×2.00; nota de adjudicación posterior corrobora: https://www.valencia.es/es/-/adjudicaci%C3%B3n-contrato-regeneraci%C3%B3n-p%C3%A9rez-gald%C3%B3s-giorgeta . Proyecto, no medición de obra.
- ES10 València Gaspar Aguilar, nota municipal de reordenación: https://www.valencia.es/es/-/reordenaci%C3%B3n-de-la-avenida-de-gaspar-aguilar-de-val%C3%A8ncia ; extracto oficial, bici bidir 2.30–2.50 en calzada, 1.70 en puntos de parada; caso local, no mínimo general.
- ES11 Zaragoza, Corredor Verde Oliver–Valdefierro fase II, memoria refundida noviembre 2008, §4.1.2.1 pp.21–23 y sección de Parque Oliver: https://zaragoza.es/contenidos/contratos/corredor/01_TXT_REFUNDIDO_NOV08/Memoria_Anejos/Memoria/Memoria.pdf#page=22 ; texto consultado; 10.50 por calzada de 3 carriles, mediana 3.0 en tramo descrito, 2.0 en resto, bandas >10 m por margen en primer caso. No inferir ejecución.
- ES12 Vitoria-Gasteiz, Estudio de movilidad y espacio público, propuestas transformación red básica, pp.337,339–342, escenario 2015: https://www.vitoria-gasteiz.org/http/wb021/contenidosEstaticos/adjuntos/es/39/43/23943.pdf ; texto completo de secciones relevantes, capturas 0/4/5 fallidas. Propuesta histórica, distinguir situación inicial y propuesta. No confundir ancho agregado y carril.
- ES13 OC35/2014, primera reimpresión octubre 2023, tabla 5: https://publicaciones.transportes.gob.es/criterios-de-aplicacion-de-sistemas-de-contencion-de-vehiculos-orden-circular-35-2014 ; extracto oficial https://publicaciones.transportes.gob.es/downloadcustom/sample/1355#page=25 (PDF íntegro apertura fallida).
- ES14 proyecto A-54 enlace Remonde, anejo 15, §6.6.2, p.6–7: https://cdn.transportes.gob.es/portal-web-transportes/ministerio/participacion-publica/no-normativo/carreteras/12-LU-4620.B/a15_senalizacion.pdf#page=8 ; tabla 5 OC35 reproducida y captura índice 7 verificada. Selección W3 o inferior específica del proyecto, no universal.
- ES15 RD465/2025, 10 junio, catálogo de señalización, entrada 01/07/2025: https://www.boe.es/eli/es/rd/2025/06/10/465 ; enviar a WF-03, no deducir funcionamiento de señales CS1.

### 11.2 Urbano: acceso, arterial y práctica
Conservar matriz §1. ES08 aporta 3.0 carril de acceso reformado; ES09 3.0 privado y 3.2 reservado bus/taxi, no reserva compartida nativa acreditada. ES11 10.5/3=3.5 promedio por carril, mediana 3/2 según tramo. ES12 criterios de propuesta: privado 2.5, bus 3.25/3.5→3.2/3.5, franja servicio 2, acera total 2.5, ciclo uni 1.75–2→1.7–2, bidir 3.0, tranvía doble 6.5 y envolvente parada 10.0 (no ancho de andén). 2.5 es candidato contextual compacto A, no mínimo general ni cambio Narrow. ES05 Cava de San Miguel/Cuchilleros W9.50 observado 2008 sigue como caso histórico, no medición actual; ampliación del inventario de centros históricos P2 por subtipo. No usar borrador Barcelona 2016 como edición definitiva ni fijar sus cotas.

Candidatos RHT, Ground/Slope, zoning bilateral (A, no ratificados; componentes PW a desglosar):
| Sección | C (m) | W | HW | PW/lado | Nota |
|---|---:|---:|---:|---:|---|
| Acceso unidir inspirado ES05 | 3.2 | 8 | 4 | 2.4 | 3.25 fuente→3.2; adaptación, no réplica W9.5 |
| Compacta inspirada ES12 | 6.9 | 16 | 8 | 4.55 | 2×2.5 + buffer0.5 + bici1.4; reservar resguardo 0.2 en PW contiguo y no consumir paso libre 1.8; no literal a W11.75 fuente |
| Avenida 3+3 ES11 | 24 | 48 | 24 | 12 | 6×3.5+mediana3; PW total, bici y paseo por descomponer |
La segunda usa 1.4 banda actual ES04 en vez de 1.5 de propuesta histórica; diseño nuevo no réplica. Los PW derivados 4.55 no se truncan. El estacionamiento siempre en C. No reclamar accesibilidad ni funcionalidad por geometría.

### 11.3 Carreteras, rampas y contención
ES01: carril 3.50 habitual; reducciones justificadas urbanas/periurbanas con menor velocidad, mayores a izquierda en separadas; interurbano excepcional IMD<300 y medidas de cruce. Relieve accidentado/muy accidentado e IMD<3000: reducción arcén 0.50 y berma solo con justificación/señales/contención. Vp≥100 y barrera adosada continua: interior 1.50 (nota 16 estimación longitud ≥500 m). Mediana neta sin ampliación ≥2.0 o anchura de trabajo en ambos sentidos si mayor; reserva ampliación ≥10.0. Terciana distinta de mediana: entre plataformas del mismo sentido, prever barrera/drenaje/señales y posible ampliación; no asignar ancho universal. Arcén exterior de ramal ≥origen y ≥1.50; ramal doble sentido con contención central dimensionar cada semiplataforma como ramal unidireccional. En recta, carril único 4.0; curva 3.5 + sobreancho, ≥4.0. Ejemplos A no zonables Ground/Slope:
| Configuración | C | W | HW | PW/lado |
|---|---:|---:|---:|---:|
| Ramal lento unidir 0.5+4+1.5 | 6.0 | 9.0 | 4.5 | 1.5 |
| Ramal unidir desde autovía, 1+4+2.5 | 7.5 | 10.5 | 5.25 | 1.5 |
| Ramal bidir sin barrera, 2.5+3.5+3.5+2.5 | 12.0 | 15.0 | 7.5 | 1.5 |
| Ramal bidir con barrera, 2×(2.5+4+1)+mediana2 | 17.0 | 20.0 | 10.0 | 1.5 |
Último: mediana 2 condicionada a sistema de contención y estudio real; no certificación. No deducir ancho de berma o mediana universal de la barrera. No imponer PW mínimo en Bridge/Elevated/Tunnel.
ES13/14 tabla 5: límites superiores W1–W8 0.6/0.8/1.0/1.3/1.7/2.1/2.5/3.5 m; W8 y deflexión >2.5 desaconsejadas según OC35 §7 reproducida en ES14. W de trabajo no es W de red, ni huella física, ni deflexión. Clase seleccionada según obstáculos/nivel de contención, no sumar automáticamente a PW. ES14 selecciona W3 o inferior en ese proyecto. Pasar a WF-08/19; datos del dispositivo concreto P2.

### 11.4 Ciclo: banda, envolvente, estructuras y paradas
ES04 tablas 4/5: urbano uni 1.40+0.30+0.15=1.85 (un carril por sentido), uni multicarril 1.40+0.50+0.15=2.05, bidir 2.60+0.70+0.15=3.45. P13 1.8/2.0/3.4, candidato con resguardo elegido 0.2 en lugar de 0.1 =1.9/2.1/3.5; 2×1.3 para bidir, funcionalidad WF-05. Separador y resguardos en banda de separación, ampliar banda si no caben; marcas lineales ARN sin ancho propio es simplificación. Tabla 8: bajo remontable 0.10, bordillo 0.15, puntual alto 0.30, continuo alto 0.40. Tabla9: parking línea 0.90, excepcional 0.70, batería 1.40 (no lane batería nativo). ES09/10 ciclo 2.50/2.30–2.50 son proyectos locales, no reemplazan guía estatal 2.60; no inferir ancho útil ni condiciones en todos los puntos. Para §9 ejemplo bilateral, alternativa resguardo elegido 0.2 cada lado: C16.6, PW3.7, W24; acera útil 2.5 + franja1.2; no ratificada.
ES04 p.16 pasarela exclusiva bidir ancho libre 3.4=2.6+2×0.4, barandilla 1.4 alta fig.11. Mixta: banda ciclista mínima 2.45 (fig.12 incluye resguardos), recomendada 2.6, acera 2.0 recomendada. No confundir con dos lanes de 1.225. p.17 pasos inferiores exclusivos: longitud <20 m ancho4.0 altura2.4; ≥20 ancho4.5 altura2.7; excepcional ancho≥3.0, altura deseable3.0. Mixtos tabla13: <20 bici2.30, peatón1.20, margen0.50, altura2.40; ≥20 bici2.50, peatón1.50, margen0.50, altura2.70; texto recomienda acera2.0, en itinerario accesible ES03 manda 1.8 libre. No usar mínimos de tabla13 como sustitución de accesibilidad. Anchos libres reales inferiores a W8 no son autorización para nueva excepción ARN: conservar mínimo W8, no deformar ancho útil solo para llenar ni forzar PW mínimo en Bridge/Tunnel. Cotas verticales/longitud no P13. WF-09/38/39 según estructura.
ES04 p.20–21 figs.19/20: parada con vía bici elevada entre calzada y parada para demanda baja de subida/bajada, desvío por detrás de parada para demanda alta y alta frecuencia. Tratamientos localizados, no sección constante ni promesa de operación nativa. No extender a PE desvío excluido expresamente por usuario. ES03 art.36 paradas conectadas a itinerario accesible sin invadirlo, remite RD1544/2007; art.38 distinguir trazado ciclista de peatón. No certificar andén por anchura. ES12 tranvía 6.5 doble y 10 parada agregada complementa ES07 Zaragoza, no ancho de vía ni andén. Falta plano acotado as-built específico, complementario.

### 11.5 Disposición y alcance
P1 urbano fuera Madrid suficiente para candidatos genéricos (ES08–12), ciclo separación/holgura verificado ES04, excepciones mediana/ramales ES01, clases contención ES13/14. P2: casos históricos adicionales, planos específicos de estaciones, tranvía y barreras por modelo; obtener al seleccionar especialidad, sin excluir familias ni exigir adjuntos ahora. X: WF-03 señalización RD465/2025, WF-05 lanes y paradas, WF-08/19 componentes y datos, WF-09 niveles. Capturas Vitoria fallidas, Zaragoza memoria textual, OC íntegra no abierta pero tabla corroborada gráficamente en ES14; no se verificó manual Barcelona definitivo ni guía ministerial completa. Investigación directa sin subagentes ni medición CS1. Cerrar WF-25 como investigación focalizada, no ratificar N/S/W. WF-02 abierto por disposición explícita de alcance residual JP/IT; no cerrar en esta sesión ni formular como decisión ya aprobada.
