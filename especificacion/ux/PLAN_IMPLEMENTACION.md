# PLAN IMPLEMENTACION — revisión documental parcial

Fuente: INICIO_WF_UX_08.md, síntesis de decisiones ratificadas según traspaso. No es transcripción. Si surge conflicto con originales, registrar corrección y no resolver silenciosamente.

E0 documentación; E1 cierre AIN-03 Windows; E2 infraestructura inicial; E3 Roads composición; E4 auxiliares; E5 funcionalidad/elevaciones; E6 producción; E7 catálogo/presentación; E8 intercambio/aceptación. No son fases rígidas. El tracker revisado es propuesta documental publicada localmente, no aprobación de nuevas aristas ni ejecución. Solo AIN-03 mantiene su autorización anterior; esta sesión no ejecuta nada.

## P166–195 (ratificadas sin excepciones)
166 conservar 32 IDs; 167 01/02 cerrados; 168 aceptar 03 antes de nuevas capacidades; 169 seis bloques Foundation, Shared Infrastructure, Network Editors, Production, Catalog & Presentation, Exchange & Acceptance; 170 seis S01–06; 171 servicios incrementales; 172 subdividir 07; 173 subdividir 08; 174 subdividir 12; 175 subdividir 19; 176 subdividir 21; 177 subdividir 22; 178 subdividir 25; 179 subdividir 26; 180 subdividir 30; 181 64 unidades provisionales; 182 dependencias por capacidad; 183 familia temprana distinta de curaduría 18; 184 catálogo común; 185 Quays primer auxiliar sujeto a evidencia; 186 E0–E8; 187 TDD por fronteras y regresión; 188 contrato trazabilidad; 189 preservar US/AT; 190 incorporar CV/CP; 191 persistir contratos; 192 recuperar 104 propuestas antes cierre documental; 193 validar grafo; 194 RI01–15; 195 autorización expresa por unidad.


## Complemento documental de decisiones originales

Fuente y ratificaciones: [cotejo P23–P195](COTEJO_P23_P195.md). Las precisiones de vigencia prevalecen sobre la propuesta histórica; no implican verificación técnica.

- P166: Conservar los 32 tickets originales como unidades de trazabilidad.
- P167: Mantener AIN-01 y AIN-02 cerrados salvo incompatibilidad demostrada.
- P168: Completar y aceptar AIN-03 antes de iniciar nuevas capacidades de implementación.
- P169: Organizar la implementación en seis bloques de responsabilidad.
- P170: Incorporar los seis tickets transversales AIN-S01–S06.
- P171: Implementar los servicios compartidos progresivamente, evitando abstracciones prematuras.
- P172: Subdividir AIN-07 en biblioteca y cuatro editores auxiliares.
- P173: Subdividir AIN-08 en lanes, overlays, props e inspector.
- P174: Subdividir AIN-12 en apoyos, monorail y configuraciones estructurales especiales.
- P175: Subdividir AIN-19 en siete unidades de producción.
- P176: Subdividir AIN-21 en fichas técnicas y preparación Asset Editor.
- P177: Subdividir AIN-22 en vistas viales, auxiliares y exportación gráfica.
- P178: Subdividir AIN-25 por familia y recursos de objetos.
- P179: Subdividir AIN-26 en revisiones, obsolescencia y regeneración.
- P180: Subdividir AIN-30 en preparación, verificación y autorización de entrega.
- P181: Adoptar provisionalmente las 64 unidades ejecutables propuestas. **Precisión:** 64 unidades provisionales, no aprobación de cada arista.
- P182: Definir dependencias por capacidad necesaria, no únicamente por ticket padre.
- P183: Separar el contrato temprano de familias de la curaduría de AIN-18.
- P184: Mantener el catálogo común para los cinco editores.
- P185: Utilizar Quays como primer editor auxiliar de referencia, sujeto a evidencia.
- P186: Adoptar las nueve etapas de entrega E0–E8 como planificación inicial. **Precisión:** Nueve etapas iniciales, no autorización de ejecución.
- P187: Mantener TDD por fronteras y pruebas de regresión existentes.
- P188: Adoptar el contrato de trazabilidad de tickets del apartado 17.
- P189: Preservar los identificadores de las historias US y criterios AT originales.
- P190: Incorporar los criterios CV y CP a la aceptación correspondiente.
- P191: Materializar los contratos ratificados en documentación persistente.
- P192: Recuperar la trazabilidad individual de las 104 propuestas históricas antes del cierre documental.
- P193: Verificar formalmente el grafo de dependencias antes de publicar los tickets revisados.
- P194: Adoptar los criterios RI-01–RI-15 para cerrar WF-UX-07.
- P195: Exigir autorización expresa antes de iniciar cada nueva unidad de implementación.

## RI-11/S1.3 — condiciones de aceptación

P184 se incorporan mediante [anexo S1.3](RI11_S1_3_CRITERIOS.md), sin alterar autoridad ni declarar ejecución.


## RI-11/S1.6 — aplicación normativa vigente

Aplicar exclusivamente en el ámbito indicado; las formulaciones históricas incompatibles no son criterios operativos. Registro individual: `especificacion/ux/RI11_S1_6_PROPAGACION_VIGENTE.md`. No sustituye la consolidación S1.7 ni acredita pruebas de producto.

- **S16-04 (P38 → P183 y RAT-01):** Contrato temprano de familia/AI en S01; curaduría posterior en AIN-18. S02/S05 dependen de S01; 07B/C/D/E de S02/S05. No reasignar CA, no agregar aristas ni ejecutar.
- **S16-07 (164 → RAT-01 R1–R5, R7/R7.1 y R8):** Grafo vigente: 159 bloqueos, cinco integraciones obligatorias y siete unidades gate. 164 es histórico. Preservar 137 candidatos R8, evidencia de suficiencia y C1–C5 pendientes; no cambiar grafo ni iniciar ejecución.
