# AIN-S02.2-V4.5-T11-B-PROCEDENCIA — expediente documental previo a ejecución

## Entrada
[Acta PRE-CIERRE](https://github.com/zeldslayer/AIN/pull/9#issuecomment-8261484213); [run 53004360082](https://github.com/zeldslayer/AIN/actions/runs/53004360082), SHA ebc5c521fe6eb1ea8f893d8afa0c8ae0102f3f2b, árbol 74ce07ddc1c782fe65c3025c10331e1604101474. Windows 164118214127, Ubuntu 164118214572, 676 controles por plataforma, 258 pruebas producto incluyendo 19 específicas, C01 182/591/0. El presente mandato autoriza exclusivamente procedencia documental y preparación de autorización. Rigen [PRE](AIN-S02_2_V4_5_T11_B_PRE.md), [K05–K07](AIN-S02_2_V4_5.md) y su ratificación. Se preservan T09–T10 y T11-A cerrados; T11-B CB01–CB07 no_evaluado; B01, B02, B03, B04, B05 y reserva de rendimiento abiertas. Sin lectura material nueva de fuentes, cotejo, importación, migración, T12, S02.3, AIN-S04, AIN-04 ni fusión PR #9.

## P01 — Inventario documental verificado y límites

| Fuente | Identidad histórica documentada | Evidencia |
|---|---|---|
| PropertiesC.txt | Git blob d877fbb87d8027bab58f9929990805f80f3d4bda; SHA-256 b688a8d7ae654050d8e29007f633576c7c06e000b9efb4c90efec0d4834a563c; 28041 bytes | [V4.1 SEAM](AIN-S02_2_V4_1_SEAM.md), §Cotejo read-only; [traspaso](FUENTE_TRASPASO.md), §Base y fuentes: diccionario nativo aportado por usuario, tercera versión |
| DICCIONARIO_INVENTARIO.tsv | Git blob 9f571d6b3296d1095fc27a8ff1a58ac2474124f8; SHA-256 b82af61882d7170c25383b51cd99ce4ddebfd5e7cf485484fb41529448b7918f | V4.1 SEAM; 188 filas, comparador independiente histórico, no importación |
| addons.zip | SHA-256 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7; siete miembros | [V4.2](AIN-S02_2_V4_2.md), §Evidencia; [WF-05](../../nativo/INVESTIGACION_WF05.md), encabezado; [WF-18](../../nativo/INVESTIGACION_WF18.md), §Fuente E18-01: entradas fechadas 2026-09-30, no acredita fecha de extracción ni versión del juego |

Se constata por inventario Git (sin abrir los bytes) que el ZIP histórico también existe como fuentes_ux/addons.zip, blob 29c692af76534e49274df4bbf44bf5d0ff6c0ce9. [Auditoría WF-UX-08](AIN_WF-UX-08_AUDITORIA_FINAL_RI01_RI15.md) documentó identidad anterior respecto al adjunto; esto rectifica la omisión de la copia histórica en PRE, no acredita la copia hoy. El nombre addons.zip figura también en el proyecto. No se ha leído, calculado hash ni extraído ninguna copia en este corte. La presencia previa en Git no autoriza nuevas publicaciones ni eliminación/rewrite del historial; en especial, no hacer público ningún resultado nuevo de cotejo ni copiar datos al repositorio. Si se desea retirar fuentes históricas, requiere evaluación y mandato aparte; no hacerlo aquí.

## P02 — Metadatos documentales, no ratificados para la ejecución

| Campo del contrato v1 | PropertiesC | addons |
|---|---|---|
| version | 1 (contrato, no edición de fuente) | 1 |
| name | PropertiesC.txt | addons.zip |
| source_kind | property_document | donor_export |
| format | text | zip |
| dialect | propertiesc-text-v1 | netinfo-zip-v1 |
| encoding | utf-8 | utf-8 |
| edition | «tercera versión» documentada; confirmar que es la edición correcta | desconocida; no inferir edición ni build de CS1 |
| tool | desconocida | desconocida; no inferir ModTools |
| tool_version | desconocida | desconocida |
| origin_date | desconocida | desconocida; 2026-09-30 corresponde a entradas históricas, no a la fecha de extracción confirmada |
| method | diccionario nativo proporcionado por propietario, método de elaboración/captura no acreditado | exportación tabular NetInfo aportada por propietario; herramienta, contexto y método de extracción no acreditados |

Los cinco metadatos MT-M01–MT-M05 de [MT01-E07](AIN-S02_1_MT01_E07_METADATOS.json) pertenecen exclusivamente a AIN_ModTools_Evidence_01.zip con SHA-256 1e3904c67567183ff3b00d926342653b84a8ea4b45f5dbceddf149747970c942. No trasladar versión de juego, DLC, mods, contexto ni herramienta a otra fuente. Campos opcionales no acreditados pueden quedar null solo con aceptación explícita y justificación; method es obligatorio no vacío. Un método descriptivo limitado (p.ej. «documento aportado por propietario; elaboración no documentada» o «exportación NetInfo aportada por propietario; método de extracción no documentado») requiere ratificación; no equivale a acreditar el método nativo. La evidencia de procedencia se conserva localmente, sin identificadores privados ni rutas en el repo. El expediente canónico privado por fuente se construye después de ratificación con las once claves exactas, JSON UTF-8 ordenado, compacto, ensure_ascii=False y SHA-256; no confundir estos hashes con huellas históricas. No se construyen ni sellan como si fueran metadatos definitivos en este corte. Contexto CS1, DLC, mods, autoría y origen si conocidos se registran como evidencia complementaria privada; no añadir claves al objeto de API.

## P03 — Preflight futuro y aislamiento

- Responsable: propietario en PC Windows aislado, usando checkout separado en el SHA de código certificado e7601c384bdc70a7130b94f210000855b908fcf8 o el sucesor documental ratificado que conserva exactamente codigo/. Python 3.15.3, SQLite versión efectiva; registrar entorno, RAM disponible, disco libre, estimación y método de medición antes de iniciar. No existe umbral de rendimiento ratificado; si insuficiente, detener. Conservar reserva V4.2 (RSS 1225520 KiB Linux) y V4.3.
- Fuentes copiadas localmente en solo lectura, sin cambiar originales; comprobar huellas exactas, incluida PropertiesC sin conversión de CRLF, inventario independiente y ZIP. Trabajar fuera del repo, CI, nube sincronizada y cualquier base real. Red desconectada si viable; no ejecutar código contenido en fuentes. No extraer ZIP a disco. Impedir mezcla de directorios, ruta SQLite nueva inexistente, sin enlaces a bases reales. Respetar límites Z06/PRE-03.
- Validar existencia, identidad y procedencia previa a cualquier importación; fuente diferente/ausente o metadatos obligatorios insuficientes => detener/no_evaluado. Verificar comparador independiente por localizador, no solo conteos; permitir lectura diagnóstica mode=ro/query_only de BD temporal únicamente si autorizada. Si hace falta un seam nuevo, detener y consultar; no modificar contrato, código o esquema en ejecución.
- Aplicar CB01–CB07 y secuencia PRE-03 solo tras mandato de ejecución específico y ratificación de procedencia; crear BD nueva versión 3, revisión 1 PropertiesC, 2 ambas, comprobar read-only/reopen; sin migración, sin DDL externo, sin claims/edges, sin reparación. Referencia PRE-02 congelada: 1116520 ocurrencias esperadas, no observadas. No publicar fuentes, rutas, valores, nombres de activos, filas, localizadores ni SQLite; solo agregado revisado por propietario y autorización expresa de publicación. Conservar informe privado y huellas antes/después. No borrar fuentes; limpiar temporales solo bajo control del propietario.

## P04 — Secuencia de autorización

Este documento es candidato pendiente de PQA bilateral. Tras PASS, presentar exclusivamente PRV01–PRV05 planificadas y selladas en C01. El propietario puede contestar con metadatos no sensibles y declarar los desconocidos explícitamente; conservar datos sensibles solo en el expediente privado, comunicar solo su estado aquí. No confundir ratificación PRV con permiso de ejecución. Después de registrar respuestas, PQA bilateral y cierre de procedencia, emitir mandato específico T11-B-EXEC, que debe señalar SHA y perfil certificados, aceptación de metadatos/limitaciones, aislamiento, lectura diagnóstica si procede, responsables, controles CB01–CB07, permiso para leer fuentes e importar exclusivamente en BD temporal y política de salida agregada. El mandato no se presenta como aprobado ni se ejecuta aquí. Cualquier riesgo de exposición, ausencia de evidencia o identidad discrepante bloquea la ejecución; no cerrar T12 ni V4 automáticamente.

## P05 — C01
Dos mandatos registrados retrospectivamente sin presellado (AIN-S02.2-V4.5-T11-B-PRE-CIERRE y AIN-S02.2-V4.5-T11-B-PROCEDENCIA); un lote prospectivo con cinco preguntas pendientes. Entrada 182/591/0; salida prevista 185/598/5. DO115/115. C01 y los 676 controles se revalidan por replay del SHA certificado. No presentar preguntas antes de PASS bilateral. Sin nuevos controles funcionales.

## Preguntas prospectivas (no presentadas hasta PASS bilateral)
AIN-S02.2-V4.5-T11-B-PROCEDENCIA-R1 — preguntas de ratificación; no autorización de ejecución.
PRV01 — PropertiesC: ¿Confirmas tercera versión y documento aportado por ti? Indica método de elaboración, herramienta/versión y fecha de origen si conocidos; si no, ratifica null en campos opcionales y el método limitado «documento aportado por propietario; elaboración no documentada».
PRV02 — addons.zip: ¿Confirmas que se trata de la exportación NetInfo aportada por ti? Indica herramienta, versión, edición y fecha de extracción si conocidas (30/09/2026 son fechas de entradas, no fecha confirmada); si no, ratifica null en campos opcionales y método limitado «exportación NetInfo aportada por propietario; método de extracción no documentado».
PRV03 — Contexto: ¿Puedes confirmar versión CS1, DLC, mods y entorno de captura de addons.zip, o aceptar explícitamente los desconocidos como reserva? No trasladar MT-M01–MT-M05 de la otra extracción; no publicar detalles sensibles.
PRV04 — Aislamiento: ¿Ratificas preflight local privado, entradas solo lectura con huellas, BD nueva temporal fuera de repo/CI/nube/producción, límites Z06, comparador independiente, mediciones y condición de detener si no se cumple? No ejecutar todavía.
PRV05 — Alcance: ¿Ratificas que la eventual lectura diagnóstica mode=ro/query_only solo de BD temporal quede incluida en el futuro mandato separado, con CB01–CB07, sin reparar, publicar datos reales ni migrar? No es autorización de ejecución; cualquier publicación será agregado autorizado.
