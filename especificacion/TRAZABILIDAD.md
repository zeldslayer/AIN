# Trazabilidad de SPEC-001 — AIN Vanilla Edition

La especificación principal es AIN_SPEC_v1.0.md. Las referencias siguientes son anexos del paquete v1.73 preservados, no nuevos tickets. CONTEXTO y resoluciones tardías prevalecen. La aceptación final requiere aplicar las reglas completas, no solo los ejemplos de AT. La matriz siguiente indexa cobertura, no declara pruebas ejecutadas.

| Origen | Contrato de SPEC-001 | Anexo / alcance |
|---|---|---|
| WF-01,13,14,15,23 | §4.2–4.3, AT-01–05 | CONTEXTO: modularidad, PW, truncamiento, capacidad, gravel |
| WF-02,21,22,24–37 | §4.2,4.4, AT-01,11,13 | perfiles de cada país y síntesis §22; evidencia y refinamientos, no aprobación de dimensiones |
| WF-03 | §4.3,4.5–4.7, AT-10,18–20 | nativo/INVESTIGACION_WF03.md §6 y adendas |
| WF-04 | §4.4, AT-11–12 | resolución P61–65, ID y nomenclatura |
| WF-05 | §4.2,4.5–4.6, AT-08–09,13 | nativo/INVESTIGACION_WF05.md §§10–11; parámetros consultados y evidencia |
| WF-06 | §4.3–4.4, AT-02–03,05 | secciones/PROPUESTA_WF06.md y resolución P66–71 |
| WF-07 | §4.3–4.4, AT-04–05,09 | secciones/PROPUESTA_WF07.md y resolución P72–78 |
| WF-08 | §4.2–4.3,4.6, AT-03,08,20 | componentes/BIBLIOTECA_WF08.md §8 y P17–20 |
| WF-09 | §4.3,4.5, AT-04,06–07,10 | secciones/PROPUESTA_WF09.md y resolución P79–86 |
| WF-10 | §4.4–4.5, AT-09,11–13 | catalogo/PROPUESTA_WF10.md §§3–6,9–10 y RESOLUCION_P101.md íntegra |
| WF-11 | §4.8, AT-17,21–23 | entrega/PROPUESTA_WF11.md §§1–6 ratificadas P103–110 |
| WF-12 | §4.3–4.4, AT-01,05,11 | secciones/PROPUESTA_WF12.md §6, resolución P87–94 |
| WF-16,18 | §4.6, AT-13,22 | nativo/INVESTIGACION_WF18.md y COTEJO_AI_WF18.md §7 |
| WF-17 | §2,4.4, AT-11–12 | edición y catálogo único |
| WF-19 | §4.1–4.2,4.8, AT-01–08,11,14–17,21–23 | datos/CONTRATO_WF19.md §9 y adendas; MODELO_DATOS.md |
| WF-20 | §4.1,4.3,4.5,4.7–4.8, AT-06–08,16,18–24 | prototipo/FLUJO_WF20.md §§18–19; P39–60, precisiones §§13–17 |
| WF-38 | §4.5–4.6, AT-10 | nativo/INVESTIGACION_WF38.md y COTEJO_PIERS_WF38.md |
| WF-39 | §4.5, AT-10 | nativo/INVESTIGACION_WF39.md y ANEXO_SLOPE_MODELO.md v1.71 |
| WF-40 | §4.7, AT-18–21 | tickets/WF-40.md, P27–38 y adenda de entrega WF-11 |

Nota: el grupo regional 24–37 incluye refinamientos y síntesis, y WF-23 queda en geometría. Todos los números WF-01 a WF-40 están cubiertos por la tabla. Los tickets originales están bajo tickets/ y no se alteraron.

## Dependencias documentales durante implementación futura

| Dependencia | Disponible en traspaso | Acción si necesaria |
|---|---|---|
| Reglas, matrices, resoluciones, evidencia resumida | Sí | Leer anexos prevalentes; no regrillar. |
| addons.zip original | Disponible aparte en sesión de spec, SHA256 verificado | Adjuntar original si no visible en sesión siguiente; extracción para datos/donantes cuando toque. |
| TSV economía y apoyos | Cotejos conservados, no TSV originales | Solicitar original para ingestión completa o valor que no figure en cotejos. No repetir volcado si ya existe. |
| Fuentes regionales | Referencias y refinamientos, no PDFs originales | Solicitar fuente puntual si hace falta acreditar candidato. |
| Thumbnails, movilidad, Slope.zip, HTML histórico | Informes/anexo, no binarios | Solicitar para calibración o detalle concreto; HTML histórico no se reutiliza como base productiva. |
| Catálogo histórico 112 filas | No | Conciliar solo si se aporta, no necesario para dividir tickets. |
| Repo, suite de pruebas y app | No configurados/no existentes según base | /to-tickets local; no fingir publicación externa ni pruebas. |

No hay dependencia documental indispensable para consolidar esta especificación. Sí pueden existir dependencias bloqueantes para tickets de datos concretos, ficha o publicación. La ausencia de fuente no se resuelve inventando valores.
