# ARN/AIN — Perfil dimensional DE v0.2
Investigación inicial 2026-12-02; refinamiento 2026-12-03 en §12, que prevalece. Propuestas ARN no ratificadas. Estándar vinculante: CONTEXTO.md v1.20.

## 1. Método y alcance
RASt 06 (2006, reimpresión corregida 2012) + complemento 2024 para urbanas; RAL 2012 para LS I–IV; RAA 2008 para autopistas. Ediciones verificadas en catálogo FGSV [DE01–04]; libros comerciales completos no consultados. Los valores reproducidos por organismos públicos son evidencia indirecta de sus secciones, no una transcripción integral de las normas. ReStra Hamburgo, edición 2017 en versión 23.03.2026, es un requisito administrativo local junto con los textos FGSV incorporados [DE05–06]; no aplicar a toda Alemania. Berlín AV 2023 [DE07] es local. Separar norma legal (StVO, BOStrab), criterio técnico, proyecto concreto, práctica existente y propuesta ARN. No confundir límite de velocidad con velocidad de proyecto ni con seguridad real.

Unidades fuente: m. Todos los anchos nominales ARN se truncan a 0.1 m, nunca se redondean; p.ej. 3.75→3.7, 3.25→3.2, 0.75→0.7. Los valores fuente quedan intactos. No truncar X, W/HW/PW derivados. Las reducciones de mínimos no certifican conformidad. N/S/W son categorías ARN, no alemanas; — significa no generar automáticamente, P significa propuesta sin evidencia dimensional específica suficiente. N/S/W a nivel de componente no obliga a crear tres assets si no cambia el carril principal. RQ significa Regelquerschnitt, sección tipo; EKL clase de diseño. Randstreifen = banda de borde pavimentada; Seitenstreifen = arcén lateral; Bankett = berma exterior; Mittelstreifen = mediana neta. Los dos primeros se cuentan en C (no PW); no sumar una banda si ya está incluida en el ancho de otro componente. PW autopista 1.5 m de grava fijo por lado. Parking en C, TWLTL solo visual, módulos zonables 8n, no zonables libres; excepción gravel vigente sin extrapolación. Los componentes no son necesariamente lanes.

## 2. Carriles (m, propuestas ARN)
| Familia / contexto | Narrow | Standard | Wide | Fuente original / justificación |
|---|---:|---:|---:|---|
| Residential, 30 km/h | 2.7 | 3.0 | 3.2 | P; práctica Hamburgo 3.25→3.2 y 6.0 m calzada sin línea [DE12]; 2.7 no mínimo RASt verificado |
| Local Street, 30–50 | 2.7 | 3.0 | 3.2 | P, igual contexto; estrecha solo baja demanda |
| Collector, 30–50 | 3.0 | 3.2 | 3.5 | DE12; Wide P para pesados |
| Arterial urbana, 50 | 3.0 | 3.2 | 3.5 | DE12; 3.0 calzada bidireccional sin marca como adaptación; Wide P |
| Avenue / Boulevard, 30–50 | 3.0 | 3.2 | 3.5 | P análogo a arterial |
| Industrial, 30–50 | — | 3.5 | 3.7 | P vehículos pesados, no mínimo RASt confirmado |
| Arterial suburbana, 50–80 | 3.2 | 3.5 | — | P entre urbano y RQ11, no trasladar RAA automáticamente |
| Rural Local, 50–70 | 2.7 | 3.0 | 3.2 | DE11: existente 3.0; N/W P |
| Rural Collector, 60–100 | 3.0 | 3.2 | 3.5 | DE11, DE09; Standard P, depende EKL |
| Rural Highway, RQ11 / EKL3 | — | 3.5 | — | DE09, 3.50 exacto; RQ11 fijo |
| Rural Highway 2+1 principal | — | 3.5 | — | DE10, 3.50 |
| Rural Highway 2+1 adelantamiento | — | 3.2 | — | DE10, 3.25→3.2 |
| Fernautobahn RQ31, 2+2 | — | 3.7 | — | DE08: 3.75→3.7 |
| Fernautobahn RQ36, 3+3 exterior | — | 3.7 | — | DE13: 3.75→3.7 |
| Fernautobahn RQ36, 3+3 medio/interior | — | 3.5 | — | DE13: 3.50 |
| Stadtautobahn RQ31.5, 3+3 exterior | — | 3.5 | — | DE13: 3.50 |
| Stadtautobahn RQ31.5, 3+3 medio/interior | — | 3.2 | — | DE13: 3.25→3.2 |
| Ramp, un carril Q1 | — | 4.5 | — | DE21, RAA figura 53; ver §12 |
| Ramp, dos carriles Q2/Q3 | — | 3.5 | — | DE21; EKA3 3.25 condicional; Q4 es bidireccional |
| Auxiliary / giro urbano | 3.0 | 3.2 | 3.5 | DE09: giro izquierda 3.25, incorporación 3.50; urbano P |
| Service Road | 3.0 | 3.2 | 3.5 | P; distinguir vía de servicio de un camino agrícola |
| TWLTL visual | — | — | — | Sin evidencia para variante típica DE; si se solicita, visual sin lane funcional |

No confundir 2+1 con TWLTL: tiene carril adicional de adelantamiento funcional y franja divisoria, no giro bidireccional. El sentido alternante requiere transición y conectividad nativa verificadas; diseñar ambas secciones espejo, no prometer adelantamiento alterno automático.

## 3. Laterales y estacionamiento
| Componente | N | S | W | Fuente / condición |
|---|---:|---:|---:|---|
| Acera útil residencial | 1.8 | 2.2 | 2.5 | DE06 §6.1.6.1 1.80, DE07 2.20; W P |
| Acera útil comercial | 2.2 | 3.0 | 4.0 | DE07; S/W P |
| Acera útil alta demanda | 3.0 | 4.0 | 6.0 | P; no equiparar acera total con útil |
| Envolvente lateral Hamburgo a 50 | — | 2.6 | — | DE06 2.65=0.20+1.80+0.65 →0.2+1.8+0.6 |
| Envolvente lateral Berlín sin arbolado | — | 3.2 | 4.0 | DE07 mínimo general 3.20; W P según contexto |
| Envolvente lateral arterial con árboles | 4.0 | 4.5 | 5.0 | DE07 4–5 |
| Envolvente lateral comercial | 6.0 | 7.0 | 8.0 | DE07 6–8 |
| Parking paralelo | 2.0 | 2.1 | 2.3 | DE06 EAR §3.4.1 p.77: mínimo, regla, arterial cargada; DE07 2.30 condicionado a vehículo |
| Parking carga | 2.3 | 2.5 | 3.0 | DE07 2.30 según vehículo; S/W P |
| Franja fachada | 0.2 | 0.5 | 0.9 | DE06 0.20, DE07 anexo 6 ≥0.50; W P |
| Franja mobiliario | 0.6 | 1.0 | 1.5 | DE06 0.65 seguridad admite instalaciones puntuales, no fila continua; S/W P |
| Franja arbolado | 1.5 | 2.0 | 2.5 | DE07 anexo 6: alcorque ≥4 m², ancho mín. 1.50, franja verde ≥2.00; W P |
| Césped | 0.5 | 1.0 | 2.0 | P; no equivale alcorque |
| Resguardo acera-calzada | 0.3 | 0.6 | 0.8 | DE06: 0.30 ≤30 sin instalaciones, 0.65 a 50; W P |
| Bordillo integrado | 0.0 | 0.0 | 0.0 | Regla ARN; registrar altura aparte |

Envolventes son sumas/objetivos, no bandas adicionales. La franja de mobiliario puede ocupar el resguardo si se cumplen sus condiciones; no contabilizar dos veces. Las excepciones locales de estrechamiento de acera a 1.50 durante máximo 15 m (DE06) no justifican una sección general de 1.5. El ancho mínimo PW del juego no equivale a paso libre accesible.

## 4. Arcenes, bermas y medianas
| Componente | N | S | W | Fuente / condición |
|---|---:|---:|---:|---|
| Banda pavimentada borde RQ11 | — | 0.5 | — | DE09 0.50 |
| Banda borde RQ15.5, lado 1 carril | — | 0.7 | — | DE10 0.75 |
| Banda borde RQ15.5, lado 2 carriles | — | 0.5 | — | DE10 0.50 |
| Banda borde rural genérica | 0.5 | 0.7 | 1.0 | P; DE09/10 anclas |
| Arcén exterior RQ31 (sin banda) | — | 3.0 | — | DE08 3.00; banda exterior adicional 0.75→0.7 |
| Arcén exterior RQ36 (sin banda) | — | 2.5 | — | DE13 2.50; banda exterior adicional 0.50 |
| Arcén exterior Stadtautobahn RQ31.5 | — | 2.0 | — | DE13 2.00; banda exterior adicional 0.50 |
| Banda exterior autopista | 0.5 | 0.7 | — | DE08/13, según RQ no intercambiable |
| Banda interior autopista | 0.5 | 0.7 | — | DE08/13, según RQ; no es arcén de emergencia |
| PW autopista / rampa autopista | 1.5 | 1.5 | 1.5 | regla ARN; rampa interpretación previa |
| PW rural convencional | 1.5 | 2.0 | 2.5 | DE09 Bankett 1.50; S/W mayores P para otros contextos |
| Separador pintado 2+1 | — | 1.0 | — | DE10 Trennstreifen 1.00, visual; no lane |
| Mediana pintada urbana | 0.5 | 1.0 | 1.5 | P |
| Mediana elevada urbana sin refugio | 1.0 | 1.5 | 2.0 | P |
| Mediana con refugio | 2.5 | 3.0 | 4.0 | P; DE06 exige 2.50 de ancho de paso en cruces, no demuestra profundidad transversal; no confundir ambas |
| Mediana verde urbana | 2.0 | 4.0 | 6.0 | P |
| Mediana neta autopista RQ31/36 | — | 4.0 | — | DE08/13 4.00 |
| Mediana neta urbana RQ31.5 | — | 2.5 | — | DE13 2.50 |
| Mediana compacta con barrera | 0.8 | 1.2 | 2.0 | P visual ARN; no anchura de trabajo certificada |
| Boulevard central peatonal | 6.0 | 10.0 | 16.0 | P, no norma; caso Unter den Linden no medido aquí |

Una RQ31 tiene sección real 31.0 m, no 29.5 m. La RQ29.5 histórica RAS-Q 96 tenía arcenes de emergencia 2.50 y mediana 3.50 con bandas de borde 0.75. DE08 muestra comparación histórica y modernización A30, no todas las Autobahnen actuales. Las bandas de borde se pueden representar como parte del arcén total, preservando su desglose en el catálogo. No inventar anchos de seguridad de barreras. PW es geometría de juego, no toda la zona de seguridad.

## 5. Bicicleta
| Componente | N | S | W | Fuente / condición |
|---|---:|---:|---:|---|
| Schutzstreifen (banda de protección) | — | 1.5 | — | DE06 ERA p.96 1.50; comportamiento mixto no nativo demostrado, visual si no funcional |
| Radfahrstreifen (carril marcado, incluye marca) | 2.2 | 2.7 | 3.0 | DE06 2.25/2.75; Wide P; no sumar marca |
| Radweg unidireccional segregado | 2.0 | 2.5 | 3.0 | DE06 2.00/2.50; DE07 ruta rápida 3.00 |
| Copenhagen-style elevado intermedio | 2.2 | 2.7 | — | DE06 2.25/2.75, incluye borde; no afirmar coexistencia parking detrás |
| Protected Bike Lane envolvente incl. protecciones | 2.2 | 2.6 | 3.0 | DE06 2.25 mínimo con protección ≤0.25, regla 2.65–3.00 |
| Radweg bidireccional a ambos lados (cada pista) | 2.5 | 3.0 | — | DE06 2.50/3.00 |
| Radweg bidireccional a un lado | 3.0 | 3.5 | 4.0 | DE06 3.00/3.50; DE07 anexo 5 4.00 |
| Resguardo junto a parking paralelo | 0.7 | 0.9 | 1.0 | DE06 0.75/0.90; DE07 1.00, mínimo 0.75 |
| Resguardo a calzada para pista separada | 0.7 | 0.9 | 1.2 | DE06 min 0.75; S/W P |
| Seguridad lateral pista rápida (por lado) | — | 0.2 | — | DE07 anexo 7, 0.25 |
| Separador físico independiente | 0.2 | 0.5 | 0.7 | P; 0.2 basado en límite de protección estrecha DE06; descontar de envolvente PBL si se incluye |
| Senda compartida | 2.5 | 3.0 | 4.0 | DE06 ≥2.50, rural 2.50 con separación 1.75; W P |

Importante: las envolventes de carriles de Hamburgo incluyen marcas, borde o protección según tipo; no equivalen automáticamente a Lane Width. Ejemplo PBL 2.6 = carril físico 2.4 + protección 0.2 (P); útil depende del resguardo, no validado. Hamburg ReStra prioriza protección física y excluye parking detrás de PBL/Copenhagen en su configuración local. Berlín permite otras configuraciones (anexo 6). En ARN se conserva parking C, bici en C o PW, separador ocupa ancho propio excepto marcas simples/dobles. No duplicar separador ya incluido. Mantener regla mediana ciclista solo rectas. El valor 0.7 inferior a 0.75 se etiqueta adaptación ARN; para cumplir en realidad se necesitaría otro valor, no alterar truncamiento acordado.

## 6. Transporte especializado
| Componente | N | S | W | Fuente / condición |
|---|---:|---:|---:|---|
| Bus lane | 3.2 | 3.5 | 4.0 | DE06 ejemplos 9/10 p.174: 3.25/3.50; W P |
| Bus central / BRT segregado | — | 3.5 | 4.0 | P; sin norma BRT específica |
| Bus-bici compartido | — | 4.7 | — | DE06 ejemplo 9, 4.75; función nativa pendiente |
| Taxi exclusivo | 3.0 | 3.2 | 3.5 | P análogo urbano; no regulación dimensional específica |
| Bahía taxi | 2.0 | 2.1 | 2.3 | P por parking DE06 |
| Andén autobús | 2.0 | 2.5 | 3.0 | P; verificar EAÖ/accesibilidad |
| Tranvía en calzada, por vía | 3.0 | 3.2 | 3.5 | P; DE15 referencia separación ejes 3.0 para Flexity en Edisonstraße, no ancho lane |
| Tranvía segregado, por vía | 3.0 | 3.2 | 3.5 | DE14 envolvente doble 6–7 m, reparto ARN P |
| Andén tranvía lateral | — | 2.5 | 3.5 | P; validar vehículo y gálibo |
| Andén tranvía central | — | 4.0 | 5.0 | P; verificar proyecto específico |

BOStrab §34 ancho máximo de vehículo en calle hasta 3.4 m sobre carril = 2.65 m; no es ancho de infraestructura. §50 aplica límite vial cuando tranvía comparte calzada. DE14 Berlín indica envolvente típica doble aproximada 6–7 m (proyectos en planificación), no exige uniformemente 3.0/3.5 por vía. No sumar tranvía compartido y carril general como dos bandas físicas; confirmar lane/AI nativos, DLC. Sin promesa de acceso compartido taxi/bici/bus.

## 7. Velocidades nominales CS1
| Contexto | km/h | Speed Limit | Tipo |
|---|---:|---:|---|
| Shared street / paso de peatones prioritario | 10 | 0.2 | P de juego para Schrittgeschwindigkeit; no límite legal numérico |
| Zona comercial calmada | 20 | 0.4 | DE06 p.26, local |
| Residential / zona 30 | 30 | 0.6 | señalizada, no general |
| Urbana ordinaria | 50 | 1.0 | StVO §3 |
| Rural restringida | 70 | 1.4 | P si señalizada |
| Rural / urbana rápida | 80 | 1.6 | P si señalizada; StVO categorías de vehículos |
| Rural turismos | 100 | 2.0 | StVO §3, excepciones autovías y calzadas múltiples |
| Autopista señalizada | 120 | 2.4 | P si señalizada |
| Autobahn sin límite general para turismos | 130 | 2.6 | P proxy finito de juego; Richtgeschwindigkeit, no límite legal |

DE16 StVO §3, DE17 BABRiGeschwV §1, DE18 StVO Anlage 3. Autobahn puede estar señalizada o tener límites por vehículo; no prometer velocidad infinita ni señal 130 para tramos sin límite. Señalización DE y viabilidad 2.6 quedan por verificar; guardar `legal_limit=null` para sin límite general, `recommended_kmh=130`, `game_speed_limit=2.6` provisional. Señal 282/fin de prohibiciones a revisar en contrato visual. No confundir con velocidad de proyecto RAA.

## 8. Práctica y proyectos reales (valores originales)
- DE08 A30, presentación DEGES 07.01.2026 p.11: compara RQ29.5 histórica con RQ31 de proyecto. No afirmar que toda A30 esté ya ampliada.
- DE09 B533 Grafenau–Hohenau, proyecto noviembre 2022 p.28: RQ11, conexión existente Saldenau 7.0 m de calzada; conexión Hötzelsberg 5.0 m. Son anchos totales, no dos lanes certificados; proyecto no verificado construido.
- DE11 EBE4/17 Weißenfeld-Parsdorf, plano 26.01.2017 aprobado 10.07.2020, hoja 14.2/3: conexión existente 6.00 m (2×3.00), bermas asimétricas 0.50/1.50, pista lateral 3.50. No inferir RQ9 normativo universal de ese caso; no reproducir bermas asimétricas como PW asimétrico.
- DE12 Hamburgo Bundesstraße Mitte: municipio documenta transformación de 2×3.25 a calzada de doble sentido 6.00 sin eje pintado, carriles bici 2.00–2.25 con protección ante parking, cambio de parking diagonal a longitudinal. Ejecución parcial y obras posteriores descritas, no inspección actual propia.
- DE19 Colonia Gürzenichstraße, noticia municipal de finalización: casco antiguo, pavimento de piedra, calzada regular 4.00–5.50, bordillo granito; sección total y número de lanes no establecidos. Buen referente para calle histórica sin forzar dos lanes anchos.
- DE15 Berlín Edisonstraße: actuación de 2019 descrita en consulta pública con aumento de separación de ejes a 3.0 m para Flexity; no usar ese dato como ancho de vía ni afirmar obra verificada.

## 9. Ejemplos calculados (sin validación CS1)
### 9.1 Residential 16 m zonable bilateral
Parking 2.1 por lado dentro de C; acera útil 2.2 por lado en PW. |C|=2×(lane+2.1). 
| | N | S | W |
|---|---:|---:|---:|
| Carril | 2.7 | 3.0 | 3.2 |
| C | 9.6 | 10.2 | 10.6 |
| PW | 3.2 | 2.9 | 2.7 |
| Franja residual PW tras acera | 1.0 | 0.7 | 0.5 |
| X carril | ±1.35 | ±1.5 | ±1.6 |
| X parking | ±3.75 | ±4.05 | ±4.25 |
HW=8.0; acera situada en borde exterior: X ±6.9; residuo contiguo a parking. Berlín exige envolvente 3.2; solo N la alcanza; S/W son adaptaciones compactas (no Berliner Standard), o se requiere otro módulo/configuración. Hamburgo 2.65 se satisface en envolvente pero comprobar reparto 0.20/1.80/0.65. No rellenar con ancho de carril arbitrario.

### 9.2 RQ11 (no zonable), W=11.0, HW=5.5, PW=1.5, C=8.0
Secuencia de izq. a der. 1.5 | 0.5 | 3.5 | 3.5 | 0.5 | 1.5. X carriles ±1.75, bordes pavimentados ±3.75, bermas ±4.75. Coincide con anchos fuente; no acredita proyecto vial real. Si rural zonable, adaptar a módulo 16, no mantener 11 con zoning convencional.

### 9.3 RQ31 (2+2), W=30.6, HW=15.3, PW=1.5, C=27.6
| Componente por lado | Fuente | ARN | X absoluto |
|---|---:|---:|---:|
| Mediana neta única | 4.00 | 4.0 | 0 |
| Banda interior | 0.75 | 0.7 | 2.35 |
| Carril interior | 3.75 | 3.7 | 4.55 |
| Carril exterior | 3.75 | 3.7 | 8.25 |
| Banda exterior | 0.75 | 0.7 | 10.45 |
| Arcén emergencia | 3.00 | 3.0 | 12.3 |
| Berma PW | 1.50 | 1.5 | 14.55 |
W fuente 31.0, diferencia -0.4 por truncar cuatro carriles y cuatro bandas. Envolvente exterior pavimentada de arcén+banda =3.7. No inflar mediana para reproducir etiqueta nominal RQ31. No zonable.

### 9.4 RQ36 y Stadtautobahn RQ31.5 (3+3)
RQ36: por lado 1.5 PW + 2.5 arcén + 0.5 borde + 3.7 exterior + 3.5 medio + 3.5 interior + 0.7 borde; mediana 4.0. W=35.8, HW=17.9, C=32.8 (fuente 36.0). RQ31.5: por lado 1.5+2.0+0.5+3.5+3.2+3.2+0.5, mediana 2.5; W=31.3, HW=15.65, C=28.3 (fuente 31.5). Son configuraciones distintas, no N/S/W obligatorias de una única clase.

### 9.5 RQ15.5 (2+1), W=15.4, HW=7.7, PW=1.5, C=12.4
| De izquierda a derecha | Fuente | ARN | X |
|---|---:|---:|---:|
| Bankett | 1.50 | 1.5 | -6.95 |
| Randstreifen | 0.75 | 0.7 | -5.85 |
| Carril sentido A | 3.50 | 3.5 | -3.75 |
| Separador visual | 1.00 | 1.0 | -1.5 |
| Carril adelantamiento B | 3.25 | 3.2 | 0.6 |
| Carril principal B | 3.50 | 3.5 | 3.95 |
| Randstreifen | 0.50 | 0.5 | 5.95 |
| Bankett | 1.50 | 1.5 | 6.95 |
W real 15.50; PW simétrico; separador desplazado. No zonable. Las posiciones de carriles espejo cambian signo; conectividad de transición, reglas adelantamiento y marcas pendientes WF-05/WF-27.

## 10. Comparación regional y decisiones
Standard residencial US/ES/DE =3.0, permite candidatos comunes si toda geometría, marcas, props, AI y velocidades coinciden. Arterial US 3.3, ES/DE 3.2. Autopista US 3.6, ES 3.5, DE RQ31 3.7; RQ36 mezcla 3.7 y 3.5. No deduplicar por W o ancho de carril aislado; la geometría compartida no implica identidad visual o funcional. Apariencia DE (marcas centrales blancas, piedra, arbolado, Grüngleis) pendiente contrato visual. No se necesita repetir extracción addons.zip: los datos vanilla de US siguen disponibles; no se atribuyen nuevas capacidades a donantes. Sin costes/ruido inventados, sin CRP ni validación en juego. Próximo perfil IT antes de síntesis europea; DE refinamiento separado.

## 11. Registro de fuentes (consulta 2026-12-02)
- DE01 FGSV RASt, 2006, corregida 2012, ficha editorial: https://www.fgsv-verlag.de/rast
- DE02 FGSV RAL 2012, ficha: https://www.fgsv-verlag.de/ral
- DE03 FGSV RAA 2008, ficha: https://www.fgsv-verlag.de/raa-richtlinien-fur-die-anlage-von-autobahnen
- DE04 FGSV complemento RASt febrero 2024, ficha: https://www.fgsv-verlag.de/ad-hoc-arbeitspapier-zur-anwendung-der-rast-06
- DE05 Hamburgo página oficial ReStra, edición 2017 versión 23.03.2026: https://www.hamburg.de/politik-und-verwaltung/behoerden/bvm/die-themen-der-behoerde/grundlagen-strassenwesen/restra-193078
- DE06 ReStra 2026 texto PDF, p.17 (estrechas), p.22 (aceras), p.24–26 (bici/refugios), p.77–78 (EAR), p.96–97 (ERA y anchos), p.174 (bus): https://dokumente.hamburg.de/resource/blob/193072/34178351da128e832be75bb3c3fcc405/restra-data.pdf — extracción textual disponible, captura web falló.
- DE07 Berlín AV Geh- und Radwege 2023, parte peatonal y anexos 5,6,7: https://www.berlin.de/sen/uvk/_assets/verkehr/service/rechtsvorschriften/bautechnik/av_geh-und_radwege-2023.pdf?ts=1681462706 — texto disponible, captura web falló.
- DE08 DEGES A30, 07.01.2026, p.11, figuras 2/3 RAS-Q96/RQ31; captura verificada: https://www.deges.de/wp-content/uploads/2026/01/Praesentation-zur-digitalen-Buergersprechstunde-am-7.-Januar-2026.pdf?type=original ; corroboración Autobahn GmbH A20 hoja 3 corte A-A: https://www.autobahn.de/storage/user_upload/qbank/AB4_Blatt_03.pdf (captura general).
- DE09 Gobierno Niederbayern, B533 Erläuterungsbericht nov. 2022, p.28 fig.6 RQ11, captura verificada: https://regierung.niederbayern.bayern.de/mam/service/planfeststellungsverfahren/aktuell/20240601_b533/u_01_01_erl%C3%A4uterungsbericht.pdf
- DE10 Regierungspräsidium Tübingen, B311 presentación 27.10.2022, p.6 RQ15.5, captura verificada: https://rpt.baden-wuerttemberg.de/fileadmin/RP-Internet/Tuebingen/Abteilung_4/B_311_L_259_Borstkreuzung/Praesentationen/B-311_RPT-Referat-44_Praesentation_Gemeinderat_2022-10-27.pdf
- DE11 Gobierno Oberbayern, EBE4/17, hoja 14.2/3, 2017, aprobación 2020, captura verificada: https://www.regierung.oberbayern.bayern.de/mam/dokumente/bereich3/pfb/2020/14_02_stra%C3%9Fenquerschnitt_rq_9_anschlus_bestand_mit_rad-_und_wirtschaftsweg_blatt_3.pdf
- DE12 Hamburgo Bundesstraße Mitte, secciones movilidad: https://www.hamburg.de/politik-und-verwaltung/bezirke/bezirksamt-eimsbuettel/themen/mobilitaet/bundesstrasse-mitte-806548
- DE13 TU Berlin, Richter, presentación técnica alojada DEGES 2020, diapositiva 11 RQ36/RQ31.5, captura verificada: https://www.deges.de/wp-content/uploads/2020/01/Vortrag-Richter-f%C3%BCr-TW-AD-Funkturm-2020.pdf
- DE14 Berlín proyecto tranvía Buchholzer Norden, FAQ, envolvente 6–7 m: https://www.berlin.de/sen/uvk/mobilitaet-und-verkehr/verkehrsplanung/oeffentlicher-personennahverkehr/projekte-in-planung/buchholzer-norden/
- DE15 meinBerlin Schöneweide, consulta y Edisonstraße: https://mein.berlin.de/projekte/ortsteilgespraech-schoeneweide/information/
- DE16 StVO §3: https://www.gesetze-im-internet.de/stvo_2013/__3.html
- DE17 BABRiGeschwV §1: https://www.gesetze-im-internet.de/babrigeschwv_1978/__1.html
- DE18 StVO Anlage 3: https://www.gesetze-im-internet.de/stvo_2013/anlage_3.html
- DE19 Colonia Gürzenichstraße, comunicado finalización: https://www.stadt-koeln.de/politik-und-verwaltung/presse/mitteilungen/27216/index.html
- DE20 BOStrab §34: https://www.gesetze-im-internet.de/strabbo_1987/__34.html ; §50: https://www.gesetze-im-internet.de/strabbo_1987/__50.html

Pendientes históricos de v0.1: resueltos o dispuestos en §12. No cerrar normativa regional global.

## 12. Refinamiento DE v0.2 — 2026-12-03 (prevalece)

### 12.1 Fuentes y alcance
Consulta dirigida de traducciones oficiales FGSV de RAA 2008, RAL 2012, RASt 2006, complemento 2024 y ERA 2010 original reproducida en expediente municipal. No auditoría integral de vigencia ni adopción regional; ERA sucesora anunciada para 2026, publicación no confirmada. Las tablas iniciales N/S/W siguen candidatas. Referencias urbanas Hamburgo/Berlín son locales. Las secciones siguientes son fuentes contextualizadas y adaptaciones, no mínimos universales ni aprobación de assets.

- DE21 FGSV corrección RAA figura 53 (2013), captura verificada: https://www.fgsv-verlag.de/pub/media/pdf/202.k.16122013.pdf . Corroboración Q1/Q4: A9 Münchberg, informe p.27 https://www.regierung.oberfranken.bayern.de/mam/service/planfeststellungen/planung_bau/laufende_planfeststellungsverfahren/a9_muenchberg/u01_erlaeuterungsbericht.pdf ; A6 p.54 https://rp.baden-wuerttemberg.de/fileadmin/RP-Internet/Stuttgart/Abteilung_2/Referat_24/_DocumentLibraries/Planfeststellungsverfahren/A6_PA_4_Kupf_Ils_Wo/24_A6_PA_Ku_Ils_Wo_01_E-Bericht.pdf . A9 Nürnberg Ost fig.14 p.82, Q3 particular con bandas 0.50, C10/W13, captura verificada: https://www.regierung.mittelfranken.bayern.de/mam/service/planfeststellung/pls_ak-nbg-ost/ul01-erlaeuterungsbericht.pdf .
- DE22 FGSV RAA 2008 traducción oficial inglesa 2011, figs.3/5/6, pp.23–24 (capturas verificadas), §§4.5–4.6 estructuras: https://fgsv-verlag.de/pub/media/pdf/202_E_PDF.v.pdf .
- DE23 FGSV RAL 2012 traducción oficial, figs.5–9 pp.24–25 (capturas verificadas): https://www.fgsv-verlag.de/pub/media/pdf/201_E.v.pdf . B11 plano RQ11.5+ con adelantamiento cotejado: https://www.regierung.niederbayern.bayern.de/mam/service/planfeststellungsverfahren/aktuell/20211109_b11/u_06_09__rq_11_5%2B_mit_%C3%9Cberhol.pdf .
- DE24 FGSV RASt 2006, traducción oficial 2012, fig.26, fig.70, tabla 25/32, fig.93, §§6.1.7.3/6.1.8.7: https://www.fgsv-verlag.de/pub/media/pdf/200_E_PDF.v.pdf . Texto accesible; capturas fallidas. No tratar como cotejo gráfico completo.
- DE25 FGSV complemento RASt 2024 (W2), pp.7–9: https://www.fgsv-verlag.de/pub/media/pdf/26502.v.pdf . Cotejo de recomendaciones y figura de franja multifunción.
- DE26 ERA 2010, p.16 tabla 5, original en expediente municipal Neu-Anspach (captura verificada): https://rim.ekom21.de/neu-anspach/sdnetrim/UGhVM0hpd2NXNFdFcExjZVeIhkmvsaiTF7KB7YQ2EppUzbyROi5It2RqUIiyYnb0/Empfehlungen_fuer_Radverkehrsanlagen_-ERA-.pdf . Catálogo FGSV: https://www.fgsv-verlag.de/era .
- DE27 Baden-Württemberg criterios y soluciones locales, página oficial https://www.aktivmobil-bw.de/regelungen-arbeitshilfen/standards-und-musterloesungen/baden-wuerttemberg ; edición PDF identificada 02/2026, páginas fechadas 10/2025, consulta textual/captura fallida; no regla general alemana. VwV-StVO, disposición sobre Schutzstreifen: https://www.verwaltungsvorschriften-im-internet.de/bsvwvbund_26012001_S3236420014.htm . Berlín AV 2023 anexo 8 p.58 (DE07), texto cotejado, captura fallida.
- DE28 Kreis Bad Kreuznach concepto ciclista 2026, sección sobre refugios, PDF p.55: https://www.kreis-badkreuznach.de/fileadmin/media/downloads/20260310-RVK-LKKH.pdf . Consulta textual, captura fallida; evidencia regional complementaria.

### 12.2 RAA: secciones completas y rampas
Todos los anchos fuente en m; nominal ARN truncado componente a componente. Banda exterior, arcén y banda interior no se duplican. Por lado, orden exterior→interior; mediana neta única. Berma/PW ARN 1.5 por lado en Ground/Slope; no imponer en estructuras. W/C calculados; HW=W/2.

| RQ | Contexto | Carriles por lado fuente | Arcén | Banda ext/int | Mediana | W fuente | C ARN | W ARN |
|---|---|---|---:|---|---:|---:|---:|---:|
| 25 | EKA3 urbana | 3.50+3.25 | 2.0 | .50/.50 | 2.5 | 25 | 21.9 | 24.9 |
| 28 | EKA2 | 3.50+3.50 | 2.5 | .50/.50 | 4 | 28 | 25 | 28 |
| 31 | EKA1 | 3.75+3.75 | 3.0 | .75/.75 | 4 | 31 | 27.6 | 30.6 |
| 31.5 | EKA3 urbana | 3.50+3.25+3.25 | 2.0 | .50/.50 | 2.5 | 31.5 | 28.3 | 31.3 |
| 36 | EKA1 | 3.75+3.50+3.50 | 2.5 | .50/.75 | 4 | 36 | 32.8 | 35.8 |
| 38.5 | EKA3 urbana | 3.50+3.50+3.25+3.25 | 2.0 | .50/.50 | 2.5 | 38.5 | 35.3 | 38.3 |
| 43.5 | EKA1 | 3.75+3.75+3.50+3.50 | 2.5 | .50/.75 | 4 | 43.5 | 40.2 | 43.2 |

| Tipo | Componentes C fuente, de izquierda a derecha | C fuente | C ARN | W ARN | HW ARN |
|---|---|---:|---:|---:|---:|
| Q1 | .75+4.50+.75 | 6 | 5.9 | 8.9 | 4.45 |
| Q2 | .25+3.50+3.50+.25 | 7.5 | 7.4 | 10.4 | 5.2 |
| Q3 | .25+3.50+3.50+.25+2.00 | 9.5 | 9.4 | 12.4 | 6.2 |
| Q4 | .25+3.50+.50+3.50+.25 | 8 | 7.9 | 10.9 | 5.45 |

Q1 reemplaza 4.0 P por 4.5; Q2/Q3 dos lanes mismo sentido, Q4 dos sentidos con banda separadora pintada 0.5. Q2/Q3 admiten 3.25 en EKA3 en condiciones específicas de trazado. En Q3 arcén exterior 2.0, verificar imputación de línea ancha sin duplicar; Q2–Q4 bandas exteriores 0.50 en puentes en figura 53. Bankett interior puede ser ≥1.0 en fuente; PW simétrico 1.5 elegido por regla ARN para Ground/Slope, no equivalencia de todos los W fuente. En Q1/Q4 proyectos corroboran W9/11. Q3 A9 con bandas .50 es variante de proyecto distinta. No certificar barrera con PW fijo. Las estructuras RAA tienen secciones propias; WF-09/38.

### 12.3 RAL: rural
| Clase | Sección | Componentes fuente izquierda→derecha (incluye bermas) | W fuente | W ARN | C ARN |
|---|---|---|---:|---:|---:|
| EKL1 | RQ15.5 | 1.5+.75+3.5+1+3.25+3.5+.5+1.5 | 15.5 | 15.4 | 12.4 |
| EKL2 | RQ11.5+ ordinaria | 1.5+.5+3.5+.5+3.5+.5+1.5 | 11.5 | 11.5 | 8.5 |
| EKL2 | RQ11.5+ adelantamiento | 1.5+.75+3.5+.5+3.25+3.5+.5+1.5 | 15 | 14.9 | 11.9 |
| EKL3 | RQ11 | 1.5+.5+3.5+3.5+.5+1.5 | 11 | 11 | 8 |
| EKL4 | RQ9 | 1.5+.5+5.0+.5+1.5 | 9 | 9 | 6 |
| EKL1–3 especial | RQ21 | 1.5+.5+3.5+3.25+.5+2.5+.5+3.25+3.5+.5+1.5 | 21 | 20.9 | 17.9 |

RQ9 superficie pavimentada 6, ancho entre marcas laterales 5, sin línea central; marcas discontinuas laterales 1 m trazo/1 m intervalo. No dos carriles normativos de 2.5. Figura traducción tiene cifra total errónea 0.00; título y suma 9. RQ15.5 alterna 2+1, RQ11.5+ ensancha localmente; sin TWLTL. RQ21 especial por demanda, sin arcén continuo, mediana 2.5 condicionada a instalaciones/drenaje. W libre como candidato no zonable; si zoning elegible, adaptación modular explícita. No inferir 2+1 funcional ni mezclar sentidos en una franja visual.

### 12.4 RASt y ERA: ciudad, peatón, bici
RASt fig.26 casos de residencial W9 (2.5+4+2.5, calle ciclista), W10 (2.5+5+2.5), W14 (3+6+2+3, parking unilateral en C). Son envolventes, no anchos por lane; modularizar si zonable. Fig.70 acera total 2.5=0.2+1.8 útil+0.5 seguridad; no fijar todo como lane peatonal. Tabla32 refugio transversal 2.0 peatón, 2.5–3.0 bici/silla, caso especial 1.6; longitud paralela a calle 4 o ≥4 según tipo. §6.1.8.7 refugio junto a vía férrea 2.5. Tabla25 espera parada ≥2.5, fig.93 isla con marquesina ≥3.0; no equivalencia a andén tranviario genérico.

| ERA 2010 tabla 5 | Original usual | ARN nominal P13 | Nota |
|---|---:|---:|---|
| Schutzstreifen | 1.50 | 1.5 | incluye marca, antiguo mínimo 1.25 no recomendado como diseño ordinario |
| Radfahrstreifen | 1.85 | 1.8 | incluye marca; A 1.9 si preservar envolvente original |
| Radweg unidireccional | 2.00 | 2.0 | 1.60 antiguo reducido con poco flujo |
| Bidir ambos lados, por pista | 2.50 | 2.5 | 2.0 antiguo reducido |
| Bidir solo un lado | 3.00 | 3.0 | 2.5 antiguo reducido |
| Compartida peatón-bici urbana/rural | ≥2.50 / 2.50 | 2.5 | urbana excepcional según W2 |
| Separación senda rural de calzada | 1.75 | 1.7 | A 1.8 si conservar mínimo |

RASt §6.1.7.3 Schutzstreifen: antiguo mínimo 1.25, calzada central restante ≥4.5; dos bandas mínimas daban 7.0; sin línea central si restante <5.5. VwV-StVO en poblado ≤50, invasión motorizada ocasional; no carril exclusivo ni mezcla nativa acreditada. W2 2024 desaconseja antiguos mínimos reducidos de bici y bus; preferir dimensiones ordinarias. Resguardo a parking 0.75 recomendado en W2 para todos los tipos: P13 0.7 o A 0.8 si preservar referencia; no sumar dos veces al strip multifunción 3.0 que lo incluye. Separación a calzada/obstáculos 0.5/0.75 según contexto ERA, fuera del ancho útil de pista; no fusionar con marcas incluidas de carril pintado. Berlín PBL anexo8 protección habitual 1.0 (0.25+0.25+0.50, no sumar poste otra vez), no ancho ciclista; Hamburgo medidas agregadas 2.65–3.0 incluyen protección, conservar como local. BW criterios más exigentes locales según financiación/adopción. No usar diseño mínimo viejo como Narrow automático; 1.9/1.8/0.8 A son elecciones nominales deliberadas, no redondeos de P13, sin ratificar.

### 12.5 Disposición focalizada
P1: tablas RAA/RAL oficiales y rampas resueltas con figuras; RASt urbanos, refugios y ERA/parking/protección recuperados (RASt y Berlín texto, no cotejo visual completo). Diferenciar local y nacional. P2: barreras, ancho de trabajo/holgura y gálibo específicos, andenes particulares, calles históricas as-built; conservar evidencia previa, no atribuir cotas exactas no consultadas. No son bloqueantes de familias genéricas; volver al seleccionar la subfamilia. No se excluye ninguna familia por decisión del usuario. X: WF-05 conectividad 2+1/variantes RQ9, Schutzstreifen/bus-bici y proxy de velocidad sin límite; WF-03 marcas y representación; WF-08 barreras/refugios; WF-09/38 estructuras, WF-19 esquema. WF-27 cerrado como investigación focalizada por suficiencia de P1; sin ratificación N/S/W ni cierre WF-02. No adjuntos nuevos imprescindibles; edición sucesora ERA y planos específicos solo si disponibles y materialmente relevantes. Investigación directa sin subagente ni validación CS1.

## Adenda de aplicación AIN v1.65
[WF-12](../../tickets/WF-12.md) P92 descarta anchos vehiculares mixtos en una misma carretera de diseño. RQ36 y RQ31.5 conservan sus dimensiones originales diferenciadas como evidencia; adaptación uniforme justificada o exclusión, no promedio automático ni réplica exacta. No altera el contenido normativo de este informe; no se fija ancho uniforme en esta sesión.
