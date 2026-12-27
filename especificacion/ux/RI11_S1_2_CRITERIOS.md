# RI-11/S1.2 — 47 precisiones de aceptación incorporadas

Vigencia documental: autorización del propietario de ejecutar RI-11/S1 y de incorporar las 47 obligaciones ratificadas a sus criterios correspondientes (C01 lote RI11-S12). Las condiciones siguientes son exigencias derivadas de P ratificadas, no nuevos IDs RC/CV/CP/US/AT ni ratificación global de casos R3. Conservar textos originales e históricos; este anexo complementa exclusivamente la insuficiencia identificada. No se cambia ningún propietario R4.4, gate, dependencia, estado de ticket ni alcance de AIN-01/02/03. Cada ticket se remite a la misma condición; cuando se indica Scope es una contribución al alcance ya existente, no un criterio histórico nuevo. Sólo se aplica la porción pertinente a cada unidad, no se le transfiere responsabilidad de otras.

Las acciones y resultados descritos son **condiciones de aceptación por comprobar** cuando corresponda. No son evidencia funcional; se mantienen desconocidos, fuentes y gates. Una hipótesis no bloquea por sí misma; la falta de evidencia requerida por un gate vigente no se dispensa. PQA no ejecuta estas pruebas de producto.

Fuentes: RI11_DISPOSICION_80.md y su dictamen de suficiencia, COTEJO_P23_P195.md, contratos correspondientes, R4_4_INDICE_COMPLETO.md y registro de decisiones C01. DO recuperados como transcripción normalizada, no autenticación; 85 explícitas y 30 contextuales según registro anterior. P122 se apoya directamente en corrección 05166 y ratificación 05231; P158 en P158 y DO027, no se inventan DO adicionales.

## Índice de incorporación

| P | Obligación resumida en fuente | Criterios/unidades de aceptación | Estado |
|---|---|---|---|
| [P058](#p058) | Mantener WF-04 como autoridad de identidad y nomenclatura, incorporando asistencia de nombres sin sustituir su gramática. | 17:RC-002,RC-003 | Incorporada; ejecución pendiente |
| [P065](#p065) | Una ventana principal con navegación por familia y editores especializados. | S05:RC-004 | Incorporada; ejecución pendiente |
| [P066](#p066) | Paneles redimensionables y ocultables, con contexto permanente del candidato. | S05:RC-004 | Incorporada; ejecución pendiente |
| [P067](#p067) | Compartir servicios y controles mediante composición, manteniendo cálculos independientes. | 22B:CV-14; 21B:CP-17; S01:Scope; S05:Scope | Incorporada; ejecución pendiente |
| [P068](#p068) | Diccionario centralizado utilizado por inspector, diagnósticos, ayudas y fichas. | S02:RC-001,RC-025 | Incorporada; ejecución pendiente |
| [P069](#p069) | Diferenciar estado del valor, aplicabilidad y evidencia. | S02:CP-12; S04:RC-041; S05:CV-08 | Incorporada; ejecución pendiente |
| [P070](#p070) | Capas gráficas configurables según familia y contexto. | S05:RC-005; 22A:CV-07 | Incorporada; ejecución pendiente |
| [P071](#p071) | Zoom, desplazamiento, encuadre y exageración vertical sin alterar los datos. | S05:RC-008,RC-009; 22A:CV-09 | Incorporada; ejecución pendiente |
| [P072](#p072) | Mantener independientes reflexión física e inversión funcional. | S03:RC-090; 22A:RC-099 | Incorporada; ejecución pendiente |
| [P073](#p073) | Diferenciar Undo/Redo del historial de revisiones persistidas. | S03:RC-011; 26A:Scope | Incorporada; ejecución pendiente |
| [P074](#p074) | Free Width y Fixed Width con ajustes explícitamente autorizados. | 05:RC-012,RC-042,US-019,US-020 | Incorporada; ejecución pendiente |
| [P075](#p075) | Comparación de elevaciones preservando las reglas de proyección existentes. | 09:RC-013,RC-056,US-033,RC-032 | Incorporada; ejecución pendiente |
| [P076](#p076) | Diagnósticos navegables con gravedad y alcance de bloqueo. | S04:RC-014 | Incorporada; ejecución pendiente |
| [P077](#p077) | Biblioteca con definiciones, presets, instancias y procedencia diferenciados. | 07A:RC-015,RC-037; 08C:RC-031; 19A:Scope | Incorporada; ejecución pendiente |
| [P079](#p079) | Recuperación de borradores sin sobrescribir revisiones confirmadas. | S06:RC-026,RC-027 | Incorporada; ejecución pendiente |
| [P080](#p080) | Preferencias diferenciadas por ámbito. | S06:RC-021,RC-093 | Incorporada; ejecución pendiente |
| [P081](#p081) | Panel de preparación manual para Asset Editor con copia de parámetros. | 21B:RC-022,RC-034,CP-13 | Incorporada; ejecución pendiente |
| [P085](#p085) | Conservar literalmente las descripciones nativas en inglés. | S02:RC-025; 21B:CP-13 | Incorporada; ejecución pendiente |
| [P086](#p086) | Separar descripción nativa, traducción, interpretación y comportamiento observado. | S02:RC-025 | Incorporada; ejecución pendiente |
| [P087](#p087) | Identificar cada propiedad por entidad y nombre. | S02:RC-001 | Incorporada; ejecución pendiente |
| [P092](#p092) | No convertir hipótesis no verificadas en validaciones bloqueantes. | S02:CP-12; S04:RC-014 | Incorporada; ejecución pendiente |
| [P097](#p097) | Diferenciar disponibilidad de una propiedad, aplicabilidad y comportamiento efectivo. | S02:CP-12; S04:RC-041 | Incorporada; ejecución pendiente |
| [P100](#p100) | Diferenciar representación técnica, funcional, de producción y de presentación. | 22A:CV-04,CP-03,RC-059 | Incorporada; ejecución pendiente |
| [P101](#p101) | Compartir componentes gráficos sin compartir obligatoriamente los motores geométricos. | 22B:CV-14; 21B:CP-17; S01:Scope; S05:Scope | Incorporada; ejecución pendiente |
| [P103](#p103) | Identificar explícitamente los orígenes y referencias de coordenadas. | 22A:CV-03; 21A:CP-02; 22B:Scope; 08C:RC-040; 19F:RC-039 | Incorporada; ejecución pendiente |
| [P104](#p104) | Disponer de vistas especializadas según cada familia. | 22B:CV-14; 22A:Scope | Incorporada; ejecución pendiente |
| [P105](#p105) | Diferenciar geometría física, funcional, mesh y envolventes de comportamiento. | 22A:CV-04,CV-05,CP-03,RC-059 | Incorporada; ejecución pendiente |
| [P106](#p106) | Incorporar las 16 capas gráficas propuestas según su aplicabilidad. | S05:RC-005; 22A:CV-07,RC-059 | Incorporada; ejecución pendiente |
| [P107](#p107) | Organizar las cotas en cuatro niveles de detalle. | 22A:CV-01,RC-006 | Incorporada; ejecución pendiente |
| [P108](#p108) | Permitir configurar la precisión visual sin alterar la precisión interna. | 22A:CV-01,RC-006 | Incorporada; ejecución pendiente |
| [P109](#p109) | Mantener sincronizada la selección entre vistas, tabla e inspector. | S05:CV-06 | Incorporada; ejecución pendiente |
| [P110](#p110) | Incorporar zoom, pan, encuadre, cuadrícula e indicador de escala. | S05:RC-008; 22A:CV-02 | Incorporada; ejecución pendiente |
| [P111](#p111) | Permitir exageración vertical identificada explícitamente. | S05:RC-009; 22A:CV-09,CV-02 | Incorporada; ejecución pendiente |
| [P113](#p113) | Utilizar símbolos vectoriales reconocibles en lugar de cajas genéricas. | 07A:RC-091; S05:Scope | Incorporada; ejecución pendiente |
| [P114](#p114) | No depender exclusivamente del color para comunicar estados. | S04:CV-10; S05:RC-024 | Incorporada; ejecución pendiente |
| [P116](#p116) | Mantener los formatos de thumbnail y tooltip previamente establecidos. | 23:CV-11; 24:CV-12 | Incorporada; ejecución pendiente |
| [P118](#p118) | Diseñar plantillas visuales específicas para las cinco familias. | 22B:CV-14; 23:Scope; 24:Scope; 25A:Scope; 25B:Scope; 25C:Scope; 25D:Scope | Incorporada; ejecución pendiente |
| [P122](#p122) | Adoptar definitivamente X transversal, Y longitudinal y Z vertical. | 22A:CV-03; 21A:CP-02; 06:US-028,US-029; 08C:RC-040; 08D:RC-049; 11:US-040; 22C:US-083; 19F:RC-039 | Incorporada; ejecución pendiente |
| [P137](#p137) | Proporcionar tablas de coordenadas y geometría de referencia para producción. | 21A:CP-02; 22A:Scope | Incorporada; ejecución pendiente |
| [P139](#p139) | Permitir múltiples Segment Definitions por variante. | 19B:CP-04; 19E:RC-082 | Incorporada; ejecución pendiente |
| [P140](#p140) | Permitir múltiples Node Definitions por variante. | 19B:CP-04; 19C:Scope; 19E:RC-082 | Incorporada; ejecución pendiente |
| [P142](#p142) | Diferenciar reflexión física, inversión funcional, reflexión de mesh y orientación nativa. | S03:RC-090; 05:US-025; 19B:CP-04; 19C:Scope | Incorporada; ejecución pendiente |
| [P143](#p143) | Incorporar Shader Profiles versionados. | 19D:CP-05,RC-064 | Incorporada; ejecución pendiente |
| [P148](#p148) | Registrar Main Mesh, LOD Mesh y sus texturas como recursos relacionados. | 19E:CP-08; 19D:CP-06; 19A:RC-103 | Incorporada; ejecución pendiente |
| [P158](#p158) | Incorporar un panel de preparación manual para Asset Editor. | 21B:RC-034,CP-13,RC-022 | Incorporada; ejecución pendiente |
| [P159](#p159) | Diferenciar preparación del diseño, disponibilidad de recursos y verificación. | 19G:CP-11; 30B:CP-14; 30A:US-090,US-093; 30C:US-092 | Incorporada; ejecución pendiente |
| [P163](#p163) | Mantener la independencia de los cinco editores especializados durante la producción. | 21B:CP-17; S01:Scope; 07B:Scope; 07C:Scope; 07D:Scope; 07E:Scope | Incorporada; ejecución pendiente |

## Resoluciones individuales

### P058

- **Obligación ratificada:** Mantener WF-04 como autoridad de identidad y nomenclatura, incorporando asistencia de nombres sin sustituir su gramática. (COTEJO_P23_P195.md:79; CONTRATO_MODELO_DOMINIO.md:53).
- **Evidencia de ratificación:** DO004 (aprobacion_explicita); RI11-DO-01, fuente DO L25–29; respuesta L69–69.
- **Brecha:** Insuficiente para acreditar integralmente: preservación de gramática WF-04.
- **Condición de aceptación incorporada:** Asistir nombre y título a partir del candidato conforme a la gramática vigente WF-04; comprobar un nombre conforme y una propuesta incompatible, que no puede modificar gramática, identidad AS, alias histórico ni publicación. Distinguir funciones según WF-04, no imponer gramática propia.
- **Propietarios y destinos (R4.4):**
  - AIN-17: RC-002 (R4_4_INDICE_COMPLETO.md:176), RC-003 (R4_4_INDICE_COMPLETO.md:177).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P065

- **Obligación ratificada:** Una ventana principal con navegación por familia y editores especializados. (COTEJO_P23_P195.md:94; CONTRATO_UI_UX.md:15).
- **Evidencia de ratificación:** DO021 (aprobacion_explicita); RI11-DO-03, fuente DO L147–151; respuesta L209–209.
- **Brecha:** Insuficiente para acreditar integralmente: ventana única y navegación por familia.
- **Condición de aceptación incorporada:** Desde una única ventana principal navegar Roads, Quays, Flood Walls, Canals y Fences y acceder al editor especializado correspondiente; cambiar familia no uniformiza cálculos ni obliga a abrir otra ventana principal.
- **Propietarios y destinos (R4.4):**
  - AIN-S05: RC-004 (R4_4_INDICE_COMPLETO.md:25).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P066

- **Obligación ratificada:** Paneles redimensionables y ocultables, con contexto permanente del candidato. (COTEJO_P23_P195.md:95; CONTRATO_UI_UX.md:16).
- **Evidencia de ratificación:** DO022 (aprobacion_explicita); RI11-DO-03, fuente DO L153–157; respuesta L209–209.
- **Brecha:** Insuficiente para acreditar integralmente: ocultar/restaurar y contexto permanente.
- **Condición de aceptación incorporada:** Redimensionar, ocultar y restaurar paneles dentro del workspace; en cada transición mantener visible contexto del candidato activo y familia, sin mutar candidato ni revisión.
- **Propietarios y destinos (R4.4):**
  - AIN-S05: RC-004 (R4_4_INDICE_COMPLETO.md:25).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P067

- **Obligación ratificada:** Compartir servicios y controles mediante composición, manteniendo cálculos independientes. (COTEJO_P23_P195.md:96; CONTRATO_UI_UX.md:17).
- **Evidencia de ratificación:** DO023 (aprobacion_explicita); RI11-DO-03, fuente DO L159–163; respuesta L209–209.
- **Brecha:** Insuficiente para acreditar integralmente: composición de servicios sin compartir cálculos.
- **Condición de aceptación incorporada:** Comparar dos familias con el mismo control/servicio compuesto: reutilizar infraestructura, mantener reglas y resultados de cálculo propios del editor; no aplicar fórmulas W/HW/PW/C de Roads a auxiliares. Verificar el contrato de cinco familias sin imponer motor único.
- **Propietarios y destinos (R4.4):**
  - AIN-22B: CV-14 (R4_4_INDICE_COMPLETO.md:255).
  - AIN-21B: CP-17 (R4_4_INDICE_COMPLETO.md:225).
  - AIN-S01: Scope existente (L9–10; colaboración de alcance).
  - AIN-S05: Scope existente (L9–10; colaboración de alcance).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P068

- **Obligación ratificada:** Diccionario centralizado utilizado por inspector, diagnósticos, ayudas y fichas. (COTEJO_P23_P195.md:97; CONTRATO_UI_UX.md:18).
- **Evidencia de ratificación:** DO024 (aprobacion_explicita); RI11-DO-03, fuente DO L165–169; respuesta L209–209.
- **Brecha:** Insuficiente para acreditar integralmente: uso del diccionario por los cuatro consumidores.
- **Condición de aceptación incorporada:** Consultar la misma propiedad contextual desde inspector, diagnóstico, ayuda y ficha; las cuatro superficies consumen el diccionario central con la misma definición y procedencia, sin duplicar o contradecir registros.
- **Propietarios y destinos (R4.4):**
  - AIN-S02: RC-001 (R4_4_INDICE_COMPLETO.md:7), RC-025 (R4_4_INDICE_COMPLETO.md:8).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P069

- **Obligación ratificada:** Diferenciar estado del valor, aplicabilidad y evidencia. (COTEJO_P23_P195.md:98; CONTRATO_UI_UX.md:19).
- **Evidencia de ratificación:** DO025 (aprobacion_explicita); RI11-DO-03, fuente DO L171–175; respuesta L209–209.
- **Brecha:** Insuficiente para acreditar integralmente: separación de los tres estados.
- **Condición de aceptación incorporada:** Para una propiedad, comprobar separadamente estado del valor (incluido cero explícito/desconocido), aplicabilidad y evidencia; ninguno implica otro. Inspector, vistas y diagnóstico conservan los tres significados sin convertir desconocido o no aplicable en cero, ni presencia en verificación.
- **Propietarios y destinos (R4.4):**
  - AIN-S02: CP-12 (R4_4_INDICE_COMPLETO.md:12).
  - AIN-S04: RC-041 (R4_4_INDICE_COMPLETO.md:18).
  - AIN-S05: CV-08 (R4_4_INDICE_COMPLETO.md:31).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P070

- **Obligación ratificada:** Capas gráficas configurables según familia y contexto. (COTEJO_P23_P195.md:99; CONTRATO_UI_UX.md:20).
- **Evidencia de ratificación:** DO026 (aprobacion_explicita); RI11-DO-03, fuente DO L177–181; respuesta L209–209.
- **Brecha:** Insuficiente para acreditar integralmente: aplicabilidad por familia y contexto.
- **Condición de aceptación incorporada:** En cada familia y contexto aplicable activar, ocultar y combinar capas configurables; las no aplicables no crean gráficos y las desconocidas no simulan datos; ninguna operación modifica datos.
- **Propietarios y destinos (R4.4):**
  - AIN-S05: RC-005 (R4_4_INDICE_COMPLETO.md:26).
  - AIN-22A: CV-07 (R4_4_INDICE_COMPLETO.md:252).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P071

- **Obligación ratificada:** Zoom, desplazamiento, encuadre y exageración vertical sin alterar los datos. (COTEJO_P23_P195.md:100; CONTRATO_UI_UX.md:21).
- **Evidencia de ratificación:** DO011 (aprobacion_explicita); RI11-DO-02, fuente DO L77–81; respuesta L139–139.
- **Brecha:** Insuficiente para acreditar integralmente: pan y ausencia de modificación del modelo.
- **Condición de aceptación incorporada:** Ejecutar zoom, pan, encuadre y exageración vertical y regresar a escala normal; dimensiones, coordenadas, identidad y geometría almacenadas permanecen idénticas antes/después. Transformaciones exclusivamente visuales.
- **Propietarios y destinos (R4.4):**
  - AIN-S05: RC-008 (R4_4_INDICE_COMPLETO.md:27), RC-009 (R4_4_INDICE_COMPLETO.md:28).
  - AIN-22A: CV-09 (R4_4_INDICE_COMPLETO.md:253).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P072

- **Obligación ratificada:** Mantener independientes reflexión física e inversión funcional. (COTEJO_P23_P195.md:101; CONTRATO_UI_UX.md:22).
- **Evidencia de ratificación:** DO012 (aprobacion_explicita); RI11-DO-02, fuente DO L83–87; respuesta L139–139.
- **Brecha:** Insuficiente para acreditar integralmente: independencia bidireccional de operaciones.
- **Condición de aceptación incorporada:** Reflejar físicamente sin invertir función; en caso independiente invertir función sin reflejar físicamente. Mostrar estados distintos para simetría física y funcional; ninguna operación deduce reflexión mesh u orientación nativa.
- **Propietarios y destinos (R4.4):**
  - AIN-S03: RC-090 (R4_4_INDICE_COMPLETO.md:16).
  - AIN-22A: RC-099 (R4_4_INDICE_COMPLETO.md:245).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P073

- **Obligación ratificada:** Diferenciar Undo/Redo del historial de revisiones persistidas. (COTEJO_P23_P195.md:102; CONTRATO_UI_UX.md:23).
- **Evidencia de ratificación:** DO013 (aprobacion_explicita); RI11-DO-02, fuente DO L89–93; respuesta L139–139.
- **Brecha:** Insuficiente para acreditar integralmente: separación de historial persistido.
- **Condición de aceptación incorporada:** Editar un borrador, Undo y Redo, confirmar según contrato; historial de edición y revisiones persistidas son independientes; Undo/Redo no reescribe automáticamente una revisión confirmada/publicada ni promueve un borrador.
- **Propietarios y destinos (R4.4):**
  - AIN-S03: RC-011 (R4_4_INDICE_COMPLETO.md:14).
  - AIN-26A: Scope existente (L9–10; colaboración de alcance).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P074

- **Obligación ratificada:** Free Width y Fixed Width con ajustes explícitamente autorizados. (COTEJO_P23_P195.md:103; CONTRATO_UI_UX.md:24).
- **Evidencia de ratificación:** DO014 (aprobacion_explicita); RI11-DO-02, fuente DO L95–99; respuesta L139–139.
- **Brecha:** Insuficiente para acreditar integralmente: dos modos y autorización explícita de ajustes.
- **Condición de aceptación incorporada:** Editar dimensiones en Free Width y Fixed Width distinguiendo variación de ancho total y restricción fija; ante incompatibilidad en Fixed mostrar propuesta de ajustes con prioridad vigente US-020 (aceras/mobiliario/arbolado/parking/mediana preferidos, arcén último, sin ordenar estrictamente los preferidos) o rechazar, y aplicar solo tras autorización expresa; cancelar conserva dimensiones. Sin redistribución automática.
- **Propietarios y destinos (R4.4):**
  - AIN-05: RC-012 (R4_4_INDICE_COMPLETO.md:49), RC-042 (R4_4_INDICE_COMPLETO.md:50), US-019 (R4_4_INDICE_COMPLETO.md:44), US-020 (R4_4_INDICE_COMPLETO.md:45).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P075

- **Obligación ratificada:** Comparación de elevaciones preservando las reglas de proyección existentes. (COTEJO_P23_P195.md:104; CONTRATO_UI_UX.md:25).
- **Evidencia de ratificación:** DO015 (aprobacion_explicita); RI11-DO-02, fuente DO L101–105; respuesta L139–139.
- **Brecha:** Insuficiente para acreditar integralmente: preservación de reglas de proyección.
- **Condición de aceptación incorporada:** Comparar Ground, Elevated, Bridge, Slope y Tunnel existentes con C compartido cuando corresponde, PW local, referencias, correspondencia explícita de roles (no por índices) y excepciones explícitas; diferenciar cambios proyectados y locales. La comparación no edita, elimina huérfanos ni sobrescribe excepciones; toda adaptación sigue reglas de proyección y confirmación vigentes, sin extender excepciones a otra familia.
- **Propietarios y destinos (R4.4):**
  - AIN-09: RC-013 (R4_4_INDICE_COMPLETO.md:87), RC-056 (R4_4_INDICE_COMPLETO.md:90), US-033 (R4_4_INDICE_COMPLETO.md:83), RC-032 (R4_4_INDICE_COMPLETO.md:88).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P076

- **Obligación ratificada:** Diagnósticos navegables con gravedad y alcance de bloqueo. (COTEJO_P23_P195.md:105; CONTRATO_UI_UX.md:26).
- **Evidencia de ratificación:** DO016 (aprobacion_explicita); RI11-DO-02, fuente DO L107–111; respuesta L139–139.
- **Brecha:** Insuficiente para acreditar integralmente: gravedad y alcance de bloqueo.
- **Condición de aceptación incorporada:** Navegar desde diagnóstico hasta entidad/regla/revisión afectada, distinguiendo gravedad y alcance exacto de bloqueo; un error impide únicamente la salida afectada y la advertencia/hipótesis sin evidencia no bloquea por sí sola.
- **Propietarios y destinos (R4.4):**
  - AIN-S04: RC-014 (R4_4_INDICE_COMPLETO.md:17).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P077

- **Obligación ratificada:** Biblioteca con definiciones, presets, instancias y procedencia diferenciados. (COTEJO_P23_P195.md:106; CONTRATO_UI_UX.md:27).
- **Evidencia de ratificación:** DO017 (aprobacion_explicita); RI11-DO-02, fuente DO L113–117; respuesta L139–139.
- **Brecha:** Insuficiente para acreditar integralmente: distinción de las cuatro entidades.
- **Condición de aceptación incorporada:** Consultar definición versionada y procedencia; crear dos instancias desde un preset y editar una colocación: definición, preset, instancia y procedencia permanecen distinguibles y la otra instancia intacta. No convertir preset en dato verificado ni inventar miniatura.
- **Propietarios y destinos (R4.4):**
  - AIN-07A: RC-015 (R4_4_INDICE_COMPLETO.md:157), RC-037 (R4_4_INDICE_COMPLETO.md:161).
  - AIN-08C: RC-031 (R4_4_INDICE_COMPLETO.md:67).
  - AIN-19A: Scope existente (L9–10; colaboración de alcance).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P079

- **Obligación ratificada:** Recuperación de borradores sin sobrescribir revisiones confirmadas. (COTEJO_P23_P195.md:108; CONTRATO_UI_UX.md:29).
- **Evidencia de ratificación:** DO019 (aprobacion_explicita); RI11-DO-02, fuente DO L125–129; respuesta L139–139.
- **Brecha:** Insuficiente para acreditar integralmente: no sobrescritura y condiciones R7-C1–C5.
- **Condición de aceptación incorporada:** Aplicar los cinco casos completos R7-C1–C5 (R7.1): borrador distinguible, recuperación ofrecida sin sustituir A, identidad y revisión base conservadas, confirmar/cancelar sin alterar historial y ausencia de borrador sin inventarlo. El contrato mínimo S06→26A y el gate completo S06→32 no cambian.
- **Propietarios y destinos (R4.4):**
  - AIN-S06: RC-026 (R4_4_INDICE_COMPLETO.md:35), RC-027 (R4_4_INDICE_COMPLETO.md:36).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P080

- **Obligación ratificada:** Preferencias diferenciadas por ámbito. (COTEJO_P23_P195.md:109; CONTRATO_UI_UX.md:30).
- **Evidencia de ratificación:** DO020 (aprobacion_explicita); RI11-DO-02, fuente DO L131–135; respuesta L139–139.
- **Brecha:** Insuficiente para acreditar integralmente: aislamiento por ámbito.
- **Condición de aceptación incorporada:** Cambiar preferencia en ámbito A, cerrar/reabrir; A restaura su valor, B conserva el suyo y las revisiones del candidato quedan intactas. Sin propagación automática entre ámbitos.
- **Propietarios y destinos (R4.4):**
  - AIN-S06: RC-021 (R4_4_INDICE_COMPLETO.md:34), RC-093 (R4_4_INDICE_COMPLETO.md:37).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P081

- **Obligación ratificada:** Panel de preparación manual para Asset Editor con copia de parámetros. (COTEJO_P23_P195.md:110; CONTRATO_UI_UX.md:31).
- **Evidencia de ratificación:** DO027 (aprobacion_explicita); RI11-DO-03, fuente DO L183–187; respuesta L209–209.
- **Brecha:** Insuficiente para acreditar integralmente: copia de parámetros y preparación manual conjuntamente.
- **Condición de aceptación incorporada:** Desde panel manual de familia y revisión, consultar y copiar parámetros aplicables con nombre nativo, valor/unidad y origen; falta de dato diferenciada de cero; operación no crea/importa assets, CRP ni declara verificación.
- **Propietarios y destinos (R4.4):**
  - AIN-21B: RC-022 (R4_4_INDICE_COMPLETO.md:222), RC-034 (R4_4_INDICE_COMPLETO.md:223), CP-13 (R4_4_INDICE_COMPLETO.md:224).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P085

- **Obligación ratificada:** Conservar literalmente las descripciones nativas en inglés. (COTEJO_P23_P195.md:122; DICCIONARIO_NATIVO.md:16).
- **Evidencia de ratificación:** DO031 (aprobacion_contextual); RI11-DO-04, fuente DO L217–221; respuesta L309–309.
- **Brecha:** Insuficiente para acreditar integralmente: literalidad de descripción inglesa, no solo nombre.
- **Condición de aceptación incorporada:** Comparar descripción inglesa mostrada con fuente nativa y conservarla literalmente, incluidas grafías; traducción/interpretación separadas. Si no existe tooltip, indicarlo sin reconstruirlo; panel manual conserva nombre nativo.
- **Propietarios y destinos (R4.4):**
  - AIN-S02: RC-025 (R4_4_INDICE_COMPLETO.md:8).
  - AIN-21B: CP-13 (R4_4_INDICE_COMPLETO.md:224).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P086

- **Obligación ratificada:** Separar descripción nativa, traducción, interpretación y comportamiento observado. (COTEJO_P23_P195.md:123; DICCIONARIO_NATIVO.md:17).
- **Evidencia de ratificación:** DO032 (aprobacion_contextual); RI11-DO-04, fuente DO L223–227; respuesta L309–309.
- **Brecha:** Insuficiente para acreditar integralmente: separación de cuatro clases de información.
- **Condición de aceptación incorporada:** Consultar propiedad con descripción nativa, traducción, interpretación técnica y comportamiento observado como cuatro campos distinguibles y con evidencia correspondiente; una hipótesis o descripción no se presenta como observación; ausencia no se rellena.
- **Propietarios y destinos (R4.4):**
  - AIN-S02: RC-025 (R4_4_INDICE_COMPLETO.md:8).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P087

- **Obligación ratificada:** Identificar cada propiedad por entidad y nombre. (COTEJO_P23_P195.md:124; DICCIONARIO_NATIVO.md:18).
- **Evidencia de ratificación:** DO033 (aprobacion_contextual); RI11-DO-04, fuente DO L229–233; respuesta L309–309.
- **Brecha:** Insuficiente para acreditar integralmente: clave compuesta entidad y nombre.
- **Condición de aceptación incorporada:** Consultar propiedades homónimas de dos entidades; identificarlas por entidad y nombre nativo, conservar registros independientes, y resolver la misma entrada contextual en los consumidores.
- **Propietarios y destinos (R4.4):**
  - AIN-S02: RC-001 (R4_4_INDICE_COMPLETO.md:7).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P092

- **Obligación ratificada:** No convertir hipótesis no verificadas en validaciones bloqueantes. (COTEJO_P23_P195.md:129; DICCIONARIO_NATIVO.md:23).
- **Evidencia de ratificación:** DO038 (aprobacion_contextual); RI11-DO-04, fuente DO L259–263; respuesta L309–309.
- **Brecha:** Insuficiente para acreditar integralmente: hipótesis no bloqueantes.
- **Condición de aceptación incorporada:** Registrar hipótesis no verificada como tal; consultar diagnóstico e intentar salida: la hipótesis por sí sola no la bloquea. Impedir únicamente salidas con incumplimiento acreditado de regla aplicable, sin inventar umbrales ni validar comportamiento por presencia.
- **Propietarios y destinos (R4.4):**
  - AIN-S02: CP-12 (R4_4_INDICE_COMPLETO.md:12).
  - AIN-S04: RC-014 (R4_4_INDICE_COMPLETO.md:17).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P097

- **Obligación ratificada:** Diferenciar disponibilidad de una propiedad, aplicabilidad y comportamiento efectivo. (COTEJO_P23_P195.md:134; DICCIONARIO_NATIVO.md:28).
- **Evidencia de ratificación:** DO043 (aprobacion_contextual); RI11-DO-04, fuente DO L289–293; respuesta L309–309.
- **Brecha:** Insuficiente para acreditar integralmente: separación disponibilidad/aplicabilidad/comportamiento.
- **Condición de aceptación incorporada:** Comparar propiedad disponible pero no aplicable, disponible aplicable con efecto desconocido y efecto observado contextualizado; registrar disponibilidad, aplicabilidad y comportamiento efectivo independientemente. No generalizar por AI, familia, elevación ni dependencia.
- **Propietarios y destinos (R4.4):**
  - AIN-S02: CP-12 (R4_4_INDICE_COMPLETO.md:12).
  - AIN-S04: RC-041 (R4_4_INDICE_COMPLETO.md:18).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P100

- **Obligación ratificada:** Diferenciar representación técnica, funcional, de producción y de presentación. (COTEJO_P23_P195.md:145; CONTRATO_VISUAL.md:16).
- **Evidencia de ratificación:** DO046 (aprobacion_contextual); RI11-DO-05, fuente DO L317–321; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: cuatro representaciones independientes.
- **Condición de aceptación incorporada:** Consultar desde el mismo candidato representaciones técnica, funcional, de producción y de presentación como modos distinguibles; compartir datos no implica equivalencia de geometría ni composición gráfica. Ningún modo altera los datos ni fabrica mesh.
- **Propietarios y destinos (R4.4):**
  - AIN-22A: CV-04 (R4_4_INDICE_COMPLETO.md:250), CP-03 (R4_4_INDICE_COMPLETO.md:254), RC-059 (R4_4_INDICE_COMPLETO.md:241).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P101

- **Obligación ratificada:** Compartir componentes gráficos sin compartir obligatoriamente los motores geométricos. (COTEJO_P23_P195.md:146; CONTRATO_VISUAL.md:17).
- **Evidencia de ratificación:** DO047 (aprobacion_contextual); RI11-DO-05, fuente DO L323–327; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: independencia de motores geométricos.
- **Condición de aceptación incorporada:** Reutilizar componentes gráficos comunes entre las cinco familias donde proceda, comprobando que cada una mantiene su motor/reglas geométricas específicos y no se exige un motor común; un cambio de vista de familia no traslada fórmulas viales.
- **Propietarios y destinos (R4.4):**
  - AIN-22B: CV-14 (R4_4_INDICE_COMPLETO.md:255).
  - AIN-21B: CP-17 (R4_4_INDICE_COMPLETO.md:225).
  - AIN-S01: Scope existente (L9–10; colaboración de alcance).
  - AIN-S05: Scope existente (L9–10; colaboración de alcance).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P103

- **Obligación ratificada:** Identificar explícitamente los orígenes y referencias de coordenadas. (COTEJO_P23_P195.md:148; CONTRATO_VISUAL.md:19).
- **Evidencia de ratificación:** DO048 (aprobacion_contextual); RI11-DO-05, fuente DO L329–333; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: orígenes y referencias explícitos en todas las vistas.
- **Condición de aceptación incorporada:** En tablas, vistas y referencias aplicables declarar marco, origen y unidad explícitos; distinguir convención AIN de parámetros raw CS1, referencias locales/globales y transformaciones acreditadas. No reinterpretar offsets sin fuente.
- **Propietarios y destinos (R4.4):**
  - AIN-22A: CV-03 (R4_4_INDICE_COMPLETO.md:249).
  - AIN-21A: CP-02 (R4_4_INDICE_COMPLETO.md:221).
  - AIN-22B: Scope existente (L9–10; colaboración de alcance).
  - AIN-08C: RC-040 (R4_4_INDICE_COMPLETO.md:68).
  - AIN-19F: RC-039 (R4_4_INDICE_COMPLETO.md:214).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P104

- **Obligación ratificada:** Disponer de vistas especializadas según cada familia. (COTEJO_P23_P195.md:149; CONTRATO_VISUAL.md:20).
- **Evidencia de ratificación:** DO049 (aprobacion_contextual); RI11-DO-05, fuente DO L335–339; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: vistas específicas por familia.
- **Condición de aceptación incorporada:** Comparar vistas especializadas Roads, Quays, Flood Walls, Canals y Fences según contrato de familia; sólo representar parámetros y capas aplicables. Fence y otros datos sin evidencia permanecen desconocidos, no se extrapolan vistas viales.
- **Propietarios y destinos (R4.4):**
  - AIN-22B: CV-14 (R4_4_INDICE_COMPLETO.md:255).
  - AIN-22A: Scope existente (L9–10; colaboración de alcance).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P105

- **Obligación ratificada:** Diferenciar geometría física, funcional, mesh y envolventes de comportamiento. (COTEJO_P23_P195.md:150; CONTRATO_VISUAL.md:21).
- **Evidencia de ratificación:** DO050 (aprobacion_contextual); RI11-DO-05, fuente DO L341–345; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: distinción de cuatro geometrías/envolventes.
- **Condición de aceptación incorporada:** En un candidato con límites no coincidentes, distinguir geometría física, funcional, mesh y envolventes de comportamiento, cada una con significado y evidencia propios; ausencia de mesh/envolvente acreditada no produce geometría ficticia ni inferencia de efecto.
- **Propietarios y destinos (R4.4):**
  - AIN-22A: CV-04 (R4_4_INDICE_COMPLETO.md:250), CV-05 (R4_4_INDICE_COMPLETO.md:251), CP-03 (R4_4_INDICE_COMPLETO.md:254), RC-059 (R4_4_INDICE_COMPLETO.md:241).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P106

- **Obligación ratificada:** Incorporar las 16 capas gráficas propuestas según su aplicabilidad. (COTEJO_P23_P195.md:151; CONTRATO_VISUAL.md:22).
- **Evidencia de ratificación:** DO051 (aprobacion_contextual); RI11-DO-05, fuente DO L347–351; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: inventario de 16 capas aplicables.
- **Condición de aceptación incorporada:** Contrastar las 16 capas aprobadas: Physical Geometry, Functional Geometry, Mesh Geometry, Dimensions, Coordinates, Direction, Props & Trees, Markings, Terrain, Water, Collision Envelope, Water Blocking, Structures, Reference, Diagnostics, Selection. Cada una tiene aplicabilidad por familia/contexto; ausencia o desconocido no genera datos, ni activa regla técnica sin evidencia.
- **Propietarios y destinos (R4.4):**
  - AIN-S05: RC-005 (R4_4_INDICE_COMPLETO.md:26).
  - AIN-22A: CV-07 (R4_4_INDICE_COMPLETO.md:252), RC-059 (R4_4_INDICE_COMPLETO.md:241).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P107

- **Obligación ratificada:** Organizar las cotas en cuatro niveles de detalle. (COTEJO_P23_P195.md:152; CONTRATO_VISUAL.md:23).
- **Evidencia de ratificación:** DO052 (aprobacion_contextual); RI11-DO-05, fuente DO L353–357; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: cuatro niveles de cotas.
- **Condición de aceptación incorporada:** Cambiar entre D1 general, D2 componentes, D3 funcional y D4 producción; verificar nivel de detalle y cotas conforme al contrato visual, sin alterar valores del modelo ni forzar datos no aplicables.
- **Propietarios y destinos (R4.4):**
  - AIN-22A: CV-01 (R4_4_INDICE_COMPLETO.md:247), RC-006 (R4_4_INDICE_COMPLETO.md:240).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P108

- **Obligación ratificada:** Permitir configurar la precisión visual sin alterar la precisión interna. (COTEJO_P23_P195.md:153; CONTRATO_VISUAL.md:24).
- **Evidencia de ratificación:** DO053 (aprobacion_contextual); RI11-DO-05, fuente DO L359–363; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: precisión visual independiente de interna.
- **Condición de aceptación incorporada:** Cambiar precisión visual de cotas y comparar datos almacenados y resultados internos antes/después: idénticos; redondeo de presentación no cambia incremento ni precisión del cálculo.
- **Propietarios y destinos (R4.4):**
  - AIN-22A: CV-01 (R4_4_INDICE_COMPLETO.md:247), RC-006 (R4_4_INDICE_COMPLETO.md:240).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P109

- **Obligación ratificada:** Mantener sincronizada la selección entre vistas, tabla e inspector. (COTEJO_P23_P195.md:154; CONTRATO_VISUAL.md:25).
- **Evidencia de ratificación:** DO054 (aprobacion_contextual); RI11-DO-05, fuente DO L365–369; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: sincronización incluye tabla e inspector.
- **Condición de aceptación incorporada:** Seleccionar recíprocamente elemento en cada vista gráfica, tabla e inspector aplicables: misma identidad activa en todas; cambio de selección no modifica datos y no se deduce identidad de píxeles.
- **Propietarios y destinos (R4.4):**
  - AIN-S05: CV-06 (R4_4_INDICE_COMPLETO.md:30).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P110

- **Obligación ratificada:** Incorporar zoom, pan, encuadre, cuadrícula e indicador de escala. (COTEJO_P23_P195.md:155; CONTRATO_VISUAL.md:26).
- **Evidencia de ratificación:** DO055 (aprobacion_contextual); RI11-DO-05, fuente DO L371–375; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: pan, cuadrícula e indicador de escala.
- **Condición de aceptación incorporada:** Ejecutar zoom, pan, encuadre, mostrar cuadrícula e indicador de escala; a escala normal comprobar proporcionalidad y relación indicada con distancias conocidas, operaciones sin mutación geométrica ni cambio de identidad.
- **Propietarios y destinos (R4.4):**
  - AIN-S05: RC-008 (R4_4_INDICE_COMPLETO.md:27).
  - AIN-22A: CV-02 (R4_4_INDICE_COMPLETO.md:248).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P111

- **Obligación ratificada:** Permitir exageración vertical identificada explícitamente. (COTEJO_P23_P195.md:156; CONTRATO_VISUAL.md:27).
- **Evidencia de ratificación:** DO056 (aprobacion_contextual); RI11-DO-05, fuente DO L377–381; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: etiqueta explícita de exageración.
- **Condición de aceptación incorporada:** Activar exageración vertical, identificar explícitamente que está activa (factor cuando corresponda), restaurar proporcionalidad; cotas, geometría interna y referencias permanecen sin cambio.
- **Propietarios y destinos (R4.4):**
  - AIN-S05: RC-009 (R4_4_INDICE_COMPLETO.md:28).
  - AIN-22A: CV-09 (R4_4_INDICE_COMPLETO.md:253), CV-02 (R4_4_INDICE_COMPLETO.md:248).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P113

- **Obligación ratificada:** Utilizar símbolos vectoriales reconocibles en lugar de cajas genéricas. (COTEJO_P23_P195.md:158; CONTRATO_VISUAL.md:29).
- **Evidencia de ratificación:** DO057 (aprobacion_contextual); RI11-DO-05, fuente DO L383–387; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: símbolos reconocibles en lugar de cajas.
- **Condición de aceptación incorporada:** En representaciones físicas y funcionales aplicables usar símbolos vectoriales reconocibles en vez de cajas genéricas; selección por símbolo y nombre remite a misma definición. No presentar una silueta desconocida como acreditada ni fijar paleta o biblioteca nueva.
- **Propietarios y destinos (R4.4):**
  - AIN-07A: RC-091 (R4_4_INDICE_COMPLETO.md:162).
  - AIN-S05: Scope existente (L9–10; colaboración de alcance).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P114

- **Obligación ratificada:** No depender exclusivamente del color para comunicar estados. (COTEJO_P23_P195.md:159; CONTRATO_VISUAL.md:30).
- **Evidencia de ratificación:** DO058 (aprobacion_contextual); RI11-DO-05, fuente DO L389–393; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: todos los estados, no solo advertencias.
- **Condición de aceptación incorporada:** Sin distinguir colores, comprobar que estados, advertencias y diferencias funcionales se reconocen mediante texto, símbolo u otra señal no cromática, tanto en diagnóstico como en vistas aplicables; no certificar accesibilidad integral ni imponer umbrales no aprobados.
- **Propietarios y destinos (R4.4):**
  - AIN-S04: CV-10 (R4_4_INDICE_COMPLETO.md:24).
  - AIN-S05: RC-024 (R4_4_INDICE_COMPLETO.md:29).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P116

- **Obligación ratificada:** Mantener los formatos de thumbnail y tooltip previamente establecidos. (COTEJO_P23_P195.md:161; CONTRATO_VISUAL.md:32).
- **Evidencia de ratificación:** DO060 (aprobacion_contextual); RI11-DO-05, fuente DO L401–405; respuesta L409–409.
- **Brecha:** Insuficiente para acreditar integralmente: formatos nativos además de legibilidad.
- **Condición de aceptación incorporada:** Conservar composiciones y tamaños nativos 109×100 thumbnail y 492×147 tooltip; variar zoom/ajustes de vista técnica sin alterar formato/composición propia. La legibilidad a resolución nativa sigue exigiendo prototipo y no se declara probada.
- **Propietarios y destinos (R4.4):**
  - AIN-23: CV-11 (R4_4_INDICE_COMPLETO.md:262).
  - AIN-24: CV-12 (R4_4_INDICE_COMPLETO.md:267).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P118

- **Obligación ratificada:** Diseñar plantillas visuales específicas para las cinco familias. (COTEJO_P23_P195.md:163; CONTRATO_VISUAL.md:34).
- **Evidencia de ratificación:** DO062 (aprobacion_explicita); RI11-DO-06, fuente DO L425–429; respuesta L486–486.
- **Brecha:** Insuficiente para acreditar integralmente: plantillas específicas, no solo geometría.
- **Condición de aceptación incorporada:** Comprobar plantillas específicas Roads, Quays, Flood Walls, Canals y Fences, incluidas composiciones pertinentes de thumbnail/tooltip según contratos respectivos; no aplicar W/PW/C Roads a auxiliares ni inventar agua/aspecto Fence. Verificación de representación y evidencia nativa pendientes.
- **Propietarios y destinos (R4.4):**
  - AIN-22B: CV-14 (R4_4_INDICE_COMPLETO.md:255).
  - AIN-23: Scope existente (L9–10; colaboración de alcance).
  - AIN-24: Scope existente (L9–10; colaboración de alcance).
  - AIN-25A: Scope existente (L9–10; colaboración de alcance).
  - AIN-25B: Scope existente (L9–10; colaboración de alcance).
  - AIN-25C: Scope existente (L9–10; colaboración de alcance).
  - AIN-25D: Scope existente (L9–10; colaboración de alcance).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P122

- **Obligación ratificada:** Adoptar definitivamente X transversal, Y longitudinal y Z vertical. (COTEJO_P23_P195.md:175; CONTRATO_VISUAL.md:38).
- **Evidencia de ratificación:** P122: respuesta 05166 y ratificación 05231; sin DO separado.
- **Brecha:** Insuficiente para acreditar integralmente: ejes definitivos en todos los consumidores sin migración nativa.
- **Condición de aceptación incorporada:** Aplicar X transversal, Y longitudinal, Z vertical en referencias AIN; sección XZ, planta XY, perfil YZ. En consumidores de geometría, ficha, exportación y props cotejar marco/origen y separar raw nativo (incluido VerticalOffset); en 08D editar elevación de superficie no muta VerticalOffset nativo ni viceversa; no renombrar/migrar código o payload ni inferir transformación sin evidencia. La versión Y vertical anterior no rige.
- **Propietarios y destinos (R4.4):**
  - AIN-22A: CV-03 (R4_4_INDICE_COMPLETO.md:249).
  - AIN-21A: CP-02 (R4_4_INDICE_COMPLETO.md:221).
  - AIN-06: US-028 (R4_4_INDICE_COMPLETO.md:53), US-029 (R4_4_INDICE_COMPLETO.md:54).
  - AIN-08C: RC-040 (R4_4_INDICE_COMPLETO.md:68).
  - AIN-08D: RC-049 (R4_4_INDICE_COMPLETO.md:73).
  - AIN-11: US-040 (R4_4_INDICE_COMPLETO.md:100).
  - AIN-22C: US-083 (R4_4_INDICE_COMPLETO.md:256).
  - AIN-19F: RC-039 (R4_4_INDICE_COMPLETO.md:214).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P137

- **Obligación ratificada:** Proporcionar tablas de coordenadas y geometría de referencia para producción. (COTEJO_P23_P195.md:198; CONTRATO_PRODUCCION_CS1.md:20).
- **Evidencia de ratificación:** DO073 (aprobacion_explicita); RI11-DO-07, fuente DO L506–510; respuesta L563–563.
- **Brecha:** Insuficiente para acreditar integralmente: tablas y geometría de referencia, no solo sistema de coordenadas.
- **Condición de aceptación incorporada:** Con la revisión de origen, entregar tabla de coordenadas y geometría de referencia para producción, con marco, origen, unidades y ejes P122. Conservar parámetros raw CS1 separados; no equiparar referencia a mesh ni generar mesh automático.
- **Propietarios y destinos (R4.4):**
  - AIN-21A: CP-02 (R4_4_INDICE_COMPLETO.md:221).
  - AIN-22A: Scope existente (L9–10; colaboración de alcance).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P139

- **Obligación ratificada:** Permitir múltiples Segment Definitions por variante. (COTEJO_P23_P195.md:200; CONTRATO_PRODUCCION_CS1.md:22).
- **Evidencia de ratificación:** DO074 (aprobacion_explicita); RI11-DO-07, fuente DO L512–516; respuesta L563–563.
- **Brecha:** Insuficiente para acreditar integralmente: multiplicidad de Segment Definitions.
- **Condición de aceptación incorporada:** Registrar al menos dos Segment Definitions de una misma Network Variant sin fusionarlas: condiciones nativas y orientación distinguibles; editar una no altera la otra ni Node/LOD por implicación; sin simular conexión.
- **Propietarios y destinos (R4.4):**
  - AIN-19B: CP-04 (R4_4_INDICE_COMPLETO.md:192).
  - AIN-19E: RC-082 (R4_4_INDICE_COMPLETO.md:206).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P140

- **Obligación ratificada:** Permitir múltiples Node Definitions por variante. (COTEJO_P23_P195.md:201; CONTRATO_PRODUCCION_CS1.md:23).
- **Evidencia de ratificación:** DO075 (aprobacion_explicita); RI11-DO-07, fuente DO L518–522; respuesta L563–563.
- **Brecha:** Insuficiente para acreditar integralmente: multiplicidad de Node Definitions.
- **Condición de aceptación incorporada:** Registrar al menos dos Node Definitions de una misma Network Variant con identidad y condiciones nativas diferenciadas; edición de una no modifica otra ni Segment/LOD por implicación; no inferir conexión real del dibujo. 19B conserva CP-04 y 19C su colaboración.
- **Propietarios y destinos (R4.4):**
  - AIN-19B: CP-04 (R4_4_INDICE_COMPLETO.md:192).
  - AIN-19C: Scope existente (L9–10; colaboración de alcance).
  - AIN-19E: RC-082 (R4_4_INDICE_COMPLETO.md:206).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P142

- **Obligación ratificada:** Diferenciar reflexión física, inversión funcional, reflexión de mesh y orientación nativa. (COTEJO_P23_P195.md:203; CONTRATO_PRODUCCION_CS1.md:25).
- **Evidencia de ratificación:** DO077 (aprobacion_explicita); RI11-DO-07, fuente DO L530–541; respuesta L563–563.
- **Brecha:** Insuficiente para acreditar integralmente: suficiencia integral no demostrada por los vínculos citados.
- **Condición de aceptación incorporada:** Ejercitar por separado reflexión física, inversión funcional, reflexión de mesh y orientación nativa: una no desencadena implícitamente las demás. Registrar valores/condiciones nativas acreditadas, no inferirlas por geometría ni efecto de mesh.
- **Propietarios y destinos (R4.4):**
  - AIN-S03: RC-090 (R4_4_INDICE_COMPLETO.md:16).
  - AIN-05: US-025 (R4_4_INDICE_COMPLETO.md:47).
  - AIN-19B: CP-04 (R4_4_INDICE_COMPLETO.md:192).
  - AIN-19C: Scope existente (L9–10; colaboración de alcance).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P143

- **Obligación ratificada:** Incorporar Shader Profiles versionados. (COTEJO_P23_P195.md:204; CONTRATO_PRODUCCION_CS1.md:26).
- **Evidencia de ratificación:** DO078 (aprobacion_explicita); RI11-DO-07, fuente DO L543–547; respuesta L563–563.
- **Brecha:** Insuficiente para acreditar integralmente: versionado de Shader Profiles.
- **Condición de aceptación incorporada:** Asociar Shader Profiles versionados a recursos; consultar dos perfiles/revisiones distintas, conservar referencia a versión concreta y separar propiedades verificadas de pendientes. Cambiar un perfil no modifica otro ni AI/familia/elevación automáticamente.
- **Propietarios y destinos (R4.4):**
  - AIN-19D: CP-05 (R4_4_INDICE_COMPLETO.md:202), RC-064 (R4_4_INDICE_COMPLETO.md:194).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P148

- **Obligación ratificada:** Registrar Main Mesh, LOD Mesh y sus texturas como recursos relacionados. (COTEJO_P23_P195.md:209; CONTRATO_PRODUCCION_CS1.md:31).
- **Evidencia de ratificación:** DO079 (aprobacion_explicita); RI11-DO-07, fuente DO L549–553; respuesta L563–563.
- **Brecha:** Insuficiente para acreditar integralmente: relación de Main/LOD y sus texturas.
- **Condición de aceptación incorporada:** Registrar y consultar Main Mesh, LOD Mesh y sus texturas relacionadas con identidad y versión individuales; modificar relación de uno sin fusionar IDs ni atribuir a otro. Registrar origen y disponibilidad, mapas/canales sólo acreditados; ausencia _c/_i en Networks no es diagnóstico.
- **Propietarios y destinos (R4.4):**
  - AIN-19E: CP-08 (R4_4_INDICE_COMPLETO.md:210).
  - AIN-19D: CP-06 (R4_4_INDICE_COMPLETO.md:203).
  - AIN-19A: RC-103 (R4_4_INDICE_COMPLETO.md:189).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P158

- **Obligación ratificada:** Incorporar un panel de preparación manual para Asset Editor. (COTEJO_P23_P195.md:219; CONTRATO_PRODUCCION_CS1.md:41).
- **Evidencia de ratificación:** P158: ratificación original; DO027/P081 complementa panel manual; sin DO separado.
- **Brecha:** Insuficiente para acreditar integralmente: panel manual completo, no solo nombres.
- **Condición de aceptación incorporada:** Abrir panel manual para Asset Editor por familia/revisión y consultar valores, nombres nativos y recursos aplicables, con copia conforme P081 y estados de evidencia; sin automatizar importación, creación CRP o verificación real.
- **Propietarios y destinos (R4.4):**
  - AIN-21B: RC-034 (R4_4_INDICE_COMPLETO.md:223), CP-13 (R4_4_INDICE_COMPLETO.md:224), RC-022 (R4_4_INDICE_COMPLETO.md:222).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P159

- **Obligación ratificada:** Diferenciar preparación del diseño, disponibilidad de recursos y verificación. (COTEJO_P23_P195.md:220; CONTRATO_PRODUCCION_CS1.md:42).
- **Evidencia de ratificación:** DO089 (aprobacion_explicita); RI11-DO-08, fuente DO L621–625; respuesta L647–647.
- **Brecha:** Insuficiente para acreditar integralmente: tres estados independientes.
- **Condición de aceptación incorporada:** Registrar preparación del diseño/documental, disponibilidad de recursos y verificación efectiva como dimensiones independientes; comparar diseño preparado con archivo faltante y archivo disponible sin prueba real. Conservar seis estados SPEC §4.8, revisión de evidencia y bloqueo solo de salida afectada; no promover a verificado por preparar/exportar.
- **Propietarios y destinos (R4.4):**
  - AIN-19G: CP-11 (R4_4_INDICE_COMPLETO.md:216).
  - AIN-30B: CP-14 (R4_4_INDICE_COMPLETO.md:292).
  - AIN-30A: US-090 (R4_4_INDICE_COMPLETO.md:288), US-093 (R4_4_INDICE_COMPLETO.md:289).
  - AIN-30C: US-092 (R4_4_INDICE_COMPLETO.md:293).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

### P163

- **Obligación ratificada:** Mantener la independencia de los cinco editores especializados durante la producción. (COTEJO_P23_P195.md:224; CONTRATO_PRODUCCION_CS1.md:46).
- **Evidencia de ratificación:** DO092 (aprobacion_explicita); RI11-DO-08, fuente DO L639–643; respuesta L647–647.
- **Brecha:** Insuficiente para acreditar integralmente: independencia de editores durante toda producción, no solo fichas.
- **Condición de aceptación incorporada:** Recorrer producción de las cinco familias (Roads, Quays, Flood Walls, Canals, Fences) con contratos, lógica y parámetros propios en cada etapa aplicable; componentes/servicios comunes no imponen reglas incompatibles ni fórmulas Road a auxiliares. Preservar datos desconocidos, gates de familia/AI y producción manual.
- **Propietarios y destinos (R4.4):**
  - AIN-21B: CP-17 (R4_4_INDICE_COMPLETO.md:225).
  - AIN-S01: Scope existente (L9–10; colaboración de alcance).
  - AIN-07B: Scope existente (L9–10; colaboración de alcance).
  - AIN-07C: Scope existente (L9–10; colaboración de alcance).
  - AIN-07D: Scope existente (L9–10; colaboración de alcance).
  - AIN-07E: Scope existente (L9–10; colaboración de alcance).
- **Resultado documental:** brecha S1.2 cubierta por incorporación de condición explícita; criterio original y evidencia futura conservados.

