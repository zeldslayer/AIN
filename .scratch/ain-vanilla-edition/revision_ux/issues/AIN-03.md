# Editar una sección Ground y sus cotas (AIN-03)

ID: AIN-03  
Parent: SPEC-001  
Status: closed  
Authorization: owner-accepted-AA01-AIN-03-CIERRE-no-new-execution  
Dependencies: AIN-02

## Objective / Scope
Crear una sección vial mínima, editar franjas numéricas en tabla e inspector, seleccionar en frontal/planta sincronizadas y confirmar/reabrir una revisión con cotas derivadas.

## Out of Scope
No CRP automático, modelador automático, dependencia obligatoria de mods, ni asumir verificación real. No implementar hasta autorización expresa. Los cambios ajenos a esta unidad se mantienen fuera de alcance.

## Decision References
P61 P84 P121 P165 P168; no ampliar alcance. Contratos UX sintetizados, pendientes de cotejo literal. [Contrato histórico](../../issues/03-ground-editor.md)

## User Stories
- US-014: Como autor, quiero editar numéricamente franjas con inserción por zona y orden físico, para construir secciones coherentes. **CA:** Añadir, borrar, mover, modificar desde tabla/vista; frontal y planta sincronizados; no usar píxeles como autoridad.
- US-015: Como autor, quiero consultar W/HW/PW/C y X exactos, para obtener medidas para Asset Editor. **CA:** W=2HW=C+2PW; bordes ±HW; límites PW simétricos; centro de cada componente derivado de orden y ancho.
- US-021: Como autor, quiero editar contenido asimétrico dentro de límites simétricos, para diseñar carriles y laterales distintos. **CA:** PW izquierdo/derecho de igual ancho, contenido diferente permitido; X=0 no tiene que ser eje de tráfico.
- US-023: Como autor, quiero distinguir ancho físico, útil, resguardo y marca, para evitar doble conteo. **CA:** Partición física sin solape; pieza cruzando zona desglosada; bordillo integrado y marcas lineales sin ancho propio.
- US-072: Como autor, quiero seleccionar componentes desde tabla y vistas sincronizadas, para editar de manera intuitiva. **CA:** Inspector contextual, inserción ordenada, cotas y nivel visibles; cambios coherentes en vistas.

## Acceptance Tests
Sin AT histórico primario; verificar capacidad descrita en Scope e integrar AT pertinentes; ningún AT se declara ejecutado.

## Evidence / Test Boundaries
Historial y evidencia de código existentes se conservan. Ver codigo/evidencia y contrato original. No repetir pruebas en sesión documental. Los criterios históricos completos del ticket padre siguen vinculantes para el alcance pertinente; el reparto no certifica cobertura de propuestas UX faltantes.

## Gate protegido
Windows v1.100 30/30, manual REV07–09 según evidencia y cotejo de nomenclatura REV10–12 del traspaso; no implementar nuevas capacidades. Cierre requiere aceptación expresa. Linux histórico 21 aprobadas/9 omitidas/0 fallos.

## AIN-03-CIERRE — aceptación expresa (2026-12-28)

AA01 PASS; cinco CA propios conformes. Aceptación del propietario: [fuente literal](../../../../continuidad/fuentes/AIN-03-CIERRE_RESPUESTA.md). [Dictamen de cierre](../../../../codigo/evidencia/AIN03_CIERRE_v1.103.4.md). Cierre en candidato documental sujeto a PQA y autorización de integración. F03 no bloqueante, no resuelta causalmente. No se certifican AT integrados, CS1 ni nuevas capacidades. AIN-04 no iniciado ni autorizado.
