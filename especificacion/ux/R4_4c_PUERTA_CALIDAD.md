# R4.4c — Establecimiento de PQA-01

Base R4.4b: AIN_WF-UX-08_R4_4b_CORRECCIONES_AUDITORIA.zip, SHA-256 458f1366156de10d47ff9000818bdd69690147e13e314fffb3f5601a72182fe3. Autorización: instaurar prevención de recurrencia mediante mattpocock-skills antes de R4.5.

## Resultado

- AGENTS.md activa CONTROL_CALIDAD.md y PROTOCOLO_CONTINUIDAD.md; la entrada vigente remite a la puerta.
- Perfil WF-UX-08 conserva los 31 tests existentes y las 139 huellas protegidas tomadas de R4.4b. Se verificaron contra bytes del ZIP base, no se regeneraron a partir de resultados de la nueva puerta.
- El comando de entrada coteja inventario exacto, hashes, referencia protegida, tres verificadores y regresión. El de salida añade SHA-256 externo de base, diff exhaustivo declarado, dos ejes de revisión y CRC/contenido final. La comparación final confirma que los controles no cambiaron el árbol.
- Se adoptó writing-for-agents para los apuntadores y criterios de terminación; diagnosing-bugs y tdd para el ciclo de respuesta a defectos; se adapta el principio de dos ejes de code-review al traspaso ZIP sin repositorio Git. No se ejecutó el procedimiento Git ni se utilizaron revisores externos en esta entrega. Las revisiones se hicieron separadamente por el mismo agente.
- No se añadieron pruebas unitarias en fronteras nuevas sin aprobación; la puerta se validó además mediante diez experimentos de aceptación negativos sobre copias desechables (ver evidencia). Conservar las fronteras ya aprobadas y acordar nuevas cuando corresponda. No se modificó ningún test previo.

## Cobertura preventiva de incidencias anteriores

| Incidencia | Defensa obligatoria |
|---|---|
| ERR-01/03 (formato R3-A omitido, tabla duplicada) | Población esperada independiente, extractor completo, prueba roja y conjunto exacto. |
| ERR-02/07 (referencias y autoridad histórica) | Entrada única, revisión de estándares y referencias, historia explícita. |
| ERR-04/05/06 (dueño, capacidades, JSON) | Comparación integral de fuente, ID, propietario, capacidad y formatos derivados con regresión. |
| ERR-08/11 (aristas, disposiciones) | Cotejo exacto R3 ↔ grafo ↔ interfaces, pruebas de cambios materiales y condiciones. |
| ERR-09 (anclaje erróneo) | Localizador único del criterio, revisión contra fuente y no mera coincidencia textual. |
| ERR-10 (instrucción obsoleta) | Revisión de apuntadores, puerta de solo lectura y referencia protegida que no se sustituye para pasar. |

## Verificación de establecimiento

Se ejecutaron los 31 tests documentales y los tres verificadores; las pruebas de aceptación de la puerta usaron copias desechables y devolvieron código 1 por las causas previstas: seis de entrada y cuatro de salida. Todas figuran en herramientas_documentales/EVIDENCIA_PQA_01_NEGATIVOS.txt. No se alteró la base en estos experimentos. Para repetirlos tras un cambio de la puerta, usar una copia íntegra, alterar una sola variable según la evidencia, regenerar el manifiesto solo en las tres mutaciones que lo indican y ejecutar el modo correspondiente; para salida usar un registro/ZIP de ensayo, no una revisión real. El resultado esperado es FAIL por la causa específica, no un fallo incidental.

## Revisión de dos ejes

- Estándares: revisados apuntadores, estado vigente, separación de política/procedimiento, interfaces de CLI de solo lectura, inventario exacto, referencia externa, rechazo de omisiones y alcance de pruebas. La declaración de revisión no puede certificar por sí sola que un agente revisó de verdad; requiere evidencia y criterio humano/agente. No existe rama Git/CI protegida en este ZIP.
- Especificación: se revisó el diff completo contra R4.4b y la petición de instaurar prevención antes de R4.5. Los cambios se restringen a gobernanza, controles, evidencia y continuidad; no alteran fuentes, grafo, tickets ni código del producto. El perfil actual es documental, no autoriza implementación ni afirma equivalencia semántica total. El siguiente agente debe presentar el PASS de entrada y al final el de salida.

## Estado

R4.4c es una medida de proceso, no una resolución funcional. R4.5 no iniciado. WF-UX-08 abierto, SPEC candidata; RI-06/07/11/13 y AIN-03 conservan sus reservas. La puerta reduce recurrencia y detecta cambios accidentales; no puede garantizar ausencia universal de errores ni impedir que alguien ignore/modifique deliberadamente la herramienta y la base de confianza. Su obligatoriedad se aplica al usar el paquete; para ejecución automática fuera de él se necesita conectar CI o las instrucciones persistentes del entorno.
