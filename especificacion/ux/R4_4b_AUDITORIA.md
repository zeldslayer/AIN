# R4.4b — Corrección de siete defectos y segunda pasada

## Alcance y veredicto
Base: AIN_WF-UX-08_R4_4a_EXTRACTOR_CORREGIDO.zip, SHA-256 0ef20f3bdfac644c681e3c43716d6b11055842c3be4be18c0e26d3df39d57b8b. CRC sin errores; 383 entradas del manifiesto originales verificadas. Autorización: ejecutar las siete correcciones y repetir auditoría. No autoriza implementación, cambios funcionales ni cierre de WF-UX-08.

**PASS documental limitado**: siete defectos iniciales corregidos y tres adicionales detectados durante segunda pasada y corregidos; 31 pruebas de regresión aprobadas. R4.5 no iniciado. Puede retomarse como contraste semántico, no como implementación.

## Primera pasada — siete correcciones

| ID | Corrección | Evidencia |
|---|---|---|
| ERR-02 | Nueve documentos apuntaban al índice incompleto. Se actualizan los enlaces operativos al índice de 293 IDs; el índice viejo permanece explícitamente histórico. | R4_4_INDICE_COMPLETO.md; 293 identificadores y localizadores cotejados. |
| ERR-03 | El extractor escanea todo el informe, exige cabecera exacta, separador y tabla única; rechaza filas fuera de tabla. | Pruebas de segunda tabla, fila huérfana y cabecera alterada. |
| ERR-04 | Propiedad contrastada con las 64 unidades ejecutables, mapa residual de los 293 IDs y asignaciones US/AT/P101 del grafo; segunda pasada verifica presencia en tickets. | Mutaciones de dueño inexistente y existente incorrecto rechazadas. |
| ERR-05 | Las ocho capacidades se comparan campo por campo con la extracción original de R4.4a, no solo por recuento. | S01 P; 07C/07D/19C E; 07E/25B/25C/25D D. Mutaciones de identidad, dictamen y caso rechazadas. |
| ERR-06 | Comparación integral de la extracción literal y el JSON en cada ejecución; se retira la escritura automática. | JSON alterado y Markdown alterado rechazados; fuentes A explícitas, null donde no existe columna. |
| ERR-07 | Entrada única INICIO_SIGUIENTE_CHAT.md; entrada alternativa redirige; checkpoints y reservas anteriores marcados históricos; grafo ratificado diferenciado de histórico y candidato. | Estados R7/R7.1 y AIN-01/02/03 preservados. |
| ERR-08 | Verificador de grafos independiente: 159 bloqueos, 5 integraciones, extremos, duplicados, orden topológico de 64, 9 agregadores, gate de 7 unidades, condición R7.1 y autorizaciones. | Comparación exacta R3 ↔ grafo ↔ registro de interfaces; mutaciones de arista, ciclo, orden, gate, integración, R7, evidencia y autorización rechazadas. |

El archivo base_r44a.json contiene huellas semánticas de la extracción y del grafo recibidos, y las ocho filas originales de capacidad. No se genera a partir del nuevo extractor. Es una referencia de regresión, no una firma externa ni una nueva fuente normativa.

## Segunda pasada — nuevos defectos

| ID | Hallazgo | Gravedad | Disposición |
|---|---|---|---|
| ERR-09 | RC-001 y US-001 en R4_4_PRECEDENCIA_CANDIDATOS.md remitían a línea 1 (título general) en vez de línea 5 (encabezado exacto). Los otros 93 anclajes son correctos, incluidos 4 criterios en lista y 3 P101 en tabla. | Media | Corregidos ambos; verificador exige anclaje único y archivo correcto en las 95 precisiones. |
| ERR-10 | R4_4_CORRECCION_EXTRACTOR.md todavía instruía usar --write, retirado para evitar sobrescribir evidencia. | Media | Historizada la instrucción; entrada vigente solo lectura. |
| ERR-11 | El primer control de grafo R4.4b cotejaba textos de entrega/límite/localizador de 164 interfaces, pero solo comprobaba disposición exacta para R7.1 e integraciones. El resto podía alterarse conservando los extremos. | Media | Se comprueba disposición exacta de las 164 aristas, incluidos 150 bloqueos generales, 6 gates, 2 precedencias históricas, 1 condicional y 5 integraciones. Prueba de mutación añadida. |

Control adicional de las 95 precisiones P: coincidencia literal de dueño, fundamento y caso con R3, y disposiciones: 93 no vinculantes, RC-026 limitada a R7-C1–C5, US-015 aclaración externa protegida. Presencia de los 293 IDs en sus tickets asignados y 288 casos no protegidos (280 criterios + 8 capacidades) comprobada. Los 13 casos de 01/02/03 no se incorporan al ticket protegido: quedan en el informe externo R3-D; diferencia deliberada, no un defecto.

## Resultados y límites

- 293 primarios: A31, B116, C73, D73; 169 E, 95 P, 29 D. Ocho capacidades adicionales (3 E/1 P/4 D). Total JSON: 301.
- 73 unidades: 64 ejecutables, 9 agregadores; 159 bloqueos + 5 integraciones; 7 unidades en gate AIN-32.
- 31/31 pruebas documentales aprobadas. No se detectaron otros errores materiales en los controles ejecutados tras corregir ERR-09–11. No se garantiza ausencia universal de defectos.
- Los cuatro informes R3, código del producto, fuentes UX, grafo ratificado y todos los archivos internos del tracker permanecen idénticos byte a byte a R4.4a. No se modifica ningún propietario, dictamen, caso, arista, condición ni ratificación.
- RI-06: necesidad de bloqueo completo no demostrada; política ratificada preservada. RI-07/11: equivalencia semántica normativa no certificada; RI-13: tracker definitivo pendiente.
- WF-UX-08 abierto, SPEC candidata. AIN-01/02 cerrados; AIN-03 protegido pendiente Windows v1.100 30/30 y controles manuales. R7-C1–C5 no ejecutados. No se hicieron pruebas de producto ni de juego.
- Próximo: R4.5, contraste literal de precisiones y resolución de discrepancias materiales, sin reabrir lo ratificado ni declarar cierre integral.

## Reproducción

Desde raíz, Python 3 (biblioteca estándar):
```sh
sha256sum -c SHA256SUMS_WF_UX_08.txt
python herramientas_documentales/extraer_r3.py
python herramientas_documentales/verificar_grafo.py
python herramientas_documentales/verificar_precedencia.py
python -m unittest discover -s herramientas_documentales -v
```
