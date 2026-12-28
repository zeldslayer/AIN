# AIN-03 — auditoría de aceptación (28-12-2026, Lima)

**Dictamen:** evidencia técnica favorable para el alcance Ground protegido, con una comprobación puntual pendiente de trazabilidad GUI de eliminación. No es cierre ni autorización AIN-04.

## Base fija y puertas
- main: `6e124bfa5db8540fc75d47920dc55406dd79fac0`; árbol `fe24ad4a5ae5790d45b778597f35b7e5991aada2`, idéntico al candidato CI `6db824da9670972b6d3593a4b8a44d00d573e794`.
- Tag `v1.103.4` -> `58f386cacf07464d3ae6057db85c3256a1298756` (importación original); ZIP original SHA-256 `6ddde47bcfeea12b372d74c038a0ba19ebb70807d3247e3061948848ae1769a9`.
- WF-INFRA-01 cerrado en [PR #1](https://github.com/zeldslayer/AIN/pull/1#issuecomment-8148559275). [CI 52182216031](https://github.com/zeldslayer/AIN/actions/runs/52182216031): Windows y Ubuntu success, 49/49 producto cada uno, 45/45 documental, 8/8 infraestructura; C01 59 lotes, 328 registros, 0 pendientes. Evidencia CI anterior reconsultada, no nueva ejecución de esos jobs. El perfil Git V1 se aplica al bootstrap y no debe relajarse.
- Reejecución **nueva** de las 21 pruebas independientes de Qt, Python 3.12.16, en copia temporal de archivos del commit fijado, blobs comprobados con git hash-object: 21/21 OK, 0.016 s. Primer intento: 20 OK y un error por omitir la fixture legacy_v1.sql en la copia, se recuperó el blob exacto c7db4a26ad1d5786ceb328c3e8f5e36f1507dc03 y se repitieron las 21 sin cambios de pruebas. PySide6 ausente en este entorno; las restantes 28 no se reejecutaron localmente.
- No se hizo nueva salida PQA ZIP ni perfil sucesor; PQA histórica y Git V1 acreditan la base, y la salida del futuro cierre requerirá perfil sucesor autorizado, C01 y diff. Sin cambios a main, código, tests, grafo ni contratos.

## Matriz
Autoridad: [SPEC v1.1](https://github.com/zeldslayer/AIN/blob/6e124bfa5db8540fc75d47920dc55406dd79fac0/especificacion/AIN_SPEC_v1.1.md#L58) y [ticket histórico](https://github.com/zeldslayer/AIN/blob/6e124bfa5db8540fc75d47920dc55406dd79fac0/.scratch/ain-vanilla-edition/issues/03-ground-editor.md). Se cotejó código y afirmaciones de pruebas, no solo nombres.

| CA | Dictamen | Evidencia |
|---|---|---|
| US-014 | Conforme técnicamente; confirmación GUI puntual | Ground.insert/remove/move/modify, GroundDialog.remove_selected y edición contextual, test_edit_order_and_roundtrip, test_ground_inspector_and_reorder, test_ground_insert_zone_from_widgets, test_ground_views_cross_selection, test_contextual_positions_after_recalculation; manual v1.100 inserciones/vecinos. El resumen v1.99 P03 tiene observación sobre inserción; no hay PASS literal individual de eliminación GUI en los registros examinados ni aserción directa de clic Eliminar. |
| US-015 | Conforme | ground.py dimensions/components y exactitud Fraction (evidence.py); test_exact_asymmetric_section, test_complete_component_center_and_integrated_curb, test_native_dimension_names_and_exact_values_update, test_physical_limits_and_selected_center_on_both_views. |
| US-021 | Conforme | PW único por lado, particiones derivadas; test_exact_asymmetric_section y demo v1.99 P02 OK; contenido asimétrico permitido. X=0 referencia del asset, no eje de tráfico impuesto. |
| US-023 | Conforme | test_crossing_partition_and_invalid_draft, test_complete_component_center_and_integrated_curb, test_ground_minimum_and_empty_draft_diagnostics, test_exact_bounds_and_semantic_marks, test_ground_partition_inspector_and_mouse. Marca y bordillo integrados de ancho físico cero, diagnóstico de incompatibilidades, partición por zona. |
| US-072 | Conforme | test_ground_views_cross_selection, test_ground_partition_inspector_and_mouse, test_ground_scroll_and_coincident_mouse, test_coincident_mark_cycles_both_surfaces_at_even_and_odd_pixel_widths, test_rev12 y verificación manual sincronía/coincidencias/cotas. Vista selecciona; edición numérica por tabla/inspector; no edición geométrica por píxeles. |
| Persistencia | Conforme | test_ground_numeric_draft_confirm_reopen, test_catalog_ground_revision_preserves_evidence, test_failure_after_insert_rolls_back_and_stale_write_rejected; demo v1.99 P06 OK. |
| Borrador inválido y recuperación | Conforme | REV-08/11 y F01; errores sintácticos bloqueantes, advertencias dimensionales no bloqueantes, no corrección implícita. |

## Evidencias y reservas
- REV-10: 17; REV-11: 14; REV-12: 24; total **55** aprobaciones acumuladas, con confirmación de cobertura de los 14 criterios anteriores sin sumarlos otra vez. Los 14 PASS de v1.100 se mantienen como evidencia histórica sin inflar el recuento. Fuentes: codigo/evidencia/REV10_CIERRE_v1.101.2.md, REV11_CIERRE_v1.102.1.md, REV12_CIERRE_v1.103.4.md y continuidad/fuentes/AIN03_V1100_MANUAL.md.
- F03 sigue reserva técnica no bloqueante, no resuelta causalmente; en Windows v1.103.4 1248 avisos Qt, 0 avisos de fuentes, punto negativo o ResourceWarning; 49/49 OK. Reabrir solo si impacto reproducible o cambio de entorno pertinente.
- AT-01/02/04/06/24: contribución, no ejecución/aceptación integral ni propiedad primaria de AIN-03. No certificar juego CS1 ni dimensiones reales; no extender a elevaciones, Mesh/Lanes, modelado, auxiliares.
- No protección automática main; control manual ratificado mantenido.

## Comprobación de aceptación pendiente (AA01)
En BD sintética, crear Ground PW=1.5, A=2, B=6, C=2. Añadir una franja temporal de 1 m, seleccionarla desde frontal o planta y pulsar Eliminar selección. Verificar retorno a W=10, HW=5, C=7, PW=1.5; A/B/C conservan ancho y orden, vistas/tabla/inspector no conservan selección de la franja eliminada. Comunicar AA01 PASS o defecto. No repetir las 55 aprobaciones ni la regresión completa en PC para este control.

Tras AA01, solicitar autorización expresa AIN-03-CIERRE: materializar C01, perfil Git sucesor y PQA-01 entrada/salida; actualizar tracker y apuntador mediante rama/PR y control manual, preservar historias, reservas y pruebas; AIN-04 permanecerá no iniciado hasta autorización separada. Este issue es registro de auditoría y propuesta prospectiva, no reemplaza el registro C01 canónico ni autoriza modificar main.
