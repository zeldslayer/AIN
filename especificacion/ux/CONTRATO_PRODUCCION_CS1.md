# CONTRATO PRODUCCION CS1 — revisión documental parcial

Fuente: INICIO_WF_UX_08.md, síntesis de decisiones ratificadas según traspaso. No es transcripción. Si surge conflicto con originales, registrar corrección y no resolver silenciosamente.

Seis estados de SPEC-001 §4.8 permanecen separados de etapas de trabajo. Producción manual Blender/Asset Editor; sin CRP automático, editor UV ni dependencia BRB. _c y _i no se exigen ni se diagnostican como ausentes en meshes de Networks; no extender la corrección a Props/Buildings. Inventario de mapas preliminar; no certificar canales ni Vertex Paint. CP son síntesis pendientes de fuente literal.

## P133–165
133 seis etapas diseño/definición/recursos/configuración/verificación/publicación; 134 Blender y Asset Editor manuales; 135 Candidate/Revision/Variant/Production Record; 136 Family/AI/Shader independientes; 137 coordenadas y geometría referencia; 138 no modelador automático; 139 múltiples Segment Definitions; 140 múltiples Node Definitions; 141 condiciones nativas; 142 reflexión física/inversión funcional/reflexión mesh/orientación nativa independientes; 143 Shader Profiles versionados; 144 mapas y canales por shader; 145 no editor UV/texturas; 146 marcas longitudinales _d sin IMT; 147 Vertex Paint Profiles por shader; 148 Main/LOD meshes y texturas relacionadas; 149 indicadores complejidad sin límites universales; 150 estructuras físicas distintas de Pillar/Middle Pillar; 151 Double Decker independiente; 152 Prop Resource/Placement/Condition/Preset; 153 Native Flags; 154 identidad recurso independiente archivo; 155 recursos compartidos versionados; 156 biblioteca ≠ paquete; 157 integridad/disponibilidad; 158 panel manual Asset Editor; 159 preparación diseño/recursos/verificación independientes; 160 verificación ligada revisión; 161 detectar obsolescencia; 162 CP01–18; 163 cinco editores independientes; 164 diferir reglas sin evidencia; 165 proteger AIN-03.
Corrección expresa usuario: _c y _i NO existen en texturas de meshes de Networks. No pedir ni advertir su ausencia. Inventario preliminar _d/_a/_n/_s/_p/_r, compatibilidad y canales por shader pendientes; Props/Buildings pueden tener otros requisitos. Shaders Basic/Bridge/Rail/Wire/Fence; no deducir AI por shader. Investigar canales, Vertex Paint, LOD, importación/orientación, Fences, presupuestos y flags antes de validaciones dependientes. Recursos con ID, tipo, nombre, fuente/licencia, revisión, hash, dependencias, verificación. Revisión fija versión de recurso; no actualizar silenciosamente. Mantener seis estados originales de producción, auditar antes de ampliar. CP01–18: recursos por revisión; referencia coordenadas; físico/funcional separados; condiciones nativas Segment/Node; shader por recurso; tipo/procedencia mapas; Vertex Paint específico; LOD asociado; Double Length/Decker separados; versiones compartidas; detectar faltantes; no inventar valores; nombres nativos; verificación por revisión; detectar obsolescencia; Vanilla; particularidades cinco editores; sin CRP automático.


## Complemento documental de decisiones originales

Fuente y ratificaciones: [cotejo P23–P195](COTEJO_P23_P195.md). Las precisiones de vigencia prevalecen sobre la propuesta histórica; no implican verificación técnica.

- P133: Separar diseño, definición técnica, producción de recursos, configuración, verificación y publicación.
- P134: Mantener la producción manual en Blender y Asset Editor.
- P135: Diferenciar Network Candidate, Candidate Revision, Network Variant y Production Record.
- P136: Mantener independientes Network Family, Network AI y Shader.
- P137: Proporcionar tablas de coordenadas y geometría de referencia para producción.
- P138: No convertir AIN en un modelador automático de meshes tridimensionales.
- P139: Permitir múltiples Segment Definitions por variante.
- P140: Permitir múltiples Node Definitions por variante.
- P141: Conservar las condiciones nativas de segmentos y nodos.
- P142: Diferenciar reflexión física, inversión funcional, reflexión de mesh y orientación nativa.
- P143: Incorporar Shader Profiles versionados.
- P144: Registrar mapas de textura y sus canales según el shader aplicable. **Precisión:** Corrección 05490: no exigir _c/_i para meshes Networks; no extrapolar a otros recursos.
- P145: No incorporar un editor de UV Maps o texturas.
- P146: Mantener las marcas longitudinales integradas en _d, sin dependencia de IMT.
- P147: Incorporar Vertex Paint Profiles específicos por shader.
- P148: Registrar Main Mesh, LOD Mesh y sus texturas como recursos relacionados.
- P149: Registrar indicadores de complejidad sin imponer presupuestos universales no verificados.
- P150: Diferenciar estructuras físicas de las propiedades nativas Pillar y Middle Pillar.
- P151: Mantener Double Decker como configuración estructural independiente.
- P152: Diferenciar Prop Resource, Prop Placement, Prop Condition y Prop Preset.
- P153: Reutilizar el diccionario Native Flags para las condiciones de producción.
- P154: Identificar los recursos independientemente de sus nombres de archivo.
- P155: Permitir recursos compartidos con referencias a versiones concretas.
- P156: Diferenciar biblioteca reutilizable y paquete de producción.
- P157: Incorporar comprobaciones de integridad y disponibilidad de archivos. **Precisión:** Corrección 05490: ausencia _c/_i no es diagnóstico para meshes Networks.
- P158: Incorporar un panel de preparación manual para Asset Editor.
- P159: Diferenciar preparación del diseño, disponibilidad de recursos y verificación.
- P160: Vincular las verificaciones a revisiones concretas.
- P161: Detectar verificaciones potencialmente desactualizadas tras modificaciones.
- P162: Adoptar CP-01–CP-18 como base de aceptación de producción.
- P163: Mantener la independencia de los cinco editores especializados durante la producción.
- P164: Diferir las reglas técnicas de shaders, canales y Vertex Paint que carezcan de evidencia suficiente.
- P165: Mantener protegido el alcance de AIN-03.

## Incorporación literal y aceptación CP
Los criterios originales y casos propuestos vigentes se incorporan por referencia normativa a [COTEJO_CV_CP_RI_047.md](COTEJO_CV_CP_RI_047.md). Sustituye el estado anterior de recuperación literal pendiente; no certifica pruebas ni modifica AIN-03.

## RI-11/S1.2 — condiciones explícitas de aceptación

Las obligaciones P137, P139, P140, P142, P143, P148, P158, P159, P163 conservan autoridad ratificada y se incorporan a los criterios correspondientes mediante [RI11_S1_2_CRITERIOS.md](RI11_S1_2_CRITERIOS.md). Este complemento documenta aceptación futura, no cumplimiento ni nueva obligación. Mantener precedencias, alcance y gates.

## RI-11/S1.3 — condiciones de aceptación

P135, P136, P146, P149, P150, P152, P153, P154, P156 se incorporan mediante [anexo S1.3](RI11_S1_3_CRITERIOS.md), sin alterar autoridad ni declarar ejecución.


## RI-11/S1.4 — disposición técnica

- P147: [condición y evidencia pendiente](RI11_S1_4_RESERVAS_TECNICAS.md#p147).
- P151: [condición y evidencia pendiente](RI11_S1_4_RESERVAS_TECNICAS.md#p151).
- P164: [condición y evidencia pendiente](RI11_S1_4_RESERVAS_TECNICAS.md#p164).


## RI-11/S1.6 — aplicación normativa vigente

Aplicar exclusivamente en el ámbito indicado; las formulaciones históricas incompatibles no son criterios operativos. Registro individual: `especificacion/ux/RI11_S1_6_PROPAGACION_VIGENTE.md`. No sustituye la consolidación S1.7 ni acredita pruebas de producto.

- **S16-05 (P144/P157 → 05490):** En meshes Networks no exigir _c ni _i ni emitir diagnóstico por su ausencia. No extrapolar a Props/Buildings; conservar inventarios contextuales y reservas P164 por shader/canales y Vertex Paint.
- **S16-08 (US-048 → P164 y cotejo contextual):** Center Platform: lanes 2/3 0/true (confirmación textual CS08) y lane 10 0/false (captura CS07) son observaciones contextuales; no nueva captura ni prueba. Export WF05 sin campo; ausencia ≠ false. Sin universalizar soporte, sin heredar paradas; Ground activo según regla previa y cotejo por prefab/lane pendiente.
