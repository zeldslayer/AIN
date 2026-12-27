# RI-11/S1.8 — dictamen final de auditoría documental (propuesta de resolución)

**Dictamen: favorable al cierre documental con reservas, pendiente de decisión del propietario. RI-11 permanece abierto.** No se ratifica globalmente WF-UX-08 ni se inicia RI-13 o implementación.

## Criterio y base
RI-11: «Consolidar las decisiones ratificadas» (CRITERIOS_ORIGINALES.md:47; COTEJO_CV_CP_RI_047.md §RI-11). Base S1.7 fijada por SHA-256 publicado y PQA-01 entrada PASS. Revisión de suficiencia para consolidación documental, no aceptación del producto, ni nueva ratificación de P/DO.

## Resultados
- P01–P195: 22 bloques íntegros, 171 enunciados coincidentes y 2 correcciones expresas P30/P102. Se conservan fuentes y precedencia.
- 135 disposiciones residuales: partición exacta 49 gobernanza/alcance, 6 correspondencias directas, 47 precisiones, 29 condiciones y cuatro técnicas. Fuentes y contratos anclados individualmente. Ver RI11_S1_8_MATRIZ_SUFICIENCIA.md. Las 49 no implican ejecución; las seis no implican prueba.
- S1.1–S1.5: revalidación R9 de 129 identidades y categorías (30 total, 53 parcial, 29 técnica, 17 independiente), las 80 obligaciones y 156 pares propietario/obligación. Las coincidencias no se suman ni fusionan identidades. Las 33 D y 96 P conservan la disposición R9.
- S1.6: 8 reglas, 120 pares regla/documento, 227 localizadores; 224 textos permanecen y tres CA activos se contrastan con las sustituciones S16-03 y S16-08. La lectura histórica permanece subordinada a precedencia, no se certifica exhaustividad semántica de toda mención.
- S1.7: revisión de incorporación reproducida sobre ZIP S1.7 sellado y base S1.6. SPEC v1.0 idéntica, v1.1 consolidada candidata, tracker intacto en S1.8. 139 huellas, 293 IDs + 8 capacidades, 159 bloqueos, cinco integraciones y gate de siete; 73 registros/64 ejecutables/9 agregadores. R7-C1–C5 no ejecutados; 137 candidatos R8 no autorizados.
- DO 115/115: 85 expresas y 30 contextuales, 106 preguntas y nueve filas colectivas, transcripción normalizada no autenticada. P112/P157 complementarias, no parte de las 135 residuales. No cabe sustituir P142 por DO012.
- AIN-01/02 cerrados; AIN-03 protegido, Windows v1.100 30/30 y control manual pendientes, 61 unidades no iniciadas. No se ejecuta código del producto.

## Incidente documental S18-01
El revisor S1.7 fallaba al reproducirlo sobre el ZIP sellado: el manifiesto regenerado aparecía como cambio no permitido. Señal roja obtenida con el revisor original (AssertionError SHA256SUMS_WF_UX_08.txt). La causa es la lista de cambios permitidos que omite ese manifiesto; se conserva revisor original, se añade R2 que admite exclusivamente el cambio de manifiesto (verificado separadamente por PQA-01) y permite indicar árbol sellado. Reejecución R2 PASS sobre S1.7 congelado y S1.6. No se modifica la suite protegida ni el perfil de PQA. Riesgo residual: el revisor R2 complementa PQA, no lo sustituye.

## Revisión separada
- Estándares: corpus protegido y tracker/código intactos, C01 previo íntegro, preservación de SPEC v1.0; scripts de auditoría adicionales, historia preservada y apuntador nuevo único.
- Especificación: se contrasta el criterio RI-11 y el alcance autorizado; 195 P, 135 disposiciones, 80 obligaciones, 129 reservas, 8 reglas, 115 DO. No se identificó una omisión material de traslado dentro de los controles ejecutados. No se acredita autenticidad de transcripciones ni aceptación funcional. El defecto de reproducibilidad fue corregido, no se convierte en afirmación retrospectiva de PASS del revisor original sellado.
- Reserva documental: alcance de la auditoría limitado a fuentes recuperadas, disposición y cobertura de requisitos; las pruebas de producto, necesidad/suficiencia funcional de bloqueos y evidencias nativas quedan pendientes.
- PQA-01 de salida verifica checkpoint en espera; no equivale a ratificación del cierre. S1.8 no se declara cerrada hasta decisión y sellado posterior.

## Resolución única propuesta (C01 RI11-S18-CIERRE)
¿Apruebas RI11-S18-CIERRE y autorizas cerrar RI-11 exclusivamente en su alcance documental, conforme a la auditoría S1.8, preservando SPEC-001 v1.0, SPEC v1.1 consolidada candidata, fuentes históricas, 159 bloqueos, 5 integraciones, gate de 7, R8/R9 y las 33 reservas D, manteniendo las 80 obligaciones y su evidencia futura, sin declarar aceptación funcional, sin cerrar WF-UX-08 ni iniciar RI-13 o implementación, y condicionado a PQA-01 de salida del checkpoint de cierre?

Recomendación: aprobar el cierre documental con estas reservas, sin dispensar condiciones ni evidencias de aceptación. No iniciar fase siguiente hasta autorización separada.
