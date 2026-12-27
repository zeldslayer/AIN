# 30: Diagnóstico, compatibilidad y producción manual

**ID:** AIN-30 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-26 — Revisiones, obsolescencia y regeneración selectiva
**Contrato vinculante:** SPEC-001 §4.8; WF-11 §§1–5/P103–110; WF-19 §9; P101. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Guardar borradores, registrar compatibilidad y promover manualmente por seis estados con requisitos por tipo/revisión, comprobar publicación real previa y preservar historial.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-090** — Como autor, quiero guardar borrador inválido con diagnóstico, para seguir trabajando sin maquillar errores. **CA:** Error vinculante o faltante imprescindible bloquea solo salida/promoción afectada; borrador exportable identificado.
- [ ] **US-092** — Como curador, quiero registrar compatibilidad por revisión y nivel, para no propagar observaciones sin prueba. **CA:** Criterio, fuente, entorno, resultado, límites, DLC/mod/edificio; diseño válido no equivale a juego validado.
- [ ] **US-093** — Como curador, quiero promover manualmente entre seis estados, para registrar producción real. **CA:** Requisitos por tipo y revisión; editar/exportar/importar no asciende automáticamente; evidencia de archivo real para Asset creado.
- [ ] **US-094** — Como curador, quiero registrar comprobación real en CS1, para identificar revisión verificada. **CA:** Versión, condiciones, DLC/mods, resultado y evidencia; no validar por cálculo, donante o render.
- [ ] **US-095** — Como curador, quiero registrar publicación por colecciones, para conservar historial y alcance. **CA:** Publicado requiere validación real de esa revisión, referencia real, fecha, versión y dependencias; sin subir desde app.

## Criterios adicionales ratificados / demo verificable

- [ ] Diagnóstico por regla/ámbito/revisión/resultado/motivo/evidencia: error vinculante, faltante imprescindible, advertencia, no aplica; bloqueo específico y borrador exportable.
- [ ] Requisitos completos de los seis estados según WF-11; archivo real para Asset creado, comprobación real CS1 de revisión exacta para Validado/Publicado; referencia/fecha/versión/colecciones/dependencias.
- [ ] No promoción por edición/importación/exportación; datos sintéticos de prueba no son evidencia real; no subida automática ni nueva fase de pruebas del editor.
- [ ] Probar historial/revisión publicada, invalidez selectiva y filtros de estado; verificar serialización JSON/XLSX si AIN-27/28 ya entregados; cierre de integración en AIN-32.

## Escenarios AT a cargo

- [ ] **AT-22** — Borrador con geometría errónea, economía pendiente o dato no aplicable. Resultado: Guardable/export diagnóstico; promoción afectada bloqueada; no aplica no error; geometría válida no certificar CS1. Contribuyen AIN-21, AIN-31. La parte integrada posterior se verifica al completar AIN-31 y en AIN-32; no dar por ejecutada antes.
- [ ] **AT-23** — Promoción a Asset creado/Validado/Publicado sin evidencia. Resultado: Rechazada según requisitos; evidencia real de revisión exacta permite registro manual, sin subida automática. Contribuyen AIN-26, AIN-31. La parte integrada posterior se verifica al completar AIN-31 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-15, AT-16, AT-17, AT-21, AT-24.

## Dependencia documental / límites
Comprobación real CS1 y referencia real solo para promover candidatos concretos; pruebas de aplicación usan registros sintéticos identificados, no certifican juego.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
