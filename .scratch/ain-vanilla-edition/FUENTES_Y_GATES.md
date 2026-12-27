# Fuentes y gates de aceptación

Las dependencias siguientes son de evidencia, no aristas entre tickets de software. No se reconstruyen originales, no se aprueban dimensiones por lote ni se certifica CS1 con datos sintéticos.

| Insumo | Disponibilidad actual | Gate | Tickets |
|---|---|---|---|
| SPEC-001 y anexos WF ratificados | Incluidos; autoridad de CONTEXTO tardío | Aplicar íntegramente las reglas de cada ámbito | Todos |
| addons.zip | Separado en la sesión; SHA-256 cotejado: `1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7` | Releer original para ingesta concreta; no se reextrajo ahora | AIN-08/15/16/18/19 |
| TSV AI y apoyos | Cotejos incluidos; TSV originales no incluidos | Original si falta registro o valor necesario para ingesta completa/ficha | AIN-12/16/21 |
| PDFs regionales | Referencias y refinamientos incluidos, originales no incluidos | Fuente puntual de dimensión de candidato | AIN-02/04/05/18 |
| Slope.zip | Anexo v1.71 incluido, malla original no incluida | Inspección/calibración si necesaria, no deducir cotas no documentadas | AIN-11/19 |
| Thumbnails_Vanilla.zip y Referenciasmovilidad | Informes incluidos, binarios no incluidos | Calibración visual y verificación a tamaño nativo; no declarar golden estético previo | AIN-08/23/24/25 |
| Recursos visuales reales de prop/decal | Según candidato | Fuente fiable/entrada manual; si no, pendiente y bloqueo de pareja definitiva | AIN-19/25/26 |
| Catálogo histórico 112 filas | No incluido | Conciliar solo si reaparece, nunca importar como aprobado | AIN-18 |
| Entorno Windows | Sin repo/app/suite ni ejecución disponible en esta sesión | Verificación de GUI y entrega futura | AIN-01/32 |
| Evidencia real de CS1, archivo de asset y referencia de publicación | Según revisión real | Requisitos estrictos para promover manualmente; no para construir la aplicación | AIN-30/31 |

## Concreciones técnicas pendientes (no decisiones nuevas)

- AIN-01/02: DDL, representación exacta de decimal, migraciones, estructura física de persistencia y dependencias compatibles.
- AIN-03/08/22: interfaces públicas, representación de escena y recursos de editor; no reutilizar HTML histórico como base.
- AIN-17/18: vocabulario completo de códigos y selección concreta de candidatos, sin ratificar dimensiones masivamente.
- AIN-23–25: cámara, paleta, tipografía, código compacto, algoritmo de legibilidad, plantilla y preset opcional.
- AIN-26–31: formato físico de recursos, versionado, esquema JSON, plantilla XLSX, manifiesto y política de rutas.
- AIN-32: empaquetado Windows y licencias/versiones compatibles, sin servidor.

No es una orden de ejecución ni una fase de investigación general. Cada ticket debe mantener visibles faltantes y límites y utilizar pruebas de aplicación en sus fronteras públicas.
