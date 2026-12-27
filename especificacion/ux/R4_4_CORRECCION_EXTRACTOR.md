# R4.4a — Corrección del extractor documental

R4.5 no iniciado. R3-A usa propietario e ID combinados y fuente separada; B/C/D usan propietario e ID separados. El código histórico del extractor no está incluido: se sustituye por un extractor reproducible, sin atribuirle una implementación histórica no disponible.

- Se conservan los cuatro informes originales byte a byte. El extractor reconoce la tabla primaria por bloque, rechaza filas desconocidas y verifica el conjunto exacto de IDs, duplicados, cobertura por bloque y dictámenes.
- Resultado: A 31, B 116, C 73, D 73; 293 IDs únicos. Los 293 registros coinciden con R4.4 en propietario, dictamen, caso y localizador. No se detectó pérdida residual en ese índice.
- Se preservan adicionalmente 8 filas de capacidad sin ID (A 1, C 4, D 3), sin contarlas como criterios primarios. Las obligaciones narrativas permanecen en sus informes originales; no se afirma que el JSON las extraiga.
- JSON reproducible: `R4_4_EXTRACCION_VERIFICADA.json`. La fuente normativa separada de A se conserva; B/C/D no tienen columna equivalente y se registra null, sin inferirla.
- Seis pruebas de regresión satisfactorias: original, omisión A, duplicado, pérdida capacidad, fila desconocida, tabla ausente.

Desde la raíz ejecutar `python herramientas_documentales/extraer_r3.py` y `python -m unittest discover -s herramientas_documentales -v`. Histórico: R4.4a permitía `--write`; desde R4.4b está retirado y el control es solo lectura. Consultar el inicio vigente. La herramienta está fuera de codigo/ y no implementa AIN. El control es estructural, no certifica equivalencia normativa ni necesidad de bloqueos. R1–R7.1 y grafo intactos. WF-UX-08 abierto; SPEC candidata. Siguiente según R4.4a: R4.5; actualmente consultar INICIO_SIGUIENTE_CHAT.md.
