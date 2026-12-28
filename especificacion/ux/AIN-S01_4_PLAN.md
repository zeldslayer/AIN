# AIN-S01.4.1 — auditoría y plan (no implementación)
Base sellada Git: 9f003800b40be2a495c2cd0a46ef0a1a12b77147; árbol f5cef54054278fd8478b5e0ce1650c537ff67eb1. main 8384da7553d05330968fdac4b0363359edbb6fca. Issue #4 abierto, PR #6 integrado, PR #7 borrador sin fusión. S01.3 cerrado documentalmente; CA08 no se reabre. S01.4.1 autorizado; S01.4.2 y posteriores no autorizados.

## Cotejo normativo
Autoridades: AIN-S01_CONTRATO_PLAN.md, continuidad/fuentes/AIN-S01-RATIFICACION_{PROPUESTA,RESPUESTA}.md, D01/D02 A/D03 y CA ratificados, codigo/ain/{gui,families,catalog,domain}.py y codigo/tests/test_gui.py. 
| Criterio | Evidencia de entrada | Brecha S01.4 | Obligación observable propuesta |
|---|---|---|---|
| CA07 | MainWindow: una entrada por AS, nuevo, consultar y categoría división; contract_for público | No selector familiar ni panel de reglas/estado del editor | Cinco contratos consultables desde una ventana; Props/Decals siguen divisiones; no editor auxiliar simulado |
| CA02 | Catalog create/confirm/get, revisiones e identidad; bloqueo división y preservación de clasificación omitida | Navegación familiar no existe; riesgo si se reutilizan _load/new_asset/confirm | Selección sin escritura, sin mutar AS/revisión/división/campos/ground; confirmación explícita conserva candidato verdadero |
| CA05 | FamilyContract.parameter/require_road_geometry; W/Ground se habilitan solo por división en UI | Falta dispatch por contexto y exposición de aplicabilidad | Roads conserva Ground y reglas; auxiliares sin fórmula vial ni solicitud PW/C; Fences no completa incógnitas |

## Reglas que no cambian
| Familia | División | W | HW | PW | C | Editor |
|---|---|---|---|---|---|---|
| Roads | Roads | aplicable, ancho total | aplicable, semiancho | aplicable, Pavement Width lateral | aplicable, ancho central | Ground existente solo si candidato vial y contexto Roads; W manual solo si no hay Ground en borrador |
| Quays | Auxiliary Networks | no aplicable | aplicable, Corner Radius | raw_only, conservar literal sin cálculo | no aplicable | no disponible |
| Flood Walls | Auxiliary Networks | no aplicable | aplicable, semiancho | raw_only | no aplicable | no disponible |
| Canals | Auxiliary Networks | no aplicable | aplicable, semiancho | raw_only | no aplicable | no disponible |
| Fences | Auxiliary Networks | desconocido | desconocido | desconocido | desconocido | no disponible |
Props y Decals no tienen contrato Network; sin familia no equivale a Fence ni a desconocido dimensional. Panel consulta contract_for y muestra applicability/meaning/reason; no replica tabla en el programa. Familia, AI, shader, dato, aplicabilidad, observación, variante y producción son independientes; ausencia histórica no se rellena. Estado del editor separado del dato: distinguir el Ground existente pero no utilizable para candidato/contexto actual del editor auxiliar no implementado. No inferir familia por división/AI/shader. Road sin familia conocida conserva flujo operativo sin asignación implícita. Diferenciar ausencia histórica mediante classification_field_absent, desconocido explícito, pendiente y no aplicable; no promover ninguno por navegación. Asignación inicial por API únicamente según reglas vigentes y evidencia; pendiente/no aplicable no se tratan como desconocido.

## Frontera pública a aprobar
Widget MainWindow, interacción Qt pública con selección (QComboBox/QTest), etiquetas y botones visibles/habilitados, contenido del panel. Usar Catalog real con SQLite temporal y candidatos de familias conocidas, desconocidas explícitas e históricas ausentes; tomar AS/revisión/payload antes y después, consultar/reabrir por API. No acoplar pruebas a slots, estructura interna o señales privadas, ni simular geometría. Contrato de dominio fuente independiente de UI. Aplicar RED causal → GREEN mínimo → refactor si procede → regresión; una vertical por vez. No escribir pruebas de producto hasta DP ratificadas.
| Caso propuesto | CA | Escenario y señal esperada |
|---|---|---|
| T04-01 | CA07 | Ventana única, cuatro divisiones y cinco contratos accesibles, sin clasificar Props/Decals como familias |
| T04-02 | CA07/05 | Seleccionar Roads→Quays; mostrar semánticas y estados correctos, editor auxiliar no disponible; no geometría ficticia; no ejecutar cálculo vial por consulta auxiliar |
| T04-03 | CA05 | Flood Walls/Canals HW semiancho, PW raw_only; Fence todo unknown sin valor ficticio; neutral sin contrato |
| T04-04 | CA02 | AS conocido Road→auxiliar→Road: no nuevo AS ni revisión/payload; conservar lookup, división, texto, borrador Ground, evidencia y ancho |
| T04-05 | CA02/05 | AS auxiliar o Props/Decals consultando Roads: Ground/W no disponibles; no mutación transversal ni clasificación derivada; W/PW/C no exigidos ni editables como dimensiones viales auxiliares |
| T04-06 | CA02 | Candidatos artificiales de familias distintas mediante API real (no donantes ni prueba nativa): AS distintos, active() sin cambio por navegación, apertura y confirmación explícita UI solo cambia datos generales editados; get(as_id, revisión previa) conserva historial, familia, AI/shader y ausencia histórica; confirmar sin editar no crea revisión |
| T04-07 | CA05 | Ground Road existente: crear/editar/aplicar/reabrir; W y diagnósticos sin cambios; volver del contrato auxiliar recupera borrador intacto; W bloqueado con Ground derivado y confirmación explícita en otra vista (si DP02 A) conserva Ground pendiente y ancho |
| T04-08 | CA07 | Nuevo/abrir y cambio explícito de división de borrador: contexto inicial conforme DP01; no confundir nuevo con navegación; confirmación de datos generales conforme DP02 |
| T04-09 | CA07 | Windows manual en S01.6: 1100x650 y redimensionado, lectura/controles sin recorte y selección identificable; no certificación CS1 |
IDs identificadores de casos planificados, no US/AT nuevos ni pruebas ejecutadas. T04-06 depende del alcance de asignación inicial que decida DP03.
 
## Secuencia propuesta
S01.4.2 primera vertical de navegación y panel Roads/Quays (T04-02/04); S01.4.3 restantes contratos, dispatch y persistencia no mutante (T04-01/03/05/06/07/08); cierre S01.4 cotejo integral y regresión; caso manual T04-09 queda en S01.6. Cada paso requiere autorización puntual, alcance y PQA sucesor sellado. Ámbito futuro candidato: codigo/ain/gui.py y pruebas Qt adicionales; sin cambio de dominio, SQLite, payload, contratos, CA08 o tests previos. Si se necesitara otro archivo de producto, justificar y autorizar antes. No mock de Catalog, no pruebas pixel-perfect ni refactor general. S05 retiene navegación avanzada y selección cruzada. S01.5, AIN-04 y fusión excluidos.
 
Decisiones pendientes: [propuesta exacta](../../continuidad/fuentes/AIN-S01-4_PLAN_PROPUESTA.md). C01 conserva propuesta y espera; no aceptación funcional. 
