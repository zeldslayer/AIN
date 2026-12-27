# 25: Imágenes de auxiliares, props y decals

**ID:** AIN-25 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-23 — Thumbnail vial nativo
**Contrato vinculante:** SPEC-001 §4.7; WF-40; WF-03; WF-11 §4. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Generar pareja propia para auxiliar y prop/decal a partir de fuente fiable o manual; ofrecer preset externo opcional para encuadre de objeto largo.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-079** — Como autor, quiero generar imágenes de auxiliares con plantilla propia, para mostrar silueta funcional. **CA:** Axonometría + lateral/longitudinal y perfil si pertinente; no carriles o PW ficticios.
- [ ] **US-080** — Como autor, quiero generar imágenes de props y decals desde referencias, para mantener apariencia real. **CA:** Imagen/malla/material/patrón/silueta fiable o entrada manual; desconocido no inventado; pareja por asset publicable.
- [ ] **US-081** — Como autor, quiero usar preset Blender externo opcional, para encuadrar objetos largos sin alterar origen. **CA:** Encuadre por extremos proyectados visibles y proporción de salida; poste, brazo y cabezales completos; origen/escala/transform intactos.

## Criterios adicionales ratificados / demo verificable

- [ ] Auxiliar con axonometría y lateral/longitudinal, perfil si pertinente, sin W/PW ficticio; prop/decal con fuente o pendiente, no inventar apariencia.
- [ ] Poste, brazo y cabezales completos por extremos proyectados, sin recortar/deformar ni alterar origen/escala/transforms; Blender no obligatorio.
- [ ] Pareja PNG de tamaños nativos y mismo contrato de identificación aplicable; conflicto visual bloquea solo definitivo afectado.

## Escenarios AT a cargo

- [ ] **AT-20** — Auxiliar, señal/decal, brazo largo de semáforo. Resultado: Plantilla pertinente, fuente conocida o pendiente, encuadre sin recorte/deformación/origen alterado; no W vial inventado. Contribuyen AIN-07, AIN-19.

AT a los que contribuye (sin duplicar propiedad): AT-17, AT-24.

## Dependencia documental / límites
Malla/imagen/material/patrón real o entrada manual por candidato; referencias de objetos largos solo si imprescindibles.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
