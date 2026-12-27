# 07: Biblioteca de piezas, barreras y red auxiliar

**ID:** AIN-07 · **Parent:** SPEC-001
**Status:** ready-for-agent
**Ejecución:** no iniciado; autorización expresa de implementación pendiente. Aprobado y publicado documentalmente en v1.76.
**Blocked by:** AIN-03 — Editar una sección Ground y sus cotas
**Contrato vinculante:** SPEC-001 §§4.2–4.3,4.6; WF-08 §8/P17–20; WF-20 P44; P101.36. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Crear o referenciar una definición versionada de barrera, colocarla en lateral/centro o como protección peatonal y crear una red auxiliar independiente con sus propias medidas y ficha.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [ ] **US-060** — Como autor, quiero reutilizar definiciones de componentes y sus colocaciones, para editar sin duplicar biblioteca. **CA:** Separar tipo, subtipo, definición/revisión, instancia, fuente y anfitrión.
- [ ] **US-061** — Como autor, quiero colocar barreras centrales, laterales o peatonales desde editor, para usar perfiles documentados. **CA:** Ancho/alto/longitud/huella/resguardo por perfil; si desconocidos, pendiente; no ancho universal.
- [ ] **US-062** — Como autor, quiero diseñar redes auxiliares de barreras, vallas, muros o pantallas, para publicar complementos independientes. **CA:** Un nivel, W<8 admisible, PW y modularidad vial no aplican; sin rangos nuevos inventados.
- [ ] **US-059** — Como autor, quiero clasificar función de barreras/muros, para no atribuir física autónoma. **CA:** Ruido parametrizado en network; muro independiente no excava; no certificar efecto de malla.

## Criterios adicionales ratificados / demo verificable

- [ ] No inventar ancho, altura ni resguardo de perfil desconocido; distinguir huella, paso útil, bounds y colisión.
- [ ] Red auxiliar Single admite W<8 sin PW ni modularidad vial; conservar fuente de perfil y diagnóstico; no atribuir excavación o física autónoma ni cuantificar ruido por malla.

## Escenarios AT a cargo

Sin AT primario; probar los CA propios y contribuir a escenarios integrados cuando corresponda.

AT a los que contribuye (sin duplicar propiedad): AT-03, AT-09, AT-20, AT-24.

## Filas vinculantes P101 a cargo

| ID | Estado | Regla / límite |
|---|---|---|
| P101.36 | No | No atribuir a barreras/muros independientes o integrados funciones físicas autónomas. Si carretera tiene noise barrier, editar parámetros acústicos en network. No inferir reducción cuantificada por malla ni excavación por muro independiente. |

## Dependencia documental / límites
Original visual o perfil dimensional solo para una definición concreta si falta; no imponer medidas universales.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.
