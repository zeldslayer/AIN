# Cambios propuestos de dependencias

El tracker original queda intacto. Las nuevas aristas son decisiones de organización propuestas en esta sesión, no nueva ratificación. Se retira la dependencia de curaduría/transporte para identidad, de Slope/Tunnel para biblioteca de recursos y de editores auxiliares para lanes viales. El compositor de imágenes viales es reutilizado por auxiliares; vistas/exportación integral pueden esperar familias solo al integrar. AIN-32 reúne todas las unidades.

| Unidad | Antes | Propuesta |
|---|---|---|
| AIN-01 | — | — |
| AIN-02 | AIN-01 | AIN-01 |
| AIN-03 | AIN-02 | AIN-02 |
| AIN-04 | AIN-03 | AIN-03, AIN-S01, AIN-S03, AIN-S04 |
| AIN-05 | AIN-03 | AIN-03, AIN-S01, AIN-S03, AIN-S04 |
| AIN-06 | AIN-03 | AIN-03, AIN-S01, AIN-S04 |
| AIN-07 | AIN-03 | padre no ejecutable |
| AIN-08 | AIN-05, AIN-06, AIN-07 | padre no ejecutable |
| AIN-09 | AIN-08 | AIN-08A, AIN-08C, AIN-S04 |
| AIN-10 | AIN-09, AIN-04 | AIN-09, AIN-04 |
| AIN-11 | AIN-09 | AIN-09 |
| AIN-12 | AIN-09 | padre no ejecutable |
| AIN-13 | AIN-10, AIN-11, AIN-12 | AIN-10, AIN-11, AIN-12A, AIN-12B, AIN-12C |
| AIN-14 | AIN-08 | AIN-08A |
| AIN-15 | AIN-10, AIN-14 | AIN-10, AIN-14 |
| AIN-16 | AIN-08 | AIN-S02, AIN-08A |
| AIN-17 | AIN-15 | AIN-S01 |
| AIN-18 | AIN-13, AIN-17 | AIN-17, AIN-13, AIN-15, AIN-07B, AIN-07C, AIN-07D, AIN-07E |
| AIN-19 | AIN-11 | padre no ejecutable |
| AIN-20 | AIN-18, AIN-19, AIN-16 | AIN-18, AIN-19F, AIN-16 |
| AIN-21 | AIN-16, AIN-19, AIN-18 | padre no ejecutable |
| AIN-22 | AIN-08 | padre no ejecutable |
| AIN-23 | AIN-18, AIN-19, AIN-22 | AIN-22A, AIN-19F, AIN-17 |
| AIN-24 | AIN-23 | AIN-23 |
| AIN-25 | AIN-23 | padre no ejecutable |
| AIN-26 | AIN-20, AIN-21, AIN-24, AIN-25 | padre no ejecutable |
| AIN-27 | AIN-26 | AIN-26A, AIN-S02 |
| AIN-28 | AIN-26 | AIN-26A, AIN-21A |
| AIN-29 | AIN-28 | AIN-28, AIN-S03 |
| AIN-30 | AIN-26 | padre no ejecutable |
| AIN-31 | AIN-27, AIN-29, AIN-30 | AIN-27, AIN-29, AIN-30C, AIN-20, AIN-22C, AIN-26C |
| AIN-32 | AIN-31 | AIN-31, AIN-18, AIN-08D, AIN-12B, AIN-19G, AIN-S06 |

Ver DEPENDENCIAS.json para hijos y servicios. La descomposición por capacidad no elimina gates de evidencia nativa. No construir servicios completos antes de uso.
