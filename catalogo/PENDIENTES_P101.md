# WF-10 — Inventario de comportamiento pendiente P101 (v1.67)
Estado: preguntas HITL, no respuestas inferidas. P95–P100 y P102 aprobadas; P100 exige identificar cada DLC específico de dependencia por asset (uso final distinto de autoría, donante y recursos). P101 único pendiente. No ejecución CS1 ni nuevas pruebas. Inventario de incertidumbres materiales del corpus v1.66, no catálogo universal de capacidades del motor. Respuestas: Sí (vanilla con DLC si aplica), No, Visual, Mod, Condicionado (indicar condiciones), Desconocido. Identificadores P101.01–P101.36 estables.

## A. Circulación y accesos
| ID | Pregunta concreta | Fuente / límite |
|---|---|---|
| 01 | Un único lane Car Both en RoadAI ordinaria, con vehículos en ambos sentidos y cesión de paso. | WF-05 §§2,3,7: solo Pit Lane 1 Lane RaceRoadAI observado. |
| 02 | Calle compartida a nivel con peatones y coches utilizando la misma superficie, sin acera separada. | WF-05 §7; US §8, DE RQ9. |
| 03 | Callejón/shared court con acceso restringido a residentes/servicio/emergencias sin zona peatonal especial. | WF-05 §§3,6,7. |
| 04 | Restringir circulación a vehículos pequeños (JP) o pesados (industrial) por categoría, no solo ancho, sin políticas de distrito. | JP §9; WF-06 industrial; WF-05 §10.1. |
| 05 | Variante LHT/RHT: inversión automática de lanes asimétricos, flechas, señales/props direccionales y accesos/paradas según mapa, sin crear espejo; especificar qué se invierte. | AU/JP, WF-05 §§5,7, CONTEXTO. |
| 06 | Alternancia longitudinal 2+1/1+2 con transiciones/nodos, carril de adelantamiento que termina y cambia de sentido en siguiente tramo (no reversibilidad temporal). | WF-05 §7, DE RQ15.5, WF-07. |
| 07 | Continuidad funcional de entradas/salidas de rampa en 2+2→2+3 o similares con barrera central, sin cruce indebido de mediana. | WF-07 P73, P77. |
| 08 | Carril auxiliar de aceleración/deceleración o adelantamiento que empieza/termina y conecta correctamente en nodos. | WF-07 §5, síntesis §3. |
| 09 | Carril reservado estático (p. ej. bus, pesado, categoría específica) en autopista, con conexiones selectivas a ramales. | WF-05 §§6–7, WF-07 P77. |
| 10 | Bahía de emergencia funcional para vehículos averiados, diferente de parking o lane de tráfico. | AU managed freeway/ALR, síntesis §5. |

## B. Ciclismo
| ID | Pregunta concreta | Fuente / límite |
|---|---|---|
| 11 | Dos lanes Bicycle F/B contiguos en un solo lateral de la carretera. | WF-05 §§2,7. |
| 12 | Un único lane Bicycle Both funcional, en vez de dos unidireccionales. | WF-05 §§2,7; IT §11. |
| 13 | Ciclovía en mediana recta con acceso/conexión funcional desde otras ciclovías en nodos. | WF-05 §7; CONTEXTO (solo rectas). |
| 14 | Contraflujo segregado en calle motorizada de sentido único, con bici en sentido opuesto. | WF-05 §7; PE §10; JP/IT. |
| 15 | Contraflujo no segregado: carril motor compartido con bicicleta en su sentido y banda exclusiva bici contraria. | PE §10; WF-05 §7. |
| 16 | Carril mixto coche+bicicleta/chevrón funcional (no solo marca), con ambos modos en misma franja. | WF-05 §§2,7; JP §9. |
| 17 | Schutzstreifen: banda ciclista utilizable ocasionalmente por motor sin convertirse en carril general. | WF-05 §7; DE §12. |
| 18 | Carril compartido bus+bici con exclusión del tráfico general. | WF-05 §7; síntesis §3. |
| 19 | Zona de espera adelantada ciclista en semáforo con funcionamiento propio y prioridad, no solo decal. | WF-05 ticket insumos IT; IT §11. |
| 20 | Paradero con plataforma sobre ciclovía: continuidad ciclista y prioridad peatonal al subir/bajar del bus (no desvío posterior). | PE §10; ES §11. |

## C. Transporte público y especial
| ID | Pregunta concreta | Fuente / límite |
|---|---|---|
| 21 | Carril exclusivo taxi, sin circulación ordinaria. | WF-05 §10.1: Taxi categoría seleccionable, sin donante exclusivo. |
| 22 | Carril reservado compartido bus+taxi, sin tráfico ordinario. | ES §11; WF-05 §§6,10. |
| 23 | Bahía/paradero taxi en calzada, con parada funcional distinta de parking común. | ES §5; WF-05. |
| 24 | Carril bus-priority permite a coches entrar solo para girar/salir, vs bus-only y excepciones de emergencia/servicio; indicar configuración o límites. | WF-05 §§6,10.1: patrón de categorías ya conocido, algoritmo no. |
| 25 | BRT con parada central funcional de bus y andén peatonal conectado. | WF-05 §7; PE §10. |
| 26 | BRT con puertas al lado del andén central (izquierda/derecha según mapa/vehículo), subida/bajada correcta. | WF-05 §7; PE §10. |
| 27 | BRT con carril de sobrepaso junto a estación: bus que no para adelanta al detenido, con retorno al carril principal. | WF-05 §§3,7; PE §10. |
| 28 | Plataforma/lane compartido por tranvía y bus, incluyendo parada común funcional (overlay existente no garantiza parada). | WF-05 §§3,7; IT §11. |
| 29 | Trolebús reservado (no compartido con coches) fuera de depósito, con catenaria y conexión funcional. | WF-05 §§3,7. |
| 30 | Monorraíl integrado en Elevated y Bridge con continuidad al Ground y soportes compatibles. | WF-38 §3, WF-09; donantes E/B existentes. |
| 31 | Zona peatonal con acceso exclusivo a bus/servicio/emergencia, sin tráfico privado normal, usando AI/política de zona; qué modos especiales admiten combinaciones. | WF-05 §§3,6,10.1; WF-06. |
| 32 | Peaje funcional con network personalizada: necesita edificio/sistema de peaje o puede cobrar por lane/AI de carretera por sí sola. | WF-05 §§3,7; WF-07. |

## D. Elevaciones y complementos
| ID | Pregunta concreta | Fuente / límite |
|---|---|---|
| 33 | Parking paralelo en E/B/S/T funciona como estacionamiento, no solo huella. | WF-09 P81. |
| 34 | Peatones y ciclistas funcionales en E/B/S/T, especialmente túnel; especificar restricciones por modo/nivel. | WF-09 P81/P85; WF-05 §3. |
| 35 | PW=0 en E/B/T y transición entre niveles con W/PW diferentes manteniendo C/X: separar aceptación de ancho cero y conexión de nodos. | WF-09 §§1,4,P86; WF-39. |
| 36 | Barreras integradas/independientes impiden cruce de vehículos/peatones; pantalla acústica reduce ruido y muro independiente modifica terreno o solo visual: distinguir funciones. | WF-08 §§4–5; WF-07 P76; WF-38/39. |

## Ya resuelto/no reabrir
TWLTL y WCLT visuales sin lane funcional; 2+1 fijo con donante, ALR estática sin control dinámico; no reversibilidad temporal por defecto; desvío ciclista posterior de parada PE excluido del catálogo funcional; nuevos tipos corsie IT y réplicas exactas NEXCO/Shuto diferidos; estación COSAC exacta diferida pero BRT genérico candidato; parking no paralelo y zoning unilateral fuera del núcleo/optativos; paradas solo Ground; monorraíl sin S/T; Slope trinchera con muros; doble tablero funcional mediante mods y pilar básico opcional; cambio dinámico de árboles nativo y otros props mediante mods; IMT opcional; ancho uniforme de lanes motor incluidos bus/tram/trolebús, excluir configuración incompatible; P15 categorías y P16 andén central tranvía (Center Platform=true, Stop Offset=0) ya resueltos. No preguntar de nuevo.

## Incertidumbres por asset (no preguntas globales adicionales)
Ancho mínimo compatible por vehículo/modo, límites concretos de ancho/huella y uso, conexión exacta, valores de flags/permisos, soportes/gálibos, portales simples/dobles y colisión, comportamiento de elementos de semáforo/props, dependencias específicas, parámetros AI/ruido/economía y configuración de aeropuerto/evento según donante. Mantener registros pendientes cuando no haya evidencia; no validar automáticamente por respuesta general ni afirmar que todos los candidatos funcionan. Los casos aeroportuarios y de eventos se conservan como familias especiales según donante, sin simular operación aeroportuaria o carreras en RoadAI común. No se solicita volcado nuevo ni pruebas en esta ronda.

## Cierre v1.68
Inventario histórico, ya respondido: [resolución vinculante P101.01–36](RESOLUCION_P101.md).
