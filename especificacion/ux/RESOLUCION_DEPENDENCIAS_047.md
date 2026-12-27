# Resolución individual de 47 caminos alternativos
Propuesta: conservar contratos directos salvo ratificación. La necesidad de terminar el proveedor completo no se deduce del contrato.
| Consumidor | Proveedor | Contrato | Clase propuesta | Disposición | Camino alternativo comprobado |
|---|---|---|---|---|---|
| AIN-04 | AIN-03 | Modelo de franjas y cotas para cabida zonable | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-03 → AIN-S01 → AIN-04 |
| AIN-05 | AIN-03 | Modelo de franjas y cotas para anchuras no zonables | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-03 → AIN-S01 → AIN-05 |
| AIN-06 | AIN-03 | Franjas y cotas para desniveles y materiales | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-03 → AIN-S01 → AIN-06 |
| AIN-22A | AIN-06 | Superficies y bordillos para representación física | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-06 → AIN-08A → AIN-08B → AIN-22A |
| AIN-32 | AIN-18 | Catálogo y decisiones P101 para aceptación integral | Integración | Conservar provisionalmente; interfaz por verificar | AIN-18 → AIN-20 → AIN-31 → AIN-32 |
| AIN-04 | AIN-S01 | Discriminador Roads y aplicabilidad W/PW | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S01 → AIN-S02 → AIN-S04 → AIN-04 |
| AIN-05 | AIN-S01 | Discriminador Roads y aplicabilidad de rampas | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S01 → AIN-S02 → AIN-S04 → AIN-05 |
| AIN-06 | AIN-S01 | Familia y aplicabilidad de superficies | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S01 → AIN-S02 → AIN-S04 → AIN-06 |
| AIN-S05 | AIN-S01 | Contexto de familia para paneles especializados | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S01 → AIN-S02 → AIN-S04 → AIN-S05 |
| AIN-19A | AIN-S01 | Familia y variante para inventario de recursos | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S01 → AIN-S02 → AIN-19A |
| AIN-21A | AIN-S01 | Familia para campos de ficha | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S01 → AIN-S02 → AIN-21A |
| AIN-16 | AIN-S02 | Unidades y procedencia de magnitudes económicas | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-08A → AIN-16 |
| AIN-27 | AIN-S02 | Diccionario para intercambio de parámetros | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-19A → AIN-26A → AIN-27 |
| AIN-07B | AIN-S02 | Propiedades nativas de Quays | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-S04 → AIN-S05 → AIN-07B |
| AIN-07C | AIN-S02 | Propiedades nativas de Flood Walls | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-S04 → AIN-S05 → AIN-07C |
| AIN-07D | AIN-S02 | Propiedades nativas de Canals | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-S04 → AIN-S05 → AIN-07D |
| AIN-07E | AIN-S02 | Propiedades nativas de Fences | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-S04 → AIN-S05 → AIN-07E |
| AIN-08A | AIN-S02 | Tipos y direcciones de Lane | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-S04 → AIN-05 → AIN-08A |
| AIN-08C | AIN-S02 | Flags y condiciones de colocación | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-08A → AIN-08C |
| AIN-08D | AIN-S02 | Propiedades contextuales del inspector | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-08A → AIN-08D |
| AIN-12A | AIN-S02 | Pillar y Middle Pillar nativos | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-S04 → AIN-09 → AIN-12A |
| AIN-12C | AIN-S02 | Parámetros estructurales nativos acreditados | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-12A → AIN-12C |
| AIN-19B | AIN-S02 | Flags Segment/Node | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-19A → AIN-19B |
| AIN-19C | AIN-S02 | Condiciones nativas de Props | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-19A → AIN-19C |
| AIN-19D | AIN-S02 | Nombres y parámetros de shader acreditados | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-19A → AIN-19D |
| AIN-21A | AIN-S02 | Unidades y nombres de ficha | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-S02 → AIN-16 → AIN-21A |
| AIN-29 | AIN-S03 | Atomicidad de importación, distinta de Undo/Redo | Integración | Conservar provisionalmente; interfaz por verificar | AIN-S03 → AIN-26A → AIN-28 → AIN-29 |
| AIN-S06 | AIN-S03 | Estado de edición recuperable, distinto de historial confirmado | Integración | Conservar provisionalmente; interfaz por verificar | AIN-S03 → AIN-S05 → AIN-S06 |
| AIN-08A | AIN-S03 | Mutación de Lane mediante transacción de editor | Integración | Conservar provisionalmente; interfaz por verificar | AIN-S03 → AIN-05 → AIN-08A |
| AIN-26A | AIN-S03 | Revisiones confirmadas, distintas de pila Undo/Redo | Integración | Conservar provisionalmente; interfaz por verificar | AIN-S03 → AIN-S06 → AIN-26A |
| AIN-09 | AIN-S04 | Diagnóstico de proyección y excepciones | Integración | Conservar provisionalmente; interfaz por verificar | AIN-S04 → AIN-05 → AIN-08A → AIN-09 |
| AIN-21B | AIN-S04 | Diagnóstico de recursos faltantes en preparación | Integración | Conservar provisionalmente; interfaz por verificar | AIN-S04 → AIN-S05 → AIN-08D → AIN-21A → AIN-21B |
| AIN-26B | AIN-S04 | Diagnóstico de obsolescencia | Integración | Conservar provisionalmente; interfaz por verificar | AIN-S04 → AIN-S05 → AIN-S06 → AIN-26A → AIN-26B |
| AIN-30A | AIN-S04 | Diagnóstico de preparación de diseño | Integración | Conservar provisionalmente; interfaz por verificar | AIN-S04 → AIN-21B → AIN-30A |
| AIN-22A | AIN-S05 | Selección y capas en vistas viales | Integración | Conservar provisionalmente; interfaz por verificar | AIN-S05 → AIN-08B → AIN-22A |
| AIN-22B | AIN-S05 | Selección y capas en vistas auxiliares | Integración | Conservar provisionalmente; interfaz por verificar | AIN-S05 → AIN-07B → AIN-22B |
| AIN-32 | AIN-S06 | Recuperación y preferencias en prueba integral | Integración | Conservar provisionalmente; interfaz por verificar | AIN-S06 → AIN-26A → AIN-27 → AIN-31 → AIN-32 |
| AIN-08C | AIN-07A | Identidad de biblioteca para colocación de Props | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-07A → AIN-08A → AIN-08C |
| AIN-09 | AIN-08A | Geometría funcional Lane para proyección | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-08A → AIN-08C → AIN-09 |
| AIN-32 | AIN-08D | Inspector en flujo integral | Integración | Conservar provisionalmente; interfaz por verificar | AIN-08D → AIN-21A → AIN-28 → AIN-29 → AIN-31 → AIN-32 |
| AIN-13 | AIN-12A | Huella y gálibo de apoyos en extremos | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-12A → AIN-12B → AIN-13 |
| AIN-32 | AIN-12B | Estructuras en prueba integral | Integración | Conservar provisionalmente; interfaz por verificar | AIN-12B → AIN-13 → AIN-18 → AIN-32 |
| AIN-19F | AIN-19A | Identidad de recurso para Markings | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-19A → AIN-19D → AIN-19F |
| AIN-25E | AIN-19A | Inventario para recursos visuales Props/Decals | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-19A → AIN-19F → AIN-23 → AIN-25E |
| AIN-19G | AIN-19D | Shader Profile para integridad de archivos | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-19D → AIN-19E → AIN-19G |
| AIN-32 | AIN-19G | Integridad de recursos en prueba integral | Integración | Conservar provisionalmente; interfaz por verificar | AIN-19G → AIN-21B → AIN-30A → AIN-30B → AIN-30C → AIN-31 → AIN-32 |
| AIN-31 | AIN-26C | Estado de regeneración para manifiesto de exportación | Funcional | Conservar provisionalmente; interfaz por verificar | AIN-26C → AIN-30C → AIN-31 |
