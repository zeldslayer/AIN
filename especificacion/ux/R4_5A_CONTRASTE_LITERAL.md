# R4.5-A — Contraste literal inicial (parcial)

Base R4.4c, SHA-256 0c94135810a63c4e61d1d137711457aab41f7cbf67951d2cfc488455b1b85152. PQA-01 entrada PASS, 31 pruebas. Alcance: ocho precisiones transversales seleccionadas por disponibilidad de ratificaciones explícitas. No se promueve ningún candidato completo ni se altera el grafo. Los textos P se cotejan con los bloques originales indicados en `fuentes_ux/AIN_transcripcion_bloques.txt` y el índice `COTEJO_P23_P195.md`.

| ID | Núcleo respaldado y fuente | Disposición del caso candidato |
|---|---|---|
| RC-001 | P68 (04683/04715): diccionario centralizado utilizado por inspector, diagnósticos, ayudas y fichas; P87 (04997/05003): entidad y nombre. | Restituir ambos núcleos; consulta cruzada y colisión de nombres son casos observables congruentes, no requisitos de arquitectura. |
| RC-025 | P85–88 (04997/05003): literal inglés, separación descripción/traducción/interpretación/observación y distinción de ausencia de tooltip. | Caso congruente en esos aspectos; no exige traducir una descripción inexistente ni fija diseño de ayuda. |
| RC-004 | P66 (04683/04715): paneles redimensionables y ocultables, contexto permanente del candidato. | Ocultar/restaurar/redimensionar comprueba núcleo; familia siempre visible no se desprende literalmente de P66, conservar como detalle candidato. |
| RC-005 | P70 (04683/04715): capas configurables según familia y contexto; P106 (05157/05166): 16 capas según aplicabilidad. | Alternar en Roads y auxiliar es muestra, no cobertura de todas las familias. No exigir una presentación concreta de no aplicabilidad. |
| RC-008 | P71 (04683/04715): zoom, desplazamiento, encuadre y exageración sin alterar datos; P110 (05157/05166): zoom, pan, encuadre, cuadrícula y escala. | Núcleo congruente; encuadre específicamente de selección y persistencia de selección lógica son detalles del caso, no texto literal P110. |
| RC-009 | P71 (04683/04715) y P111 (05157/05166): exageración vertical sin alterar datos, identificada explícitamente. | Cotas constantes e identificación respaldadas; retorno a proporcional es escenario de prueba, no obligación autónoma de control específico. |
| RC-011 | P73 (04683/04715): diferenciar Undo/Redo de historial de revisiones persistidas. | Caso de edición y confirmación congruente; no define política de historial publicado ni mecanismo de almacenamiento. |
| RC-021 | P80 (04683/04715): preferencias diferenciadas por ámbito. | Restauración tras reapertura es caso candidato; P80 por sí solo no establece persistencia de cada preferencia. Mantener separación de revisión y preferencia, sin ampliar alcance. |

Resultado: 8/95 contrastes iniciales; 87 pendientes. Las disposiciones son delimitaciones analíticas y no sustituyen los textos ratificados. No se solicita ratificación adicional para conservar el núcleo existente. RI-06/07/11/13 siguen abiertos; no se ha evaluado necesidad de cierre completo de nuevas aristas en este tramo. No se inicia implementación. La fase R4.5 permanece parcial.
