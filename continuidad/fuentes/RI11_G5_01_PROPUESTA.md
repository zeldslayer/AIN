RI11-G5-01/A
A01: Mantener un editor independiente para Fence.
A02: No imponer las reglas geométricas propias de las carreteras.
A03: Diferenciar ancho nominal, espesor físico y altura geométrica.
A04: No interpretar Max Height como altura física de la cerca.
A05: Contemplar paneles, postes y extremos según el donante.
A06: No imponer universalmente el shader Fence.
A07: Mantener la verificación geométrica y funcional en AIN-07E.
RI11-G5-01/B
B01: Mantener un perfil propio para Flood Wall.
B02: Diferenciar Land Side y Water Side.
B03: Separar geometría visual, colisión y bloqueo de agua.
B04: No interpretar los 40 m nominales como espesor físico del muro.
B05: Mantener Water Block Offset como propiedad independiente.
B06: No establecer Max Height + 0,5 como fórmula universal.
B07: Conservar la verificación funcional y gráfica en AIN-25B.
RI11-G5-01/C
C01: Mantener un editor independiente para Canal.
C02: Contemplar las familias normal y Wide.
C03: Diferenciar ancho nominal, ancho físico y ancho de navegación.
C04: Separar profundidad geométrica, depresión del terreno y bloqueo de agua.
C05: No imponer igualdad universal entre Min Height y Water Block Offset.
C06: Contemplar los carriles Ferry según el donante.
C07: No interpretar automáticamente `canal-slope` como variante de elevación Slope.
C08: No simular hidráulica dentro de AIN.
C09: Mantener la verificación funcional y gráfica en AIN-25C.
RI11-G5-01/D
D01: Mantener thumbnail y tooltip como recursos independientes.
D02: Vincular los recursos al donante y su revisión.
D03: Diferenciar representación Main y LOD.
D04: No reutilizar automáticamente representaciones viales.
D05: No deducir la apariencia exclusivamente del nombre del material o shader.
D06: Mostrar estado pendiente cuando falte evidencia gráfica.
D07: Mantener la acreditación de recursos y apariencia en AIN-25D.
G5-01 ¿Puede Fence utilizar cualquier shader compatible o existen restricciones específicas?
G5-02 ¿La separación de postes de Fence está determinada por la malla o existe una propiedad editable independiente?
G5-03 ¿Fence admite nodos o funciona exclusivamente mediante segmentos?
G5-04 ¿Fence puede seguir la pendiente del terreno?
G5-05 ¿Water Block Offset determina la altura de bloqueo del agua independientemente de la altura física de Flood Wall?
G5-06 ¿Puede Flood Wall utilizar una geometría visual completamente distinta sin alterar el bloqueo de agua, manteniendo sus propiedades?
G5-07 ¿Land Side y Water Side están determinados por la orientación de la Network?
G5-08 ¿Min Height determina la profundidad de la depresión del terreno en Canal?
G5-09 ¿Water Block Offset puede editarse independientemente de Min Height en Canal?
G5-10 ¿Pueden modificarse el ancho y posición de los carriles Ferry?
G5-11 ¿Puede existir un Canal funcional sin carriles Ferry?
G5-12 ¿Pueden crearse thumbnail y tooltip personalizados para estas tres familias mediante el mismo procedimiento utilizado para carreteras?
