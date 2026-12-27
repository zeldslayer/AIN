# Auditoría semántica residual — fronteras de editores y producción

Contraste de CONTRATO_MODELO_DOMINIO, CONTRATO_UI_UX, BLOQUE_C_AUDITORIA, RATIFICACION_GRAFO_R1_R5 y tickets. Se corrigen omisiones de obligaciones ya registradas; los casos observables son propuestas de comprobación, no pruebas ejecutadas.

## Hallazgos y correcciones

### AIN-07B — Editor Quays (AIN-07B)

**Fuente:** P29–33, P39, P43–46, P50.

**Obligación omitida o insuficientemente delimitada:** Quay: perfil, función y equipamiento separados; Half Width como Corner Radius; PW conservado sin cálculo. Circulación peatonal/ciclista condicionada; equipamiento industrial contemplado.

**Criterio observable propuesto:** Editar perfil y equipamiento independientemente; comprobar que PW no altera geometría y que circulación no acreditada queda pendiente.

### AIN-07C — Editor Flood Walls (AIN-07C)

**Fuente:** P34–37, P39, P43–47, P50.

**Obligación omitida o insuficientemente delimitada:** Flood Wall independiente; Land Side/Water Side; Half Width semiancho; PW conservado sin cálculo; Min Height, Water Block Offset y profundidad mesh independientes. Basic referencia, no exclusividad.

**Criterio observable propuesto:** Cambiar Water Block Offset sin alterar profundidad mesh ni Min Height; conservar orientación y no aplicar fórmula vial.

### AIN-07D — Editor Canals (AIN-07D)

**Fuente:** P39–52.

**Obligación omitida o insuficientemente delimitada:** Canal: perfil, función, acabado; Half Width semiancho; PW sin cálculo; Min Height y Water Block Offset independientes, igualdad sugerida; Medium Canal referencia; Ferry Lanes; terreno deprimido y bloqueo de agua sin simulación hidráulica. Bridge referencia.

**Criterio observable propuesto:** Registrar valores desiguales sin error por desigualdad; representar depresión y Ferry Lane sin certificar circulación; comprobar ausencia de cálculo PW.

### AIN-07E — Editor Fences (AIN-07E)

**Fuente:** P54–56, RC-069.

**Obligación omitida o insuficientemente delimitada:** Fence con editor propio; dimensiones y condiciones solo acreditadas; no trasladar semántica de otras AI.

**Criterio observable propuesto:** Registrar propiedad desconocida sin asignar cero ni fórmula vial; impedir solo salida que requiera evidencia faltante.

### AIN-S01 — Familias, AI y variantes (AIN-S01)

**Fuente:** P54–56, P65–67.

**Obligación omitida o insuficientemente delimitada:** Cinco editores con lógica propia, cuatro divisiones, identidad AS común, familia/AI/shader independientes.

**Criterio observable propuesto:** Seleccionar cada familia y comprobar aplicabilidad de campos sin convertir auxiliar en Road; conservar identidad al navegar.

### AIN-22B — Vistas técnicas auxiliares (AIN-22B)

**Fuente:** P44, P46, P52, P54, CV-14.

**Obligación omitida o insuficientemente delimitada:** Vistas auxiliares respetan dimensiones propias y valores nativos conservados; PW no calculado no equivale a dato eliminado; Ferry Lane aplicable a Canal.

**Criterio observable propuesto:** Mostrar PW raw cuando exista, sin cota vial; representar Ferry Lane cuando corresponda; distinguir dato desconocido de no aplicable.

### AIN-21B — Panel manual Asset Editor (AIN-21B)

**Fuente:** P81, P158, CP-13, CP-17, CP-18.

**Obligación omitida o insuficientemente delimitada:** Transferencia manual por familia y revisión, nombres nativos, sin CRP ni validación automática; particularidades de cinco editores.

**Criterio observable propuesto:** Copiar parámetro con unidad y origen; cambiar familia y comprobar campos aplicables; ausencia de evidencia no se presenta como validación.

## Dependencias y límites

R1–R5 prevalecen sobre CONTRATOS_ENTRE_UNIDADES histórico. Las 47 relaciones transitivas tienen contrato candidato, no prueba de necesidad de bloqueo completo. No se reclasifican aristas. RI-06 sigue parcial.

RI-05: fronteras documentales precisadas; evidencia de comportamiento nativo y comprobación de integración no ejecutadas. RI-07/11: siete unidades contrastadas en este tramo; no se certifica el resto.
