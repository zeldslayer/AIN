# 06: Tipologías, superficies, bordillos y Y local

**ID:** AIN-06 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-03 — Editar una sección Ground y sus cotas
**Contrato vinculante:** SPEC-001 §4.3; WF-06/07/08; WF-20 §§10,16–17. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Elegir tipología y material de una sección y observar desnivel y separadores reales en las vistas y ficha.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-027** — Como autor, quiero seleccionar tipología con bordillo, autopista, gravel o pavimentada sin bordillo, para separar sección y superficie. **CA:** Material y tipología independientes de zoning/familia; PW fijo autopista solo donde aplica.
- [ ] **US-028** — Como autor, quiero ver bordillos y alturas físicas, para entender el desnivel real. **CA:** h ordinaria fija 0.15; acera/mediana elevada Y0, calzada/parking/mediana pintada −0.15; bici Y0; no convertir a VerticalOffset nativo.
- [ ] **US-029** — Como autor, quiero distinguir superficie sin bordillo y gravel, para mantener representación correcta. **CA:** Autopista y pavimentada sin bordillo base Y0; gravel superficie completa Y0, dos carriles ordinarios; >2 documentado.
- [ ] **US-030** — Como autor, quiero usar separadores ciclistas y medianas físicas o pintadas, para representar su función real. **CA:** Separador físico ocupa ancho; mediana pintada no lane; marca lineal no aumenta W.

## Criterios adicionales ratificados / demo verificable

- [ ] Demostrar Y0/−0.15 y h=0.15 de bordillo ordinario, sin convertirlo en VerticalOffset nativo; perfil especial documentado.
- [ ] Demostrar marca lineal sin ancho, mediana pintada no lane, separador físico con ancho; gravel >2 carriles solo con justificación.

## Escenarios AT a cargo

Sin AT primario; probar los CA propios y contribuir a escenarios integrados cuando corresponda.

AT a los que contribuye (sin duplicar propiedad): AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
