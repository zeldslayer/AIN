# RI11-G4-01 — Resolución ratificada

96 P + 27 D = 123/129 levantadas para planificación. Seis D vigentes (G5: 4; G6: 2). 129 obligaciones, cero aceptaciones funcionales.

## US-038 — RI11-G4-01/A-R2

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

Obligación residual: AIN-10: documentar por nivel donante, estructura, tablero y rodadura; verificar evidencia individual para madera, distinguir apariencia _d de composición física, compatibilidad visual de pilares y donante explícito S/T.

## US-043 — RI11-G4-01/B-R2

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

Obligación residual: AIN-12C: identificar donante/configuración, dimensiones, niveles, gálibos y procedencia; verificar en entorno externo concreto la superposición manual; cotejar AIN-11 y AT-10, sin automatizar segunda Network.

B02 sustituida por B02-R2. La apariencia de madera en Gravel Road E/B y el uso de herramientas externas se basan en confirmación del propietario, no en pruebas nuevas. C01: las dos propuestas se recuperan retrospectivamente; no se realizó checkpoint previo a preguntar. No declarar presellado. La evidencia histórica y las obligaciones de aceptación se conservan. No se inicia G5, RI-13 ni implementación.
