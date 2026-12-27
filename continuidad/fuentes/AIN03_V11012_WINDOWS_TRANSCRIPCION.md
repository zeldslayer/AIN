# Evidencia Windows — v1.101.2 (dos corridas, mensaje del propietario)
Fecha de registro: 2026-12-23. Fuente: salida PowerShell pegada en el mensaje inmediatamente anterior a la propuesta REV-10-CIERRE. ID de mensaje no disponible. No se dispone del archivo TXT original en bytes ni de su hash; esta es una transcripción normalizada de los 35 resultados de cada ejecución y extractos literales de los finales y avisos. No es un log bruto autenticado; se omiten repeticiones de advertencias y códigos de color. El texto original pegado permanece en la conversación. No se atribuye un recuento exacto a los avisos repetitivos de esta versión.

Comando reportado (normalizado sin prefijos de continuación):
```powershell
Set-Location 'D:\APPS\AIN\codigo'
$py = '.\.venv\Scripts\python.exe'
& $py -W always::ResourceWarning -m unittest discover -s tests -v 2>&1 |
    Tee-Object -FilePath .\AIN03-v1101.2-Windows.txt
```

Extractos del final de corrida 1 y corrida 2 (sin códigos ANSI):
```
Ran 35 tests in 1.569s

OK
```
```
Ran 35 tests in 1.101s

OK
```

Entre ambas corridas el propietario reportó: `& $py -m ain --db .\demo-v1101.1.sqlite3`. Volvió al prompt; no se infiere una prueba adicional de la base de datos.

## Población exacta observada en ambas corridas
El identificador se expresa como módulo.clase.método; cada resultado ok aparece en el texto del propietario. Ningún FAIL, ERROR, skip ni ResourceWarning reportado. La mención ResourceWarning como opción de comando no es una advertencia.

| Nº | ID | Corrida 1 | Corrida 2 |
|---|---|---|---|
| 1 | test_catalog.CatalogTests.test_create_confirm_reopen | ok | ok |
| 2 | test_catalog.CatalogTests.test_data_states_original_and_adaptation_survive_reopen | ok | ok |
| 3 | test_catalog.CatalogTests.test_failure_after_insert_rolls_back_and_stale_write_rejected | ok | ok |
| 4 | test_catalog.CatalogTests.test_identity_history_and_retirement | ok | ok |
| 5 | test_catalog.CatalogTests.test_migration_explicit_backup_history_and_publication_reference | ok | ok |
| 6 | test_evidence.EvidenceTests.test_evidence_revision_reopens_with_raw_and_source | ok | ok |
| 7 | test_evidence.EvidenceTests.test_exact_conversion_and_non_nominal_values | ok | ok |
| 8 | test_evidence.EvidenceTests.test_nominal_and_derived_at01 | ok | ok |
| 9 | test_ground.GroundTests.test_catalog_ground_revision_preserves_evidence | ok | ok |
| 10 | test_ground.GroundTests.test_complete_component_center_and_integrated_curb | ok | ok |
| 11 | test_ground.GroundTests.test_contextual_positions_after_recalculation | ok | ok |
| 12 | test_ground.GroundTests.test_crossing_partition_and_invalid_draft | ok | ok |
| 13 | test_ground.GroundTests.test_edit_order_and_roundtrip | ok | ok |
| 14 | test_ground.GroundTests.test_exact_asymmetric_section | ok | ok |
| 15 | test_ground.GroundTests.test_ground_minimum_and_empty_draft_diagnostics | ok | ok |
| 16 | test_ground.GroundTests.test_ground_width_range_diagnostic_preserves_exact_draft | ok | ok |
| 17 | test_ground.GroundTests.test_insert_by_zone_preserves_physical_order | ok | ok |
| 18 | test_ground.GroundTests.test_zone_insertion_rejects_displaced_component | ok | ok |
| 19 | test_ground_view.GroundSceneTests.test_coincident_selection_cycles_without_losing_surface | ok | ok |
| 20 | test_ground_view.GroundSceneTests.test_exact_bounds_and_semantic_marks | ok | ok |
| 21 | test_ground_view.GroundSceneTests.test_projection_extreme_exact_coordinates | ok | ok |
| 22 | test_gui.GuiTests.test_create_edit_reopen_using_widgets | ok | ok |
| 23 | test_gui.GuiTests.test_evidence_edit_reopen_and_cancel_using_widgets | ok | ok |
| 24 | test_gui.GuiTests.test_ground_contextual_positions_and_fixed_diagnostics | ok | ok |
| 25 | test_gui.GuiTests.test_ground_insert_zone_from_widgets | ok | ok |
| 26 | test_gui.GuiTests.test_ground_inspector_and_reorder | ok | ok |
| 27 | test_gui.GuiTests.test_ground_numeric_draft_confirm_reopen | ok | ok |
| 28 | test_gui.GuiTests.test_ground_partition_inspector_and_mouse | ok | ok |
| 29 | test_gui.GuiTests.test_ground_scroll_and_coincident_mouse | ok | ok |
| 30 | test_gui.GuiTests.test_ground_views_cross_selection | ok | ok |
| 31 | test_rev10.Rev10Tests.test_position_grows_and_popup_fits_full_label | ok | ok |
| 32 | test_rev10.Rev10Tests.test_positions_are_explicit_and_tooltip_follows_selection | ok | ok |
| 33 | test_rev10_f01.Rev10F01Tests.test_zone_label_has_clearance_from_arrow_across_fonts_and_styles | ok | ok |
| 34 | test_rev10_r2.Rev10R2Tests.test_coincident_mark_cycles_both_surfaces_at_even_and_odd_pixel_widths | ok | ok |
| 35 | test_rev10_r2.Rev10R2Tests.test_zone_clearance_survives_font_growth_in_scroll_area | ok | ok |

## Avisos representativos (texto literal sin códigos ANSI)
- QFontDatabase: Cannot find font directory D:/APPS/AIN/codigo/.venv/Lib/site-packages/PySide6/lib/fonts.
- Note that Qt no longer ships fonts. Deploy some (from [https://dejavu-fonts.github.io/](https://dejavu-fonts.github.io/) for example) or switch to fontconfig.
- This plugin does not support propagateSizeHints()
- This plugin does not support raise()
- This plugin does not support grabbing the keyboard
- QFont::setPointSizeF: Point size <= 0 (-0.750000), must be greater than 0
- OpenThemeData() failed for theme 0 (BUTTON). (Controlador no vßlido.)
- OpenThemeData() failed for theme 1 (COMBOBOX). (Controlador no vßlido.)
- OpenThemeData() failed for theme 2 (EDIT). (Controlador no vßlido.)
- OpenThemeData() failed for theme 3 (HEADER). (Controlador no vßlido.)
- OpenThemeData() failed for theme 4 (LISTVIEW). (Controlador no vßlido.)
- OpenThemeData() failed for theme 8 (SCROLLBAR). (Controlador no vßlido.)

El aviso QFont negativo aparece dos veces por corrida, durante test_position_grows_and_popup_fits_full_label; OpenThemeData figura durante las pruebas de fuentes y estilos F01 y R2. Todos esos métodos finalizaron ok. No se acredita origen preciso de los avisos ni se afirma que hayan desaparecido.
