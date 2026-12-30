# AIN-S02.2-V4.2-IMPL · Donantes ZIP documentales

Base 492f94446d9a733daf944eebec09322cb4f4755c, [ratificación Z01–Z06](AIN-S02_2_V4_2_RAT_CIERRE.md), [PQA bilateral de entrada](https://github.com/zeldslayer/AIN/actions/runs/52846803688). [Mandato literal](../../continuidad/fuentes/AIN-S02-2-V4-2-IMPL-AUT.md) y [C01](../../continuidad/cierres/AIN-S02-2-V4-2-IMPL-AUT.json). DP02, DP07, CA03, PF02/05/06. C01 pasa de 165/550/0 a 166/551/0 al incorporar solo el mandato. La implementación de T03–T04 queda verificada si el SHA de entrega supera ambos trabajos de CI con 610 históricos y 15 adicionales. La suite de 208 incluye las 15. Sin aceptación global de S02.2.

## Comportamiento y trazabilidad

- T03. Z01–Z04. CatalogV3.import_source reconoce únicamente el dialecto explícito netinfo-zip-v1 con procedencia canónica. netinfo_container verifica el ZIP sin extraer en disco y entrega los siete miembros en orden central. dictionary_zip conserva cabeceras, filas y campos por posición. El ZIP se guarda una vez, con SHA-256 individual de los miembros descomprimidos. query_revision y la instantánea semántica comprueban la integridad de la fuente y del inventario. La prueba mínima comprueba 20 padres y 503 hijos, los dos maestros, List, duplicados y celdas vacías.
- T04. Z01–Z06. Rechazo transaccional ante inventario, estructura, integridad, gramática, procedencia, revisión o presupuesto incompatibles. Mismos bytes y canon conservan la identidad. Con otro canon se rechaza el conflicto. Una escritura abortada en el séptimo miembro se revierte y puede repetirse. Los límites se ejercitan también con presupuestos de prueba. Pruebas de colisión y corrupción en bases temporales.
- [Pruebas](../../codigo/tests/test_dictionary_v42.py) y [registro rojo y verde](../../.github/ain-s02-2-v4-2-impl/TDD.txt). El primer fallo fue el rechazo del dialecto por V1. Después se reprodujeron aceptación de gramática inválida, inventario incompleto y duplicación con otra procedencia. Los fallos incidentales por constantes todavía ausentes se distinguen de los fallos de comportamiento. Se sustituyeron solo las huellas de cabecera en los contextos de prueba y se comprobó rechazo con la configuración normal. CI nunca usa el ZIP privado.

## V42-H01 · Detección tardía de campos excesivos

Durante la revisión de V4.2 se comprobó que el lector inicial de Deflate acumulaba el miembro completo antes de aplicar Z06. En test_t04_byte_limits una celda sobredimensionada seguida de CRC erróneo producía primero el fallo de integridad al final del flujo. La corrección limita la salida a bloques de 4 KiB, comprueba líneas parciales, tamaño real y población durante la lectura y revisa la longitud del BLOB antes de proyectarlo en consulta. El lector valida una vez los siete miembros y repite el flujo inmutable para escribir sin almacenar todas las filas en memoria. La misma prueba ahora detecta primero la celda excesiva. La revisión posterior incluye el estado SQL tras reapertura y la ausencia de extracciones. Persiste el coste de materializar la instantánea. La prueba forma parte de los 15 controles nuevos.

## V42-H02 · Salida Deflate pendiente al agotar la entrada

La segunda revisión detectó un rechazo Z01/Z06 de una línea válida de 4096 bytes más LF comprimida a 43 bytes. Al alcanzar el límite de salida de un bloque, zlib podía consumir toda la entrada antes de entregar el LF. test_t03_pending_deflate_output_at_block_boundary reprodujo el fallo en la comprobación de fin de flujo. La lectura final continúa con el mismo límite mientras haya progreso, sin omitir CRC, tamaño ni fin de flujo. Regresión verde incluida en los 15 controles. El comportamiento del compresor depende de la plataforma.

## V42-H03 · Compatibilidad de diagnóstico V1

El [primer intento](https://github.com/zeldslayer/AIN/actions/runs/52852802499) sobre ae4dddd1cde48c51e17f1bc7828b9e841b7a1863 se conserva como fallido. Tras pasar las 15 pruebas nuevas en Ubuntu, el diagnóstico generalizado de inventario rompió las cuatro variantes de test_t05_seven_physical_records_exact_occurrences_and_bytes de V1.2. Reproducido localmente con el test histórico intacto. Se restauró literalmente «Miembro no íntegro» sin alterar la validación, los datos, las pruebas ni el recuento. Las tres pruebas V1.2 y las 27 locales pasaron. El sucesor en rama separada parte de la misma base ratificada y exige repetir el PQA completo. El diagnóstico histórico es deliberadamente genérico.

## Medición sintética Z06

Linux local, CPython 3.12.16, una ejecución de [scale.py](../../.github/ain-s02-2-v4-2-impl/scale.py) desde la raíz mediante `PYTHONPATH=codigo:codigo/tests python -B .github/ain-s02-2-v4-2-impl/scale.py`. Siete miembros fabricados, método almacenado, 1 115 764 ocurrencias y el mismo número de bindings en una revisión. El tiempo de consulta excluye la apertura. RSS máximo del proceso hasta cada medición, en KiB.

```text
ZIP bytes 5431186 DB bytes 319737856 import seconds 4.019 peak KiB 53756
query seconds 4.249 peak KiB 1225520
```

La instantánea completa materializa ambas colecciones. Su consumo de memoria limita las consultas grandes. El ensayo no estima el máximo de dos millones, revisiones acumuladas, donantes reales ni capacidad en Windows. Sin umbral de aceptación de rendimiento inferido.

## Alcance

B01 identidad y duplicados, B02 unidades y factor real, B03 MT04, B04 efecto y AIN-12C y B05 consumidores futuros siguen abiertas. Sin datos reales, migración, DDL, enlaces, V4.3, S02.3, AIN-S04, AIN-04 ni fusión del PR #9.
