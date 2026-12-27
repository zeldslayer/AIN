# RI-11/S1.3 — condiciones de aceptación documental

Autorización C01 RI11-S13. Se complementa el criterio de capacidad existente en Scope/Acceptance Tests, sin crear IDs ni reasignar propietarios. Cada unidad aplica exclusivamente su porción pertinente. No se declara prueba funcional ni se modifican gates, dependencias o estados. Los contratos y P ratificados son autoridad; DO complementa donde existe.

## P078
- Fuente P: COTEJO_P23_P195.md:107 — Catálogo común con filtros específicos de familia.
- Contrato: CONTRATO_UI_UX.md:28 — - P78: Catálogo común con filtros específicos de familia.
- DO: ### DO018 — Catálogo común (P78) (línea 119)
- Unidades existentes: AIN-17
- Condición de aceptación: Consultar catálogo común de las cinco familias con filtros específicos de propiedades aplicables; no imponer parámetros Roads a auxiliares.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P088
- Fuente P: COTEJO_P23_P195.md:125 — Diferenciar ausencia de tooltip, comportamiento desconocido y ausencia de efecto observado.
- Contrato: DICCIONARIO_NATIVO.md:19 — - P88: Diferenciar ausencia de tooltip, comportamiento desconocido y ausencia de efecto observado.
- DO: ### DO034 — Estados de conocimiento (P88) (línea 235)
- Unidades existentes: AIN-S02
- Condición de aceptación: Consultar tres casos: tooltip ausente, comportamiento desconocido y ausencia de efecto observado; distinguirlos sin inferir falta de función.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P089
- Fuente P: COTEJO_P23_P195.md:126 — Conservar valores de donantes para propiedades insuficientemente verificadas.
- Contrato: DICCIONARIO_NATIVO.md:20 — - P89: Conservar valores de donantes para propiedades insuficientemente verificadas.
- DO: ### DO035 — Valores de donantes (P89) (línea 241)
- Unidades existentes: AIN-S02, AIN-16
- Condición de aceptación: Ante propiedad insuficientemente verificada, conservar valor original del donante y su procedencia; no sustituirlo por valor arbitrario.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P090
- Fuente P: COTEJO_P23_P195.md:127 — Mantener enumeraciones nativas con agrupaciones visuales propias de AIN.
- Contrato: DICCIONARIO_NATIVO.md:21 — - P90: Mantener enumeraciones nativas con agrupaciones visuales propias de AIN.
- DO: ### DO036 — Enumeraciones nativas (P90) (línea 247)
- Unidades existentes: AIN-S02
- Condición de aceptación: Agrupar visualmente opciones sin alterar enumeración nativa, valores ni significado.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P091
- Fuente P: COTEJO_P23_P195.md:128 — Separar Native Network Tags de Catalog Tags.
- Contrato: DICCIONARIO_NATIVO.md:22 — - P91: Separar Native Network Tags de Catalog Tags.
- DO: ### DO037 — Clasificación de etiquetas (P91) (línea 253)
- Unidades existentes: AIN-S02
- Condición de aceptación: Consultar Native Network Tags y Catalog Tags como clasificaciones independientes, sin fusionarlas.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P093
- Fuente P: COTEJO_P23_P195.md:130 — Utilizar un diccionario común con interpretaciones específicas por AI, familia y elevación.
- Contrato: DICCIONARIO_NATIVO.md:24 — - P93: Utilizar un diccionario común con interpretaciones específicas por AI, familia y elevación.
- DO: ### DO039 — Diccionario contextual (P93) (línea 265)
- Unidades existentes: AIN-S02, AIN-21A
- Condición de aceptación: Consultar una propiedad desde diccionario común y ficha contextual; distinguir interpretación según AI, familia y elevación sin atribuir efectos no acreditados.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P094
- Fuente P: COTEJO_P23_P195.md:131 — Conservar las fuentes originales y su historial de correcciones.
- Contrato: DICCIONARIO_NATIVO.md:25 — - P94: Conservar las fuentes originales y su historial de correcciones.
- DO: ### DO040 — Trazabilidad de fuentes (P94) (línea 271)
- Unidades existentes: AIN-S02
- Condición de aceptación: Corregir una entrada conservando fuente original e historial de correcciones, sin sobrescribir evidencia histórica.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P095
- Fuente P: COTEJO_P23_P195.md:132 — Incorporar un registro independiente de Native Flags con sus descripciones y evidencia.
- Contrato: DICCIONARIO_NATIVO.md:26 — - P95: Incorporar un registro independiente de Native Flags con sus descripciones y evidencia.
- DO: ### DO041 — Native Flags (P95) (línea 277)
- Unidades existentes: AIN-S02
- Condición de aceptación: Consultar registro independiente Native Flags con descripción y evidencia disponible; no inventar valores binarios.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P096
- Fuente P: COTEJO_P23_P195.md:133 — Conservar las opciones nativas duplicadas o ambiguas hasta verificar su identidad interna.
- Contrato: DICCIONARIO_NATIVO.md:27 — - P96: Conservar las opciones nativas duplicadas o ambiguas hasta verificar su identidad interna.
- DO: ### DO042 — Opciones ambiguas (P96) (línea 283)
- Unidades existentes: AIN-S02
- Condición de aceptación: Conservar opciones duplicadas o ambiguas como entradas diferenciadas hasta verificar identidad interna; no fusionar por nombre.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P115
- Fuente P: COTEJO_P23_P195.md:160 — Representar las diferencias entre elevaciones mediante estados visuales.
- Contrato: CONTRATO_VISUAL.md:31 — - P115: Representar las diferencias entre elevaciones mediante estados visuales.
- DO: ### DO059 — Diferencias entre elevaciones (P115) (línea 395)
- Unidades existentes: AIN-22A, AIN-09
- Condición de aceptación: Comparar elevaciones mostrando diferencias mediante estados visuales según aplicabilidad; conservar proyección y datos originales.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P117
- Fuente P: COTEJO_P23_P195.md:162 — Utilizar composiciones independientes para vistas técnicas, thumbnails y tooltips.
- Contrato: CONTRATO_VISUAL.md:33 — - P117: Utilizar composiciones independientes para vistas técnicas, thumbnails y tooltips.
- DO: No se atribuye DO adicional; autoridad P ratificada.
- Unidades existentes: AIN-22A, AIN-22C, AIN-23, AIN-24
- Condición de aceptación: Verificar composiciones independientes de vista técnica, thumbnail y tooltip; preservar formatos y contratos respectivos, sin derivar obligatoriamente una composición de otra.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P123
- Fuente P: COTEJO_P23_P195.md:176 — Separar las paletas de materiales, funciones, representación técnica e interfaz.
- Contrato: CONTRATO_VISUAL.md:39 — - P123: Separar las paletas de materiales, funciones, representación técnica e interfaz.
- DO: ### DO063 — Separación de paletas (P123) (línea 431)
- Unidades existentes: AIN-S05
- Condición de aceptación: Distinguir paletas de materiales, funciones, representación técnica e interfaz; cambiar tema sin alterar significado de material o función.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P124
- Fuente P: COTEJO_P23_P195.md:177 — Utilizar colores representativos de materiales reales y superficies Vanilla como referencia.
- Contrato: CONTRATO_VISUAL.md:40 — - P124: Utilizar colores representativos de materiales reales y superficies Vanilla como referencia.
- DO: ### DO064 — Referencias cromáticas (P124) (línea 442)
- Unidades existentes: AIN-S05
- Condición de aceptación: Usar referencias de materiales reales y superficies Vanilla para colores representativos; no exigir equivalencia fotométrica ni HEX definitivos.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P125
- Fuente P: COTEJO_P23_P195.md:178 — Permitir variaciones cromáticas según los perfiles regionales.
- Contrato: CONTRATO_VISUAL.md:41 — - P125: Permitir variaciones cromáticas según los perfiles regionales.
- DO: ### DO065 — Variaciones regionales (P125) (línea 448)
- Unidades existentes: AIN-S05
- Condición de aceptación: Aplicar variación cromática regional sin modificar geometría ni propiedades funcionales.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P126
- Fuente P: COTEJO_P23_P195.md:179 — Utilizar Material Symbols como biblioteca preferente de iconos generales.
- Contrato: CONTRATO_VISUAL.md:42 — - P126: Utilizar Material Symbols como biblioteca preferente de iconos generales.
- DO: ### DO066 — Material Symbols (P126) (línea 454)
- Unidades existentes: AIN-S05
- Condición de aceptación: Usar Material Symbols como preferencia para iconos generales, no como exclusividad.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P127
- Fuente P: COTEJO_P23_P195.md:180 — Permitir bibliotecas externas complementarias cuando aporten símbolos adecuados.
- Contrato: CONTRATO_VISUAL.md:43 — - P127: Permitir bibliotecas externas complementarias cuando aporten símbolos adecuados.
- DO: ### DO067 — Bibliotecas complementarias (P127) (línea 460)
- Unidades existentes: AIN-S05
- Condición de aceptación: Admitir bibliotecas complementarias si aportan símbolos adecuados y cumplen licencia y procedencia P131.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P128
- Fuente P: COTEJO_P23_P195.md:181 — Crear símbolos propios para elementos especializados de AIN.
- Contrato: CONTRATO_VISUAL.md:44 — - P128: Crear símbolos propios para elementos especializados de AIN.
- DO: ### DO068 — Símbolos propios (P128) (línea 466)
- Unidades existentes: AIN-S05
- Condición de aceptación: Cuando no exista símbolo adecuado para elemento especializado, utilizar símbolo propio de AIN.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P129
- Fuente P: COTEJO_P23_P195.md:182 — Diferenciar iconos de interfaz, símbolos técnicos, siluetas físicas y símbolos de presentación.
- Contrato: CONTRATO_VISUAL.md:45 — - P129: Diferenciar iconos de interfaz, símbolos técnicos, siluetas físicas y símbolos de presentación.
- DO: ### DO069 — Categorías gráficas (P129) (línea 472)
- Unidades existentes: AIN-S05
- Condición de aceptación: Distinguir iconos UI, símbolos técnicos, siluetas físicas y símbolos de presentación.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P130
- Fuente P: COTEJO_P23_P195.md:183 — Utilizar SVG como formato preferente y distribuir los recursos localmente.
- Contrato: CONTRATO_VISUAL.md:46 — - P130: Utilizar SVG como formato preferente y distribuir los recursos localmente.
- DO: ### DO070 — Formato y distribución (P130) (línea 478)
- Unidades existentes: AIN-S05, AIN-22C
- Condición de aceptación: Preferir SVG para recursos vectoriales y distribuirlos localmente; preservar PNG nativo de thumbnail y tooltip.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P135
- Fuente P: COTEJO_P23_P195.md:196 — Diferenciar Network Candidate, Candidate Revision, Network Variant y Production Record.
- Contrato: CONTRATO_PRODUCCION_CS1.md:18 — - P135: Diferenciar Network Candidate, Candidate Revision, Network Variant y Production Record.
- DO: ### DO071 — Entidades de producción (P135) (línea 494)
- Unidades existentes: AIN-26A
- Condición de aceptación: Distinguir Network Candidate, Candidate Revision, Network Variant y Production Record, preservando relaciones y trazabilidad.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P136
- Fuente P: COTEJO_P23_P195.md:197 — Mantener independientes Network Family, Network AI y Shader.
- Contrato: CONTRATO_PRODUCCION_CS1.md:19 — - P136: Mantener independientes Network Family, Network AI y Shader.
- DO: ### DO072 — Familia, AI y Shader (P136) (línea 500)
- Unidades existentes: AIN-S01, AIN-19D
- Condición de aceptación: Registrar Family, AI y Shader independientemente; no deducir automáticamente una propiedad de otra.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P146
- Fuente P: COTEJO_P23_P195.md:207 — Mantener las marcas longitudinales integradas en _d, sin dependencia de IMT.
- Contrato: CONTRATO_PRODUCCION_CS1.md:29 — - P146: Mantener las marcas longitudinales integradas en _d, sin dependencia de IMT.
- DO: No se atribuye DO adicional; autoridad P ratificada.
- Unidades existentes: AIN-19F
- Condición de aceptación: Registrar marcas longitudinales integradas en _d sin exigir IMT; conservar IMT opcional.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P149
- Fuente P: COTEJO_P23_P195.md:210 — Registrar indicadores de complejidad sin imponer presupuestos universales no verificados.
- Contrato: CONTRATO_PRODUCCION_CS1.md:32 — - P149: Registrar indicadores de complejidad sin imponer presupuestos universales no verificados.
- DO: ### DO080 — Complejidad de recursos (P149) (línea 555)
- Unidades existentes: AIN-19E
- Condición de aceptación: Mostrar indicadores de complejidad sin imponer límites universales bloqueantes carentes de evidencia.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P150
- Fuente P: COTEJO_P23_P195.md:211 — Diferenciar estructuras físicas de las propiedades nativas Pillar y Middle Pillar.
- Contrato: CONTRATO_PRODUCCION_CS1.md:33 — - P150: Diferenciar estructuras físicas de las propiedades nativas Pillar y Middle Pillar.
- DO: ### DO081 — Pilares (P150) (línea 571)
- Unidades existentes: AIN-12A, AIN-12B, AIN-12C
- Condición de aceptación: Distinguir estructuras físicas de soporte y referencias nativas Pillar/Middle Pillar; no asumir equivalencia automática.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P152
- Fuente P: COTEJO_P23_P195.md:213 — Diferenciar Prop Resource, Prop Placement, Prop Condition y Prop Preset.
- Contrato: CONTRATO_PRODUCCION_CS1.md:35 — - P152: Diferenciar Prop Resource, Prop Placement, Prop Condition y Prop Preset.
- DO: ### DO083 — Entidades de Props (P152) (línea 583)
- Unidades existentes: AIN-08C, AIN-19F
- Condición de aceptación: Distinguir Prop Resource, Prop Placement, Prop Condition y Prop Preset, sin confundir recursos, definiciones y colocaciones.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P153
- Fuente P: COTEJO_P23_P195.md:214 — Reutilizar el diccionario Native Flags para las condiciones de producción.
- Contrato: CONTRATO_PRODUCCION_CS1.md:36 — - P153: Reutilizar el diccionario Native Flags para las condiciones de producción.
- DO: ### DO084 — Native Flags (P153) (línea 589)
- Unidades existentes: AIN-08C, AIN-S02
- Condición de aceptación: Consultar condiciones de producción mediante el diccionario central Native Flags; no mantener definiciones paralelas contradictorias.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P154
- Fuente P: COTEJO_P23_P195.md:215 — Identificar los recursos independientemente de sus nombres de archivo.
- Contrato: CONTRATO_PRODUCCION_CS1.md:37 — - P154: Identificar los recursos independientemente de sus nombres de archivo.
- DO: ### DO085 — Identidad de recursos (P154) (línea 595)
- Unidades existentes: AIN-19A, AIN-19G
- Condición de aceptación: Cambiar nombre de archivo sin implicar necesariamente cambio de identidad del recurso; conservar ID y referencias según versión.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P156
- Fuente P: COTEJO_P23_P195.md:217 — Diferenciar biblioteca reutilizable y paquete de producción.
- Contrato: CONTRATO_PRODUCCION_CS1.md:39 — - P156: Diferenciar biblioteca reutilizable y paquete de producción.
- DO: ### DO087 — Biblioteca y paquete de producción (P156) (línea 607)
- Unidades existentes: AIN-19A, AIN-19G
- Condición de aceptación: Distinguir biblioteca reutilizable y conjunto seleccionado para producción concreta; no confundir disponibilidad en biblioteca con inclusión en paquete.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

## P184
- Fuente P: COTEJO_P23_P195.md:253 — Mantener el catálogo común para los cinco editores.
- Contrato: PLAN_IMPLEMENTACION.md:33 — - P184: Mantener el catálogo común para los cinco editores.
- DO: No se atribuye DO adicional; autoridad P ratificada.
- Unidades existentes: AIN-17
- Condición de aceptación: Mantener catálogo común accesible para los cinco editores, conservando filtros y aplicabilidad por familia conforme a P078.
- Evidencia futura: registrar caso, contexto y resultado observado; conservar gates y evidencia técnica pendiente.
- Disposición: cobertura documental incorporada; ejecución no autorizada.

