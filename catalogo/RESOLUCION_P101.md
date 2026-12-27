# Resolución P101.01–36 — v1.68

Fuente: respuestas directas del usuario en la sesión de cierre de WF-10, 2026-12-05. Decisiones de alcance, no nuevas pruebas de CS1. Las respuestas condicionadas conservan incertidumbres por asset.

| ID | Estado | Regla / límite |
|---|---|---|
| P101.01 | No | Carril único Car Both ordinario excluido. |
| P101.02 | Condicionado | Plazas & Promenades; emergencias pueden circular. No inferir acceso general de coches. |
| P101.03 | TM:PE | Acceso restringido fuera de zona peatonal especial. |
| P101.04 | TM:PE | Restricciones por categoría vehicular. |
| P101.05 | Condicionado | Inversión universal del mapa; no selección por tramo o zona. No inferir inversión correcta de cada prop o marca. |
| P101.06 | Sí | Alternancia longitudinal 2+1 / 1+2; no reversibilidad temporal. |
| P101.07 | TM:PE | Conexiones de incorporación selectivas con barrera; geometría admisible sin prometer control nativo. |
| P101.08 | TM:PE | Conexiones funcionales de carriles auxiliares en nodos. |
| P101.09 | TM:PE | Managed lanes y conexiones selectivas. |
| P101.10 | No | Bahía de emergencia funcional no admitida. |
| P101.11 | Sí | Dos lanes ciclistas unidireccionales contiguos en un lateral. |
| P101.12 | No | Bicycle Both excluido por clipping; emplear dos lanes. |
| P101.13 | Sí | Ciclovía en mediana: sin serpenteo dentro de un segmento, sea recto o curvo. Sustituye interpretación anterior de solo segmentos rectos. |
| P101.14 | Sí | Contraflujo ciclista segregado. |
| P101.15 | Condicionado | Autos y bicicletas pueden compartir lane, con riesgo de atascos por diferencia de velocidad. Preferir lane ciclista propio, desplazado lateralmente en la franja compartida; contraflujo con lane propio. No prometer eliminación del atasco. |
| P101.16 | Condicionado | Carril mixto coche+bici; considerar limitación de 15, sin inferir condiciones adicionales. |
| P101.17 | No | Schutzstreifen funcional no admitido; motos consideradas vehículos. |
| P101.18 | Condicionado | Bus+bici; condiciones exactas no especificadas, no certificar permisos ni comportamiento por asset. |
| P101.19 | No | Bike box funcional no admitido; marca no implica prioridad. |
| P101.20 | Visual | Parada sobre ciclovía con clipping bicicletas/peatones; no anunciar prioridad funcional. |
| P101.21 | TM:PE | Taxi-only. |
| P101.22 | TM:PE | Bus+taxi exclusivo requiere TM:PE; bus-only nativo. |
| P101.23 | Condicionado | Parada taxi especializada es edificio con DLC, no carretera. Identificar DLC exacto cuando se seleccione edificio; no afirmar dependencia no confirmada. |
| P101.24 | Mod + nodos | Bus-priority con giro de coches requiere manejo de nodos y mod; no dar por resuelto automáticamente. |
| P101.25 | Sí | BRT con plataforma central y acceso peatonal. |
| P101.26 | Sí | Acceso por puertas al lado de plataforma BRT; verificar vehículo concreto si corresponde. |
| P101.27 | Condicionado | Carril/bahía de parada y carril adyacente de sobrepaso; no adelantamiento dinámico en mismo lane ni detección automática de bus detenido. |
| P101.28 | Sí | Plataforma compartida bus/tranvía, incluida parada. |
| P101.29 | TM:PE | Trolebús exclusivo fuera de depósito. |
| P101.30 | Sí | Monorraíl integrado E/B con continuidad Ground; sin S/T según regla previa. |
| P101.31 | Condicionado | Plazas & Promenades: reglas fijas mediante políticas de distrito; buses y tranvías solo en variantes específicas con Bus Lanes o Tram Tracks, sin líneas de bus en calle peatonal simple. Workshop + TM:PE permite control granular según configuración; no prometer en vanilla. Mantener separación entre servicio, emergencia y transporte. |
| P101.32 | Edificio requerido | Peaje funcional necesita edificio; network sola no cobra. |
| P101.33 | Sí | Parking paralelo funcional E/B/S/T; no cambia prohibición de paradas de transporte fuera de Ground. |
| P101.34 | Sí | Peatones y bicicletas funcionales E/B/S/T según compatibilidad del diseño. |
| P101.35 | No | PW=0 no admitido E/B/T. Respuesta a pregunta compuesta: no acredita transición con W/PW diferentes; mantener variación local aprobada P79–86 y compatibilidad de nodos por candidato, sin afirmar que toda transición funciona. |
| P101.36 | No | No atribuir a barreras/muros independientes o integrados funciones físicas autónomas. Si carretera tiene noise barrier, editar parámetros acústicos en network. No inferir reducción cuantificada por malla ni excavación por muro independiente. |

## Política de inclusión
El núcleo Vanilla Edition no exige mods. Diseños utilizables nativamente cuya función especial requiere TM:PE pueden ser candidatos con esa limitación explícita; no promocionar la función como nativa. Si la función esencial depende del mod, no clasificar como funcionalmente completo en el núcleo. Representaciones visuales se identifican como tales; no generar por defecto las excluidas. Los casos condicionados requieren condiciones y evidencia por candidato, no inferir compatibilidad universal. P100: indicar DLC específicos por asset, incluidos los de edificios requeridos, distinguiendo autoría y uso; desconocido no equivale a ninguno. No asignar DLC faltante por conjetura. P101.13: la trayectoria mantiene su offset transversal sin serpentear dentro de segmento recto o curvo. P101.35: PW debe ser positivo en todos los niveles; no fijar mínimo numérico nuevo E/B/T. P101.36: ruido como parámetro de la network. Esta resolución prevalece sobre incertidumbres y formulaciones previas de los mismos comportamientos; conservar documentación original como histórica.

No se certifican assets concretos ni conexiones, DLC finales, geometría definitiva o parámetros de AI. Sin nueva fase de pruebas del editor.
