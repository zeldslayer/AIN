# CONTRATO VISUAL — revisión documental parcial

Fuente: INICIO_WF_UX_08.md, síntesis de decisiones ratificadas según traspaso. No es transcripción. Si surge conflicto con originales, registrar corrección y no resolver silenciosamente.

X transversal, Y longitudinal, Z vertical; sección XZ, planta XY y perfil YZ. El cambio es documental: no se renombra código, payload ni fixtures. Referencias verticales nativas de props se mapean explícitamente y no se reinterpretan por mera sustitución de caracteres. No hay HEX aprobados, orientación de signos completa ni prototipo nuevo. CV son identificadores recuperados como síntesis, pendientes de cotejo literal.

## P100–132
100 cuatro representaciones técnica/funcional/producción/presentación; 101 componentes gráficos compartidos sin motor único; 102 convención original corregida por usuario y P122: X transversal, Y longitudinal, Z vertical; 103 orígenes/referencias explícitos; 104 vistas por familia; 105 distinguir físico/funcional/mesh/envolventes; 106 16 capas; 107 cuatro niveles cotas; 108 precisión visual independiente; 109 selección sincronizada; 110 zoom/pan/encuadre/cuadrícula/escala; 111 exageración vertical identificada; 112 paleta semántica con colores de calzadas; 113 símbolos vectoriales reconocibles; 114 no depender solo color; 115 diferencias entre elevaciones; 116 formatos thumbnail 109×100 y tooltip 492×147; 117 composiciones independientes; 118 plantillas cinco familias; 119 revisión origen; 120 CV01–14; 121 proteger AIN-03. 122 ejes definitivos X/Y/Z; 123 paletas material/función/técnica/interfaz; 124 referencia materiales reales y Vanilla; 125 variantes regionales; 126 Material Symbols preferente; 127 bibliotecas complementarias; 128 símbolos propios; 129 separar iconos UI/símbolos técnicos/siluetas/presentación; 130 SVG local preferente; 131 procedencia/licencia/versión; 132 prototipos reales para evaluar paleta y legibilidad. No hay HEX definitivos ni prototipos aprobados. XZ sección, XY planta, YZ perfil; orientación/signos/orígenes concretos aún por definir. Capas: Physical Geometry, Functional Geometry, Mesh Geometry, Dimensions, Coordinates, Direction, Props & Trees, Markings, Terrain, Water, Collision Envelope, Water Blocking, Structures, Reference, Diagnostics, Selection. Cotas D1 general, D2 componentes, D3 funcional, D4 producción.
CV01–14 (síntesis): cotas exactas; escala; referencias; físico/funcional distinguibles; no mesh ficticio; selección sincronizada; no datos no aplicables ficticios; desconocido no cero; exageración no altera datos; diagnósticos no solo color; legibilidad thumbnail nativo; legibilidad tooltip nativo; revisión origen; especificidad familia. Recuperar redacción original antes de publicación.


## Complemento documental de decisiones originales

Fuente y ratificaciones: [cotejo P23–P195](COTEJO_P23_P195.md). Las precisiones de vigencia prevalecen sobre la propuesta histórica; no implican verificación técnica.

- P100: Diferenciar representación técnica, funcional, de producción y de presentación.
- P101: Compartir componentes gráficos sin compartir obligatoriamente los motores geométricos.
- P102: Utilizar X transversal, Y vertical y Z longitudinal como convención interna. **Precisión:** Propuesta original sustituida por respuesta 05166 y P122: X transversal, Y longitudinal, Z vertical.
- P103: Identificar explícitamente los orígenes y referencias de coordenadas.
- P104: Disponer de vistas especializadas según cada familia.
- P105: Diferenciar geometría física, funcional, mesh y envolventes de comportamiento.
- P106: Incorporar las 16 capas gráficas propuestas según su aplicabilidad.
- P107: Organizar las cotas en cuatro niveles de detalle.
- P108: Permitir configurar la precisión visual sin alterar la precisión interna.
- P109: Mantener sincronizada la selección entre vistas, tabla e inspector.
- P110: Incorporar zoom, pan, encuadre, cuadrícula e indicador de escala.
- P111: Permitir exageración vertical identificada explícitamente.
- P112: Utilizar una paleta semántica adaptable a los temas de interfaz. **Precisión:** Respuesta 05166 añade mejorar paleta con colores de calzadas; P123–132 desarrollan; no HEX aprobados.
- P113: Utilizar símbolos vectoriales reconocibles en lugar de cajas genéricas.
- P114: No depender exclusivamente del color para comunicar estados.
- P115: Representar las diferencias entre elevaciones mediante estados visuales.
- P116: Mantener los formatos de thumbnail y tooltip previamente establecidos.
- P117: Utilizar composiciones independientes para vistas técnicas, thumbnails y tooltips.
- P118: Diseñar plantillas visuales específicas para las cinco familias.
- P119: Vincular los recursos visuales a la revisión de origen del candidato.
- P120: Adoptar los criterios CV-01–CV-14 como base de aceptación visual.
- P121: Mantener protegido el alcance de AIN-03 según §11.
- P122: Adoptar definitivamente X transversal, Y longitudinal y Z vertical.
- P123: Separar las paletas de materiales, funciones, representación técnica e interfaz.
- P124: Utilizar colores representativos de materiales reales y superficies Vanilla como referencia.
- P125: Permitir variaciones cromáticas según los perfiles regionales.
- P126: Utilizar Material Symbols como biblioteca preferente de iconos generales.
- P127: Permitir bibliotecas externas complementarias cuando aporten símbolos adecuados.
- P128: Crear símbolos propios para elementos especializados de AIN.
- P129: Diferenciar iconos de interfaz, símbolos técnicos, siluetas físicas y símbolos de presentación.
- P130: Utilizar SVG como formato preferente y distribuir los recursos localmente.
- P131: Registrar procedencia, licencia y versión de los recursos gráficos.
- P132: Evaluar la paleta definitiva y la legibilidad mediante prototipos gráficos reales.

## Incorporación literal y aceptación CV
Los criterios originales y casos propuestos vigentes se incorporan por referencia normativa a [COTEJO_CV_CP_RI_047.md](COTEJO_CV_CP_RI_047.md). Sustituye el estado anterior de recuperación literal pendiente; no certifica pruebas ni modifica AIN-03.

## RI-11/S1.2 — condiciones explícitas de aceptación

Las obligaciones P100, P101, P103, P104, P105, P106, P107, P108, P109, P110, P111, P113, P114, P116, P118, P122 conservan autoridad ratificada y se incorporan a los criterios correspondientes mediante [RI11_S1_2_CRITERIOS.md](RI11_S1_2_CRITERIOS.md). Este complemento documenta aceptación futura, no cumplimiento ni nueva obligación. Mantener precedencias, alcance y gates.

## RI-11/S1.3 — condiciones de aceptación

P115, P117, P123, P124, P125, P126, P127, P128, P129, P130 se incorporan mediante [anexo S1.3](RI11_S1_3_CRITERIOS.md), sin alterar autoridad ni declarar ejecución.


## RI-11/S1.4 — disposición técnica

- P132: [condición y evidencia pendiente](RI11_S1_4_RESERVAS_TECNICAS.md#p132).


## RI-11/S1.6 — aplicación normativa vigente

Aplicar exclusivamente en el ámbito indicado; las formulaciones históricas incompatibles no son criterios operativos. Registro individual: `especificacion/ux/RI11_S1_6_PROPAGACION_VIGENTE.md`. No sustituye la consolidación S1.7 ni acredita pruebas de producto.

- **S16-01 (P12/P102 → P122, 05166):** X transversal, Y longitudinal, Z vertical; XZ sección, XY planta, YZ perfil. En referencias geométricas históricas Y0 significa Z0; conservar magnitudes, no convertir offsets nativos, raw XYZ, ejes OBJ ni código. No acreditar aceptación geométrica.
- **S16-06 (P101.13 histórica):** Ciclovía central en mediana: segmento recto o curvo sin serpenteo, conservando offset. La antigua limitación solo rectas no es gate; no acreditar nodos, conexiones ni motor.
