# Perfil JP v0.4 — investigación dimensional y refinamiento focalizado
**Actualización de alcance v1.23: §11 prevalece sobre pendientes históricos; propuesta dimensional sin ratificar.**
Fecha: 2026-12-02. Estado: propuesta, no ratificada. LHT. Unidades m salvo indicación. O = fuente oficial; P = práctica documentada; A = adaptación ARN. Los anchos originales se conservan en la evidencia; las tablas de diseño usan truncamiento P13. No se ha ejecutado CS1.

## 1. Fuentes y alcance
- JP01 O: [Road Structure Ordinance, e-Gov](https://laws.e-gov.go.jp/law/345CO0000000320?occasion_date=20261001), decreto 320/1970, consulta a octubre 2026: página dinámica sin texto íntegro recuperable. Contraste con [texto japonés reproducido](https://elaws.jp/view/345CO0000000320), art.3,5–13 y [MLIT traducción inglesa arts.1–10](https://www.mlit.go.jp/road/road_e/r1_standard.html), [11–20](https://www.mlit.go.jp/road/road_e/r1_standard_2.html), [21–30](https://www.mlit.go.jp/road/road_e/r1_standard_3.html). La traducción inglesa contiene errores materiales en art.5: invierte 3.25/2.75 para tipo 4 clase 1 y da 2.75 al tipo 4 clases 2–3 ordinario, donde texto japonés indica 3.0; tampoco usar 3.0 para pequeños tipo 3 clase 3. Se prioriza japonés corroborado por JP02. No auditoría jurídica exhaustiva.
- JP02 O: [Ordenanza de estructura de vías metropolitanas de Tokio](https://www.reiki.metro.tokyo.lg.jp/reiki/reiki_honbun/g101RG00004360.html), arts.3–13, 2012 con modificaciones. Aplicación a vías administradas por Tokio, no todas las calles municipales. Añade tipo 4 clase 4 con calzada sin división en carriles de 4 m (3 excepcional). Art.3 tabla corrobora las anchuras del art.5 nacional; art.11 aceras 2/3.5 y suplementos. Referencia urbana normativa, no levantamiento de calle existente.
- JP03 O: [MLIT/NPA guía de entorno ciclista seguro y cómodo, junio 2024](https://www.mlit.go.jp/road/road/bicycle/), [anuncio](https://www.mlit.go.jp/report/press/road01_hh_001815.html). Ficha consultada, no PDF completo. [Comité 24/11/2026](https://www.mlit.go.jp/road/ir/ir-council/bicycle-safe/bicycle-safe_20261124s.html) trabaja en posibles cambios, no asumir nueva guía aprobada. Dimensiones de bici aquí proceden del decreto y Tokio, no atribuirlas a la guía sin lectura.
- JP04 O/P: [MLIT explicación de estructura vial, sección 2-3-1](https://www.mlit.go.jp/road/sign/pdf/kouzourei_3-2.pdf#page=33), p.64 impresa, PDF p.33, captura verificada. Lecho tranviario mínimo 3 simple/6 doble. Ilustración y foto Toyama Light Rail (ejemplo de configuración, no medición de ancho ejecutado). Vehículo típico ≤2.5, separación lateral a estructuras ≥0.23 y entre vehículos ≥0.4, referencias de gálibo, no lane width. 
- JP05 O: [Orden ministerial accesibilidad vial](https://laws.e-gov.go.jp/law/418M60000800116?occasion_date=20250401), arts.17–19, extracto indexado; parada bus altura estándar 0.15, andén tranvía ancho útil ≥1.5 unilateral/2 bilateral; [Tokio reglamento de accesibilidad](https://www.reiki.metro.tokyo.lg.jp/reiki/reiki_honbun/g101RG00004372.html), arts.14–15, corrobora. No convertir altura en ancho nominal.
- JP06 O: [NPA reglas y LHT](https://www.npa.go.jp/english/bureau/traffic/), [NPA nuevo límite en calles locales](https://www.npa.go.jp/bureau/traffic/seikatsudouro/seikatsudoro.html), vigente desde 01/09/2026. 30 km/h por defecto para vías generales sin los supuestos de 60 (línea central, carriles delimitados, separación direccional estructural, vía exclusiva de motor y otros supuestos legales); señal específica prevalece. No asumir 30 para toda vía residencial ni 60 para toda avenida.

## 2. Clasificación original y carriles
Tipo 1 autopista/automotor rural; 2 autopista/automotor urbana; 3 otras vías rurales; 4 otras vías urbanas. Clase depende de volumen, geografía y función; no equivale a UI ARN. 'Small motor vehicle road' es categoría específica; no representa cualquier carretera estrecha con camiones. JP01 art.5, JP02 art.3:
| Tipo/clase | Ordinario original | Pequeños original | ARN ordinario/pequeños |
|---|---:|---:|---|
| 1/1–2 | 3.5 | 3.5 | 3.5/3.5 |
| 1/3 | 3.5 | 3.25 | 3.5/3.2 |
| 1/4 | 3.25 | 3.0 | 3.2/3.0 |
| 2/1 | 3.5 | 3.25 | 3.5/3.2 |
| 2/2 | 3.25 | 3.0 | 3.2/3.0 |
| 3/1 | 3.5 | 3.0 | 3.5/3.0 |
| 3/2 | 3.25 | 2.75 | 3.2/2.7 |
| 3/3 | 3.0 | 2.75 | 3.0/2.7 |
| 3/4 | 2.75 | 2.75 | 2.7/2.7 |
| 4/1 | 3.25 | 2.75 | 3.2/2.7 |
| 4/2–3 | 3.0 | 2.75 | 3.0/2.7 |
Tipo 3 clase 5: calzada total 4.0, 3.0 excepcional; no 2 carriles de 4. Tokio 4/4 análogo. Incremento 0.25 permitido en determinadas clases ordinarias (1/1–2,3/2,4/1) según tráfico; no incremento universal. Art.7 vía de servicio 4.0 total sin bici, no lane estándar. 

## 3. Candidatos ARN — familias vehiculares
N/S/W no son categorías jurídicas. Guion: no candidato obligatorio. A en todos los mapeos a familia.
| Familia | N | S | W | Contexto |
|---|---:|---:|---:|---|
| Residential / Local | 2.7 | 3.0 | 3.2 | JP01/02; N adaptación, no norma ordinaria tipo 4 |
| Collector | 3.0 | 3.2 | 3.5 | tipo 4/3 y 4/1; W derivación clase 1 ampliada |
| Arterial / Avenue | 3.0 | 3.2 | 3.5 | tipo 4, W condicionado |
| Industrial | — | 3.5 | 3.7 | tráfico pesado A, ampliación 3.75→3.7 solo clases aplicables |
| Rural local | 2.7 | 3.0 | 3.2 | tipo 3/4–2 |
| Rural collector/highway | 3.0 | 3.2 | 3.5 | tipo 3/3–1 |
| Motorway rural | 3.2 | 3.5 | 3.7 | tipo 1/4 vs 1/1–2, ampliación condicionada |
| Expressway urbana | 3.2 | 3.5 | — | tipo 2/2–1, no vía exclusiva de pequeños sin evidencia |
| Rampa | — | 3.5 | — | A, geometría de rampas pendiente |
| Auxiliar/giro | 2.7 | 3.0 | 3.2 | A; ascenso 3.0 JP01 arts.21–30 (localizador exacto pendiente) |
| Servicio independiente | — | 4.0 | — | envolvente calzada, unidireccional ARN si procede |

## 4. Laterales, medianas y arcenes
| Componente | N | S | W | Evidencia |
|---|---:|---:|---:|---|
| Acera útil ordinaria | 2.0 | 2.5 | 3.0 | JP01 art.11/JP02 art.11; S/W A |
| Acera alta demanda | 3.5 | 4.0 | 5.0 | JP01; S/W A |
| Acera histórica estrecha | 1.5 | — | — | A, no mínimo ordinario ni medición |
| Parking paralelo | 2.0 | 2.5 | 3.0 | A basado en stopping lane 2.5; no equivalencia legal |
| Stopping lane / bahía | 1.5 | 2.5 | — | JP01 art.9: N excepcional por baja proporción pesada |
| Mobiliario | 0.5 | 1.0 | 2.0 | JP01 suplemento otros/banco/banco cubierto |
| Arbolado | 1.5 | 2.0 | 3.0 | JP01 art.11-4 1.5 estándar; resto A |
| Fachada / césped | 0.5 | 1.0 | 1.5 | A |
| Arcén exterior rural tipo 3 | 0.5 | 0.7 | 1.2 | JP01 art.8, original 0.75/1.25 |
| Arcén exterior tipo 1/1–2 | 1.7 | 2.5 | — | original 1.75 excepción/2.5 ordinario |
| Arcén exterior tipo 1/3–4 | 1.2 | 1.7 | — | original 1.25 excepción/1.75 ordinario; una calzada direccional de un carril puede requerir 2.5 |
| Arcén exterior tipo 2 | — | 1.2 | — | original 1.25 |
| Arcén derecho tipo 1/1–2 (si no center strip) | — | 1.2 | — | original 1.25 |
| Arcén derecho tipo 1/3–4 y 2 (si no center strip) | — | 0.7 | — | original 0.75 |
| Arcén urbano no obligatorio si acera/ciclo protege | — | 0.5 | — | art.8.7; omisión condicionada |
| PW autopista grava | 1.5 | 1.5 | 1.5 | regla vinculante, no norma JP |
| PW rural | 1.5 | 2.0 | 2.5 | A |
| Barrera | 0.5 | 0.8 | 1.2 | A, ancho ocupado no ensayo de contención |

**Center strip** (中央帯) incluye dos bandas marginales. La mediana neta (分離帯) es la diferencia; no sumar bandas y arcenes derechos sobre la misma franja. JP01 art.6:
| Clase | Total original normal/reducido | Banda por lado original normal/reducida | ARN banda por lado + neta = agregado (normal) |
|---|---|---|---|
| 1/1–2 | 4.5 / 2.0 | 0.75 / 0.25 | 0.7+3.0+0.7=4.4 |
| 1/3–4 | 3.0 / 1.5 | 0.5 / 0.25 | 0.5+2.0+0.5=3.0 |
| 2/1 | 2.25 / 1.5 | 0.5 / 0.25 | 0.5+1.2+0.5=2.2 |
| 2/2 | 1.75 / 1.25 | 0.5 / 0.25 | 0.5+0.7+0.5=1.7 |
| 3/1–4 | 1.75 / 1.0 | 0.25 | 0.2+1.2+0.2=1.6 |
| 4/1–3 | 1.0 / — | 0.25 | 0.2+0.5+0.2=0.9 |
Valores agregados ARN inferiores por truncamiento no cumplen exactamente mínimo fuente. Si se desea conservar envolvente 4.5, usar mediana neta 3.1 como adaptación declarada (no cambiar P13); banda sigue truncada. Reducciones por estructuras/topografía, no N universal. Bandas exteriores incluidas en arcén, no ancho adicional.

## 5. Ciclovías y transporte
| Componente | N | S | W | Evidencia |
|---|---:|---:|---:|---|
| Carril bici marcado | 1.0 | 1.5 | 2.0 | JP01 art.9-2, N excepcional; W A |
| Pista segregada unidireccional | 1.5 | 2.0 | 2.5 | JP01 art.10, N excepcional; W A |
| Pista bidireccional total | 2.4 | 3.0 | 4.0 | A, no trasladar automáticamente mínimo 2.0 por sentido |
| Compartida bici-peatón total | 3.0 | 4.0 | 5.0 | JP01 art.10-2: 4.0 alta demanda; W A |
| Separador físico | 0.3 | 0.5 | 1.0 | A; separado de pista, no duplicar buffer |
| Bus lane | 3.0 | 3.2 | 3.5 | A, no norma específica verificada |
| BRT independiente | — | 3.5 | — | A, fuente específica pendiente |
| Taxi lane | 2.7 | 3.0 | 3.2 | A |
| Plataforma bus | 2.0 | 2.5 | 3.5 | A; altura 0.15 fuente JP05 |
| Tranvía lecho simple | — | 3.0 | 3.5 | JP04, W A |
| Tranvía lecho doble total | — | 6.0 | 7.0 | JP04, W A; 2×3.0 como adaptación de lane |
| Andén tranvía útil unilateral | — | 1.5 | 2.0 | JP05; W A |
| Andén tranvía útil bilateral | — | 2.0 | 3.0 | JP05; W A |
Carril bici a izquierda LHT, si banda de detención queda al lado interior de esta (derecha de la banda). No asignar stopping lane como parking funcional sin decidir usos. Tranvía compartido/segregado, buses y taxi: familias propias; prioridad, paradas, DLC y cohabitación de lanes pendientes WF-05. No simular vehículo pequeño con filtro arbitrario ni cruces de carril dinámicos.

## 6. Velocidades y aspecto
JP01 art.13: proyecto 1/1 120, 1/2 100, 1/3 80, 1/4 60; 2/1 80, 2/2 60; tipo 3 20–80 según clase; tipo 4 30–60, excepción 20; servicio 20/30/40. Límite legal JP06 separado. Propuestas editor local 30→0.6, arterial 50→1.0 o 60→1.2 según señal, autopista urbana 60/80→1.2/1.6, rural 80/100→1.6/2.0, no asignación automática a clase. No equiparar velocidad de diseño a límite ni afirmar comportamiento AI. Props LHT: señales, flechas, parada al lado izquierdo, marcas y orientación de texturas, giro a derecha; registrar referencia y flags antes de asegurar inversión. Mirroring geométrico X→−X no demuestra inversión funcional. Priorizar misma geometría compartida con AU cuando se pruebe identidad visual/funcional; no duplicar por LHT sin necesidad. Referencias de marcas y vías históricas medidas pendientes.

## 7. Ejemplos aritméticos ARN (no assets)
Orden transversal simétrico salvo indicación. W/HW/PW calculados sin redondear; lados PW iguales. A: rellenos se distribuyen en laterales, no carriles. Z = zonable; NZ = no zonable.
| Caso | Zona | C (m) | PW por lado | W | HW |
|---|---|---|---:|---:|---:|
| Local mínimo, 2×2.7 + 0.3×2 resguardo | Z | 6.0 | 5.0 | 16.0 | 8.0 |
| Local parking bilateral, 2×3.0 + 2×2.5 | Z | 11.0 | 2.5 | 16.0 | 8.0 |
| Arterial 4×3.2 + 1.0 mediana + 2×1.5 bici + 2×0.6 buffer | Z | 18.0 | 3.0 | 24.0 | 12.0 |
| Avenida LRT 4×3.2 + 6.0 lecho + 2×0.6 protección | Z | 20.0 | 6.0 | 32.0 | 16.0 |
| Rural 2×3.0 + 2×0.7 arcén | Z | 7.4 | 4.3 | 16.0 | 8.0 |
| Autopista rural 4×3.5 + 2×2.5 arcén exterior + 2×0.7 banda + 3.0 mediana | NZ | 23.4 | 1.5 | 26.4 | 13.2 |
| Autopista urbana 4×3.2 + 2×1.2 exterior + 2×0.5 banda + 1.2 neta | NZ | 17.4 | 1.5 | 20.4 | 10.2 |
| Calzada compartida estrecha 4.0 total, sin afirmar dos carriles | Z | 4.0 | 2.0 | 8.0 | 4.0 |
PW local mínimo 5.0 = acera 2.0+arbolado 1.5+césped 1.5; arterial PW 3.0 = acera 2.0+franja 1.0 (ejemplo no alta demanda). LRT PW 6.0 = acera 3.5+arbolado 1.5+mobiliario 1.0. Rural PW 4.3 = acera 2.0+césped 2.3, periurbana; si rural no acceso puede proponer NZ libre sujeto clasificación. Calzada 4.0 no equivale a dos lanes válidos; reservar candidato visual/compartido WF-05. Ningún gravel nuevo: 10/12 único confirmado usuario. TWLTL exclusivamente visual.

## 8. Pendientes
JP: consulta directa e-Gov íntegra, guía ciclo PDF, reglamentos de marcas/señales, calles históricas con anchos medidos, rutas metropolitanas y rampas (Shuto/NEXCO), bus/BRT de referencia (p. ej. Tokyo BRT), casos LRT Toyama/Utsunomiya con planos, taxi, barreras, nieve y túneles. No tratar foto como as-built dimensional. WF-34 abierto; resolver comportamiento nativo en WF-05 y metadatos en WF-19. No cerrar WF-02 ni ratificar N/S/W. Sin nueva duda HITL indispensable.

## 9. Refinamiento focalizado JP v0.2 — 2026-12-03 (WF-34, parcial)
Esta sección prevalece sobre §1–8 cuando haya discrepancia. No altera CONTEXTO, no ratifica N/S/W, no mide carreteras ejecutadas ni acredita comportamiento CS1. O = norma o documento oficial, distinguido por tipo; R = reproducción de norma; A = adaptación. P13 conserva original y trunca cada componente de diseño, no suma ni coordenadas. PW mínimo y grava autopista 1.5 por lado solo Ground/Slope según CONTEXTO v1.13; los ejemplos anteriores se interpretan Ground, no Elevated/Bridge/Tunnel. Parking en C; stopping lane no es parking automáticamente.

### 9.1 Fuentes y grado de acceso
- JP07 O/R: [e-Gov Decreto 320/1970, fecha consultada 03/12/2026](https://laws.e-gov.go.jp/law/345CO0000000320?occasion_date=20261203), resultados oficiales indexados, pero apertura sin líneas y [API XML](https://laws.e-gov.go.jp/api/1/lawdata/345CO0000000320) fallida. [Reproducción japonesa](https://elaws.jp/view/345CO0000000320), arts.1–8, 10–11-4, 27–30 cotejados en texto; contraste [e-Gov 25/05/2026](https://laws.e-gov.go.jp/law/345CO0000000320?occasion_date=20260525) art.27, [e-Gov 18/06/2021](https://laws.e-gov.go.jp/law/345CO0000000320?occasion_date=20210618) art.5 excepciones, [e-Gov 19/05/2021](https://laws.e-gov.go.jp/law/345CO0000000320?occasion_date=20210519) art.28. No equivalen a cotejo íntegro vigente. Se conserva corroboración Tokio JP02 del informe inicial, no reabierta esta sesión.
- JP08 O guía: [MLIT/NPA 25/06/2024](https://www.mlit.go.jp/road/road/bicycle/pdf/guideline.pdf#page=52), texto PDF recuperado, capítulo II §§1–2, figura II-5, II-14 y II-15; [versión NPA](https://www.npa.go.jp/bureau/traffic/bicycle/pdf/20240625guideline.pdf#page=70) texto de capítulo II. Capturas PDF p.52 MLIT y p.70 NPA fallidas, no cotejo visual. [Resumen MLIT p.5 impresa](https://www.mlit.go.jp/road/road/bicycle/pdf/point.pdf#page=6), texto accesible/captura fallida. [Página de publicación](https://www.mlit.go.jp/road/road/bicycle/) sigue mostrando edición junio 2024; [comité 24/11/2026](https://www.mlit.go.jp/road/ir/ir-council/bicycle-safe/bicycle-safe_20261124s.html) materiales de revisión, no se identificó reemplazo aprobado. No atribuir a futura guía requisitos de borrador.
- JP09 O contextual: [comparativo ETC-A1420200P, octubre 2020, operadores NEXCO/Shuto/Hanshin/Honshu-Shikoku](https://shop.ri-nexco.co.jp/contents/pdf/2010/714.pdf#page=28), p.28 impresa, sección (b) geometría de ramales del lado autopista de peaje, tabla e), columnas antigua/nueva coincidentes. Texto recuperado, captura fallida. Es una referencia auxiliar de contexto ETC, NO el manual geométrico integral ni una sección construida. [NEXCO diseño colección IV geometría](https://shop.ri-nexco.co.jp/item/780/) julio 2023 (intercambios julio 2022) ficha/índice, no contenido. [Shuto índice técnico](https://www.shutoko.jp/ss/tech-shutoko/kijyun/) y [NEXCO revisiones](https://www.e-nexco.co.jp/en/bids/tech_info/) identifican documentación disponible; no prueban geometría específica ni vigencia de todas las ediciones.
- JP10 O: [NPA límite en vías locales](https://www.npa.go.jp/bureau/traffic/seikatsudouro/seikatsudoro.html), anuncio oficial de entrada en vigor 01/09/2026; [comunicado normativo 26/07/2024](https://www.npa.go.jp/laws/notification/koutuu/kisei/kisei20240726_2.pdf#page=1), referencia Decreto 248/2024 (extracto indexado). Se mantiene JP06, sin asignar velocidad por clase de proyecto.

### 9.2 Clasificación y excepciones que afectan el núcleo
Arts.3.4–6/4: 小型道路 no significa vía pequeña ni carril estrecho, sino vía/parte de vía con restricción a vehículos pequeños en circunstancias especiales. Para tipo 3 clases 1–4 y tipo 4 clases 1–3 se exige estructura sin acceso vehicular directo al predio (p. ej. elevada); en vía íntegra alternativa para vehículos excluidos; carril reservado segregado. No inferir restricción jurídica de ancho, ni prohibición automática implementable en CS1. Los 2.75 de tipo 4 pequeño no justifican 2.7 urbano ordinario. Tabla §2 corroborada en reproducción japonesa art.5.4, incluyendo 4/1 ordinario 3.25 vs pequeño 2.75 y 4/2–3 ordinario 3.0 vs pequeño 2.75; no seguir traducción inglesa incompatible. Tipo 3/4 ordinario sí 2.75. Clase municipal 4/4 en tabla art.3 nacional; dimensión 4/3 de Tokio es referencia local, no atribuirla al art.5.5 nacional (solo 3/5). Art.5.5: 3/5 calzada total 4.0, 3.0 condicionada por tráfico muy bajo y circunstancias especiales o estrechamiento art.31-2. Art.30: apartaderos cuando proceda; no dos lanes 4.0 ni prometer circulación alternada. Art.7.2: vía de servicio 4.0 total excluida banda ciclista. No confundir con rampa.

| Contexto | Original m | ARN m | Disposición |
|---|---:|---:|---|
| Urbana ordinaria 4/2–3 | 3.0 | 3.0 | Base por clase; S candidato |
| Urbana ordinaria 4/1 | 3.25 | 3.2 | Clase distinta, no W universal |
| 4/1 ampliada según tráfico | 3.50 | 3.5 | Aumento condicionado 0.25 |
| Urbana pequeña 4/1–3 | 2.75 | 2.7 | Subtipo restringido, no ordinario |
| 4/2–3 ordinaria junto a giro/variación de velocidad (art.27.3) | 2.75 | 2.7 | Reducción localizada, no sección normal |
| 4/1 ordinaria junto a auxiliar | 3.0 | 3.0 | Reducción localizada |
| 4 pequeña junto a auxiliar | 2.5 | 2.5 | Reducción localizada específica |
| Giro/aceleración/deceleración art.27.4, ordinaria / pequeña | 3.0 / 2.5 | 3.0 / 2.5 | Estándares de intersección; no rampa principal |
| 1/2–3 pequeña, 2/1 ordinaria o pequeña, reducción especial art.5.4 | −0.25 | truncar resultado | 1/2 pequeña 3.25→3.2; 1/3 pequeña 3.0; 2/1 ordinaria 3.25→3.2 y pequeña 3.0 |

No cambiar N/S/W §3 sin WF-12: local N2.7 permanece A sin base ordinaria uniforme; no promover a nueva vía tipo 4 ordinaria. Collector/Arterial 3.0/3.2/3.5 siguen candidatos de clases/condiciones distintas. Auxiliares: sustituir referencia vaga por art.27.3–4 para giro y cambio de velocidad; ascenso separado, no revalidado aquí. No trasladar ancho vehículo de diseño a lane. 30 km/h desde 01/09/2026 para vías generales en condiciones legales (sin línea/carriles/separación, etc.); señal específica prevalece; 30→0.6 editor es equivalencia nominal, no efecto probado ni velocidad de diseño.

### 9.3 Mediana y laterales
Art.6.4,6,7 JP07: center strip incluye bandas; mediana neta excluye bandas. Los valores normales §4 se mantienen, incluyendo 1/1–2 original 4.5=0.75+3.0+0.75 y ARN 4.4; 2/1 original 2.25=0.5+1.25+0.5 y ARN 2.2. Reducción por túnel ≥100 m, puente/elevado ≥50 m o circunstancias especiales, no consecuencia de cualquier Elevated en CS1. Ejemplos reducidos originales 1/1–2 2.0=0.25+1.5+0.25 → 1.9; 2/1 1.5=0.25+1.0+0.25 →1.4; 3/1–4 1.0=0.25+0.5+0.25 →0.9. La fuente no autoriza doble conteo de banda/arcén ni garantiza contención. Art.11-3 exige considerar retirada nieve, sin cuantía universal; art.11-4 arbolado estándar 1.5, no convertir menciones discordantes de ejemplos de redistribución en regla. Art.10-2/11: franja útil más suplementos cuando corresponda, no interpretar PW total como paso libre. P2 barreras/nieves/gálibos especiales diferidos a subtipo.

### 9.4 Ciclo — guía oficial consultada por texto
Selección orientativa JP08 (resumen p.5): pista si límite >50 km/h; carril exclusivo si >40 km/h o >4.000 vehículos/día cuando no aplica pista; mezcla para contexto más lento y bajo volumen, considerar velocidad real y continuidad. No es regla de clasificación automática ARN. Cap.II §2, p.II-13–14: pista ≥2.0, 1.5 excepción preferentemente localizada, ancho útil sin obstáculos/cordón que reduzca paso. No considerar 2.0 total universal por sentido ni 1.5 estándar; 2.4/3.0/4.0 bidir siguen A. Carril exclusivo ≥1.5 (art.9-2 admite 1.0 por excepción); marcas de ancho total/parcial, figura II-14 p.II-23. LHT borde izquierdo; si stopping lane, interior del mismo según contexto. Compartida peatón-bici art.10-2: ≥3.0/4.0 según demanda peatonal, envolvente única; no dos anchos añadidos. Contraflujo ciclista en calle unidireccional (fig.II-15): caso de excepción señalizada, no equiparar a carril exclusivo regulado en contrasentido ni prometer routing.

Figura II-5: marca tipo chevrón azul para calzada mixta: original ancho 0.75, largo ≥1.50, proporción 1:1.6, repetición normal 10 m; borde derecho a 1.0 m de referencia lateral según acera/línea exterior, excluyendo zonas no transitables. No lane extra, ni ancho de espacio ciclista; metadatos de prop/marca, ancho gráfico original conservado (0.7 si se usa como ancho nominal de componente, no modificar textura/escala arbitrariamente). WF-03 visual, WF-05 interacción y LHT, WF-19 distinción marca/espacio útil/función. No reinterpretar como permiso de desvío posterior de parada, ya excluido por usuario. Guía de redistribución ilustra propuestas, no medidas as-built. Se detectaron discrepancias en texto extraído NPA de algunas tablas/diagramas (p. ej. 4/1 3.5 vs 3.25); por ello no adoptar secciones completas sin cotejo visual y prevalece el decreto para clasificación.

### 9.5 Rampas — primer contraste de fuente de operadores
Art.28.4 JP07 excluye de aplicación a ramales de enlace los arts.5–8 y otros (12,13,15,16,18–20,22,25): no transferir automáticamente sección troncal al enlace. JP09 p.28 aporta rangos contextualizados del lado autopista del peaje, no clasificación geométrica integral A/B/C/D ni prueba de Shuto/NEXCO vigente en todos los enlaces.

| Componente fuente | 1 carril original | 2 carriles original |
|---|---:|---:|
| Lane | 3.25–3.50 | 2×(3.25–3.50) |
| Arcén izquierdo (incluye banda) | 1.00–2.50 | 0.50–0.75 |
| Arcén derecho (incluye banda) | 0.50–1.00 | 0.50–0.75 |
| Agregado fuente | 4.75–7.00 | 7.50–8.50 |

Banda 0.25–0.50 incluida; no sumarla otra vez. Extremos de rango no son catálogo ni asignación por velocidad. Candidatos A rectos Ground/Slope NZ, PW simétrico 1.5 grava por lado; C suma izquierda + lanes + derecha, W=C+3, HW=W/2. Ejemplos computados, no nuevos N/S/W:

| Caso | Izq | Lanes | Der | C | PW/lado | W | HW |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 lane compacto | 1.0 | 3.5 | 0.5 | 5.0 | 1.5 | 8.0 | 4.0 |
| 1 lane amplio por arcén (no W de lane) | 2.5 | 3.5 | 1.0 | 7.0 | 1.5 | 10.0 | 5.0 |
| 2 lanes compacto | 0.5 | 2×3.2 | 0.5 | 7.4 | 1.5 | 10.4 | 5.2 |
| 2 lanes amplio | 0.7 | 2×3.5 | 0.7 | 8.4 | 1.5 | 11.4 | 5.7 |

El extremo fuente 4.75→4.7 daría W7.7, inferior a mínimo general W8: no adoptar; alternativa 8.0 arriba sin alterar norma. Agregado 7.5→7.4 en doble y 8.5→8.4 por P13, no cumplimiento exacto. Sugerencia de trabajo 3.2 y 3.5 por lane en ambas cantidades, sin asignar N/S/W y con evidencia ETC limitada. Izq/der son sentido de marcha LHT; C asimétrico interior con PW simétrico. No forzar sección Ground a otras elevaciones, ni inferir radio/sobreancho/nariz/gálibo a partir de sección recta. Comparación AU: no deduplicar 3.5 por lane sin contrastar arcenes, G/F/V; no importar 4.0 de WA a JP.

### 9.6 Disposición y adjuntos prioritarios
| Brecha P1 síntesis §8 | Estado | Acción residual |
|---|---|---|
| e-Gov y clases | corroborada parcialmente | cotejo de versión íntegra oficial pendiente; mantener candidatos y restricción a pequeños |
| Center strip | suficiente para descomposición candidata | no afirmar cumplimiento ni barreras |
| Calzadas 4/3 y límite 2026 | suficiente para distinción geométrica y legal contextual | funcionalidad en WF-05; sin caso as-built |
| Guía ciclo 2024 | texto oficial suficiente para distinción de familias y cotas básicas; verificación visual pendiente | no promover láminas de redistribución ni bidir a norma |
| Rampas | evidencia primaria contextual ETC; manual integral y ámbito Shuto sin resolver | mantener WF-34 abierto; no generalizar ni seleccionar familia definitiva |

Adjuntos P1, en orden: (1) 道路構造令, exportación e-Gov PDF/XML vigente al 03/12/2026, y si disponible 道路構造令の解説と運用 (Japan Road Association, marzo 2021 o edición vigente; capítulos de clases, anchos y enlace); (2) 安全で快適な自転車利用環境創出ガイドライン junio 2024 PDF completo [MLIT](https://www.mlit.go.jp/road/road/bicycle/pdf/guideline.pdf) o [NPA](https://www.npa.go.jp/bureau/traffic/bicycle/pdf/20240625guideline.pdf), una copia basta, capítulo II y selección; (3) [NEXCO 設計要領 第四集 幾何構造](https://shop.ri-nexco.co.jp/item/780/) edición disponible más reciente, especialmente インターチェンジ幾何構造編, §§ de sección transversal, rampas, narices y nieve; (4) Shuto: manual geométrico aplicable a ramales/本線 o secciones típicas acotadas de enlaces urbanos (fuente de operador, edición/fecha), no se verificó título/edición exactos; [índice Shuto](https://www.shutoko.jp/ss/tech-shutoko/kijyun/). Opcional comparativo ETC completo p.28 para cotejo visual. P2 solo si se incorpora subtipo: planos acotados de calles históricas, Utsunomiya/Toyama LRT, Tokyo BRT, norma de marcas/señales, nieve y manuales de barreras. No exigir todos para núcleo. X: WF-05/03/19; Doubledecker solo WF-38. No preguntar nuevamente decisiones acordadas. Se mantiene WF-34 abierto parcial por acceso/alcance rampas y verificación visual, WF-02 abierto; IT puede avanzar independientemente si JP espera adjuntos. No cierre implícito ni ratificación.

## 10. Refinamiento JP v0.3 — 2026-12-03 (WF-34)
Prevalece sobre §§1–9 en acceso, aplicación ciclo y disposición. Usuario aporta Japon.zip e informa que no pudo acceder al resto; no interpretar esto como exclusión expresa. Sin cambios vinculantes, N/S/W ni comportamiento nativo ratificados.

### 10.1 Cotejo directo y fuentes
- JP11 O, `345CO0000000320_20201125_502CO0000000329_h1.pdf`, 14 pp, decreto 320/1970, revisión vigente desde 2020-11-25. [e-Gov al 03/12/2026](https://laws.e-gov.go.jp/law/345CO0000000320?occasion_date=20261203) muestra mismo Law RevisionID `345CO0000000320_20201125_502CO0000000329`; cotejo de versión suficiente para investigación, no auditoría legal. PDF íntegro extraído; tablas arts.5–6 pp.3–4 cotejadas visualmente, arts.1–4 pp.1–2, 8–11 pp.4–6 y 27–28 p.10 por texto. Advertencia menor Poppler en PDF, extracción y render de páginas revisadas correctos. JP07 queda corroborado por original. No redistribuir.
- JP12 O guía, `guideline.pdf`, 141 pp, MLIT/NPA junio 2024, [publicación](https://www.mlit.go.jp/road/road/bicycle/). Extracción íntegra; cotejo visual local de pp.45,49,50,62,64,67,69 (figs. II-5/8/9/14/16/18/19). Texto pp.52,61,63,65–66,68,70 complementa. La captura web del PDF falló, pero el adjunto permite ver las figuras. JP08 deja de ser solo texto. No auditoría de los 141 folios ni supuesta revisión 2026.
- JP13 O diseño, `shiro216.pdf`, 2 pp, 資料２ ＬＲＴデザインの検討状況について, Haga-Utsunomiya. Informe de diseño FY2016–17, p.2 conceptual; amarillo símbolo (rayo/arroz), secundarios acromáticos, marquesina vidrio/espacio informativo, material local piedra Oya, iluminación LED y poste cónico de acero. No proporciona sección transversal acotada ni ancho de andén/carril, no as-built; insumo visual WF-03/08 exclusivamente.
- JP14 O manual regional público: [MLIT Hokuriku, capítulo 2 intersecciones, §2-4-1(3), p.2-7, figura 2.7](https://www.hrr.mlit.go.jp/gijyutu/kaitei/sekkei_r/02Split/02.PDF#page=7). Captura verificada: sección de conexión lateral B para tipos 3/4 (incl. tramo de rampa) con acera exterior sin cota y arcén 1.50 + carril 3.25 + arcén 0.75 = 5.50 m de calzada y arcenes. Contexto regional, no sección NEXCO/Shuto, no afirmar calle o rampa de autopista idéntica.
- JP15 O estudio de proyecto [MLIT, LRT導入空間イメージ, referencia 2, PDF p.15](https://www.mlit.go.jp/common/001250625.pdf#page=15); captura verificada. Utsunomiya oeste: W30 m, vía doble central, 2 o 4 carriles según alternativa; ensanche en intersecciones con parada. No anchos internos ni as-built; texto p.16 alternativas W22.5 doble y W20/19.5 simple, sin cotejo visual de p.16. No mezclar con proyecto ejecutado al este. 
- JP16 O regional contextual [Fukushima, §4-2 tabla 4-2-1](https://www.pref.fukushima.lg.jp/uploaded/attachment/244436.pdf#page=61); texto indexado pero captura falló; columnas extraídas presentan inconsistencias (p. ej. B/C), no se incorporan dimensiones hasta cotejo visual. Se utiliza JP14 y JP09 sin intercambiar nomenclatura A/B/C/D.

### 10.2 Decreto: confirmaciones y límites
Art.1 distingue normas nacionales de referencia para ordenanzas locales. Art.3.4–6 pp.1–2: pequeño reservado a vehículos pequeños bajo condiciones de acceso, alternativas y estructura; no sinónimo de local Narrow. Art.4 vehículo de diseño pequeño 6×2×2.8 m vs ordinario 12×2.5×3.8 m, semirremolque 16.5×2.5×3.8 (4.1 en vías logísticas importantes); no dimensiones de lane. Art.5.4 tabla p.3–4 confirma tabla §9.2, incluida 4/1 ordinario 3.25, pequeño 2.75 y 4/2–3 ordinario 3.00; excepción +0.25 limitada por clase/condición. Art.5.5 calzada 3/5 de 4 m total (3 bajo condiciones), no 2 lanes. Art.6 tabla p.4 confirma agregado y bandas (p. ej. tipo 4 agregado 1.0, bandas 0.25 cada una, neta 0.50). Arts.8–11 corroboran distinción arcén, stopping, bici y acera. Art.27.4 auxiliares 3.0/2.5, art.28.4 exime 5–8, 12,13,15,16,18–20,22,25 en ramales; no trasladar tronco. No cambios en anchos vehiculares §9. La categoría de pequeño y la local 30 siguen separadas; NPA JP10 no reabierta. 

### 10.3 Ciclismo: precisiones de guía y secciones acotadas
Fig.II-8 (PDF49) pista unidireccional como regla básica, bilateral si se implanta un sentido según referencia de guía. Fig.II-9 (PDF50) bidir 2.0 agregado, excepcional/transitoria si concurren cuatro condiciones: continuidad en longitud suficiente, no cruces con otra pista bidir antes/dentro/después, accesos limitados y seguridad/continuidad, posibilidad de regular unidireccional al completar red. Procurar convertir existentes cuando posible; no prohibición absoluta ni 2 m por sentido. Pista 2.0 útil excluye bordillos/obstáculos (p.52), 1.5 excepcional; exclusivo 1.5, 1.0 reducción localizada (p.61), fig.II-14 (PDF62) azul total/parcial. Chevrón fig.II-5 (PDF45): gráfico 0.75×≥1.50, ángulo 1:1.6, separación 10 m ordinaria (más densa en conflictos, suburbana hasta aprox.100 si visibilidad); extremo derecho respecto a bordillo ≥1.0 con acera, a línea exterior 1.0 sin acera, descontar cuneta si procede. No lane ni ancho físico adicional; preservar cota fuente de marca gráfica. No confundir con senda peatonal+bici 3/4 agregado del decreto.

Secciones C–C' normales tras redistribución, sin stopping, de figs.II-16/18/19, PDF64/67/69, originales (guía, NO as-built), de izquierda a derecha:
| Fuente | Acera/verde/bici por lado | Vehicular | Centro agregado | W real guía |
|---|---|---|---|---:|
| II-16 | 2.0/1.5/1.5 | 2×3.0 | ninguno | 16.0 |
| II-18 | 2.0/1.5/1.5 | 4×3.0 | ninguno | 22.0 |
| II-19 | 3.0/1.5/1.5 | 4×3.0 | 1.0 | 25.0 |
La guía también ilustra stopping unilateral de 1.5 (16/22) o 2.5 (25), combinado con carril bici 1.5 en franja 3.0/4.0 y ajustes asimétricos de acera/verde. No son parking automático (art.9), ni lane adicional duplicado. En ARN parking paralelo dentro de C, PW simétrico; adaptar sección B–B' por separado sin copiar anchuras laterales desiguales. No agregar simultáneamente valores de las secciones A/B/C. La reducción 3.25→3.0 en 22/25 se justifica mediante reclasificación tipo4/2 en tablas II-4/5, no regla universal de reducción; 1.0 de centro agregado de II-19, no neta.

### 10.4 Candidatos ARN derivados (A, Ground/Slope, Z bilateral, no N/S/W)
| Ref | C (bici en C) | PW lado | W | HW | composición PW por lado |
|---|---:|---:|---:|---:|---|
| JP-C16 | 9.0 | 3.5 | 16.0 | 8.0 | acera2.0 + verde1.5 |
| JP-C24 | 15.0 | 4.5 | 24.0 | 12.0 | acera3.0 + verde1.5 |
| JP-C32 | 16.0 | 8.0 | 32.0 | 16.0 | acera3.0 + verde1.5 + franja3.5 |
C16: 2×3 +2×1.5; C24: 4×3 +2×1.5; C32: 4×3+2×1.5 + 0.2×2 bandas + 0.6 neta. C32 parte de agregado 1.0: original 0.25+0.50+0.25; P13 da 0.2+0.5+0.2=0.9. Se propone ampliar neta a 0.6 (decisión A, no truncamiento ni norma) para conservar agregado 1.0 y PW componentes en décimas. C32 es menor módulo que conserva todas las envolventes de referencia, W24 alternativo exigiría recortar laterales y justificarlo; W32 ancho lateral importante, no aprobarlo automáticamente. C24 +2 al original (acera +1 por lado); C32 +7 (franja 3.5 por lado). No inventar que 22/25 zonan como vanilla. No necesidad de aumentar carriles para rellenar. WF-06/12 decidirán configuración y aplicabilidad. 

### 10.5 Rampas y transporte
JP14 corrobora de modo independiente la familia de conexión 1 carril 3.25, asimetría 1.50/0.75; original C5.50, ARN C5.4=1.5+3.2+0.7. Si se evalúa variante NZ sin acera de referencia, A W8.4/HW4.2/PW1.5 por lado Ground/Slope; no es copia de figura (acera sin cota omitida), ni autopista acreditada; conservar fuente y aplicación separadas. Las rampas JP09 de peaje §9.5 mantienen candidatos W8/10/10.4/11.4, no genéricos NEXCO. JP14 no reemplaza manuales operadores, pero aporta referencia no limitada a peaje; no adoptar sección de Fukushima sin imagen. No inferir radios, narices, barreras ni gálibo. JP13 aporta lenguaje visual LRT (amarillo/acromático, vidrio, piedra, poste); JP15 corrobora concepto de W30 con 2/4 carriles y vía doble, paradas pueden exigir ensanche; no medir por dibujo. W32 §7 permanece adaptación para 4 carriles + vía doble, no réplica de W30. P2 planos LRT/BRT detallados diferidos a subtipo, no duplicar colores/branding sin decisión.

### 10.6 Disposición de brechas y decisión pendiente
| P1 | Estado | Residual |
|---|---|---|
| decreto, clases, center strip, calzada 4/3 | resuelto documentalmente para perfil | no auditoría legal, ni nativo |
| guía ciclo 2024 y secciones | resuelto para selección candidata | no validación de comportamiento, bidir no general |
| rampas genéricas | evidencia suficiente para candidatos acotados y contexto: JP09/14 | manual NEXCO/Shuto y comentario JRA inaccesibles según usuario; réplica exacta no acreditada |
No insistir en adjuntos inaccesibles. Para cierre focalizado pleno, pendiente disposición explícita de si se limita el núcleo JP a rampas genéricas inspiradas en evidencia disponible, dejando réplica de NEXCO/Shuto para un subtipo futuro (recomendación, NO decisión ratificada). Si se requiere réplica, permanece P1 sin solución. No interpretar imposibilidad de acceso como autorización de excluir. WF-34 abierto avanzado por alcance residual; continuar IT WF-29 de forma independiente, sin esperar documentos. P2 nieve, as-built, planos LRT/BRT/barreras específicos según subtipo; X WF-03/05/08/19. WF-02 abierto y dependiente de disposición, N/S/W no ratificados. PW por nivel, Doubledecker WF-38 intactos. No CRP/app/Excel, no fuentes originales en continuidad.

## 11. Disposición expresa de alcance — v1.23 (2026-12-03)
El usuario acepta expresamente diferir las réplicas exactas NEXCO/Shuto, manteniendo rampas JP genéricas. JP09 (ETC) y JP14 (MLIT Hokuriku) fundamentan candidatos contextuales; no acreditan una geometría universal de operador. Reincorporar réplicas específicas solo con manual/cotas pertinentes; no exigir nuevos adjuntos ahora. Se conserva evidencia, no se excluye definitivamente la especialidad. N/S/W y funcionamiento CS1 no ratificados.
WF-34 cerrado como investigación focalizada. No se modifican cifras ni fuentes anteriores. Las limitaciones históricas de evidencia se conservan.
