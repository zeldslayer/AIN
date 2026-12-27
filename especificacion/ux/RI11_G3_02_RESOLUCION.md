# RI11-G3-02 — resolución vigente

RI11-G3-02 A–D ratificada y materializada. 96 P + 11 D levantadas para planificación (107/129, 82,95 %); 22 D vigentes: cuatro G3 (RC-078, RC-075, RC-068, RC-086) y 18 restantes. Las 129 obligaciones, sus propietarios, criterios y pruebas de aceptación se conservan. Ninguna aceptación funcional. RI-11 abierto; S1.8 no ratificada; RI-13 e implementación no iniciados.

## Alcance ratificado

- **RI11-G3-02/A:** Levantar las 10 reservas propuestas exclusivamente para planificación, conservando todas sus obligaciones funcionales.
- **RI11-G3-02/B:** Mantener RC-078, RC-075, RC-068 y RC-086 hasta su resolución específica.
- **RI11-G3-02/C:** Corregir RC-079 para identificar los canales RGBA como Vertex Paint de Wire y no como canales de una textura.
- **RI11-G3-02/D:** Distinguir las reglas de autoría de AIN de las propiedades nativas observadas, especialmente en UV Wire, dimensiones LOD y shaders Main/LOD.

## Disposición individual

| Reserva | Propietario | Estado vigente | Obligación residual |
|---|---|---|---|
| RC-065 | AIN-08D | Levantada para planificación | Comparar perfiles y efectos en AIN-08D; mantener IDs por rol; no inferir efectos de nombre. |
| RC-071 | AIN-08D | Levantada para planificación | Captura y contexto visual en AIN-08D; no tratar U ±1 como invariancia universal. |
| RC-078 | AIN-08D | D vigente | Resolver únicamente si se requiere origen explícito/default nativo; almacenar desconocido; no inferir a partir del slot. |
| RC-079 | AIN-08D | Levantada para planificación | Variación controlada por canal y observación al aceptar AIN-08D; conservar texto histórico y realizar corrección trazable posterior. |
| RC-063 | AIN-19D | Levantada para planificación | Pruebas de compatibilidad contextual por nivel/recurso en AIN-19D; no generalizar inventario a importación. |
| RC-068 | AIN-19D | D vigente | Precisar ámbito autoría vs runtime y tratar desconocidos como advertencias, no bloquear. Una única ratificación conjunta de precisiones. |
| RC-074 | AIN-19D | Levantada para planificación | Verificar que AIN-19D no diagnostica ausencia; no extrapolar Props/Buildings. |
| RC-075 | AIN-19D | D vigente | Preservar tres estados; demostrar origen/efecto solo donde sea necesario, no rellenar con defaults. |
| RC-086 | AIN-19D | D vigente | Confirmar que máximos y LOD cuadrado son política de autoría/advertencia y no restricciones universales; pruebas límite en AIN-19D si fueran necesarias. |
| RC-081 | AIN-19E | Levantada para planificación | Prueba contextual por perfil y rol en AIN-19E; conservar desconocido, G3-42 por cara sin inferencia GPU. |
| RC-085 | AIN-19E | Levantada para planificación | Variación individual RGBA por canal/perfil/rol en AIN-19E. |
| RC-088 | AIN-19G | Levantada para planificación | Manifiesto y comprobación de presencia/origen/importación en AIN-19G. |
| RC-073 | AIN-22A | Levantada para planificación | Caso contextual dos perfiles con mapas de fuente en AIN-22A; no simular desconocido. |
| RC-083 | AIN-22A | Levantada para planificación | Comparar representación esquemática con fuente y muestra contextual al aceptar AIN-22A. |

## Corrección C — RC-079

Wire: canales RGBA de Vertex Paint (no mapa de textura), shader/perfil y rol Main/LOD; R fase, G=0, B magnitud de oscilación, A ignorado y 255 de autoría según G3-07/13. Registrar variación controlada por canal, interpretación y efecto contextual como aceptación futura; no extrapolar a otro perfil ni combinación.

La formulación anterior mapa/canal R,G,B es antecedente histórico, no el criterio operativo.

## Precisión D

Separar receta de autoría y observación runtime: U ±1 es referencia Wire (V ±H/2); conservar UV nativas distintas de donante documentado (Tram Wire U ±0,01 y V ±1 observados). LOD cuadrado y máximos Main 2048×2048 / LOD 512×512 son política de autoría y advertencia, no prueba de límite del motor; no rechazar donantes nativos por esos supuestos. Conservar perfiles, mallas y materiales Main/LOD por rol; no fusionar Main_native y Main_alias por coincidencia de malla/shader. Desconocidos explícitos, sin diagnóstico bloqueante por hipótesis.

RC-068 y RC-086 siguen abiertas pese a delimitar el contrato: no existe ensayo positivo/negativo contextual ni límite de importación acreditado. RC-078 y RC-075 conservan origen/default desconocido; no se universaliza. ACI/XYS internos desconocidos no bloquean exportación. No repetir ModTools por ahora.

## Evidencia y límites

Cotejo G3_COTEJO_R5: extracción de 771 prefabs cargados (incluye dos assets de prueba no identificados); versión declarada, no certificación independiente; RGBA y dimensiones observados no acreditan render ni importación. Sin pruebas funcionales. C01: propuesta de cuatro opciones registrada desde la respuesta previa visible, no presellada en formato de plan, aunque el dictamen y matriz estaban sellados en R5. Respuesta literal íntegra preservada, cierre documental del lote no de RI-11.
