# 32: Flujo completo Windows y cierre de aceptación

**ID:** AIN-32 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-31 — Entrega de asset, selección o colección
**Contrato vinculante:** SPEC-001 §§2,4.1,5–7; WF-20 §§18–19; WF-11. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Demostrar flujo local completo desde catálogo a edición, diagnóstico, ficha, exportación y reapertura; verificar todos los AT y criterios de tickets previos, sin certificar assets reales.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

No incorpora historias nuevas; verifica integración de las ya asignadas.

## Criterios adicionales ratificados / demo verificable

- [ ] Ejecutar AT-24 en Windows: edición numérica, vistas sincronizadas, flechas/modos/inspector, diff PW/Excel, selección/lote, reapertura sin servidor.
- [ ] Revisar AT-01–24 y CA US-001–097 en fronteras públicas; registrar resultado, evidencia, entorno y faltantes, incluidos P101.01–36 y matriz WF-10; cerrar solo criterios satisfechos.
- [ ] Probar roundtrip y export de estados/compatibilidad posteriores a AIN-27/28, obsolescencia de publicación y filtro final; distribución local Windows conforme decisiones de stack, sin imponer instalador específico.
- [ ] No nueva fase específica Asset Editor, no validación CS1 de catálogo, no CRP; cualquier aceptación visual pendiente por fuente queda explícita.

## Escenarios AT a cargo

- [ ] **AT-24** — Flujo GUI Windows de catálogo a exportación. Resultado: Edición numérica y sincronía frontal/planta, flechas/modos/inspector, diff PW/Excel, selección/lote, reapertura sin servidor. Contribuyen AIN-01, AIN-02, AIN-03, AIN-04, AIN-05, AIN-06, AIN-07, AIN-08, AIN-09, AIN-10, AIN-11, AIN-12, AIN-13, AIN-14, AIN-15, AIN-16, AIN-17, AIN-18, AIN-19, AIN-20, AIN-21, AIN-22, AIN-23, AIN-24, AIN-25, AIN-26, AIN-27, AIN-28, AIN-29, AIN-30, AIN-31.

## Dependencia documental / límites
Entorno Windows real para verificar GUI final; no disponible como evidencia en esta sesión. Fuentes puntuales/calibración según tickets, sin inventarlas.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
