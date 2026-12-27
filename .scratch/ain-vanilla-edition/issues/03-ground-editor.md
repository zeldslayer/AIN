# 03: Editar una sección Ground y sus cotas

**ID:** AIN-03 · **Parent:** SPEC-001
**Status:** in-progress
**Ejecución:** AIN-03 autorizado exclusivamente; cuatro fronteras TDD aprobadas. Primer ciclo de dominio geométrico RED/GREEN completado (test_exact_asymmetric_section). Regresión Linux: 9 aprobadas, 2 omitidas por ausencia de PySide6, 0 fallos. AIN-01/02 cerrados; AIN-03 en curso; 29 sin iniciar. Pendientes restantes ciclos de dominio, edición, catálogo SQLite, Qt, revisión y aceptación Windows. No iniciar AIN-04 ni posteriores. AT integrados pendientes. Este estado prevalece sobre notas históricas.
**Blocked by:** AIN-02 — Evidencia y medidas exactas
**Contrato vinculante:** SPEC-001 §§4.1–4.3; WF-06; WF-19 §9; WF-20 §§14,18–19. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Crear una sección vial mínima, editar franjas numéricas en tabla e inspector, seleccionar en frontal/planta sincronizadas y confirmar/reabrir una revisión con cotas derivadas.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-014** — Como autor, quiero editar numéricamente franjas con inserción por zona y orden físico, para construir secciones coherentes. **CA:** Añadir, borrar, mover, modificar desde tabla/vista; frontal y planta sincronizados; no usar píxeles como autoridad.
- [ ] **US-015** — Como autor, quiero consultar W/HW/PW/C y X exactos, para obtener medidas para Asset Editor. **CA:** W=2HW=C+2PW; bordes ±HW; límites PW simétricos; centro de cada componente derivado de orden y ancho.
- [ ] **US-021** — Como autor, quiero editar contenido asimétrico dentro de límites simétricos, para diseñar carriles y laterales distintos. **CA:** PW izquierdo/derecho de igual ancho, contenido diferente permitido; X=0 no tiene que ser eje de tráfico.
- [ ] **US-023** — Como autor, quiero distinguir ancho físico, útil, resguardo y marca, para evitar doble conteo. **CA:** Partición física sin solape; pieza cruzando zona desglosada; bordillo integrado y marcas lineales sin ancho propio.
- [ ] **US-072** — Como autor, quiero seleccionar componentes desde tabla y vistas sincronizadas, para editar de manera intuitiva. **CA:** Inspector contextual, inserción ordenada, cotas y nivel visibles; cambios coherentes en vistas.

## Criterios adicionales ratificados / demo verificable

- [ ] Probar inserción por zona y orden físico, movimiento, eliminación y selección cruzada; X no se calcula desde píxeles.
- [ ] Verificar partición, HW, C, PW simétricos y centros exactos, incluso contenido asimétrico y piezas cruzando límites; mantener borrador inválido con diagnóstico.

## Escenarios AT a cargo

Sin AT primario; probar los CA propios y contribuir a escenarios integrados cuando corresponda.

AT a los que contribuye (sin duplicar propiedad): AT-01, AT-02, AT-04, AT-06, AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.


## Actualización v1.84 (prevalece sobre notas anteriores)
v1.84 parcial — AIN-03 en curso exclusivamente. Ciclos RED/GREEN 02 (partición y diagnósticos), 03 (edición por índice y serialización), 04 (revisión SQLite y evidencia) aprobados. Linux: 12 aprobadas, 2 omitidas Qt, 0 fallos. Pendientes inserción explícita por zona, diagnósticos completos, Qt, revisión y aceptación Windows. AT integrados pendientes. AIN-01/02 cerrados; 29 sin iniciar. No iniciar AIN-04 ni posteriores.


## Actualización v1.85 (prevalece sobre notas anteriores)
AIN-03 exclusivamente en curso. Ciclo 05 RED/GREEN: inserción por zona y posición sobre límites físicos actuales, sin redimensionar vecinos. Linux: 13 aprobadas, 2 omitidas Qt, 0 fallos. Pendiente verificar inserciones en piezas cruzadas y cambios de límites, diagnósticos completos, Qt, revisión y aceptación Windows. AIN-01/02 cerrados; 29 sin iniciar. AT integrados pendientes. No iniciar AIN-04 ni posteriores.

## Actualización v1.86 (prevalece sobre notas anteriores)
AIN-03 exclusivamente en curso. Ciclo 06 RED/GREEN: diagnóstico PW Ground inferior a 1.5 m, W no positivo y ancho útil + resguardo excesivo con ID preservado. Se actualizó la expectativa del fixture anterior PW=1 m: partición aritmética válida, pero diagnóstico normativo. Linux: 14 aprobadas, 2 omitidas Qt, 0 fallos (16 total). Pendientes casos límite de inserción, centros de piezas completas, bordillo integrado, diagnósticos restantes, Qt, revisión y aceptación Windows. AIN-01/02 cerrados; 29 sin iniciar; AT integrados pendientes. No iniciar AIN-04 ni posteriores.


## Actualización v1.87 (prevalece sobre notas anteriores)
AIN-03 exclusivamente en curso. Ciclo 07 RED/GREEN aprobado: centros y límites de componentes completos independientes de particiones; bordillo integrado sin ancho propio, diagnóstico de ancho declarado no nulo, serialización compatible con registros anteriores por valor predeterminado. Linux: 15 aprobadas, 2 omitidas Qt, 0 fallos (17 total, 0.091 s). Pendientes casos límite de inserción, diagnósticos restantes, Qt, revisión y aceptación Windows. AIN-01/02 cerrados; 29 sin iniciar; AT integrados pendientes. No iniciar AIN-04 ni posteriores.


## Actualización v1.88 (prevalece sobre notas anteriores)
AIN-03 exclusivamente en curso. Ciclo 08 RED/GREEN: inserción por zona rechaza una franja que queda totalmente fuera de la zona solicitada tras recalcular, sin redimensionar vecinos. Se permite cruce parcial de límites. Linux: 16 aprobadas, 2 omitidas Qt, 0 fallos (18 total, 0.103 s). Pendientes casos límite adicionales, Qt, revisión y aceptación Windows. AIN-01/02 cerrados; 29 sin iniciar; AT integrados pendientes. No iniciar AIN-04 ni posteriores.


## Actualización v1.89 (prevalece sobre notas anteriores)
AIN-03 exclusivamente en curso. Ciclo 09 RED/GREEN: diagnóstico W_FUERA_RANGO para W fuera de 8–64 m (SPEC-001 §4.3), sin modificar el borrador. Fixture anterior W=6 actualizado para exigir también este diagnóstico. Linux: 17 aprobadas, 2 omitidas Qt, 0 fallos (19 total, 0.093 s). Pendientes Qt, diagnósticos dependientes de contexto, revisión y aceptación Windows. AIN-01/02 cerrados; 29 sin iniciar; AT integrados pendientes. No iniciar AIN-04 ni posteriores.


## Actualización v1.90 (prevalece sobre notas anteriores)
AIN-03 exclusivamente. Primera integración Qt provisional: diálogo de tabla numérica, PW, añadir al final, eliminar, cotas y diagnósticos; aplicar al borrador y confirmar/reabrir por catálogo. Prueba GUI escrita antes del código, pero RED/GREEN no verificable: PySide6 ausente y pip no encontró distribución. No contar como ciclo TDD cerrado. Compilación Python correcta; regresión 20 pruebas, 17 aprobadas, 3 omitidas, 0 fallos. Pendientes inspector, movimiento e inserción por zona en GUI, frontal/planta y selección cruzada, casos límite, revisión y aceptación Windows. AIN-01/02 cerrados, AIN-03 en curso, 29 sin iniciar; AT integrados pendientes. No iniciar AIN-04 ni posteriores. IDs de franjas nuevas mediante UUID; PW inicial de 1.5 como mínimo de diseño, no dimensión regional. 


## Actualización v1.91 (prevalece sobre notas anteriores)
AIN-03 exclusivamente en curso. Inspector editable sincronizado con tabla, cotas X y límites de selección, movimiento arriba/abajo por identidad. Prueba test_ground_inspector_and_reorder escrita antes del código; RED/GREEN no verificables por ausencia de PySide6. Compilación correcta; Linux 21 pruebas, 17 aprobadas, 4 omitidas, 0 fallos (0.102 s). Pendientes inserción por zona desde GUI, frontal/planta, revisión y aceptación Windows; verificar también TDD-10. AIN-01/02 cerrados, 29 sin iniciar, AT integrados pendientes. No iniciar AIN-04 ni posteriores.


## Actualización v1.92 (prevalece sobre notas anteriores)
v1.92 parcial — AIN-03 exclusivamente. Inserción GUI por zona, posición y ancho mediante dominio existente; selección de nueva franja y rechazo sin mutación. Prueba test_ground_insert_zone_from_widgets escrita antes del código; Qt omitido, RED/GREEN no verificables. Pendientes frontal/planta, validación Qt, revisión y aceptación Windows. AIN-01/02 cerrados; 29 sin iniciar; AT integrados pendientes. No iniciar AIN-04.


## Actualización v1.93 (prevalece sobre notas anteriores)
v1.93 parcial — AIN-03 exclusivamente. Vistas frontal y planta esquemáticas con selección cruzada por ID y límites derivados del dominio; prueba test_ground_views_cross_selection escrita antes del código. Qt ausente: RED/GREEN no verificables. Compilación correcta; Linux 23 pruebas, 17 aprobadas, 6 omitidas, 0 fallos. Pendientes validación Qt, refinamiento visual (desniveles y representación diferenciada), revisión y aceptación Windows. AIN-01/02 cerrados; 29 sin iniciar; AT integrados pendientes. No iniciar AIN-04.


## Actualización v1.94 (prevalece sobre notas anteriores)
Ciclo 14: escena semántica independiente de Qt, límites exactos y distinción marca/bordillo/superficie; RED por módulo inexistente, GREEN 1/1. Frontal esquemático diferenciado de planta, sin inventar Y a partir del nombre libre. Qt no ejecutado; 24 pruebas, 18 aprobadas, 6 omitidas, 0 fallos. US-028 (alturas físicas) no asignada a AIN-03; no adelantar su implementación. Revisión preliminar: selección de marcas coincidentes sigue ambigua en vistas (tabla permite elegir); falta verificar GUI y aceptación Windows. No revisión independiente ni bundle Git nuevo. AIN-03 único autorizado; AIN-01/02 cerrados, 29 sin iniciar.

Validación Windows desde codigo con entorno instalado: `.venv\Scripts\python.exe -W always::ResourceWarning -m unittest discover -s tests -v`. Exigir cero omisiones, comprobar selección, edición, persistencia y borradores inválidos manualmente. No cerrar sin aceptación expresa.


## Actualización v1.95 (prevalece sobre notas anteriores)
Ciclo 15 RED/GREEN: selección cíclica de objetivos gráficos superpuestos, primero componentes puntuales y después superficies en orden físico. Clics repetidos recorren los IDs; tolerancia de 3 píxeles solo para interacción. Prueba independiente de Qt: 2/2 verdes (RED previo por función inexistente). Regresión: 25 pruebas, 19 aprobadas, 6 omitidas Qt, 0 fallos, 0.079 s. Compilación correcta. Integración mousePressEvent pendiente de ejecución Qt. CA US-015/021/023 con evidencia de dominio, US-014/072 pendientes de validación GUI; no marcar CA cerrados. Próximo paso: ejecutar suite Windows y comprobar clics repetidos, edición, persistencia y borradores inválidos. AIN-03 único autorizado; AIN-01/02 cerrados, 29 sin iniciar; AT pendientes. Sin revisión independiente ni bundle Git nuevo. No iniciar AIN-04 ni cerrar sin aceptación expresa.


## Actualización v1.96 (prevalece sobre notas anteriores)
AIN-03 único autorizado. Windows v1.95: 25/25 OK, 0.609 s, evidencia aportada por usuario; ciclos 10–13 GREEN posterior sin RED histórico. Revisión estática parcial documentada en codigo/evidencia/v1.96-revision.md: falta consulta GUI del desglose por zona, clic real no cubierto, riesgos de representación extrema y accesibilidad. Protocolo preliminar en v1.96-demo.md. Código y pruebas intactos; próxima iteración corregir desglose y validar, luego aceptación expresa. AIN-01/02 cerrados, 29 sin iniciar, AT integrados pendientes. No iniciar AIN-04.


## Actualización v1.97 (prevalece sobre notas anteriores)
AIN-03 único autorizado. v1.97: REV-01 desglose físico por zona de solo lectura en inspector, derivado de Ground.parts(), se limpia con entrada no interpretable. REV-02 cobertura nueva mediante QTest.mouseClick en frontal y planta, cambio PW y limpieza; prueba escrita antes de implementación, omitida antes y después por ausencia PySide6. No RED/GREEN verificable para ciclo 16. Linux 26 pruebas, 19 aprobadas, 7 omitidas, 0 fallos, 0.106 s; compilación correcta. Windows v1.95 25/25 histórico, no valida cambios v1.97. Pendientes ejecutar 26 pruebas Windows, clics coincidentes, REV-03/04/05/06 y aceptación manual. AIN-01/02 cerrados, 29 sin iniciar, AT pendientes. Sin revisión independiente ni bundle nuevo. No iniciar AIN-04.

## Actualización v1.98 (prevalece sobre notas anteriores)
AIN-03 exclusivamente. REV-03: proyección normaliza coordenadas exactas antes de convertir a float, evitando desbordamiento y subdesbordamiento de escala para magnitudes probadas. Ciclo 17 RED por función inexistente, GREEN 3/3; regresión Linux 27 pruebas, 20 aprobadas, 7 omitidas Qt, 0 fallos, 0.098 s. Compilación correcta. Integración Qt pendiente; no se garantiza robustez de toda entrada extrema. REV-01/02 pendientes de Windows; REV-04/05/06 pendientes. Windows v1.95 histórico 25/25. AIN-01/02 cerrados, 29 sin iniciar, AT pendientes. No iniciar AIN-04 ni cerrar sin aceptación expresa. Sin revisión independiente ni bundle nuevo.


## Actualización v1.99 (prevalece sobre notas anteriores)
AIN-03 exclusivamente. v1.99: REV-04 diálogo con área desplazable y botones Aplicar/Cancelar fuera del scroll; REV-05 panel refleja Ground aplicado al borrador sin escritura SQLite; REV-06 título principal y CLI actualizados, etiquetas de evidencia AIN-02 conservadas por pertenecer a ese módulo. REV-02 prueba QTest de clics coincidentes y scroll añadida; prueba de persistencia ampliada con panel. Qt ausente, pruebas omitidas antes/después; no RED/GREEN nuevo acreditado. Linux 28 pruebas, 20 aprobadas, 8 omitidas, 0 fallos. Compilación correcta. Próximo paso ejecutar 28 pruebas Windows y demo v1.99, corregir defectos y solicitar aceptación expresa. Windows v1.95 histórico 25/25. AIN-01/02 cerrados, 29 sin iniciar, AT pendientes. Sin revisión independiente ni bundle nuevo. No iniciar AIN-04.

## Actualización v1.100 (prevalece sobre notas anteriores)
# v1.100 — AIN-03
Windows v1.99: usuario reportó 28/28 OK, 0.325 s. Manual P01/P02/P04/P06 OK; P03 inserción contextual y P05 advertencias con observaciones. Capturas muestran A=3 B=5 C=1, PW=1.5; rechazo izquierdo posición 1, inserciones derecha y central coherentes. Encabezado bordillo recortado.
REV-07: selector de límites físicos válidos tras recalcular, usando partición exacta; no cambia el contrato previo insert_in_zone. REV-08: panel fijo con gravedad textual y contraste, diagnósticos de borrador siguen no bloqueantes; entradas no interpretables bloquean aplicar. REV-09: columnas ajustadas al contenido, nombre ocupa espacio restante.
RED/GREEN de dominio acreditado (ciclo 18); Qt no disponible, prueba nueva y prueba adaptada pendientes. Linux 30 pruebas, 21 aprobadas, 9 omitidas, 0 fallos. Compilación correcta. Sin revisión independiente ni bundle Git.
Validar Windows 30/30 y repetir solo REV-07/08/09: A=3 B=5 C=1, PW=1.5, inserción 1 m: izquierda inicio, derecha antes/después C, central entre A/B y B/C. PW=0.5 advertencia, PW=abc error y aplicar deshabilitado; restaurar 1.5. Reducir ventana y comprobar panel fijo y encabezado completo (scroll horizontal si necesario). AIN-03 no cerrado; AIN-04 no autorizado.
