# R4.5-C — Núcleo vial

Base R4.5-B SHA-256 db5b210774d4ffc7a4b13f8b49ee7ac90eed0ed70e89ebfa444cc04f0bbd1e68. PQA-01 entrada PASS. Población: 32 filas P del informe R3-B. Fuentes: SPEC-001 v1.0 (US y CA originales), COTEJO_US_097 (reproducción de CA), COTEJO_P23_P195 (enunciados y respuestas recuperados), REQUISITOS_COMPLEMENTARIOS_RC104 (RC), BLOQUE_B_RC034 (B), RATIFICACION_RC_R6 (RAT-03), catalogo/RESOLUCION_P101 y PENDIENTES_P101. Los casos R3 no adquieren autoridad propia. Las referencias P se interpretan según su enunciado, no por similitud temática.

| ID | Fuente y obligación respaldada | Disposición y límite |
|---|---|---|
| US-019 | CA W8–64 no múltiplo obligatorio, unilateral opcional/mod; P74 Free/Fixed y ajustes autorizados. | Conservar modos explícitos y no duplicar solo por quitar zoning; no imponer ancho libre a toda familia. |
| US-025 | CA 4 habitual, 6 especial, superior justificado, barrera evaluable; P23 asimetría por circulación y P142 cuatro operaciones. | Separar operaciones; no garantizar espejo nativo ni imponer barrera universal o ancho automático. |
| RC-042 | RC distribución controlada; US-020 CA prioriza aceras/mobiliario/arbolado/parking/mediana, arcén último; P74. | Propuesta autorizada, nunca ajuste automático de carril; no inventar orden estricto entre elementos preferidos. |
| RC-092 | B y RAT-03 incremento configurable, P74/P108 precisión visual independiente. | Cambio de incremento no cambia dimensión hasta edición; no fijar incremento, redondeo o algoritmo. |
| US-028 | CA h 0.15, acera/mediana elevada 0, calzada/parking/mediana pintada −0.15, bici 0; P122 ratificado. | Z vertical sustituye Y, sin conversión de VerticalOffset nativo. No migración automática de datos nativos. |
| US-029 | CA autopista y pavimentada sin bordillo base 0, gravel superficie 0, dos lanes ordinarios, >2 documentado; P122. | Z0 vigente; no generalizar número de lanes a otras superficies. |
| US-047 | CA campos lane y selectores documentados, Mixed no inferido; P69/P85–89. | Conservar literal, traducción, interpretación y evidencia separadas; no imponer campos nativos desconocidos. |
| RC-029 | B y RAT-03 composición compatible, geometrías física/funcional distintas; P105. | Composición sin alterar ajenos; drag/drop no obligatorio; no confundir dominio con renderizado. |
| RC-036 | B y RAT-03 usuarios documentados; P105/CV04. | Etiquetar usuarios acreditados; desconocido no equivale a prohibido ni permitido. |
| US-074 | CA overlays fuera PNG CS1, props ordinarios excluidos/distintivos conservados; P105–111. | Separar capas, precisión y navegación de exportación; no imponer un algoritmo de renderizado. |
| US-063 | CA lane auxiliar sin sumar ancho, múltiples props, giro, repetición, flags y paso útil; P122/P152/153. | Distinguir recurso/colocación/condición/preset; ejes vigentes; no deducir huella ni compatibilidad de flags. |
| RC-031 | RC presets; P77 definiciones/presets/instancias/procedencia y P152. | Distinguir recurso y colocación; dos instancias son escenario analítico, no cardinalidad obligatoria ni esquema de almacenamiento. |
| RC-040 | RC coordenadas locales/globales; P103/P122. | Identificar origen y referencia; no transformar offsets sin evidencia; unidades según contrato, no fórmula universal. |
| RC-053 | B y RAT-03 inspector por categoría; P87/P152. | Campos aplicables y desconocidos; no certificar propiedades nativas por categoría sin evidencia. |
| RC-023 | RC indicadores de procedencia; P69/P86/P88/P89. | Distinguir introducido, derivado y donante, conservar desconocido; no exigir taxonomía cerrada ni sustituir desconocido por cero. |
| RC-049 | B y RAT-03 superficie física y VerticalOffset independientes; P122. | Edición no altera silenciosamente el otro campo; no excluir relaciones explícitas acreditadas. |
| RC-051 | B y RAT-03 default y personalizado; P69/P89. | Default acreditado o desconocido; no inventar valor universal. |
| RC-054 | B y RAT-03 conversión visible bidireccional, 50 km/h = 1.0 nominal; US-068. | Conservar nombre/unidad; no inferir velocidad legal ni precisión de redondeo. |
| US-033 | CA rol explícito, no índice; WF-05 compartidos, offsets/AI/speed/flags/props no por esa sola regla; P75/P115. | Preservar excepciones y correspondencia por rol; reordenar es escenario, no algoritmo obligatorio. |
| RC-032 | B y RAT-03 proyección y excepciones locales; P75/P93/CV14. | Conservar excepción aplicable y mostrar diferencia; no override universal entre familias. |
| RC-056 | RC comparación de cotas en unidades comunes; P75/P115 y P103 referencias. | Comparar cotas aplicables con referencia explícita; C/PW/W no se extrapolan fuera dominio vial P54. |
| RC-084 | B y RAT-03 superficie local aplicable; P75/P93/P136/CV14. | Conservar otros niveles salvo proyección exigida; no independencia universal. |
| US-040 | CA AAH W8 Bézier 64×12 referencia; P122 y P103. | Perfil longitudinal YZ con origen explícito; no regla de pendiente, gálibo, longitud o PW. |
| US-041 | CA central/pareado/pórtico/cabezal/estribo; bounds no prueban huella/colisión/gálibo; P150. | Separar soporte físico de Pillar/Middle Pillar; no umbrales ni deducciones por ancho. |
| US-045 | CA matriz familia/nivel, W/PW/continuidad/barrera/apoyo, C igual no prueba conexión; P139–141. | Relacionar múltiples Segment/Node Definitions y condiciones nativas; no certificar conexión. |
| US-051 | CA bici propia preferida, bus+bici condicionado; catálogo P101.15/16/18. | Conservar riesgo de atascos y referencia a limitación de 15; no convertir 15 en magnitud o límite de velocidad. |
| US-057 | CA inversión por mapa, espejo explícito, props/marcas no garantizados; P25/P142 y catálogo P101.05. | Driving Side independiente; distinguir cuatro operaciones sin afirmar soporte universal. |
| US-055 | CA DLC y distrito; catálogo P101.02/31. | Emergencia condicionada; buses/tranvías solo variantes específicas, calle simple sin líneas bus; no granularidad vanilla fuera alcance. |
| US-058 | CA peaje y taxi especializado requieren edificio; P27 y catálogo P101.23/32. | Diseño/producción independiente de asignación; DLC exacto desconocido si no acreditado. |
| P101.16 | RESOLUCION_P101 fila 16 dice «considerar limitación de 15»; fila 15 describe conflicto coche+bici; PENDIENTES_P101 numera 15/16 como casos. | Conservar referencia literal al caso 15, no inventar valor, unidad ni umbral. |
| P101.17 | RESOLUCION_P101 fila 17 excluye Schutzstreifen funcional y considera motos vehículos; US-052 CA. | Conservar ambas obligaciones; marca no acredita prioridad. |
| P101.31 | RESOLUCION_P101 fila 31 distingue servicio/emergencia/transporte, distrito y variantes Bus Lanes/Tram Tracks. | No generalizar acceso ni prometer control granular vanilla; conservar condiciones Workshop/TM:PE. |

Revisión de estándares: población exacta 32 IDs únicos, sin solapamiento con A/B. Revisión de especificación: cotejo de CA, enunciados P y RC, B/RAT-03 y catálogo; límites explícitos. La expresión «limitación de 15» no acredita una magnitud: se conserva como referencia al caso numerado, sin nueva regla. No se modifican fuentes, casos candidatos, tickets ni grafo. No se ejecutan pruebas de producto. RI-06 no abordado; RI-07/11/13 abiertos. Acumulado 52/95, restan 43.
