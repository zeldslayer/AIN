# Propagación RI-11 — G2/G4/G5/G6

Estado único: G6, 129/129 reservas levantadas para planificación; 129 obligaciones vigentes, cero aceptaciones funcionales. No cierre RI-11, no RI-13 ni implementación.

Autoridad: registros ratificados G2, G4, G5, G6. La presente consolidación no crea decisiones ni altera propietarios, grafo o estados. Las resoluciones anteriores siguen vigentes en su ámbito; el estado histórico no reabre reservas.

## Excepciones expresas

- RI11-G2-01/F-R2: sin requisito funcional de modelo ni lado de puertas; orientación visual estética; verificar carriles, paradas, conectividad peatonal y embarque/desembarque. Conservar bahía/carril adyacente, sin sobrepaso dinámico en el mismo lane y COSAC genérico.

- RI11-G6-01/B05.2-R3: thumbnail: sin velocidad; tooltip: indicadores laterales de velocidad por calzada permitidos; sin cotas, capas de diagnóstico, cuadrículas, advertencias ni etiquetas textuales adicionales de elevación. Conservar semántica, tamaños, transparencia y casos de aceptación; no fijar estilo, valores ni posición exacta.

## Propagación RI-11 — Capacidad sin ID 07E

Propietario: AIN-07E. Ratificación: RI11-G5-01/A-R2. Levantada exclusivamente para planificación.

- A01: Mantener un editor independiente para Fence.

- A02: No imponer las reglas geométricas propias de las carreteras.

- A03: Diferenciar ancho nominal, espesor físico y altura geométrica.

- A04: No interpretar Max Height como altura física de la cerca.

- A05: Contemplar paneles, postes y extremos según el donante.

- A06: No imponer universalmente el shader Fence.

- A07: Mantener la verificación geométrica y funcional en AIN-07E.

- A08: Admitir cualquier shader compatible con la Network.

- A09: Contemplar postes mediante Props con separación simétrica.

- A10: Limitar la composición geométrica de Fence a segmentos, sin nodos.

- A11: Permitir adaptación a la pendiente del terreno.

- A12: Diferenciar los elementos incorporados a la malla de los Props independientes.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Export versionado con definición y unidad específica por propiedad Fence, geometría real y recursos/transformaciones; medición de altura, espesor, postes y extremos, contexto de terreno y colisión; contraste de los dos perfiles de shader.

Evidencia residual vigente: Export versionado con definición y unidad específica por propiedad Fence, geometría real y recursos/transformaciones; medición de altura, espesor, postes y extremos, contexto de terreno y colisión; contraste de los dos perfiles de shader.

Fuente ratificada: [resolución](RI11_G5_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — Capacidad sin ID 25B

Propietario: AIN-25B. Ratificación: RI11-G5-01/B-R2. Levantada exclusivamente para planificación.

- B01: Mantener un perfil propio para Flood Wall.

- B02: Diferenciar Land Side y Water Side.

- B03: Separar geometría visual, colisión y bloqueo de agua.

- B04: No interpretar los 40 m nominales como espesor físico del muro.

- B05: Mantener Water Block Offset como propiedad independiente.

- B06: No establecer Max Height + 0,5 como fórmula universal.

- B07: Conservar la verificación funcional y gráfica en AIN-25B.

- B08: Mantener Water Block Offset independiente de la altura física del muro.

- B09: Permitir modificaciones geométricas sin alterar las propiedades hidráulicas.

- B10: Respetar la asignación nativa de Land Side y Water Side.

- B11: No ofrecer inversión arbitraria de Land Side y Water Side como propiedad editable.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Donante y revisión, perfil físico acotado/orientado, captura de colisión y bloqueo de agua con Water Block Offset explícito, conversión de coordenada vertical nativa a Z interna documentada y pareja thumbnail/tooltip vinculada.

Evidencia residual vigente: Donante y revisión, perfil físico acotado/orientado, captura de colisión y bloqueo de agua con Water Block Offset explícito, conversión de coordenada vertical nativa a Z interna documentada y pareja thumbnail/tooltip vinculada.

Fuente ratificada: [resolución](RI11_G5_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — Capacidad sin ID 25C

Propietario: AIN-25C. Ratificación: RI11-G5-01/C-R2. Levantada exclusivamente para planificación.

- C01: Mantener un editor independiente para Canal.

- C02: Contemplar las familias normal y Wide.

- C03: Diferenciar ancho nominal, ancho físico y ancho de navegación.

- C04: Separar profundidad geométrica, depresión del terreno y bloqueo de agua.

- C05: No imponer igualdad universal entre Min Height y Water Block Offset.

- C06: Contemplar los carriles Ferry según el donante.

- C07: No interpretar automáticamente `canal-slope` como variante de elevación Slope.

- C08: No simular hidráulica dentro de AIN.

- C09: Mantener la verificación funcional y gráfica en AIN-25C.

- C10: Interpretar Min Height y Max Height como límites verticales de la Network.

- C11: Contemplar su intervención en el bloqueo de agua cuando Block Water esté activado.

- C12: Contemplar su intervención en las restricciones de proximidad vertical entre Networks.

- C13: No utilizar Min Height para calcular la profundidad de excavación.

- C14: Mantener Water Block Offset como propiedad editable independiente.

- C15: No ofrecer edición del ancho ni posición de los carriles Ferry.

- C16: Admitir canales funcionales sin carriles Ferry.

- C17: Diferenciar la funcionalidad hidráulica de la funcionalidad de transporte.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Export de Water Block Offset por donante, perfil y sección/longitud física con orientación y escala, fuente de terreno/agua y transición efectiva, evidencia de operación Ferry contextual y pareja gráfica nativa.

Evidencia residual vigente: Export de Water Block Offset por donante, perfil y sección/longitud física con orientación y escala, fuente de terreno/agua y transición efectiva, evidencia de operación Ferry contextual y pareja gráfica nativa.

Fuente ratificada: [resolución](RI11_G5_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — Capacidad sin ID 25D

Propietario: AIN-25D. Ratificación: RI11-G5-01/D-R2. Levantada exclusivamente para planificación.

- D01: Mantener thumbnail y tooltip como recursos independientes.

- D02: Vincular los recursos al donante y su revisión.

- D03: Diferenciar representación Main y LOD.

- D04: No reutilizar automáticamente representaciones viales.

- D05: No deducir la apariencia exclusivamente del nombre del material o shader.

- D06: Mostrar estado pendiente cuando falte evidencia gráfica.

- D07: Mantener la acreditación de recursos y apariencia en AIN-25D.

- D08: Utilizar el procedimiento común de creación de thumbnail y tooltip para Fence, Flood Wall y Canal.

- D09: No exigir un procedimiento exclusivo para cada familia.

- D10: Permitir recursos gráficos personalizados.

- D11: Diferir la acreditación de imágenes originales a los criterios de aceptación correspondientes.

- D12: No considerar la ausencia actual de imágenes como bloqueo de planificación.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Pareja nativa thumbnail 109×100 y tooltip 492×147 con nombre/revisión, capturas y geometría acotada de paneles, postes y extremos, procedencia de material/colores; separar Main/LOD y vistas.

Evidencia residual vigente: Pareja nativa thumbnail 109×100 y tooltip 492×147 con nombre/revisión, capturas y geometría acotada de paneles, postes y extremos, procedencia de material/colores; separar Main/LOD y vistas.

Fuente ratificada: [resolución](RI11_G5_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — RC-055

Propietario: AIN-08A. Ratificación: RI11-G2-01/A. Levantada exclusivamente para planificación.

RI11-G2-01/A — RC-055: ¿Ratificas configurar sentido principal y excepciones por carril, separando Direction/FinalDirection, tipos y categorías de vehículos, y representación geométrica? Mantener el contraflujo ciclista en lane propio, preservar datos del donante y no invertir la malla por la sola dirección del carril; verificar permiso y circulación, incluidos contextos LHT/RHT, en AIN-08A. Recomiendo levantar D para planificación.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Export de selectores con categorías concretas por lane y AI/build, sentido principal funcional y excepción, contexto LHT/RHT, prueba de circulación/permiso y que representación no muta mesh.

Evidencia residual vigente: Verificar permisos y circulación LHT/RHT, categorías, sentido y malla.

Fuente ratificada: [resolución](RI11_G2_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — US-048

Propietario: AIN-10. Ratificación: RI11-G2-01/B. Levantada exclusivamente para planificación.

RI11-G2-01/B — US-048: ¿Ratificas tratar Medium Road Tram Ground lanes 2/3 (Stop Offset 0, Center Platform true) y lane 10 (0, false) como antecedentes contextuales, sin generalizarlos? Paradas configurables solo en Ground; no heredar a E/B/S/T. Conservar valores raw importados, documentar diferencias y no imputar campos ausentes; verificar evidencia por prefab/lane en AIN-10. Recomiendo levantar D para planificación.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Capturas originales o export versionado de StopOffset/CenterPlatform de esos lanes, revisión y nivel; no extender 0/true a otros ni paradas a E/B/S/T.

Evidencia residual vigente: Verificar evidencia por prefab/lane y revisión; no heredar paradas.

Fuente ratificada: [resolución](RI11_G2_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — P101.02

Propietario: AIN-15. Ratificación: RI11-G2-01/C. Levantada exclusivamente para planificación.

RI11-G2-01/C — P101.02: ¿Ratificas que la calle peatonal de Plazas & Promenades permite la excepción de emergencia, pero no acceso general de automóviles; transporte únicamente en variantes específicas y servicios/política distrital tratados por separado? Mantener comprobación de variante, política, categorías y circulación en AIN-15, sin extrapolar TM:PE a vanilla. Recomiendo levantar D para planificación.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Identificar variante, DLC, área y política, categorías y prueba comparativa emergencia vs coche ordinario, dejando servicios y transporte como contextos separados.

Evidencia residual vigente: Verificar variante, política, categorías y circulación.

Fuente ratificada: [resolución](RI11_G2_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — P101.18

Propietario: AIN-14. Ratificación: RI11-G2-01/D. Levantada exclusivamente para planificación.

RI11-G2-01/D — P101.18: ¿Ratificas admitir bus+bicicleta en un mismo carril únicamente como combinación condicionada a soporte acreditado, sin equipararlo a coexistencia de carriles separados ni prometer permiso por categoría visible? Si no hay evidencia, preferir carriles separados y conservar el compartido como no verificado; AIN-14 debe verificar categorías, tipos, geometría y circulación. Recomiendo levantar D para planificación con esta condición; si conoces las condiciones nativas exactas, indícalas.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Capturas de categorías completas por lane, AI/revisión, separación o coincidencia real de geometría, condiciones y circulación Bus/Bicycle vs coche general.

Evidencia residual vigente: Verificar categorías, tipos, geometría y circulación; compartido condicionado.

Fuente ratificada: [resolución](RI11_G2_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — P101.23

Propietario: AIN-15. Ratificación: RI11-G2-01/E. Levantada exclusivamente para planificación.

RI11-G2-01/E — P101.23: ¿Ratificas registrar Taxi Stand de After Dark como referencia de DLC para la parada especializada, tratada como edificio independiente de la carretera, sin convertirlo en dependencia universal de redes con taxis? AIN-15 conservará identificación del edificio concreto, revisión, asignación y prueba funcional como aceptación pendiente. Recomiendo levantar D para planificación.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Identificar prefab concreto de edificio, fuente de DLC y revisión; asociación/ubicación a candidato y evidencia de que es parada funcional no parking/road.

Evidencia residual vigente: Identificar edificio, revisión, asignación y prueba funcional.

Fuente ratificada: [resolución](RI11_G2_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — P101.26

Propietario: AIN-15. Ratificación: RI11-G2-01/F-R2. Levantada exclusivamente para planificación.

La compatibilidad del modelo del vehículo con la plataforma BRT no constituye un requisito funcional.
Las puertas no constituyen entidades funcionales del vehículo que condicionen el embarque o desembarque.
No se exigirá compatibilidad entre el lado de las puertas y la posición del andén.
No se exigirán modelos vehiculares específicos ni puertas bilaterales.
La orientación visual del vehículo respecto al andén será una consideración estética, no una restricción funcional.
AIN-15 conservará la obligación de verificar la configuración de carriles, las paradas, la conectividad peatonal y el funcionamiento del embarque y desembarque.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Identificar modelo bus concreto, revisión, LHT/RHT, orientación/posición de puertas y andén, evidencia de embarque/desembarque correcto, ruta peatonal.

Evidencia residual vigente: Verificar configuración de carriles, paradas, conectividad peatonal y embarque/desembarque; sin requisito de modelo o puertas.

Fuente ratificada: [resolución](RI11_G2_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — US-038

Propietario: AIN-10. Ratificación: RI11-G4-01/A-R2. Levantada exclusivamente para planificación.

- A01: Identificar los donantes individualmente para cada elevación.

- A02: Diferenciar material estructural, tablero y superficie de rodadura.

- A03: Admitir madera como material candidato para Elevated y Bridge.

- A04: No extrapolar automáticamente los materiales de Ground a otras elevaciones.

- A05: Exigir donantes explícitos para configuraciones excepcionales Slope y Tunnel.

- A06: No inferir la composición física exclusivamente del shader o nombre del material.

- A07: Conservar la comprobación individual de donantes y materiales en AIN-10.

- A08: La apariencia visual del material estructural estará determinada por la textura `_d`, sin atribuirle propiedades físicas no acreditadas.

- A09: Permitir reutilizar pilares entre Elevated y Bridge cuando sean visualmente compatibles.

- A10: No exigir pilares exclusivos para cada elevación.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Registrar por nivel material físico de estructura, tablero y rodadura con fuente del donante y observación contextual. Requerir donante explícito para S/T y evidencia individual para madera.

Evidencia residual vigente: AIN-10: documentar por nivel donante, estructura, tablero y rodadura; verificar evidencia individual para madera, distinguir apariencia _d de composición física, compatibilidad visual de pilares y donante explícito S/T.

Fuente ratificada: [resolución](RI11_G4_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — US-043

Propietario: AIN-12C. Ratificación: RI11-G4-01/B-R2. Levantada exclusivamente para planificación.

- B01: Diferenciar Double Length de Double Decker.

- B03: Identificar donante, dimensiones, niveles y gálibos.

- B04: Registrar la procedencia vanilla, DLC o dependencia externa.

- B05: No generar automáticamente una segunda Network al seleccionar el apoyo.

- B06: No imponer Bending=False universalmente.

- B07: Mantener la comprobación funcional en AIN-12C, cotejada con AIN-11 y AT-10.

- B02-R2: Admitir Double Decker como configuración opcional dependiente de mods externos.

- B08: No presentar Double Decker como funcionalidad nativa de Vanilla Edition.

- B09: La colocación de la segunda Network será manual y externa a AIN.

- B10: Registrar Precision Engineering y Network Anarchy como referencias de herramientas externas, sin convertirlas en dependencias obligatorias de AIN.

- B11: No automatizar la colocación, alineación ni conexión de la segunda Network.

- B12: Mantener la verificación funcional de configuraciones Double Decker condicionada a su entorno de ejecución.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Identificar un apoyo Double Decker concreto y configuración, dimensiones y gálibos, procedencia y dependencia mod para superposición funcional. Cotejar AT-10 con AIN-11 y mantener la generación de segunda red fuera del criterio.

Evidencia residual vigente: AIN-12C: identificar donante/configuración, dimensiones, niveles, gálibos y procedencia; verificar en entorno externo concreto la superposición manual; cotejar AIN-11 y AT-10, sin automatizar segunda Network.

Fuente ratificada: [resolución](RI11_G4_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — CV-11

Propietario: AIN-23. Ratificación: RI11-G6-01/A. Levantada exclusivamente para planificación.

- A01: Mantener resolución nativa de 109 × 100 px.
- A02: Mantener composición axonométrica independiente.
- A03: Preservar transparencia conforme a AT-18.
- A04: Utilizar plantillas específicas por familia de Network.
- A05: Preservar los atributos semánticos y distintivos aplicables establecidos en el contrato visual.
- A06: Vincular cada imagen a su revisión de origen.
- A07: Mantener independientes la identidad gráfica y la geometría de la Network.
- A08: No fijar todavía colores HEX definitivos.
- A09: Inspeccionar los prototipos a resolución nativa durante AIN-23.
- A10: Registrar los elementos reconocibles y los conflictos gráficos, sin inventar umbrales cuantitativos.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Prototipo real 109×100 identificado; reconocimiento y conflictos

Evidencia residual vigente: Prototipo real 109×100 identificado; reconocimiento y conflictos

Fuente ratificada: [resolución](RI11_G6_01_RESOLUCION.md). No hay aceptación funcional.

## Propagación RI-11 — CV-12

Propietario: AIN-24. Ratificación: RI11-G6-01/B con B05.2-R3. Levantada exclusivamente para planificación.

- B01: Mantener resolución nativa de 492 × 147 px.
- B02: Conservar las composiciones frontal y planta corta alineadas.
- B03: Mantener independencia respecto del thumbnail y la vista técnica.
- B04: Preservar orden, anchuras relativas, dirección, función y separadores físicos.
- B06: Permitir agrupación únicamente de carriles contiguos homogéneos, conservando conteo y dirección.
- B07: No modificar dimensiones físicas para encajar la representación.
- B08: No ocultar atributos obligatorios para resolver conflictos de densidad.
- B09: Diagnosticar los conflictos gráficos cuando la representación no resulte legible.
- B10: No imponer una densidad máxima de carriles sin ratificación.
- B11: Verificar prototipos reales a resolución nativa durante AIN-24.
- B12: Preservar íntegramente AT-18, AT-19 y US-078.

### B05-R2 con B05.2-R3 (sustituye B05 original)
- B05.1: No incorporar al tooltip capas de diagnóstico técnico, cotas, cuadrículas ni advertencias de validación.
- B05.2-R3: Permitir indicadores de velocidad situados lateralmente respecto de la carretera, representando la velocidad de la calzada correspondiente.
- B05.3: No incorporar etiquetas textuales adicionales de elevación.
- B05.4: Preservar flechas, marcas viales, vehículos, señalización y demás elementos gráficos necesarios para identificar la Network.
- B05.5: Mantener disponible la información técnica excluida en las vistas correspondientes de AIN.
- B05.6: No confundir las capas informativas adicionales con los elementos propios de la representación gráfica de la Network.

La excepción de velocidad prevalece sobre la prohibición histórica de velocidad en CV-12; no modifica las restantes obligaciones. Casos obligatorios: 2+3/3+2, césped/árbol, tranvía compartido/reservado, 6+6. Prototipos reales identificados por revisión, inspección nativa y registro de conflictos pendientes. Sin pruebas de juego. No se fija posición exacta, estilo ni valores de velocidad. C01 retrospectivo; redacción R3 normalizada de la respuesta literal, no nueva ratificación.

Antecedente histórico (la parte expresamente sustituida no es criterio operativo): Prototipo real 492×147 identificado; atributos y conflictos en casos densos

Evidencia residual vigente: Prototipo real 492×147 identificado; atributos y conflictos en casos densos

Fuente ratificada: [resolución](RI11_G6_01_RESOLUCION.md). No hay aceptación funcional.
