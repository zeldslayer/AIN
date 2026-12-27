# Bloque B — resolución individual de 34 RC parciales

Registro WF-UX-08-RAT-02, respuesta literal del usuario: «De acuerdo con la resolución, continuemos con los otros RC, no estes dando vueltas». Alcance: ocho propuestas anteriores RC-003/010/015/016/017/018/019/020; no ratifica las restantes ni autoriza implementación.

V = núcleo vigente respaldado por decisiones citadas; A = detalle analítico candidato; D = evidencia nativa condicionada. Los casos observables son especificación de aceptación propuesta, no pruebas ejecutadas. Se mantienen las clasificaciones históricas C/P/D. Los textos de origen se conservan en español; las notas de contraste usan terminología técnica inglesa.

## RC-003 — Nombres semánticos de componentes
- Fuente literal y decisiones candidatas: UX-03, bloque 01723, UI-02; P58, P68; -.
- V (núcleo): WF-04 and central dictionary govern names
- Ratificación RAT-02 y límites: No new naming grammar
- Aceptación observable propuesta: Different functions have distinguishable names
- Contraste semántico y frontera: US-004/005 and AT-12 concern asset identity, not component grammar; AIN-17 owns naming, S02 supplies terms
- Ticket: AIN-17; referencia RC localizada; no se certifica implementación.

## RC-010 — Duplicación, reflexión y edición múltiple
- Fuente literal y decisiones candidatas: UX-10, bloque 01723, UI-06; P72, P73, P142; CP03.
- V (núcleo): Physical reflection independent of functional inversion
- Ratificación RAT-02 y límites: Duplication and batch editing approved in this chat; exact selection mechanics open
- Aceptación observable propuesta: Reflect without reversing circulation; duplicate preserves originals; batch edit affects selected items only
- Contraste semántico y frontera: CP03 and P72 cover separation, not batch editing; AT-14 concerns persistence, not undo; S03 owns transactions
- Ticket: AIN-S03; referencia RC localizada; no se certifica implementación.

## RC-015 — Biblioteca de componentes con miniaturas
- Fuente literal y decisiones candidatas: UX-15, bloque 01723, UI-10; P77, P113; -.
- V (núcleo): Definitions, instances and provenance separate
- Ratificación RAT-02 y límites: Miniature availability, not mandatory generation
- Aceptación observable propuesta: Show correct thumbnail where available; missing image explicitly unavailable
- Contraste semántico y frontera: US-060 covers reuse, not thumbnails; AIN-07A library consumes graphical resources
- Ticket: AIN-07A; referencia RC localizada; no se certifica implementación.

## RC-016 — Favoritos y componentes utilizados recientemente
- Fuente literal y decisiones candidatas: UX-16, bloque 01723, UI-10; P77, P80; -.
- V (núcleo): Preferences by scope
- Ratificación RAT-02 y límites: Favorites and recent lists approved; retention policy open
- Aceptación observable propuesta: Use a nonfavorite; it appears in recent but not favorites
- Contraste semántico y frontera: US-060 does not cover history; AIN-07A owns library, S06 preference persistence
- Ticket: AIN-07A; referencia RC localizada; no se certifica implementación.

## RC-017 — Búsqueda y filtros de propiedades
- Fuente literal y decisiones candidatas: UX-17, bloque 01723, UI-11; P78; -.
- V (núcleo): Family-specific catalog filters
- Ratificación RAT-02 y límites: Property search approved; matching algorithm open
- Aceptación observable propuesta: Search and filter applicable properties; no inapplicable match presented as applicable
- Contraste semántico y frontera: US-002/013 catalog scope, not search semantics; AIN-18 catalog, contextual inspector AIN-08D
- Ticket: AIN-18; referencia RC localizada; no se certifica implementación.

## RC-018 — Comparación visual entre revisiones
- Fuente literal y decisiones candidatas: UX-18, bloque 01723, UI-12; P119, P135; CV13.
- V (núcleo): Visual resources tied to revision; revisions distinct
- Ratificación RAT-02 y límites: Comparison approved; layout open
- Aceptación observable propuesta: Compare two revisions, identify changed content, neither modified
- Contraste semántico y frontera: US-097 and AT-21 preserve history; CV13 provenance, not comparison; AIN-26A owns comparison
- Ticket: AIN-26A; referencia RC localizada; no se certifica implementación.

## RC-019 — Atajos de teclado y menús contextuales
- Fuente literal y decisiones candidatas: UX-19, bloque 01723, UI-13; P80; -.
- V (núcleo): Preferences by scope
- Ratificación RAT-02 y límites: Keyboard shortcuts and context menus approved; bindings open
- Aceptación observable propuesta: Documented shortcut and menu invoke same permitted action
- Contraste semántico y frontera: No historical US/AT establishes shortcuts; S06 owns preferences, S03 action execution
- Ticket: AIN-S06; referencia RC localizada; no se certifica implementación.

## RC-020 — Temas claro y oscuro
- Fuente literal y decisiones candidatas: UX-20, bloque 01723, UI-13; P80, P112; -.
- V (núcleo): Semantic palette adapts to themes
- Ratificación RAT-02 y límites: Light/dark approved; colors not fixed
- Aceptación observable propuesta: Switch themes without changing candidate; warnings remain distinguishable
- Contraste semántico y frontera: CV10 supports noncolor cues; S06 theme, S05 rendering
- Ticket: AIN-S06; referencia RC localizada; no se certifica implementación.

## RC-024 — Accesibilidad y escalado DPI
- Fuente literal y decisiones candidatas: UX-24, bloque 01723, UI-03; P66, P114; CV10.
- V (núcleo): Resizable panels and noncolor state cues
- A/D (detalle pendiente de ratificación o evidencia): DPI support proposed; no numerical accessibility standard ratified
- Aceptación observable propuesta: Change OS DPI; controls remain usable and warning text/icon distinguishable
- Contraste semántico y frontera: US-073/074 and AT-24 cover visual GUI, not DPI matrix; CV10 warnings only; S05 owns layout
- Ticket: AIN-S05; referencia RC localizada; no se certifica implementación.

## RC-026 — Indicador de cambios sin confirmar
- Fuente literal y decisiones candidatas: UX-26, bloque 01723, UI-12; P73, P79; -.
- V (núcleo): Undo distinct from revisions; recovery preserves confirmed revision
- A/D (detalle pendiente de ratificación o evidencia): Dirty indicator proposed, not new persistence mechanism
- Aceptación observable propuesta: Edit unconfirmed, indicator changes; confirm or cancel, state reflects result
- Contraste semántico y frontera: AT-14 atomic persistence does not cover dirty UI; S06 owns recovery indicator, S03 supplies transaction state
- Ticket: AIN-S06; referencia RC localizada; no se certifica implementación.

## RC-029 — Compositor visual
- Fuente literal y decisiones candidatas: UX-29, bloque 01856, UI-10; P70, P77, P105; CV04.
- V (núcleo): Configurable layers; physical and functional geometry distinct
- A/D (detalle pendiente de ratificación o evidencia): Visual composition interaction proposed; no drag/drop mandate
- Aceptación observable propuesta: Compose compatible elements, show physical and functional disposition without altering unrelated elements
- Contraste semántico y frontera: US-046/047 and AT-08 cover overlays; CV04 supports distinction; AIN-08A domain composition, S05/22A visual rendering
- Ticket: AIN-08A; referencia RC localizada; no se certifica implementación.

## RC-030 — Presets de Markings
- Fuente literal y decisiones candidatas: UX-30, bloque 01856, UI-15; P28, P77, P146; CP16.
- V (núcleo): Longitudinal markings in _d, IMT not required; presets distinct from instances
- A/D (detalle pendiente de ratificación o evidencia): Marking preset schema proposed
- Aceptación observable propuesta: Apply a preset, retain source and parameters; longitudinal output remains _d
- Contraste semántico y frontera: US-066 and CP16 cover vanilla production, US-065 concerns props not markings; AIN-19F owns marking presets
- Ticket: AIN-19F; referencia RC localizada; no se certifica implementación.

## RC-032 — Configuración global y excepciones
- Fuente literal y decisiones candidatas: UX-32, bloque 01856, UI-08; P75, P93; CV14.
- V (núcleo): Projection and local exceptions preserved
- A/D (detalle pendiente de ratificación o evidencia): No generic global override across families
- Aceptación observable propuesta: Change shared setting; applicable local exception retained; show resulting difference
- Contraste semántico y frontera: US-031–033/064 and AT-06 directly constrain road projection; CV14 prevents cross-family assumptions; AIN-09 owns projection
- Ticket: AIN-09; referencia RC localizada; no se certifica implementación.

## RC-036 — Identificación explícita de usuarios de Shared Lanes
- Fuente literal y decisiones candidatas: UX-36, bloque 02034, UI-02; P58, P105; CV04.
- V (núcleo): Physical/functional geometry separate; native shared modes require evidence
- A/D (detalle pendiente de ratificación o evidencia): Explicit permitted-user labels proposed; unknown modes not invented
- Aceptación observable propuesta: Show documented users for shared lane; unknown compatibility stays unknown
- Contraste semántico y frontera: US-046/047 and AT-08/19 cover shared overlay; CV04 visual distinction; AIN-08A owns lane composition
- Ticket: AIN-08A; referencia RC localizada; no se certifica implementación.

## RC-039 — Anclajes relativos y absolutos para Markings
- Fuente literal y decisiones candidatas: UX-39, bloque 02034, UI-15; P28, P103, P146; CP02.
- V (núcleo): Coordinate references explicit; longitudinal markings _d
- A/D (detalle pendiente de ratificación o evidencia): Relative/absolute anchoring proposed; no native marking API implied
- Aceptación observable propuesta: Change reference geometry; relative anchor follows reference, absolute retains coordinates in declared frame
- Contraste semántico y frontera: US-066 does not specify anchors; CP02 coordinate reference only; AIN-19F owns markings
- Ticket: AIN-19F; referencia RC localizada; no se certifica implementación.

## RC-044 — Exportación de configuraciones reutilizables
- Fuente literal y decisiones candidatas: UX-44, bloque 02034, UI-14; P135, P156; CP10.
- V (núcleo): Reusable library distinct from production package; revisions distinct
- A/D (detalle pendiente de ratificación o evidencia): Reusable configuration export proposed within versioned JSON, not new format
- Aceptación observable propuesta: Export configuration with schema, source identity and version; import does not overwrite master silently
- Contraste semántico y frontera: US-085 and AT-15 cover versioned exchange; CP10 resource versions; AIN-27 owns exchange
- Ticket: AIN-27; referencia RC localizada; no se certifica implementación.

## RC-045 — Reordenamiento visual con validación previa
- Fuente literal y decisiones candidatas: UX-45, bloque 02034, UI-06; P73, P74, P76; -.
- V (núcleo): Explicitly authorized adjustments and navigable diagnostics
- A/D (detalle pendiente de ratificación o evidencia): Visual reorder prevalidation proposed
- Aceptación observable propuesta: Attempt incompatible reorder; report reason before commit, original state unchanged
- Contraste semántico y frontera: US-020 and AT-14 cover explicit adjustments/atomicity, not reorder; S03 transaction, S04 validation
- Ticket: AIN-S03; referencia RC localizada; no se certifica implementación.

## RC-046 — Previsualización de consecuencias antes de aplicar cambios
- Fuente literal y decisiones candidatas: UX-46, bloque 02034, UI-09; P74, P76; CV10.
- V (núcleo): Authorized adjustments; diagnostic severity and scope
- A/D (detalle pendiente de ratificación o evidencia): Preview consequences proposed, only known consequences
- Aceptación observable propuesta: Preview change before commit, show affected dimensions/diagnostics and unknowns, cancel leaves state intact
- Contraste semántico y frontera: US-020/032/090 and AT-06/22 partial; CV10 warning cues; S04 diagnostics, S03 commit
- Ticket: AIN-S04; referencia RC localizada; no se certifica implementación.

## RC-047 — Etiquetas automáticas derivadas del candidato
- Fuente literal y decisiones candidatas: UX-47, bloque 02237, UI-11; P58, P78; -.
- V (núcleo): WF-04 authority; family filters
- A/D (detalle pendiente de ratificación o evidencia): Automatic derived tags proposed, not automatic renaming
- Aceptación observable propuesta: Change relevant field; derived tag updates, stable ID and publication unchanged
- Contraste semántico y frontera: US-004/005 and AT-12 protect identity; AIN-17 owns derivation, AIN-18 consumes tags
- Ticket: AIN-17; referencia RC localizada; no se certifica implementación.

## RC-048 — Separar nombre, dirección y posición de componentes
- Fuente literal y decisiones candidatas: UX-48, bloque 02237, UI-02; P58, P72; -.
- V (núcleo): Naming authority; physical reflection distinct from functional inversion
- A/D (detalle pendiente de ratificación o evidencia): Independent component name/direction/position fields proposed
- Aceptación observable propuesta: Move component without changing semantic name or direction unless explicitly requested
- Contraste semántico y frontera: AT-12 asset identity not component fields; US-047 lane position/direction; AIN-17 naming, AIN-08A geometry
- Ticket: AIN-17; referencia RC localizada; no se certifica implementación.

## RC-049 — Distinguir Surface Elevation de Lane Vertical Offset
- Fuente literal y decisiones candidatas: UX-49, bloque 02237, UI-04; P87, P103, P105; CV03.
- V (núcleo): Physical and functional geometry separate; coordinate reference explicit
- A/D (detalle pendiente de ratificación o evidencia): Inspector presentation proposed
- Aceptación observable propuesta: Show physical surface Z and native VerticalOffset independently; editing one does not silently change other
- Contraste semántico y frontera: US-028 explicitly separates; US-047 native field; CV03 coordinates; AIN-08D inspector
- Ticket: AIN-08D; referencia RC localizada; no se certifica implementación.

## RC-051 — Distinguir ancho predeterminado y personalizado
- Fuente literal y decisiones candidatas: UX-51, bloque 02237, UI-05; P69, P89; CP12.
- V (núcleo): Value state/applicability/evidence separate; preserve donor values
- A/D (detalle pendiente de ratificación o evidencia): Default/custom indicator proposed; no universal defaults
- Aceptación observable propuesta: Show source default and edited value distinctly; unknown default not invented
- Contraste semántico y frontera: US-089 and AT-13 distinguish states; CP12 unknown; AIN-08D inspector
- Ticket: AIN-08D; referencia RC localizada; no se certifica implementación.

## RC-052 — Identidad independiente de anclajes coincidentes
- Fuente literal y decisiones candidatas: UX-52, bloque 02237, UI-15; P103, P152, P154; CP02.
- V (núcleo): Resource identity independent of filenames; placement distinct; coordinate reference explicit
- A/D (detalle pendiente de ratificación o evidencia): Distinct IDs for coincident anchors proposed
- Aceptación observable propuesta: Create two coincident anchors; edit one without changing other
- Contraste semántico y frontera: US-063 covers multiple props; AT-08 host and footprint; CP02 coordinate frame, not identity; AIN-08C placement
- Ticket: AIN-08C; referencia RC localizada; no se certifica implementación.

## RC-053 — Inspector especializado por categoría de Prop
- Fuente literal y decisiones candidatas: UX-53, bloque 02237, UI-15; P87, P152; -.
- V (núcleo): Prop resource/placement/condition/preset separate; entity-specific dictionary
- A/D (detalle pendiente de ratificación o evidencia): Category-specific inspector proposed; native fields evidence-conditioned
- Aceptación observable propuesta: Select different categories; show applicable fields and explicit unknowns
- Contraste semántico y frontera: US-063 and US-089 partial; AIN-08C owns prop semantics, AIN-08D inspector
- Ticket: AIN-08C; referencia RC localizada; no se certifica implementación.

## RC-054 — Conversión visible km/h ↔ Speed Limit
- Fuente literal y decisiones candidatas: UX-54, bloque 02237, UI-05; P68, P87; CP13.
- V (núcleo): 50 km/h = 1.0 nominal; native name retained
- A/D (detalle pendiente de ratificación o evidencia): Visible bidirectional conversion proposed, no legal speed inference
- Aceptación observable propuesta: Enter 50 km/h, display 1.0 and original unit; reverse conversion preserves value
- Contraste semántico y frontera: US-068 directly covers conversion; CP13 native naming; AIN-08D display, S02 dictionary
- Ticket: AIN-08D; referencia RC localizada; no se certifica implementación.

## RC-055 — Dirección principal y excepciones funcionales
- Fuente literal y decisiones candidatas: UX-55, bloque 02237, UI-02; P72, P105; CV04.
- V (núcleo): Physical reflection and functional inversion separate
- A/D (detalle pendiente de ratificación o evidencia): Principal direction and exceptions proposed; native support conditional
- Aceptación observable propuesta: Set principal direction and documented exception; preserve both, unknown native combinations flagged
- Contraste semántico y frontera: US-047 and AT-19 direction representation, CV04 distinction; AIN-08A lane semantics
- Ticket: AIN-08A; referencia RC localizada; no se certifica implementación.

## RC-084 — Configuración de superficies por elevación
- Fuente literal y decisiones candidatas: UX-84, bloque 03020, UI-08; P75, P93, P136; CV14.
- V (núcleo): Projection rules and AI/family/elevation context
- A/D (detalle pendiente de ratificación o evidencia): Surface configuration by elevation proposed, not universal independence
- Aceptación observable propuesta: Change applicable local surface; preserve other levels except explicitly required projection
- Contraste semántico y frontera: US-031–033/064 and AT-06/07 constrain projection; CV14 family scope; AIN-09 owns level rules
- Ticket: AIN-09; referencia RC localizada; no se certifica implementación.

## RC-092 — Incrementos dimensionales configurables
- Fuente literal y decisiones candidatas: UX-92, bloque 03123, UI-07; P74, P108; CV01.
- V (núcleo): Free/Fixed Width explicit adjustments; visual precision independent
- A/D (detalle pendiente de ratificación o evidencia): Configurable edit step proposed; not same as precision or rounding
- Aceptación observable propuesta: Change step, stored dimension unchanged until explicit edit; no automatic lane resizing
- Contraste semántico y frontera: US-019/020 and AT-01/05 preserve dimensions; CV01 exact cotas; AIN-05 nonzonable calculations, S05 UI preference
- Ticket: AIN-05; referencia RC localizada; no se certifica implementación.

## RC-094 — Perfiles de representación de miniaturas
- Fuente literal y decisiones candidatas: UX-94, bloque 03123, UI-16; P116, P117, P118; CV11.
- V (núcleo): Native formats, separate compositions and five family templates
- A/D (detalle pendiente de ratificación o evidencia): Selectable thumbnail profiles proposed; no new formats
- Aceptación observable propuesta: Select profile; retain source revision and geometry, output native size and semantics
- Contraste semántico y frontera: US-075/077 and AT-18 directly constrain outputs; CV11 legibility; AIN-23 common graphics and road thumbnail
- Ticket: AIN-23; referencia RC localizada; no se certifica implementación.

## RC-095 — Vista previa simultánea de recursos gráficos
- Fuente literal y decisiones candidatas: UX-95, bloque 03123, UI-16; P117, P119; CV11,CV12.
- V (núcleo): Independent compositions tied to revision
- A/D (detalle pendiente de ratificación o evidencia): Simultaneous preview proposed; scope across families not just Props/Decals
- Aceptación observable propuesta: Display thumbnail and tooltip together with revision and template IDs, no regeneration on view alone
- Contraste semántico y frontera: US-082 and AT-18 preview but not simultaneity; CV11/12; AIN-25E only Props/Decals, common preview responsibility needs AIN-26A/S05 contract
- Ticket: AIN-25E; referencia RC localizada; no se certifica implementación.

## RC-096 — Unidades métricas y unidades del juego
- Fuente literal y decisiones candidatas: UX-96, bloque 03123, UI-01; P25, P68, P87; CP13.
- V (núcleo): Measurement System independent; native names and values preserved
- A/D (detalle pendiente de ratificación o evidencia): Dual unit display proposed; conversions only when documented
- Aceptación observable propuesta: Show metric and native values with units and conversion source; unknown conversion not fabricated
- Contraste semántico y frontera: US-068 speed specific, US-089 unknown, CP13 native names; S02 dictionary owns conversion definitions
- Ticket: AIN-S02; referencia RC localizada; no se certifica implementación.

## RC-097 — Identidad gráfica configurable por proyecto
- Fuente literal y decisiones candidatas: UX-97, bloque 03123, UI-16; P123, P125, P129; CV11.
- V (núcleo): Separate semantic palettes and regional variations
- A/D (detalle pendiente de ratificación o evidencia): Project-level identity configuration proposed; no unrestricted override of required symbols
- Aceptación observable propuesta: Change project presentation identity, geometry and required semantics unchanged
- Contraste semántico y frontera: US-075/077 and AT-18 preserve semantics; CV11 legibility; AIN-23 graphics, S06 preference scope
- Ticket: AIN-23; referencia RC localizada; no se certifica implementación.

## RC-101 — Generar indicadores de distribución 1B1F, 1B2F, etc.
- Fuente literal y decisiones candidatas: UX-101, bloque 03170, UI-02; P23, P24, P58; -.
- V (núcleo): Asymmetric Road defined by unequal circulation lanes; WF-04 grammar
- A/D (detalle pendiente de ratificación o evidencia): Generated 1B2F indicator proposed; do not count parking or sidewalks
- Aceptación observable propuesta: One backward and two forward circulation lanes yield 1B2F; noncirculation components do not alter count
- Contraste semántico y frontera: US-004/005 and AT-19 cover asymmetry, AT-12 identity; AIN-17 naming, AIN-08A lane counts
- Ticket: AIN-17; referencia RC localizada; no se certifica implementación.

## RC-104 — Diferenciar dependencias detectadas y dependencias obligatorias
- Fuente literal y decisiones candidatas: UX-104, bloque 03170, UI-09; P69, P97, P159; CP12.
- V (núcleo): Availability/applicability/behavior and readiness distinct
- A/D (detalle pendiente de ratificación o evidencia): Detected versus mandatory dependency indicator proposed; no inferred mandatory DLC/mod
- Aceptación observable propuesta: Show detected resource and evidence-backed mandatory resource separately; unknown status remains unknown
- Contraste semántico y frontera: US-089/090 and AT-22 constrain unknowns/blocking; CP12; S04 diagnostics, S02 native evidence
- Ticket: AIN-S04; referencia RC localizada; no se certifica implementación.

## Discrepancia material
RC-095: propietario AIN-25E tiene alcance Props/Decals; la vista simultánea es transversal. Propuesta: mantener propietario para integración Props/Decals y asignar contrato común de preview a AIN-26A con S05, sin modificar grafo ni unidades. Requiere ratificación si implica ampliar responsabilidad.
Los demás detalles A permanecen candidatos; no se presupone su aprobación. RI-07/11 siguen parciales; bloque C debe verificar contratos y cobertura de tickets.

## Actualización vigente — RAT-03
WF-UX-08-RAT-03: «Apruebo las 26 resoluciones restantes y R6. Continúa con el bloque C». Ratifica las disposiciones comunicadas, no detalles adicionales no presentados ni ejecución. R6: AIN-26A propietario principal RC-095; S05 soporte UI; 25E integración Props/Decals; 23 y auxiliares proveedores. Sin aristas nuevas.
Las indicaciones anteriores de ratificación pendiente son históricas. Los 34 RC P tienen resolución aprobada en el alcance comunicado; evidencia nativa sigue condicionada.
