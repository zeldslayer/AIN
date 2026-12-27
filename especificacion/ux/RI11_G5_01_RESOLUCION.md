# RI11-G5-01

RI11-G5-01 A-R2, B-R2, C-R2 y D-R2 ratificadas y materializadas. 96 P + 31 D = 127/129 levantadas para planificación (98,45 %). G6: CV-11 y CV-12 pendientes. 129 obligaciones vigentes, 0 aceptaciones funcionales. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; G6, RI-13 e implementación no iniciados. Registro vigente exclusivo: especificacion/ux/RI11_G5_01_VIGENTE.json. Los apuntadores anteriores son históricos. C01 retrospectivo, sin presellado; no repetir preguntas. G6-11/12 interpretados como G5-11/12 según ratificación R2. No pruebas de juego.

A — Capacidad sin ID 07E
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

B — Capacidad sin ID 25B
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

C — Capacidad sin ID 25C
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

D — Capacidad sin ID 25D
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

Las condiciones originales y evidencia faltante permanecen en cada fila del registro vigente. Las parejas gráficas nativas pendientes no se fabrican.
