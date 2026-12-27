# Contrato maestro — v0.2, WF-19
Fecha: 2026-12-04. Base: continuidad v1.28. Estado: contrato lógico aprobado en §9; se preserva propuesta histórica §§1–8; no DDL ni implementación. CONTEXTO.md prevalece. Este documento organiza las adendas de MODELO_DATOS.md sin revocar evidencia ni aprobar candidatos dimensionales.

## 1. Fuente única y alcance
Una fuente de verdad local, aplicación y Excel derivados del mismo contrato. Cinco dominios: normativa/evidencia, biblioteca, redes/geometría, función/presentación, gestión. No editor de CRP ni generación procedural en juego. No adoptar framework, UI, motor de render ni catálogo final aquí. Modelo relacional lógico; nombres en inglés provisionales, textos de gestión en español y publicación en inglés. No convertir automáticamente los siete perfiles de trabajo en diseños aprobados.

## 2. Entidades y relaciones candidatas
| Entidad lógica | Identidad / alcance / relaciones |
|---|---|
| Source / Evidence | Referencia estable, edición, URL/documento, página/tabla, fecha de consulta/vigencia, ámbito y condición; nivel de evidencia y notas. Referencias, no originales. Una afirmación puede tener varias evidencias. |
| RegionalProfile / DimensionRule | Perfil y handedness de referencia, clase/contexto, tipo de vía/vehículo, condiciones, velocidad, AADT/PCU si aplica, vigencia; dimensión original y adaptación; N/S/W opcional por contexto sin ratificar. |
| PieceDefinition | Definición reutilizable de componente, prop/árbol, barrera, marca, soporte u otro subtipo; dimensiones conocidas, origen/donante, material, dependencias y restricciones. No confundir pieza con su instancia. |
| Asset | ID estable opaco respecto de región, medidas y nombre; código descriptivo mutable, título, familia, AI/categoría, edición Vanilla, zona, estado; perfil(es) mediante relación; registro de publicación y revisión. Tipo de red carretera/auxiliar; otros tipos no decididos. |
| AssetLevel | Asset 1:N niveles existentes; carretera Ground/Elevated/Bridge/Slope/Tunnel según corresponda; auxiliar exactamente uno, etiqueta interna propuesta Single, no enum nativo ni Ground inferido. Donante, AI y propiedades específicas. |
| Geometry / GeometryRevision | Definición transversal física ordenada, reusable entre configuraciones si idéntica; revisión explícita; niveles pueden apuntar a la misma revisión. W/HW/PW y C para carretera; envolvente propia para auxiliar. Restricción longitudinal, zonificación efectiva cuando aplique, geometría y uso por separado. |
| ComponentPlacement | Instancia de pieza en revisión de sección: orden, ancho nominal, región PW_L/C/PW_R cuando procede, posición, ancho útil, altura y superficie; partición física disjunta. Referencia a regla/evidencia de dimensión. |
| LaneRole / LaneInstance | Identidad lógica dentro de asset/configuración y correspondencia explícita por nivel; base compartida solo para parámetros consultados en WF-05. Cada instancia conserva geometría real por nivel, referencia física (una o varias franjas cuando justificado) o soporte auxiliar explícito, dirección, X, ancho, Y, speed, datos de parada y evidencia. No emparejar por índice automáticamente. |
| Presentation / Placement | Marca/prop/árbol/barrera integrada y representación, referencia a anfitrión y nivel, XYZ, marco, giro, repetición, flags por dominio, huella/resguardo, solape permitido o conflicto; predeterminado vs sustitución dinámica nativa/mod. Piezas físicas incluidas en la partición no vuelven a sumar ancho. |
| LocalTreatment / NetworkRelation | Tratamientos de nodo/estación/terminal/transición y corredores de networks independientes, restricciones longitudinales; vínculo sin asumir conectividad funcional. Extensible a WF-38/39 sin fijar double-decker. |
| Donor / NativeObservation | Prefab, elevación, LaneIndex y valores brutos como evidencia; nombres de campos confirmados solamente; valores originales intactos y separados del diseño ARN. |
| Dependency | Relación a DLC, recurso, asset o mod; rol autoría/ejecución/opcional, ámbito familia/donante/asset/nivel/pieza; evidencia y estado. None del dump no demuestra ausencia de DLC. |
| Economy / CompatibilityRecord | Economía y ruido por alcance/nivel o asset según evidencia, unidades AI, método y donante, datos pendientes de WF-18. Compatibilidad vinculada a revisión, criterio, fecha, resultado y evidencia; no fase nueva de pruebas. |
| Collection / Membership | N:M assets, perfiles y colecciones; estado de publicación. No duplicar asset solo por pertenecer a otra colección. |

Cardinalidades y nombres son propuesta lógica, no tablas SQL obligatorias. Un asset puede representar varias regiones; GeometryRevision no es asset, y una sección no es prefab independiente publicable. No crear una tabla distinta por región, anchura o variante. N/S/W pertenece a la relación entre diseño y contexto/regla, con posibilidad de exposición como atributo descriptivo, no PK. D/E/G/F/V son comparaciones separadas: dimensión, envolvente, geometría, función, visual; coincidencia W no implica equivalencia. La identidad pública final y deduplicación se resuelven WF-04/10.

## 3. Identidad, reutilización y edición
IDs permanentes legibles (p.ej. NET-000123, GEO-000045; prefijos solo ilustrativos). No usar ancho, nombre, país, N/S/W, LaneIndex o título Workshop como PK. Reutilizar definiciones y geometría mediante referencias explícitas, no por coincidencia numérica ni hash solo. Distintas configuraciones funcionales/visuales predeterminadas pueden necesitar assets distintos, aun con geometría compartida. Árboles dinámicos nativos, otros props dinámicos mediante mods; núcleo sin dependencia obligatoria. Una edición de geometría compartida crea una revisión; modificar una carretera no propaga silenciosamente a otras: elegir explícitamente adoptar nueva revisión o editar copia. Lo mismo para una pieza cuya modificación afecte dimensiones/representación publicadas; evitar duplicar fichas sin cambio material. Identidad y revisión son diferentes. Historial mínimo suficiente, no event sourcing ni colaboración multiusuario presumida.

## 4. Medidas, cálculo y validación
- Original con unidad, definición de medida, contexto y evidencia; conversión exacta; adaptación ARN con método (P13 truncamiento vs alternativa deliberada), motivo y estatus. Agregado/neto/útil/huella/holgura son significados distintos, igual que cota vertical, pendiente y longitud localizada. No truncar donante, coordenada o magnitud vertical solo por ser numérica. Conservar velocidad de proyecto, legal, recomendada y juego separadas; speed nominal = km/h/50.
- Propuesta de cálculo decimal exacto, sin redondeo binario como autoridad; nominal de diseño a 0.1 m truncado, valores originales y derivados conservan precisión, visual hasta 3 decimales; conversión de ft exacta 0.3048 m. Formato de almacenamiento decimal textual o entero escalado con escala explícita a elegir al implementar; no fijar rejilla de 0.1 para todos los datos. Derivados se recalculan, no editan como autoridad paralela; si W objetivo o PW de diseño introducido, comprobar contra resultado físico. Precisión/tolerancia de importación explícita, no esconder errores de suma.
- Carretera: partición física desde -HW hasta +HW, W=sum anchos físicos, HW=W/2; límites simétricos de PW, suma de cada lateral PW y de C=2(HW-PW), PW no negativo y menor HW. Anchos de componentes y contenido pueden ser asimétricos. X inicio/fin acumulativo y centro derivado. Si una franja atraviesa límite C/PW, desglose explícito de ocupación por zona sin duplicar su ancho; parking debe permanecer íntegro en C. Lane vehicular coincide con ancho físico del carril, peatonal con ancho útil; soporte auxiliar y overlays documentados no duplican W. Separador físico de bici suma una vez, bordillo/marca visual no. TWLTL físico con marcas, sin lane vehicular. Ciclo mediana restricción recta, no garantía nativa.
- Reglas de carretera: W 8–64; zonable bilateral modular 8, excepción gravel W_físico=W_zoning_efectivo−2 solo con evidencia específica (10/12 confirmado); no extrapolar; W libre no zonable dentro límites. PW≥1.5 solo Ground/Slope; autopista fijo 1.5 en esos niveles; otros niveles sin mínimo pero coherencia geométrica. No afirmar PW=0 aceptado por motor. Auxiliares: único nivel y ancho propio (W<8 admitido), sin aplicar módulo/PW de carretera. No inventar rango numérico ni usar PW=0 para representar no aplicable.
- Huella vs ancho útil y espacio de trabajo de barrera separados. Registrar anfitrión y marco de referencia del prop; no inferir inversión LHT ni colisión. Solape visual intencional y overlay funcional con evidencia se distinguen de conflicto físico. Piezas con huella desconocida no pueden certificarse libres de conflicto. Tratamientos localizados no se extienden a todo el segmento uniforme automáticamente.
- Niveles: compartir tipos/categorías/permisos/Allow Connect consultados según WF-05, con correspondencia de roles explícita. Parada StopType/Stop Offset/Center Platform específica por nivel; preservar 0 y false observados, no heredar por defecto. Geometría, speed, offsets, props, AI, flags y evidencia no se heredan por la aclaración. Conservar observaciones originales y discrepancias explícitas, no producir niveles inexistentes. Selectores 1/2 separados, Mixed parcial y None observado no equivalen a desconocido; no fabricar máscara ni algoritmo. No validar comportamiento por coincidencia de geometría.

## 5. Semántica de faltantes y estado
Cada dato relevante puede ser conocido (incluye cero/false/None nativo), desconocido (valor ausente y motivo), no aplicable (sin valor y motivo), o pendiente de decisión (candidato separado). No usar 0, texto vacío ni None nativo como comodín de null. Evidencia de valor y cumplimiento son independientes; separar observado/documentado/adaptado/no acreditado y procedencia (no fijar aquí taxonomía final de perfiles). Diferimiento JP/IT explícito y condición de reapertura, no exclusión permanente. Estado de alcance, estado de datos, resultado de comprobación geométrica y compatibilidad en juego separados de los seis estados de producción ya acordados.

Validación propuesta en tres clases: error estructural (IDs, referencias, geometría inconsistente, restricciones vinculantes incumplidas); advertencia/pendiente (datos desconocidos, desviación normativa, comportamiento X, cabida sin huella); no aplica (por tipo/ámbito). Permitir conservar borradores incompletos o inválidos con diagnóstico, pero impedir marcarlos como listos/exportarlos como ficha final si fallan sus requisitos; exportación de diagnóstico siempre identificada. No eliminar evidencia original aunque difiera de ARN. Reglas de fuente reales se evalúan en su contexto, no equivalen a reglas ARN; una geometría válida no certifica juego. Los seis estados se conservan; criterios detallados de transición quedan WF-11.

## 6. Persistencia, intercambio y versionado (propuesta)
| Opción | Beneficio | Coste/riesgo |
|---|---|---|
| SQLite local maestro | Relaciones, restricciones, transacciones y consultas, archivo local único | Necesita aplicación o editor compatible; migraciones y copia coherente |
| JSON como maestro | Legible, portátil, diffs fáciles | Relaciones y actualizaciones atómicas requieren validación propia; consultas y cambios globales más laboriosos |
| XLSX como maestro | Edición masiva familiar | Referencias, tipos, historia y sincronización frágiles; duplicación y fórmulas manipulables |

Recomendación SQLite local, sin servidor obligatorio ni decisión de framework. JSON versionado como formato de intercambio/copia legible; Excel derivado y auditable, con hojas por entidad y vistas aplanadas, IDs estables y revisión de origen. Si se requiere editar en Excel, importación explícita de campos autorizados: validar, previsualizar altas/cambios/conflictos, aplicar transacción o rechazar lote; no sincronización bidireccional silenciosa, fórmulas/derivados no autoridad; no importar libro obsoleto sin resolver conflicto de revisión. No decidir todavía columnas de plantilla ni UI de importación. Exportaciones PNG/SVG/XLSX/CSV de una revisión consistente. No crear archivos reales en WF-19.

Separar schema_version (migración), catalog_revision (edición de datos), revision de asset/geometría/pieza relevante y versión publicada/Workshop si existe. No confundir con versión del ZIP de continuidad. Copia previa a migración, migración explícita, exportación completa portable y registro mínimo de cambio (fecha, entidad/revisión, motivo/origen); no borrado silencioso de referencias publicadas, archivado o retiro. No imponer Git, nube ni histórico de cada pulsación. Reproducibilidad de fichas exportadas por revisión; reglas y evidencia versionadas cuando cambia su contenido.

## 7. Casos de consistencia de diseño (conceptuales, no ensayos)
| Caso | Resultado exigido al contrato |
|---|---|
| IT 2.50 agregado, 2×1.25 original | 2×1.2=2.4 por P13 o 2×1.3=2.6 alternativa deliberada registrada, sin escoger aquí ni llamar cumplimiento a 2.4. |
| Gravel vanilla 10/12 | W físico 10, HW 5, zoning efectivo 12 como caso corroborado; no deducir otros módulos. |
| Dos regiones, geometría idéntica, distinta señal fija | Compartir GeometryRevision, evaluar configuraciones/asset separados; no exigir mod. |
| Andén tram por nivel | Stop Offset 0 y Center Platform true donde confirmado; ausencia de evidencia en otro nivel no es false ni herencia automática. |
| Barrera auxiliar W 0.8 como donante ilustrativo | Nivel único; PW no aplica; no error W<8. No certifica ancho de diseño ni colisión. |
| Árbol en acera con huella desconocida | Mantener ancho físico/útil y advertencia de cabida; no sumar huella otra vez ni marcar cabida comprobada. |
| TWLTL y lane overlay | Un solo espacio físico; TWLTL sin lane vehicular; overlay legítimo documentado no suma W. |
| Una geometría compartida editada | Nueva revisión, no modificar automáticamente otros assets ni fichas publicadas. |

## 8. Ronda HITL P21–P26 (pendiente)
- P21: ¿IDs estables independientes de atributos mutables y separación de asset/configuración/geometry revision, reutilización explícita sin propagación silenciosa? Recomendación sí.
- P22: ¿modelo por tipo de red y niveles existentes, auxiliar Single conceptual sin Ground presumido, roles de lane con parámetros consultados comunes y datos específicos por nivel? Recomendación sí.
- P23: ¿original/exacto/adaptado y medidas semánticas separadas, cálculo decimal exacto y derivados recalculados, faltantes/no aplica/0/false distintos, evidencia y validación separadas? Recomendación sí.
- P24: ¿permitir borradores con diagnósticos y bloquear promoción/ficha final por errores o requisitos faltantes, sin fases nuevas ni promesas de validación de juego? Recomendación sí.
- P25: ¿SQLite local maestro, JSON versionado para intercambio/respaldo y Excel derivado; permitir edición Excel únicamente mediante importación explícita validada con revisión y previsualización, no doble maestro? Recomendación sí; si solo consulta/exportación Excel, omitir importador inicial.
- P26: ¿separar versión de esquema, revisión catálogo/entidades relevantes y versión publicada, preservar referencias históricas y copias antes de migración, sin colaboración multiusuario ni event sourcing inicial? Recomendación sí.
No resolver WF-19 hasta respuesta; si cambia P25, refinar implementación de persistencia en siguiente ronda. La propuesta no ratifica esquema, N/S/W, dimensiones regionales, identidad pública, tecnología UI ni datos faltantes. WF-10/20 siguen bloqueados por este ticket. No se necesitó reabrir addons.zip para decisiones de contrato; la evidencia relevante ya está documentada en WF-05/08.

## 9. Resolución HITL v1.30 (prevalece)
P21–P26: sí explícito del usuario. Se aprueban las recomendaciones de §8: IDs estables y revisiones de geometría explícitas; niveles existentes y alcance por tipo; decimal exacto, medidas originales/adaptadas y estados de dato; borradores con diagnóstico, bloqueo de promoción por incumplimientos; SQLite local maestro, JSON versionado, Excel derivado, importación explícita validada con previsualización si se ofrece edición; versionado separado de esquema, catálogo, entidades y publicación. No doble maestro. Se interpreta P25 como autorización de importación controlada, sin fijar si se incluye en el MVP (WF-20). Entidades lógicas y responsabilidades aprobadas, nombres/campos físicos/DDL/migraciones concretas no fijados. N/S/W, geometrías regionales, motor gráfico, UI y marca siguen sin aprobación.

Nuevo requisito del usuario: generación de thumbnail 109×100 y tooltip 492×147 para distinguir características de las carreteras en CS1, además del nombre; snapshot mínimo 1×1 admitido para ahorrar espacio. [WF-40](../tickets/WF-40.md) resolverá diseño gráfico y exportación. Propuesta no ratificada: metadatos derivados por asset/revisión, versión de plantilla, estado de regeneración y referencia a salida PNG; no almacenar imágenes como autoridad geométrica ni exigir BLOBs. No confundir snapshot con vista superior o preview Workshop. El requisito es compatible con la fuente única aprobada.


### Referencia v1.52 (WF-18, investigación parcial)
Economy mantiene alcance por nivel/prefab y separa bruto AI, editor, UI, dato objetivo y evidencia por magnitud; ver [adenda del modelo](../MODELO_DATOS.md) y [protocolo](../nativo/INVESTIGACION_WF18.md). No cambia P21–P26 ni reabre WF-19; sin conversión o coeficientes ratificados.

### Referencia v1.53 (WF-18)
Volcado AI recibido: [cotejo](../nativo/COTEJO_AI_WF18.md). Unir por PrefabName y corpus; campo ausente no se rellena con getter cero. Valores brutos observados separados de UI y objetivo. Metadatos pendientes, sin escala UI ratificada. Sin reabrir WF-19.

### Referencia v1.54 (WF-18 cerrado)
[Resolución](../tickets/WF-18.md) y [adenda](../MODELO_DATOS.md): evidencia AI y procedencia completadas, magnitudes por nivel y donante, estimación trazable o pendiente; UI no verificada y no aplicada. No cambia P21–P26 ni reabre WF-19.

## Insumo de investigación WF-38 v1.55
[Modelo y evidencia](../nativo/INVESTIGACION_WF38.md): candidatos de asignación de soporte, procedencia, bounds/huella/colisión diferenciados y relaciones de dos tableros. No altera contrato lógico aprobado, sin DDL ni ratificación.

## Insumo WF-38 v1.56
[Cotejo](../nativo/COTEJO_PIERS_WF38.md) y adenda de MODELO_DATOS: roles y estados nativos, límites de bounds/huella/colisión, Doubledecker pendiente de selección. No cambiar contrato aprobado ni DDL.

## Adenda v1.65 — decisiones posteriores WF-12
N/S/W contextual ratificado, no PK; se mantiene el contrato lógico de §9. [Resolución](../tickets/WF-12.md) exige ancho vehicular nominal uniforme por carretera de diseño, con bus/trolebús/tranvía integrados del mismo ancho o candidato excluido por incompatibilidad. Diagnosticar incumplimiento en diseño/promoción, sin imponer igualdad a registros fuente/donante ni componentes no vehiculares. No se aprueban campos físicos ni DDL.

## Referencia v1.73 — entrega ratificada
[WF-11](../tickets/WF-11.md) P103–P110 fija criterios de promoción manual, exportación con manifiesto, evidencia por revisión y publicación con validación real. No modifica el esquema conceptual ni aprueba DDL. Consultar [criterios](../entrega/PROPUESTA_WF11.md).
