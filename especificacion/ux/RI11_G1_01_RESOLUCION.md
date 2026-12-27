# RI11-G1-01 — resolución y obligaciones residuales

RI11-G1-01 A–D ratificada y materializada: 96 P + 19 D = 115/129 levantadas para planificación (89,15 %); G1 4/4, G3 14/14, G7 1/1; 14 D pendientes (G2: 6, G4: 2, G5: 4, G6: 2). Las 129 obligaciones, propietarios, criterios y pruebas de aceptación funcional permanecen vigentes; 0 aceptaciones funcionales. RI-11 y WF-UX-08 abiertos; S1.8 no ratificada; RI-13, G2 e implementación no iniciados. 64 unidades ejecutables, 159 bloqueos, 5 integraciones y tickets protegidos sin cambio. Registro vigente exclusivo: `especificacion/ux/RI11_G1_01_VIGENTE.json`. Los anteriores apuntadores de estado quedan como antecedentes históricos; no invalidar las disposiciones previas ratificadas.

### RI11-G1-01/A — RC-062 — Map Themes y representación neutral

Propietario: AIN-S02. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

El Map Theme modifica la apariencia de las texturas de las superficies dependientes del tema (Asphalt, Pavement, Gravel, Ruining y Grass) sin modificar el asset original. Distinguir estas regiones de las texturas personalizadas: el mapa _d personalizado no se sustituye directamente por un cambio de tema. Pueden coexistir en una Network regiones dependientes y personalizadas mediante máscaras. Vista técnica de AIN con paleta neutral; no prometer reproducción visual del Map Theme ni inferir dependencia específica por disponibilidad de flags. El tiling no es ajustable nativamente desde Asset Editor; el propietario confirma que puede hacerse con scripts junto a ModTools, fuera del alcance Vanilla Edition.

**Condición original de aceptación (íntegra):** Donante/prefab, Map Theme identificado y superficie, configuración comparable con/sin tema, resultado observado; dependencia solo si acreditada, no equiparar disponibilidad con efecto.

**Evidencia funcional residual (íntegra):** Dos configuraciones comparables del mismo prefab y shader, con Map Theme identificado, mapa _r/_p, estado de dependencia y resultado observado; incluir caso sin evidencia.

No se declara realizada la prueba ni verificado el efecto del motor.

### RI11-G1-01/B — RC-066 — Exclusividad de autoría y preservación de donantes

Propietario: AIN-S04. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

En la autoría de superficies del editor vanilla, Create Pavement, Create Gravel y Create Ruining son mutuamente excluyentes según el propietario. No confundir la regla de edición con una restricción universal de valores raw: el inventario histórico registra 17/761 con dos flags activos (12 Gravel+Ruining y 5 Pavement+Ruining), todos fuera de los AIType exactos RoadAI/RoadBridgeAI/RoadTunnelAI. Preservar los valores del donante importado, informar mediante advertencia contextual, sin autocorrección ni bloqueo por coexistencia raw. La ausencia de los tres flags no implica invisibilidad: distinguir la malla y el shader. Mantener la configuración independiente por elevación e interpretar cada malla por su shader; no establecer por inferencia qué resultado produce cualquier combinación.

**Condición original de aceptación (íntegra):** Par de superficies y combinación concreta, regla/fuente nativa, entorno y resultado compatible/incompatible; caso no probado permanece hipótesis, no lista universal.

**Evidencia funcional residual (íntegra):** Comprobar por AI/level, build y shader la regla y efecto de par concreto; documentar interfaz, mapas y resultado de ambos flags; distinguir importado raw, edición y diagnóstico.

No se declara realizada la prueba ni verificado el efecto del motor.

### RI11-G1-01/C — RC-076 — Exclusividad de máscaras y coincidencias geométricas

Propietario: AIN-S04. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

En autoría, _p (acera) y _r (calzada) deben mantener regiones positivas mutuamente excluyentes: coincidencia positiva es ambigua; advertir contextualizadamente, sin prioridad universal ni inferir resultado fuera del shader y nivel. Distinguir solapamiento de píxeles de coincidencia de geometrías. La coincidencia horizontal a distinta altura es posible; permitir superposición intencional (por ejemplo, rails) si se evita z-fighting. Una coincidencia tridimensional puede dar lugar a z-fighting, no lo demuestra. La representación de sección transversal puede advertir posible coincidencia, no demostrar conflicto efectivo; no autocorregir ni bloquear por mera hipótesis de incompatibilidad.

**Condición original de aceptación (íntegra):** Mismas geometrías coincidentes, dos superficies con función y regla identificadas, evidencia del efecto funcional; coincidencia sola no prueba incompatibilidad ni autoriza autocorrección.

**Evidencia funcional residual (íntegra):** Comparar misma geometría y posición de dos superficies, máscaras y función identificadas, descartar coincidencia nominal, justificar regla por efecto observado.

No se declara realizada la prueba ni verificado el efecto del motor.

### RI11-G1-01/D — RC-061 — Propiedades del terreno y advertencias contextuales

Propietario: AIN-08D. Disposición: LEVANTAR_D_PLANIFICACION. Obligación original vigente; aceptación funcional pendiente.

Preservar los valores raw editables y tratarlos independientemente por elevación; representación esquemática, no simulación del terreno ni deducción automática de la apariencia. Las definiciones aportadas por el propietario se usan como contrato documental, no como medición del motor:
- Surface Level: altura de referencia para desplazamiento de vehículos y ciudadanos; el propietario aclara que en la práctica suele usarse el Vertical Offset de carril. Mantener ambos campos; no imponer una precedencia de runtime no probada.
- Flatten Terrain: aplanar terreno alrededor de la Network; área afectada determinada por Half Width.
- Follow Terrain: ubicar nodos según terreno al construir; recomendable desactivar en Elevated/Bridge para evitar que sigan ondulaciones cuando se busca rasante independiente.
- Flat Junctions: forzar plana el área alrededor de nodos; el centro de intersección ya es plano por defecto según el conocimiento aportado.
- Lower Terrain: llevar terreno a la altura de la base de la malla, principalmente en Elevated para evitar que el terreno la atraviese.
- Clip Terrain: crear un agujero debajo de la red, útil especialmente a nivel de suelo o ligeramente hundida. Efectividad ligada a Half Width, potencialmente poco fiable en redes estrechas.
El editor permite marcar Flatten Terrain, Lower Terrain y Clip Terrain simultáneamente; advertir riesgo contextual por efectos contrapuestos o solapados. Combinaciones a advertir: Flatten+Lower, Flatten+Follow, Lower+Clip, Follow+Flat Junctions y la triple Flatten+Lower+Clip. No convertir estas cinco advertencias en prohibiciones universales ni considerar probada la compatibilidad de combinaciones no mencionadas. Conservar propiedades seleccionadas sin autocorrección ni bloqueo por hipótesis; mantener desconocidos explícitos y separar disponibilidad, aplicabilidad y comportamiento observado.

**Condición original de aceptación (íntegra):** Propiedad de superficie, valor raw, AI/elevación, captura o fuente y efecto observado; acreditar campo separadamente del comportamiento; desconocido explícito.

**Evidencia funcional residual (íntegra):** Para propiedad concreta obtener captura/tooltip, build, contexto AI, level y shader, valor raw y variación de resultado; separar evidencia de disponibilidad, aplicabilidad y efecto.

No se declara realizada la prueba ni verificado el efecto del motor.

## Alcance de la evidencia y continuidad

La aprobación A–D está conservada literalmente en C01, junto con los dos mensajes de respuestas. La síntesis de la propuesta es retrospectiva (no hubo presellado previo); no están disponibles los enunciados íntegros G1-01–24 ni la opción A literal de G1-12, ni el texto completo de la propuesta. No se presentan reconstrucciones como citas. Las afirmaciones técnicas son conocimiento práctico declarado y condiciones de planificación, no resultados de nuevas pruebas de juego. Los escenarios de advertencia de terreno no constituyen una matriz universal de incompatibilidades; P092/P097/P105/P164 y las condiciones originales gobiernan la aceptación futura.

No iniciar el siguiente bloque. El próximo grupo según orden previo es G2 (6 D); primero aplicar C01 con plan y fuentes presellados y nueva autorización de alcance. No iniciar RI-13 ni implementación, ni cerrar RI-11/S1.8.
