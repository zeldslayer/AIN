# AIN-S02.0 — Auditoría de requisitos (2026-12-28, Lima)

Base: `0f024e3dd8a489d589397276338ea9222d0119c5` (main), árbol `379538f160e473f506a9730237abd519f97e1113`. PR #8 integrado; Issue #4 cerrado. AIN-S02 permanece **not-started / not-authorized** para implementación. Solo auditoría autorizada. No iniciar AIN-S04 ni AIN-04.

## Autoridad y población
Ticket [AIN-S02](../../.scratch/ain-vanilla-edition/revision_ux/issues/AIN-S02.md), [grafo](../../.scratch/ain-vanilla-edition/revision_ux/DEPENDENCIAS.json), [diccionario](DICCIONARIO_NATIVO.md), [P23–195](COTEJO_P23_P195.md), [S1.2](RI11_S1_2_CRITERIOS.md), [S1.3](RI11_S1_3_CRITERIOS.md), [R9](RI11_S1_5_DISPOSICION_CONSOLIDADA.md), [G1](RI11_G1_01_RESOLUCION.md). Prevalecen las ratificaciones y sustituciones explícitas, no casos históricos. 6 obligaciones propias agrupadas: RC-001,025,038,062,096 y CP-12; 18 P de alcance directo: P068, P069, P085–P099 y P153. P025/149/164/190 son referencias complementarias de RC096/CP12, no nuevos propietarios. US-063/089 contribuidas; sin US/AT primarios; AT-09/22 candidatos por CP12, no ejecutados.

## Requisitos y criterios candidatos (no ratificados como nuevo diseño, no ejecutados)
| ID | Fuente | Caso positivo / negativo observable | Frontera |
|---|---|---|---|
| S02-CA01 | RC001; P068,087,093 | Entidad+nombre literal y contexto AI/familia/elevación: la misma propiedad devuelve una entrada central desde inspector, diagnóstico, ayuda y ficha; homónimos de entidades distintas no se fusionan. No generalizar efectos. | Consulta común; cuatro consumidores, integración completa al estar disponibles |
| S02-CA02 | RC025; P085,086,088 | Literal inglés exacto (incluye grafía), traducción, interpretación y observación separados. Panel manual conserva nombre nativo. Tooltip ausente, efecto desconocido y ausencia de efecto observado no equivalentes. | Dominio/ayuda |
| S02-CA03 | RC038; P089,090,094,096 | Conservar raw y procedencia del donante, orden, valores y significado de opciones nativas, agrupación visual propia AIN sin alterarlos; corrección añade historial. WaitingPath duplicado permanece distinguible sin inferir enum distinto. | Importación/consulta/historial |
| S02-CA04 | RC038; P091,095,096,153 | Native Flags independiente con descripción y evidencia, reutilizable por condiciones de producción (AIN-08C); Native Network Tags separados de Catalog Tags. No asignar bits ni unir Create/Created, stop2/Stop2, ForwardRight u opciones ambiguas sin evidencia. | Contrato de consulta; consumidor 08C futuro |
| S02-CA05 | CP12; P069,092,097; P149,164,190 | Cero explícito, desconocido y no aplicable separados; disponibilidad, aplicabilidad, evidencia y efecto independientes. Inspector, vistas y diagnóstico conservan estado del valor, aplicabilidad y evidencia. Hipótesis no bloquea; incumplimiento acreditado de regla aplicable sí. No inventar límites. | Dominio/diagnóstico |
| S02-CA06 | RC062; P069,093,097; G1 | Identificar superficies Asphalt, Pavement, Gravel, Ruining, Grass como categorías dependientes ratificadas para planificación (apariencia cambia sin modificar asset original); regiones personalizadas _d no sustituidas directamente, coexistencia por máscaras; paleta neutral. Caso sin evidencia conserva desconocido. No inferir dependencia por disponibilidad de flags. Comparación del mismo prefab/shader, mapa _r/_p, configuración comparable con/sin tema identificado y resultado observado pendiente. Tiling por scripts/mods excluido. | Consulta documental; evidencia de motor separada |
| S02-CA07 | RC096; P025,068,087 | Valor nativo y métrico con unidad/factor/fuente acreditados; sin factor conservar raw y conversión desconocida; sin redondeo ni deducir precisión de incremento o sistema de medida a partir de región/estilo de diseño, señalización, marcas o lado de conducción. Max Slope es caso ambiguo. | Dominio/consulta |
| S02-CA08 | Scope; P098,099 | Double Length y Double Decker independientes; comportamiento de pilares requiere prueba y propietario posterior AIN-12C. Incorporación progresiva sin ampliar AIN-03; sin CRP/modelador automáticos ni mods obligatorios. | Alcance/contrato |

## Cotejo de fuente y donantes
[PropertiesC.txt](../../fuentes_ux/PropertiesC.txt) y [inventario](DICCIONARIO_INVENTARIO.tsv) (213 líneas originales; 188 filas de inventario: correspondencia literal 188/188, las restantes 25 son encabezados o vacías. Localizadores, no Property IDs ni enums). Ejemplos constatados: Max Slope L8, Enable Bending Segments/Nodes L25–26, Double Length L47, opciones de lane L73–81, WaitingPath en segmentos L97/99/101/103, Created L129, Stop2 L138, AccessFailed L158, OneWayIn L206. No se certifica verificación del motor. 
Fuente donantes externa de proyecto: addons.zip, SHA-256 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7, integridad CRC comprobada, 7 archivos, maestros 761/761 filas, lanes 4385, laneprops 31508, nodes 2333, segments 1676 (filas de datos). LaneProps/Nodes/Segments contienen valores raw de flags; presencia no prueba bits ni efecto. No se publica el archivo original ni se traslada su contenido privado al repositorio. El cotejo de población es documental, no una importación funcional ni equivalencia semántica individual.

### Contraste mínimo de correspondencia (cabeceras y cobertura)
| Entidad / literal | Campo donante constatado | Límite |
|---|---|---|
| Road: Half Width, Pavement Width, Max Slope, Bending Segments/Nodes | Maestro v2: m_halfWidth, m_pavementWidth, m_maxSlope, m_enableBendingSegments, m_enableBendingNodes; 761 valores no vacíos por campo | Correspondencia nominal, no unidad/efecto demostrado; Bending no se fusiona |
| Road: Create Pavement/Gravel/Ruining | Maestro v2: m_createPavement/Gravel/Ruining | No demuestra Map Theme observado |
| Lane: ancho, offset, tipo, dirección | Lanes: Width, VerticalOffset, LaneType, Direction | No inferir efecto |
| Lane prop: condiciones | LaneProps: FlagsRequired/Forbidden y Start/EndFlagsRequired/Forbidden; 31508 valores no vacíos por campo | No columnas Required/Forbidden2; no reconstruir faltantes |
| Node: condiciones | Nodes: FlagsRequired/Forbidden; 2333 valores no vacíos por campo | No inferir valor binario |
| Segment: condiciones direccionales | Segments: ForwardRequired/Forbidden y BackwardRequired/Forbidden; 1676 valores no vacíos por campo | WaitingPath duplicado no resuelto por nombre |
| Double Length / Double Decker | Sin columna explícita en maestro v2 | Ausencia en exportación no prueba ausencia de propiedad |

Cotejo del gate para planificación: parcial (población, literal y correspondencias nominales). Cotejo semántico campo a campo, identidad interna, conversiones y efectos se mantienen pendientes; no autoriza S02.1. 

## Dependencias
Único prerrequisito directo AIN-S01 cerrado; no añadir aristas. 73 nodos, 159 aristas, 4 cerrados, 60 no iniciados, 9 agregados. 17 dependientes directos todavía protegidos: AIN-16, AIN-27, AIN-S04, AIN-07B/C/D/E, AIN-08A/C/D, AIN-12A/C, AIN-19A/B/C/D, AIN-21A. AIN-04 depende de AIN-03, S01 y S04; S02 no lo desbloquea por sí solo. AIN-S01 conserva familias, contexto, cinco servicios SC y SQLite 2; AIN-03 no se reabre.

## Campos semánticos a preservar (sin fijar esquema)
Property ID estable, nombre/descripción nativa, entidad, tipo, unidad, opciones, referencia, traducción, interpretación, aplicabilidad, comportamiento, evidencia, verificación, relaciones, control y validación; los localizadores de filas no son Property IDs. Identidad interna sin evidencia permanece desconocida. La decisión sobre representación, claves físicas y persistencia queda para diseño ratificado.

## Brechas y reservas
- B01: identidad interna/bit de duplicados y flags sin fuente verificable. No colapsarlos; mantener ocurrencia de fuente y estado desconocido. No asumir que duplicado demuestra dos bits.
- B02: conversión de unidades no acreditada (Max Slope, otros sin factor). Conservar raw.
- B03: evidencia funcional RC062 residual de G1 (mismo prefab/shader, _r/_p y temas comparables); no se declara levantado D de ejecución.
- B04: efecto específico de AI/familia/elevación y Double Length; no generalizar por nombre; AIN-12C conserva su propietario.
- B05: integración de cuatro consumidores y producción exige fronteras públicas verificables; no declarar consumidor futuro implementado. P068 y P153 siguen vinculantes.

## Plan candidato de ejecución posterior (cada paso exige autorización)
S02.1 contrato e identidad, estados y procedencia (CA01–03/05); acordar alcance poblacional, clave de desambiguación y persistencia antes de TDD.
S02.2 importación literal, inventario, donante e historial (CA02/03/07), con pruebas de duplicados, falta de factor y cambios no destructivos.
S02.3 registro independiente Native Flags y tags (CA04), no asignar bits sin evidencia.
S02.4 consulta contextual y fronteras de consumidores (CA01/05/06/08); integrar consumidores existentes sin implementar propietarios futuros.
S02.5 auditoría de aceptación CA01–08, evidencia G1 residual o reserva explícita, regresión bilateral, PQA sucesor; cierre solo con autorización.
No se fija DDL, payload, interfaz editable ni esquema nuevo en esta fase. Ratificar decisiones de diseño y CA antes de implementación. No confundir aceptación documental con funcional.
