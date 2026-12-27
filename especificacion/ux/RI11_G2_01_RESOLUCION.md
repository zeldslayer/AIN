# G2 ratificada
96 P + 25 D = 121/129. 8 D vigentes. 129 obligaciones, cero aceptación funcional.

RC-055: RI11-G2-01/A — RC-055: ¿Ratificas configurar sentido principal y excepciones por carril, separando Direction/FinalDirection, tipos y categorías de vehículos, y representación geométrica? Mantener el contraflujo ciclista en lane propio, preservar datos del donante y no invertir la malla por la sola dirección del carril; verificar permiso y circulación, incluidos contextos LHT/RHT, en AIN-08A. Recomiendo levantar D para planificación.
Residual: Verificar permisos y circulación LHT/RHT, categorías, sentido y malla.

US-048: RI11-G2-01/B — US-048: ¿Ratificas tratar Medium Road Tram Ground lanes 2/3 (Stop Offset 0, Center Platform true) y lane 10 (0, false) como antecedentes contextuales, sin generalizarlos? Paradas configurables solo en Ground; no heredar a E/B/S/T. Conservar valores raw importados, documentar diferencias y no imputar campos ausentes; verificar evidencia por prefab/lane en AIN-10. Recomiendo levantar D para planificación.
Residual: Verificar evidencia por prefab/lane y revisión; no heredar paradas.

P101.02: RI11-G2-01/C — P101.02: ¿Ratificas que la calle peatonal de Plazas & Promenades permite la excepción de emergencia, pero no acceso general de automóviles; transporte únicamente en variantes específicas y servicios/política distrital tratados por separado? Mantener comprobación de variante, política, categorías y circulación en AIN-15, sin extrapolar TM:PE a vanilla. Recomiendo levantar D para planificación.
Residual: Verificar variante, política, categorías y circulación.

P101.18: RI11-G2-01/D — P101.18: ¿Ratificas admitir bus+bicicleta en un mismo carril únicamente como combinación condicionada a soporte acreditado, sin equipararlo a coexistencia de carriles separados ni prometer permiso por categoría visible? Si no hay evidencia, preferir carriles separados y conservar el compartido como no verificado; AIN-14 debe verificar categorías, tipos, geometría y circulación. Recomiendo levantar D para planificación con esta condición; si conoces las condiciones nativas exactas, indícalas.
Residual: Verificar categorías, tipos, geometría y circulación; compartido condicionado.

P101.23: RI11-G2-01/E — P101.23: ¿Ratificas registrar Taxi Stand de After Dark como referencia de DLC para la parada especializada, tratada como edificio independiente de la carretera, sin convertirlo en dependencia universal de redes con taxis? AIN-15 conservará identificación del edificio concreto, revisión, asignación y prueba funcional como aceptación pendiente. Recomiendo levantar D para planificación.
Residual: Identificar edificio, revisión, asignación y prueba funcional.

P101.26: La compatibilidad del modelo del vehículo con la plataforma BRT no constituye un requisito funcional.
Las puertas no constituyen entidades funcionales del vehículo que condicionen el embarque o desembarque.
No se exigirá compatibilidad entre el lado de las puertas y la posición del andén.
No se exigirán modelos vehiculares específicos ni puertas bilaterales.
La orientación visual del vehículo respecto al andén será una consideración estética, no una restricción funcional.
AIN-15 conservará la obligación de verificar la configuración de carriles, las paradas, la conectividad peatonal y el funcionamiento del embarque y desembarque.
Residual: Verificar configuración de carriles, paradas, conectividad peatonal y embarque/desembarque; sin requisito de modelo o puertas.

F original sustituida exclusivamente en requisito de modelo/puertas; antecedentes históricos intactos. F-R2 registrado retrospectivamente, no presellado. Sin pruebas de juego.
