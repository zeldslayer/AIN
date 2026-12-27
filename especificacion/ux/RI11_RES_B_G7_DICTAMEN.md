# RI-11 · G7 · Unidades y economía

US-071 — AIN-16, D mantenida. 33/33 D revisadas, 33/129 total, 0 levantadas. RI-11 abierto.

Fuentes: SPEC v1.0/v1.1 US-071, ticket AIN-16, RI11_S1_5_DISPOSICION_CONSOLIDADA.md §US-071, WF-18, nativo/COTEJO_AI_WF18.md §§1–7. La resolución v1.54 prevalece: investigación suficiente, UI sin verificar. No reabrir WF-18.

Cotejo directo de addons.zip (SHA-256 1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7): 761 filas Master_v2, cinco donantes Ground identificados de forma única; los cuatro campos económicos/acústicos no están en su encabezado. No confundir ausencia con cero. El informe histórico E18-12 acredita 761/761 concordancias, 601 filas completas, 374 campos ausentes, getters concordantes cuando existe campo. TSV AI y metadata originales externos: no revalidados directamente aquí.

| Donante | Construcción raw | Mantenimiento raw | Acumulación raw | Radio raw |
|---|---:|---:|---:|---:|
| Gravel Road | 2000 | 120 | 18 | 45 |
| Basic Road | 4000 | 200 | 12 | 40 |
| Medium Road | 6000 | 500 | 18 | 45 |
| Large Road | 8000 | 600 | 24 | 50 |
| Highway | 7000 | 600 | 40 | 55 |

Valores del informe histórico, no nueva extracción. E18-08 secundaria: raw/100 y raw×0.0016 reproducen cuatro anclas UI históricas, no acreditan unidades ni contexto del editor. No aplicar como regla. Basic Elevated/Ground 2.5 en ambas magnitudes; Medium 2.5 construcción y 2 mantenimiento: no factor universal. Radio espacial no dB; cero acústico raw no demuestra silencio efectivo.

Condición vigente: propiedad exacta, prefab, raw, captura UI y unidades en pares comparables. Recuperar capturas existentes Basic Road y Highway o Medium Road, identificar build/contexto y presupuesto si afecta; contrastar controles Asset Editor o código de versión cuando disponible. No exigir nuevo volcado masivo ni ejecutar juego sin autorización. Conservar desconocidos, ausente/error/cero, donante y método por magnitud. No ratificar fórmula ni modificar SPEC/tracker. G7 revisado, 96 P pendientes. RI-13 e implementación fuera de alcance.
