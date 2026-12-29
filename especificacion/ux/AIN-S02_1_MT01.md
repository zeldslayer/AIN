# AIN-S02.1-MT01 — conciliación documental de evidencia nativa

28-12-2026 Lima. Base e564a9225958f43fecd319afec4766c0fc3242cb, árbol f2b6c5e5efa09c64c5b55ad4a0cae0997065668d; PQA anterior bilateral run 52421604918 (Ubuntu 162158695039, Windows 162158695542). Aprobación E01–E07 en C01 AIN-S02-1-MT01; propuesta visible capturada retrospectivamente (no presellado Git). La autorización es de ejecución documental, no constatación de metadatos ni levantamiento integral. No iniciar S02.2, implementación, AIN-S04, AIN-04 ni fusionar PR #9.

## E01 — procedencia
ZIP privado AIN_ModTools_Evidence_01.zip: SHA-256 1e3904c67567183ff3b00d926342653b84a8ea4b45f5dbceddf149747970c942; 20 archivos, CRC correcto, 12 TSV con anchos coherentes, 4 COMPLETE, cuatro inventarios idénticos (761 prefabs, 43 AI). UTC 29-12-2026 01:19–01:20 (28-12 Lima). Unity.Application.version=1.0 no acredita versión CS1. CS1Version, Context, DLC, ModsAndCustomAssets y ModToolsVersion continúan pendientes del propietario; no extrapolar confirmaciones de extracciones anteriores. Identidad de Assembly-CSharp observada, no huella de binario. El [manifiesto](AIN-S02_1_MT01_EVIDENCIA.json) registra huellas de cada miembro; fuente original íntegra en Biblioteca, no publicada. CI comprueba integridad documental, no relee el ZIP privado.

## E02–E04 — conciliación individual
[Matriz](AIN-S02_1_MT01_MATRIZ.tsv): las 188 filas originales, 108 propiedades y 80 descripciones flags, enlazadas por línea y literal exacto de PropertiesC. MT01: 383 declaraciones, 50 tipos, 11 040 registros muestra. 103 propiedades tienen candidato estructural observado en entidad delimitada; no equivale a vínculo probado con control de Asset Editor. Cinco sin correspondencia unívoca (líneas 106–108, 123–124: Road Color, Shader, Model). Candidatos alternativos de AI no se fusionan ni se extrapolan; especialmente Can Modify, Pillar, Double Length. El tipo y nombre del campo observado son datos del motor en la muestra, el enlace UI sigue candidato.

MT02: 609 miembros en 27 enums, 74 relaciones campo-enum; clave tipo+literal única, decimal/hex coherente. 80/80 descripciones localizan miembro literal en enum correspondiente; no certifican significado documental. [Opciones](AIN-S02_1_MT01_OPCIONES.tsv): 543 ocurrencias de todas las listas explícitas, por línea y ordinal (463 coincidencias literales, 72 sin coincidencia literal en tipo candidato, 8 WaitingPath repetidos no desambiguados). No se cambian originales ni se inventan Property IDs.
- NetSegment+Flags WaitingPath y CombustionBan comparten 256/0x100: dos nombres, un valor; no equiparar significado ni asignar las ocho ocurrencias (97/99/101/103, ordinales 9/10) al alias sin evidencia. AccessFailed 2048/0x800 consta como miembro y descripción L158, no añadirlo a opciones originales.
- NetLane+Flags ForwardRight=80/0x50=16 OR 64; compuesto declarado, no bit independiente. Created=1; Stop2=512/0x200. Create y stop2 son literales históricos no equivalencias de UI verificadas.
- NetNode+Flags OneWayIn=16777216/0x01000000 (también FlagsLong; tipos distintos); L206 sin añadirlo automáticamente a listas. Campos Start/End Flags de LaneProp declaran NetNode+Flags o Flags2; listas L75/77/79/81 incluyen miembros de carril que no corresponden al tipo propietario. No reconstruir opciones de nodo a partir de las de carril.
- NetSegment+Flags2 y NetNode+Flags2 acreditados como tipos separados en campos con sufijo 2. FenceLeftlnvert, FenceRightlnvert, EventClose, Eventlnvert no normalizados; las discrepancias quedan pendientes de UI.
- Coexistencia de alias no implica identidad compartida de definiciones AIN. DP01–DP06 preservados.

## E05 — evidencia estructural
MT03: 36 prefabs, 2784 registros; VALUE=2028, FIELD_ABSENT=756, unidades UNVERIFIED=2784; archivo de observaciones editor 0 filas. 468/468 valores comparables de NetInfo coinciden con donante Master_v2. No inferir factor Max Slope, Speed Limit ni offsets; m_cornerRadius y m_cornerOffset no observados en propietarios inspeccionados, no declarar no aplicable.
MT05: 36 fuentes de relaciones, 40 prefabs en contexto (incluye cuatro targets adicionales); 1040 registros de contexto, 520 VALUE/520 FIELD_ABSENT, 520/520 valores NetInfo comparables coinciden con Master_v2. 360 consultas de enlaces: 26 PREFAB_REFERENCE, 14 NULL, 320 FIELD_ABSENT; 26/26 referencias comparables coinciden con donante (8 Elevated, 8 Bridge, 5 Slope, 5 Tunnel). Coincidencias por nombre+AI, no índice de carga: índices cambian; no usar como identidad estable. Familia es hint del extractor (180 prefabs UNMATCHED_AI); ausencia de campo no implica no aplicable ni alias de familia.
MT01 confirma m_doubleLength System.Boolean en RoadBridgeAI, MetroTrackBridgeAI, MonorailTrackAI y TrainTrackBridgeAI; muestra contiene True/False y subtipos que declaran el campo en RoadBridgeAI. Mantener Double Decker separado; no acreditar efectos de pilares, segmentos o nodos. AIN-12C intacto.

## E06 — disposición documental
| Reserva | Disposición ratificada para evidencia | Residuo obligatorio |
|---|---|---|
| B01 | Resolución parcial: identidad de campos, enums, miembros y valores observados; discrepancias individualizadas | UI, correspondencia de candidatos, duplicados y semántica; metadatos |
| B02 | Abierta, evidencia raw corroborada | observaciones comparables de editor y unidades/factores |
| B03 | Abierta, sin MT04 | comparación del mismo prefab/shader y tema/mapas |
| B04 | Resolución parcial estructural: referencias y Double Length | efecto contextual y propietario AIN-12C |
| B05 | Abierta | integración de consumidores futura y producción |
Ninguna reserva completa levantada. CA01–CA08, seis DP, 13 ratificaciones, código, schema SQLite 2, pruebas, PR #9 y main preservados.

## E07 — PQA y cierre condicionado
Entrada 93 lotes/416 registros/0 pendientes. C01 sucesor esperado 94/423/0 (7 aprobaciones de ejecución; no confundir con reservas pendientes). Reproducir PQA anterior íntegro y exigir 518 controles acumulados en SHA exacto Ubuntu/Windows; nuevo cotejo de población, literales, ordinales, integridad de evidencia documental y diff. E01 pendiente de cinco metadatos; E02–E06 documentados, E07 condicionado al PASS bilateral. Registro retrospectivo no certifica checkpoint de espera previo; no presentar otra ronda hasta sellar nueva revisión.
