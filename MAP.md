# Mapa Wayfinder — continuidad v1.83 (cerrado)
Label: wayfinder:map

## Destination
Estándar y especificación del catálogo maestro editable y visual de secciones transversales de CS1, regionales y Vanilla Edition, listos para implementar app, Excel y generación de imágenes de identificación CS1.

## Notes
Tracker Markdown local, sin repo configurado. CONTEXTO.md es el estándar vigente. Se autoriza producir tablas de investigación y prototipos como entregables de las decisiones; la fabricación masiva y la implementación completa ocurren cuando su diseño esté listo. No crear fases de pruebas del editor. No repetir preguntas resueltas. Resolver una decisión HITL por sesión (investigaciones pueden agruparse cuando sean independientes).

## Decisions so far
- [Criterios de entrega y registro](tickets/WF-11.md): P103–P110 ratificadas; entrega por alcance, evidencia, publicación validada y revisiones.
- [Contrato visual mínimo](tickets/WF-03.md): investigación suficiente; [referencia técnica](nativo/INVESTIGACION_WF03.md) de mallas, shaders, materiales, bordillos, flags y marcas, con límites de evidencia.
- [Matriz del catálogo y Vanilla Edition](tickets/WF-10.md): P95–P102 ratificadas; matriz de familias, D/E/G/F/V, DLC específicos, donantes y alcance funcional según P101; sin assets finales.
- [Geometría modular](tickets/WF-01.md): Módulos para zonables con excepción gravel, ancho libre no zonables.
- [Estándar y alcance](tickets/WF-13.md): Respuestas 1–80, actualizadas por P1–P12.
- [Geometría y excepciones](tickets/WF-14.md): Arcén, berma, PW, ciclovías, rural y LHT.
- [Capacidad vial](tickets/WF-15.md): 4 habitual, 6 especial, superiores justificados.
- [Ficha manual del editor](tickets/WF-16.md): Incluir economía, ruido y speed nominal.
- [Vanilla Edition y catálogo único](tickets/WF-17.md): Una edición, familias especiales separadas, catálogo maestro.

- [Perfil dimensional US](tickets/WF-21.md): investigación inicial entregada; dimensiones de trabajo por contexto, fuentes y excepciones, sin ratificación de catálogo.

- [Simplificación dimensional y fidelidad vanilla](tickets/WF-23.md): truncamiento universal de anchos nominales, parking C, TWLTL visual, PW autopista fijo y gravel 1 m menor por lado respecto a zoning efectivo; P13/P14 resueltas.

- [Perfil dimensional ES](tickets/WF-24.md): investigación inicial entregada; 3.1-IC, Madrid, accesibilidad, guía ciclista y tranvía de Zaragoza, propuestas no ratificadas.

- [Perfil dimensional DE](tickets/WF-26.md): investigación inicial entregada; RQ31/RQ36/RQ31.5 y RQ15.5, Hamburgo y Berlín, propuestas no ratificadas.

- [Perfil dimensional IT](tickets/WF-28.md): investigación inicial entregada; DM 2001/2006, ciclismo y Milán, propuestas no ratificadas.
- [Síntesis europea preliminar](tickets/WF-30.md): candidatos compartidos ES/DE/IT, sin aprobar catálogo ni deduplicar assets.

- [Perfil dimensional AU](tickets/WF-31.md): investigación inicial entregada; Austroads 2026 ficha, WA/QLD, Sydney, ciclismo y LHT; candidatos sin ratificación.

- [Perfil dimensional JP](tickets/WF-33.md): investigación inicial entregada; MLIT, Tokio, LHT, tranvía y velocidad local 2026, sin ratificación.
- [Perfil dimensional PE](tickets/WF-35.md): investigación inicial entregada; DG-2018, GH.020, manual ciclo 2024, IMP/ATU, sin ratificación.

- [Síntesis regional comparativa final](tickets/WF-37.md): comparación inicial cerrada, candidatos D/E/G/F/V, autopistas distintas aun con W igual, ruta de refinamiento; no ratificación.

- [Refinamiento de evidencia PE](tickets/WF-36.md): BRT genérico COSAC, ciclovías preexistentes documentadas y disposición de brechas; cerrado como investigación focalizada.

- [Refinamiento de evidencia AU](tickets/WF-32.md): Part3/4C/6A/6 cotejados; rampas, transporte, caminos y barreras; P2/X diferidos, sin ratificación.
- [Refinamiento de evidencia DE](tickets/WF-27.md): RAA/RAL/RASt, ERA/W2; Q1 4.5, RQ y refugios; investigación focalizada suficiente, sin ratificación.

- [Refinamiento de evidencia US](tickets/WF-22.md): mediana agregada/neta, rampas, objetivo de arcenes, ciclo bidir y acceso estrecho; cerrado focalizado.

- [Refinamiento de evidencia ES](tickets/WF-25.md): contraste urbano, envolventes ciclo, ramales, medianas y contención; cerrado focalizado sin ratificar.

- [Refinamiento de evidencia JP](tickets/WF-34.md): rampas genéricas admitidas; réplicas exactas NEXCO/Shuto diferidas por usuario.
- [Refinamiento de evidencia IT](tickets/WF-29.md): pistas convencionales admitidas; nuevas corsie diferidas por usuario.
- [Normativa y perfiles regionales](tickets/WF-02.md): siete refinamientos suficientes o con alcance explícito; perfiles de trabajo, sin ratificar N/S/W.

- [Carriles y comportamiento nativo](tickets/WF-05.md): donantes, categorías y parámetros de andén confirmados; cierre focalizado, no validación de juego.

- [Componentes, props y barreras](tickets/WF-08.md): biblioteca conceptual aprobada; auxiliares de un nivel, reutilización de props con distinción nativa/mods, huella y detalle por subtipo.

- [Contrato de datos maestro](tickets/WF-19.md): P21–P26 aprobados; SQLite, JSON y Excel derivado, revisiones, validación y faltantes; sin DDL.

- [Generación de thumbnail y tooltip](tickets/WF-40.md): P27–P38 aprobadas; axonometría vanilla, sección frontal + planta, auxiliares/props/decals y preset externo; microcomposición en WF-20.

- [Prototipo de aplicación visual](tickets/WF-20.md): P39–P60 ratificadas; flujo funcional consolidado, Python/Qt + SQLite/openpyxl, HTML histórico congelado; calibración visual diferida a diseño/implementación.

- [Identidad y nomenclatura](tickets/WF-04.md): P61–P65 ratificadas; AIN única, ID AS permanente, código mutable, regiones explícitas con + y W condicional en título.

- [Calibración económica y ruido](tickets/WF-18.md): valores AI y donantes por nivel trazables, procedencia completada; escala UI provisional y no aplicada.

- [Piers para Elevated y Bridge](tickets/WF-38.md): inventario nativo y límites de soportes; aclaración v1.57: pilar Doubledecker básico opcional, redes superpuestas mediante mods.
- [Entradas y transiciones Slope](tickets/WF-39.md): 65 pares nativos, terreno/flags/mallas/props, candidatos de portal/trinchera y límites de geometría y conexión.

- [Secciones urbanas zonables](tickets/WF-06.md): P66–P71 ratificadas; matriz funcional, W8 excepcional con bici o parking unilateral condicionado, variantes útiles sin producto cartesiano.

- [Secciones no zonables](tickets/WF-07.md): P72–P78 ratificadas; matriz funcional, asimétricas con barreras para entradas de rampa y opción sin barrera integrada para IMT voluntario.

- [Secciones por elevación](tickets/WF-09.md): P79–P86 ratificadas; PW pavement predeterminado E/B/S, trinchera Slope con muros, estructuras de puente según contexto y matriz por nivel.

- [Aplicabilidad N/S/W](tickets/WF-12.md): P87–P94 resueltas, clasificación contextual selectiva, carriles vehiculares uniformes y transporte integrado compatible o configuración excluida.

## Not yet specified
Ninguna decisión abierta del mapa. La selección concreta de assets, microcomposición y ejecución de la aplicación pasan a especificación/implementación conforme al alcance ratificado; no son tickets Wayfinder pendientes.

## Out of scope
Scripts procedurales en juego, optimización de texturas y LOD, producción CRP en esta etapa, fases específicas de pruebas del editor, dependencia obligatoria de mods en el núcleo.

## Índice operativo del tracker local
Los tickets abiertos se consultan en `tickets/`; el siguiente índice sustituye la consulta de un tracker externo.

| Decisión | Tipo | Dependencias abiertas |
|---|---|---|
| Ningún ticket abierto | — | — |

**Próxima acción recomendada:** consolidar especificación implementable y preparar tickets de implementación. Wayfinder concluido.


## Actualización AU — v1.8
Consulta directa de AGRD03-26 ed.4.0 aportado por usuario; perfil AU v0.2, sección 11 prevalece sobre propuestas anteriores. WF-32 refinado parcialmente y permanece abierto para fuentes complementarias y comportamiento nativo. Estándar vinculante intacto. Siguiente JP.


## Actualización JP/PE — v1.9
Investigaciones iniciales JP y PE entregadas; se preservan perfiles anteriores y reglas vinculantes. WF-33/WF-35 cerrados como investigación, WF-34/WF-36/WF-37 y WF-02 abiertos.

## Actualización síntesis — v1.10
WF-37 cerrado como investigación comparativa, siete perfiles intactos, síntesis enlazada. WF-02 permanece abierto y se explicitan sus dependencias de revisión de brechas materiales. Prioridad PE, AU, JP, IT, DE, US, ES propuesta por impacto dimensional. Sin cambio de reglas vinculantes, sin nuevas decisiones HITL ni creación de assets.

## Actualización PE — v1.11
[Refinamiento PE](tickets/WF-36.md) sigue abierto parcial, tabla GH.020 cotejada, candidato R16 reinterpretado, buffer parking CE.030 y texto manual ciclo corroborados, láminas COSAC sin cotas. [Perfil §9](perfiles/PE/INVESTIGACION_PE.md) y [síntesis §10](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md) prevalecen para PE. Adjuntos solicitados §9.6; AU independiente si PE espera. No cerrar WF-02 ni ratificar dimensiones.

## Actualización PE — v1.12
[Refinamiento PE](tickets/WF-36.md) sigue abierto parcial. [PE §10](perfiles/PE/INVESTIGACION_PE.md) y [síntesis §11](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md) actualizan ciclo oficial, muestra IMP y tronco COSAC; preguntas HITL de disposición §10.5, no repetir decisiones. No cierre padre. Guía ATU v02 y cotas de estaciones todavía pendientes; AU independiente.

## Actualización v1.13
[Refinamiento PE](tickets/WF-36.md) cerrado por disposición expresa; [CONTEXTO](CONTEXTO.md) actualizado: PW mínimo solo Ground/Slope, desvío ciclista posterior excluido, BRT genérico y ciclo preexistente documentado admitidos. [Piers para Elevated y Bridge](tickets/WF-38.md) y [Entradas y transiciones Slope](tickets/WF-39.md) abiertos, independientes de WF-02, bloquean decisión de secciones por elevación (no cierre de padre regional). AU siguiente; WF-02 abierto y propuestas N/S/W no ratificadas.

## Actualización v1.14
[Refinamiento AU](tickets/WF-32.md) abierto parcial, evidencia WA/QLD y rampas contrastada, adjuntos nacionales pendientes; ver [AU §12](perfiles/AU/INVESTIGACION_AU.md) y [síntesis §13](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md). [Piers](tickets/WF-38.md) incluye double-decker por petición expresa, sin ratificar geometría ni funcionalidad, mantiene dependencia de WF-09. No cerrar WF-02. JP siguiente si AU espera documentación.

## Actualización AU — v1.15
[Refinamiento AU](tickets/WF-32.md) cerrado como investigación focalizada; cuatro manuales aportados cotejados. [AU §13](perfiles/AU/INVESTIGACION_AU.md) y [síntesis §14](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md) prevalecen. Padre WF-02 abierto, siguiente JP; Doubledecker y PW por nivel intactos.

## Actualización JP — v1.16
[Refinamiento JP](tickets/WF-34.md) abierto parcial; [JP v0.2 §9](perfiles/JP/INVESTIGACION_JP.md) y [síntesis §15](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md) prevalecen. Clases y excepciones corroboradas por texto, ciclo 2024 recuperado sin captura, rampas ETC contextuales; faltan e-Gov íntegro, PDF ciclo para cotejo visual y manuales rampas. IT independiente si se esperan adjuntos. WF-02 abierto, N/S/W no ratificados, PW y Doubledecker intactos.

## Actualización JP — v1.17
[Refinamiento JP](tickets/WF-34.md) abierto avanzado; [JP v0.3 §10](perfiles/JP/INVESTIGACION_JP.md) y [síntesis §16](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md). Original decreto y guía visual resueltos, JP14 evidencia alternativa de enlace regional; manuales operador inaccesibles, pendiente disposición expresa del alcance exacto. No insistir en adjuntos. IT siguiente independiente, WF-02 abierto, no ratificar N/S/W ni cambiar PW/Doubledecker.

## Actualización IT — v1.18
[Refinamiento IT](tickets/WF-29.md) avanzado abierto; [IT v0.2 §11](perfiles/IT/INVESTIGACION_IT.md) y [síntesis §17](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md). Nueva/existente, accesibilidad, F/E y agregado ciclo corroborados; reforma 2024, proyecto 448 no vigente; decreto técnico corsie no localizado/disposición residual. Genova contextual. DE siguiente independiente. WF-02 abierto; JP residual intacto; sin ratificar N/S/W.

## Actualización IT — v1.19
[Refinamiento IT](tickets/WF-29.md) abierto residual: [IT v0.3 §12](perfiles/IT/INVESTIGACION_IT.md) y [síntesis §18](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md). Decreto técnico art.15.2 registrado oficialmente no adoptado; pistas tradicionales no dependen de él. Accesibilidad cotejada con adjunto. No exigir más adjuntos ni ratificar diferimiento de nuevas corsie por silencio; conservar dependencia de WF-02 hasta disposición de alcance. DE siguiente independiente; JP residual intacto.

## Actualización DE — v1.20
[DE §12](perfiles/DE/INVESTIGACION_DE.md), [síntesis §19](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md), [Refinamiento DE](tickets/WF-27.md) cerrado focalizado. US siguiente. Padre abierto, 3 cerrados PE/AU/DE, 2 residuales JP/IT, 2 pendientes US/ES; sin ratificar N/S/W.

## Actualización US — v1.21
[US §8](perfiles/US/INVESTIGACION_US.md), [síntesis §20](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md), [Refinamiento US](tickets/WF-22.md) cerrado focalizado. PE/AU/DE/US cerrados, JP/IT residuales, ES siguiente; WF-02 abierto y N/S/W no ratificados.

## Actualización ES — v1.22
[ES §11](perfiles/ES/INVESTIGACION_ES.md), [síntesis §21](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md), [Refinamiento ES](tickets/WF-25.md) cerrado focalizado. Cinco cerrados, dos residuales JP/IT. Próxima disposición conjunta de alcance; WF-02 abierto hasta decisión explícita; N/S/W no ratificados.

## Actualización v1.23 — cierre regional
Usuario aprueba disposiciones JP e IT; WF-34/29 cerrados, WF-02 cerrado tras evaluación de [síntesis §22](perfiles/COMPARATIVA/SINTESIS_REGIONAL.md). Sin ratificar dimensiones, N/S/W o funcionalidad. Se desbloquean WF-06/07, quedan bloqueos WF-05 en WF-08/19 y WF-06/07 en WF-12. Siguiente recomendado WF-05 (no iniciado).

## Actualización v1.24 — investigación nativa parcial
[Carriles y comportamiento nativo](tickets/WF-05.md) abierto avanzado; [evidencia nativa v0.1](nativo/INVESTIGACION_WF05.md). Próxima acción recomendada: aclarar permisos bus-priority/bus-only y parámetros parada central de donantes (§8), o acordar X residual si no hay datos; sin fases de pruebas. No se añade a decisiones cerradas. WF-08/19 conservan bloqueo, WF-06/07 independientes disponibles. 39 tickets: 24 cerrados, 15 abiertos (8 disponibles, 7 bloqueados), ningún cambio de dependencias. WF-02 cerrado, N/S/W sin ratificar.

## Actualización v1.25 — P15/P16 y DLC
[Carriles y comportamiento nativo](tickets/WF-05.md) sigue abierto avanzado. [Evidencia §10](nativo/INVESTIGACION_WF05.md): P15 resuelta, categoría Taxi visible, DLC por familia confirmado, P16 parcial (lane 10 no es 2/3). Solo falta aclaración específica de Stop Offset/Center Platform en los dos lanes peatonales centrales o diferimiento expreso. 39 tickets: 24 cerrados, 15 abiertos (8 disponibles, 7 bloqueados); dependencias intactas. No ratificación ni fase de pruebas.

## Actualización v1.26 — cierre WF-05
P16 y P15 resueltas, DLC confirmado; [resolución §11](nativo/INVESTIGACION_WF05.md). WF-05 cerrado como investigación focalizada, WF-08 y WF-19 desbloqueados. 39 tickets: 25 cerrados, 14 abiertos (9 disponibles, 5 bloqueados). WF-02 cerrado; N/S/W no ratificados. No fase de pruebas ni aprobación de esquema.

## Actualización v1.27 — biblioteca WF-08 propuesta
[Componentes, props y barreras](tickets/WF-08.md) abierto avanzado; [biblioteca v0.1](componentes/BIBLIOTECA_WF08.md) contraste props y mallas, dimensiones contextuales, P17–P20 pendientes. 39 tickets: 25 cerrados, 14 abiertos (9 sin bloqueos, de los cuales WF-08 en curso; 5 bloqueados). WF-19 disponible, WF-10 sigue bloqueado; sin nuevos tickets, ratificación N/S/W ni cambios a reglas. No cerrar sin HITL.

## Actualización v1.28 — cierre de biblioteca
[WF-08](tickets/WF-08.md) cerrado por decisión HITL P17–P20; [biblioteca v0.2](componentes/BIBLIOTECA_WF08.md). 39 tickets: 26 cerrados, 13 abiertos (8 disponibles, 5 bloqueados). WF-10 conserva WF-04/09/12/19 como bloqueos abiertos; aristas históricas intactas. WF-19 siguiente recomendado, sin aprobación del esquema. Sin ratificar N/S/W ni crear fases de pruebas.

## Actualización v1.29 — WF-19 propuesta
[Contrato de datos maestro](tickets/WF-19.md) abierto en curso; [contrato v0.1](datos/CONTRATO_WF19.md) y P21–P26 pendientes. 39 tickets: 26 cerrados, 13 abiertos (8 sin bloqueos, incluido WF-19 en curso; 5 bloqueados). No cambia aristas ni ratifica esquema/N/S/W. WF-10/20 conservan bloqueo.

## Actualización v1.30 — cierre WF-19 y nuevo requisito visual
WF-19 cerrado P21–P26, contrato conceptual aprobado. Nuevo WF-40 HITL de prototipo, disponible; dependencia histórica WF-19 cerrada. WF-20 pierde bloqueo WF-19 y recibe WF-40 (decisión de orden propuesta por asistente), WF-11 lo recibe transitivamente. WF-10 conserva WF-04/09/12. 40 tickets: 27 cerrados, 13 abiertos (8 disponibles, 5 bloqueados). Sin DDL, N/S/W, nueva fase de pruebas ni implementación. P27–P31 pendientes.

## Actualización v1.31 — alcance visual refinado
WF-40 P27–P31 respondidas, alcance ampliado a props/decals, thumbnail vanilla y tooltip esquemático, equivalencia informativa, sin velocidad ni elevaciones, escalabilidad a muchos carriles. P32–P35 pendientes; no se ratifica diseño ni se cierra el ticket. WF-20 mantiene bloqueo. 40 tickets: 27 cerrados, 13 abiertos (8 disponibles, 5 bloqueados; WF-40 en curso conversacional). Ningún nuevo ticket.

## Actualización v1.32 — referencias y precisiones visuales
WF-40 abierto: P32–P34 aceptadas con matices; referencias inspeccionadas, tooltip perspectiva pendiente, P35 aclarada pero no aprobada, P36 delimita estandarización. WF-20 sigue bloqueado. 40 tickets, 27 cerrados, 13 abiertos (8 disponibles, 5 bloqueados). Ningún ticket nuevo ni ratificación N/S/W.

## Actualización v1.33 — Streetmix y preset prop
P35/P36 aprobadas; WF-40 sigue abierto: evaluar tooltip frontal ilustrado estilo Streetmix con franja de sentido y códigos, frente a planta, y preset externo Blender para props; P37/P38 pendientes de decisión HITL, comparación nativa/gramática aún pendientes. 40 tickets, 27 cerrados, 13 abiertos (8 disponibles, 5 bloqueados). WF-20 mantiene arista WF-40. Sin tickets nuevos ni cambios de N/S/W.

## Actualización v1.34 — separación lineal y encuadre independiente
P38 aprobada (preset externo Blender), aclaración de origen de apoyo y encuadre por extensión proyectada. P37 pendiente; [Generación de thumbnail y tooltip](tickets/WF-40.md) quinta ronda propone sección frontal + franja en planta y plantilla longitudinal de auxiliares. 40 tickets, 27 cerrados, 13 abiertos (8 disponibles, 5 bloqueados); WF-20 conserva bloqueo WF-40. Sin nuevos tickets ni ratificación N/S/W.

## Actualización v1.35 — cierre conceptual WF-40
P37 aprobada; P27–P38 resueltas. Nueve pares rasterizados a tamaños nativos en lámina separada, revisión nueva por usuario y refinamiento fino en WF-20, no ratificación de geometrías. WF-40 cerrado HITL por acuerdo de alcance y lenguaje visual, WF-20 disponible (aristas históricas intactas). 40 tickets: 28 cerrados, 12 abiertos (8 disponibles, 4 bloqueados). WF-11 sigue bloqueado por WF-10/20. No nueva fase de pruebas, implementación o N/S/W. Siguiente WF-20.


## Actualización v1.36 — WF-20 propuesta
[Prototipo de aplicación visual](tickets/WF-20.md) en curso; [flujo y preguntas P39–P43](prototipo/FLUJO_WF20.md), artefacto HTML separado. 40 tickets: 28 cerrados, 12 abiertos (8 sin bloqueos, incluido WF-20 en curso, 4 bloqueados). WF-11 conserva dependencias. Sin ratificación de tecnología/N/S/W ni nuevos tickets.


## Actualización v1.37 — observaciones del editor
[Prototipo de aplicación visual](tickets/WF-20.md) permanece abierto: P39–P43 aprobadas, ocho observaciones y propuestas P44–P47 en [flujo §7](prototipo/FLUJO_WF20.md). 40 tickets, 28 cerrados, 12 abiertos (8 sin bloqueos incluido WF-20, 4 bloqueados). Aristas intactas; sin nueva fase de pruebas.

## Actualización v1.38 — decisiones del editor pendientes
[Prototipo de aplicación visual](tickets/WF-20.md) sigue abierto: [flujo §8](prototipo/FLUJO_WF20.md) concreta P44–P47 y cambios de maqueta; HTML v0.1 separado no accesible, sin modificación. 40 tickets: 28 cerrados, 12 abiertos (8 sin bloqueos incluido WF-20, 4 bloqueados). No nueva arista, ticket ni decisión cerrada; WF-11 sigue bloqueado. Próxima acción: recibir decisiones HITL y retomar maqueta existente.

## Actualización v1.39 — respuestas del editor
[Prototipo de aplicación visual](tickets/WF-20.md) permanece abierto; P44/P46/P47 ratificadas, P45 referencia vertical ratificada y altura fija pendiente, [flujo §9](prototipo/FLUJO_WF20.md). 40 tickets, 28 cerrados, 8 abiertos sin bloqueos, 4 bloqueados. Sin cambio de aristas ni alcance; WF-11 bloqueado. Siguiente: altura fija y recuperar HTML v0.1 separado.

## Actualización v1.40 — ratificación de cotas ordinarias
[Prototipo de aplicación visual](tickets/WF-20.md): P39–P47 ratificadas, incluida altura fija ordinaria ARN 0.15 m, acera Y=0, calzada urbana Y=−0.15 m, autopista sin bordillo Y=0 ([flujo §10](prototipo/FLUJO_WF20.md)). Sigue abierto: recuperar HTML v0.1 separado, refinar ocho observaciones, evaluación HITL y decisión tecnológica. 40 tickets, 28 cerrados, 8 abiertos sin bloqueos, 4 bloqueados; WF-11 bloqueado. No cambio de aristas ni nuevos tickets.

## Actualización v1.41 — prototipo refinado
[Prototipo de aplicación visual](tickets/WF-20.md): HTML v0.2 separado, [flujo §11](prototipo/FLUJO_WF20.md), P39–P47 vigentes. 40 tickets: 28 cerrados, 8 abiertos sin bloqueos, 4 bloqueados; WF-11 bloqueado. Próximo: evaluación HITL y tecnología. Sin nuevo ticket ni arista.

## Actualización v1.42 — revisión HITL del prototipo
[Prototipo de aplicación visual](tickets/WF-20.md): siete hallazgos y correcciones en [flujo §12](prototipo/FLUJO_WF20.md); HTML v0.3 separado, SVG definitivos diferidos. 40 tickets: 28 cerrados, 8 disponibles, 4 bloqueados. WF-20 abierto y WF-11 bloqueado. Próximo: revisar v0.3 y tecnología; sin nuevo ticket ni arista.

## Actualización v1.43 — tercera revisión HITL del prototipo
[Prototipo de aplicación visual](tickets/WF-20.md): [flujo §13](prototipo/FLUJO_WF20.md) diez observaciones, HTML v0.4 separado, autoridad Ground de C automática, PW local con preview, superficies y representación corregidas. WF-20 abierto, WF-11 bloqueado; 40 tickets: 28 cerrados, 8 disponibles y 4 bloqueados. Sin nuevo ticket ni arista. Próximo: revisión HITL y tecnología.

## Actualización v1.44 — consolidación del modelo antes de otro HTML
[Prototipo de aplicación visual](tickets/WF-20.md): P48–P53 ratificadas; [flujo §§14–15](prototipo/FLUJO_WF20.md) integra reglas y propuestas P54–P57 pendientes. HTML v0.4 congelado hasta entendimiento mutuo; Road Builder y gravel vanilla contrastados. 40 tickets: 28 cerrados, 8 disponibles y 4 bloqueados. WF-20 abierto y WF-11 bloqueado. No nuevo ticket, arista ni tecnología. Siguiente: resolver frontier HITL, consolidar matriz y decidir si refinar prototipo antes de selección tecnológica.

## Actualización v1.45 — reglas gravel, monorail y paradas
[Prototipo de aplicación visual](tickets/WF-20.md): P54–P57 ratificadas, P57 precisa paradas solo Ground. [Flujo §16](prototipo/FLUJO_WF20.md) integra las reglas y evidencia de superficies alternativas; P58 pendiente de confirmar tratamiento físico de infraestructura de parada. HTML v0.4 congelado. 40 tickets: 28 cerrados, 8 disponibles, 4 bloqueados; WF-20 abierto, WF-11 bloqueado. Sin nueva arista, ticket, tecnología ni fase de pruebas.

## Actualización v1.46 — infraestructura de parada y referencia visual
[Prototipo de aplicación visual](tickets/WF-20.md): P58 ratificada, [flujo §17](prototipo/FLUJO_WF20.md). P39–P58 aprobadas con precisiones; wiki Roads aportado como referencia gráfica pendiente de inspección directa. HTML v0.4 congelado. WF-20 abierto por evaluación HITL y selección tecnológica; 28 cerrados, 8 disponibles, 4 bloqueados, WF-11 bloqueado. No nueva arista/ticket ni reapertura WF-40.

## Actualización v1.47 — evaluación funcional y tecnología
[Prototipo de aplicación visual](tickets/WF-20.md): [flujo §18](prototipo/FLUJO_WF20.md) índice funcional vigente y comparación de stacks; P59/P60 pendientes. Solicitar PNG representativos y tooltips asociados para calibración visual; wiki inaccesible. HTML congelado. 28 cerrados, 8 disponibles, 4 bloqueados; WF-20 abierto y WF-11 bloqueado. No nueva arista/ticket.

## Actualización v1.48 — cierre de Prototipo de aplicación visual
WF-20 cerrado HITL: P59/P60 ratificadas, P39–P60 vigentes; [flujo §19](prototipo/FLUJO_WF20.md) registra stack, cierre sin v0.5 y análisis de los 109 PNG aportados. WF-11 mantiene ambas aristas históricas; WF-20 satisfecha, WF-10 abierta, por tanto continúa bloqueado. 40 tickets, 29 cerrados, 11 abiertos (7 disponibles, 4 bloqueados). Sin nuevos tickets, cambios de aristas ni ratificación N/S/W. Siguiente recomendado WF-04, no tratado.


## Actualización v1.49 — Identidad y nomenclatura
[Identidad y nomenclatura](tickets/WF-04.md) en ronda HITL P61–P65; no se cierra ni cambia ninguna arista. 29/40 cerrados, 7 disponibles (incluye WF-04), 4 bloqueados. Siguiente: ratificar/ajustar propuestas de identidad y nomenclatura.

## Actualización v1.50 — Identidad y nomenclatura, ronda 2
[Identidad y nomenclatura](tickets/WF-04.md): P61–P63 ratificadas; P64/P65 refinadas pendientes. AIN marca única, ARN histórico. 29/40 cerrados, 7 disponibles, 4 bloqueados. Sin cambios de aristas; WF-10/11 siguen bloqueados. Próximo: resolver únicamente P64/P65.

## Actualización v1.51 — Identidad y nomenclatura cerrada
[Identidad y nomenclatura](tickets/WF-04.md) cerrado por confirmación HITL P64/P65; P61–P65 vigentes. 30/40 cerrados, 6 disponibles, 4 bloqueados. Aristas históricas intactas, WF-04 satisfecha para WF-10; permanecen WF-09/12 abiertas y WF-11 bloqueado. Próximo recomendado WF-18, no iniciado.


## Actualización v1.52 — Calibración económica y ruido
[Calibración económica y ruido](tickets/WF-18.md) abierta tras auditoría y contraste documental; [informe](nativo/INVESTIGACION_WF18.md) registra donantes, unidades y extracción imprescindible. Sin valores AI ni conversiones inventadas, sin nuevo ticket/arista. 30/40 cerrados, 6 disponibles (incluido WF-18, a la espera de evidencia), 4 bloqueados. Próximo recomendado: recibir evidencia de WF-18 o diferir explícitamente el cálculo; no se modifica WF-10/11.

## Actualización v1.53 — volcado AI recibido
[Calibración económica y ruido](tickets/WF-18.md) permanece abierta con [cotejo AI](nativo/COTEJO_AI_WF18.md) concluido; 761/761, campos brutos disponibles, procedencia y escala UI pendientes. No repetir extracción; 30/40 cerrados, 6 disponibles, 4 bloqueados. Aristas intactas.

## Actualización v1.54 — cierre WF-18
[Calibración económica y ruido](tickets/WF-18.md) cerrada por suficiencia de datos AI y procedencia completada, con [limitación UI explícita](nativo/COTEJO_AI_WF18.md#7-resolución-y-procedencia-v154-prevalece-sobre-pendientes-de-1-5-y-6). 31/40 cerrados, 5 disponibles, 4 bloqueados. Aristas intactas, WF-10 bloqueado por WF-09/12 y WF-11 por WF-10. Siguiente recomendado WF-38, no iniciado.

## Actualización v1.55 — investigación WF-38 parcial
[Piers para Elevated y Bridge](tickets/WF-38.md) permanece abierto, [informe](nativo/INVESTIGACION_WF38.md) y solicitud de extracción de soportes. 31/40 cerrados, 5 disponibles (WF-38 espera evidencia), 4 bloqueados. Sin cambio de aristas ni nuevas decisiones HITL.

## Actualización v1.56 — cierre de investigación WF-38
[Piers para Elevated y Bridge](tickets/WF-38.md) cerrado por suficiencia de [cotejo](nativo/COTEJO_PIERS_WF38.md), no ratificación de variantes ni dimensiones. 32/40 cerrados, 4 disponibles, 4 bloqueados. Aristas históricas intactas; WF-09 conserva WF-06/07/39 abiertas. Próximo recomendado WF-39, no iniciado.

## Actualización v1.57 — cierre de investigación Slope
[WF-39](tickets/WF-39.md) cerrado como investigación suficiente; [informe](nativo/INVESTIGACION_WF39.md), 65 pares. WF-38 aclarado por usuario: soporte básico Doubledecker opcional, superposición funcional mediante mods. 33/40 cerrados, 3 disponibles, 4 bloqueados; aristas históricas intactas. WF-09 y WF-12 esperan WF-06/07. Próximo WF-06, no iniciado.

## Actualización v1.58 — WF-06 en curso
[Secciones urbanas zonables](tickets/WF-06.md) en curso HITL, P66–P71 pendientes. 33 cerrados, 1 en curso, 2 otros disponibles, 4 bloqueados; dependencias intactas. Continuar WF-06 antes de seleccionar otro ticket.

## Actualización v1.59 — WF-06 cerrado
P66–P71 ratificadas, ampliación W8 con ciclovía o estacionamiento unilateral. 34/40 cerrados, 2 disponibles (WF-03/07), 4 bloqueados. WF-09/12 esperan únicamente WF-07; WF-10 y WF-11 mantienen dependencias. Próximo recomendado WF-07, no iniciado.

## Actualización v1.60 — WF-07 en curso
[Secciones no zonables](tickets/WF-07.md) en curso HITL. [Propuesta](secciones/PROPUESTA_WF07.md) P72–P78 pendientes, no ratificadas. 34 cerrados, 1 en curso, 1 otro disponible (WF-03), 4 bloqueados. WF-09/12 esperan WF-07; no cambiar aristas. No iniciar otro ticket hasta resolver esta ronda.

## Actualización v1.61 — WF-07 cerrado
[Secciones no zonables](tickets/WF-07.md) cerrado HITL, P72–P78 ratificadas con asimétricas con barreras para entradas de rampa y opción sin barrera integrada para IMT voluntario. 35/40 cerrados, 3 disponibles (WF-03/09/12), 2 bloqueados (WF-10/11); aristas históricas intactas. Próximo recomendado WF-09, no iniciado. Sin nuevos tickets, N/S/W, catálogo, fuentes originales ni implementación.

## Actualización v1.62 — WF-09 en curso
[Secciones por elevación](tickets/WF-09.md) reclamado en tracker local; [ronda P79–P86](secciones/PROPUESTA_WF09.md) pendiente. 35/40 cerrados, 1 en curso, 2 disponibles (WF-03/12), 2 bloqueados. No cambios de aristas; WF-10 espera WF-09/12, WF-11 espera WF-10.

## Actualización v1.63 — WF-09 cerrado
[Secciones por elevación](tickets/WF-09.md) cerrado HITL, P79–P86 ratificadas con correcciones P80/P82/P84. 36/40 cerrados, 2 disponibles (WF-03/12), 2 bloqueados (WF-10/11). WF-10 solo espera WF-12; aristas históricas intactas. Próximo WF-12, no iniciado.

## Actualización v1.64 — WF-12 en curso
[Aplicabilidad N/S/W](tickets/WF-12.md) reclamada, [ronda P87–P94](secciones/PROPUESTA_WF12.md) pendiente. 36/40 cerrados, 1 en curso, 1 disponible (WF-03), 2 bloqueados (WF-10/11). No cambios de aristas ni decisiones cerradas.

## Actualización v1.65 — WF-12 cerrado
[Aplicabilidad N/S/W](tickets/WF-12.md) cerrada HITL, P87–P94 ratificadas con correcciones P90/P92. 37/40 cerrados, 2 disponibles (WF-03/10), 1 bloqueado (WF-11). Aristas históricas conservadas; siguiente recomendado WF-10, no iniciado.

## Actualización v1.66 — WF-10 en curso
[WF-10](tickets/WF-10.md) reclamado; [matriz candidata](catalogo/PROPUESTA_WF10.md) P95–P102 pendiente. 37 cerrados, 1 en curso, 1 disponible WF-03, 1 bloqueado WF-11. Sin cambio de aristas ni nueva decisión ratificada.

## Actualización v1.67 — WF-10 ratificación parcial
[WF-10](tickets/WF-10.md): P95–P100 y P102 ratificadas, P100 DLC específicos por asset; [P101](catalogo/PENDIENTES_P101.md) pendiente. 37 cerrados, 1 en curso, 1 disponible WF-03, 1 bloqueado WF-11. Aristas intactas.

## Actualización v1.68 — WF-10 cerrado
[Matriz del catálogo y Vanilla Edition](tickets/WF-10.md) cerrada; [P101](catalogo/RESOLUCION_P101.md) resuelta. 38/40 cerrados, 2 disponibles (WF-03 y WF-11), 0 bloqueados. Aristas históricas intactas. Siguiente recomendado WF-03, no iniciado; WF-11 también disponible.


## Actualización v1.69
[Contrato visual mínimo](tickets/WF-03.md) cerrado AFK, 39/40 cerrados, 1 disponible WF-11, ninguno bloqueado. No nuevas aristas ni tickets. WF-11 no iniciado.

### Evidencia complementaria v1.70
[Modelo Slope](nativo/ANEXO_SLOPE_MODELO.md), anexo de WF-03/09/39 sin reapertura. Estado 39/40; WF-11 disponible.

## Aclaración v1.71 — Slope AAH
Modelo personalizado AAH (W8/HW4), Bézier de referencia 64 m × 12 m, transición Slope automática de un único segmento sin nodos intermedios según el autor; conservar registros de nodo de donantes y distinguirlos de nodos físicos internos. No universalizar cotas ni inferir PW/C de la malla. Ver anexo v1.71.
Sin reapertura de tickets ni modificación del contrato conceptual WF-19; 39/40 cerrados, WF-11 disponible.

## Actualización v1.72 — WF-11 en curso
[Criterios de entrega y registro](tickets/WF-11.md) reclamado, [P103–P110](entrega/PROPUESTA_WF11.md) pendientes. 39 cerrados, 1 en curso, 0 disponibles sin asignar, 0 bloqueados. Aristas intactas, sin nuevas decisiones ni tickets.

## Actualización v1.73 — cierre del mapa
[Criterios de entrega y registro](tickets/WF-11.md) cerrado por ratificación íntegra P103–P110. 40/40 cerrados, 0 abiertos, 0 bloqueados. Aristas históricas intactas. Sin nueva fase de pruebas del editor ni ejecución de la aplicación. Destino alcanzado como planificación, no como producto implementado.

## Continuidad posterior al cierre — v1.74
Wayfinder permanece cerrado (40/40). [SPEC-001](tickets/SPEC-001.md) registra /to-spec consolidado. No es un ticket WF ni modifica el índice histórico. Próximo /to-tickets; no iniciar implementación sin autorización expresa.

## Continuidad posterior al cierre — v1.75
Wayfinder permanece 40/40 cerrado. [Propuesta de 32 tickets AIN](.scratch/ain-vanilla-edition/INDICE.md), independiente del mapa histórico. AIN-01 única raíz técnica, ejecución no autorizada; revisión/aprobación del desglose antes de publicar en tracker local. SPEC-001 y aristas WF intactos.

## Continuidad posterior al cierre — v1.76 — publicación aprobada /to-tickets
El usuario aprobó expresamente los 32 tickets AIN-01–32 y sus dependencias el 2026-12-05, sin cambios. [Tracker activo](.scratch/ain-vanilla-edition/INDICE.md), [trazabilidad](.scratch/ain-vanilla-edition/TRAZABILIDAD_TICKETS.md), [grafo](.scratch/ain-vanilla-edition/DEPENDENCIAS.json), [gates](.scratch/ain-vanilla-edition/FUENTES_Y_GATES.md) y [auditoría](.scratch/ain-vanilla-edition/AUDITORIA.md). Las entradas anteriores de v1.75 describen el estado histórico; sus enlaces apuntan ahora al tracker activo. 32 `ready-for-agent` documentales; 0 iniciados, 0 implementados, 0 CA/AT ejecutados. 49 aristas, 97 US, 24 AT, 36 P101 sin cambios. AIN-01 única raíz técnica; ejecución retenida para todos hasta autorización expresa independiente. /to-tickets concluido; próximo /implement-spec únicamente cuando el usuario lo autorice, empezando por AIN-01. No reabrir Wayfinder (40/40), no repetir /to-spec. SPEC-001 padre intacto por contrato del skill; su indicación histórica de /to-tickets pendiente queda superada. No se añade código, fuentes originales, CRP ni pruebas CS1.

## Adenda v1.77 — implementación exclusivamente AIN-01
El 2026-12-05 el usuario autorizó únicamente AIN-01. Código en `codigo/`, rama local `integration/ain-01`; 1 iniciado, 0 cerrados, 31 sin iniciar y sin autorización. AIN-01: cuatro CA primarios verificados en núcleo sintético, 5 tests aprobados, 1 omitido (Qt ausente), 0 fallos finales; GUI PySide6 escrita, no ejecutada; cierre pendiente de demo Windows. AT-14 contribución local comprobada, integrada pendiente de AIN-27/29/32; ningún AT integral cerrado. DDL mínimo v2, migración v1 sintética con copia previa, payload interno JSON y decimales como texto, arranque Python local sin instalador EXE; detalles en `codigo/README.md` y `codigo/evidencia/REVISION.md`. Sin subagentes disponibles, revisión propia; no certificar GUI ni CS1. SPEC-001, 32 tickets (solo estado/evidencia de AIN-01 cambiado), 49 aristas, 40/40 WF cerrados y fuentes intactos. No avanzar AIN-02 ni otro ticket hasta autorización explícita y cierre de AIN-01.

## Adenda v1.78 — corrección de pruebas AIN-01 (2026-12-09)
Evidencia Windows v1.77 aportada por el usuario: 5/6 ok, incluida GUI Qt offscreen; migración ERROR en limpieza temporal WinError 32, dos conexiones abiertas. Python315 en traceback (versión exacta no confirmada). Se corrigen ambas fixtures SQLite de `codigo/tests/test_catalog.py` con cierre explícito conservando transacciones. Reproducción Linux de dos ResourceWarning antes; después 5 ok, 1 omitido (sin Qt), sin ResourceWarning. Código productivo, DDL y SPEC-001 intactos. Ver `codigo/evidencia/v1.78-windows.md` y logs antes/después. AIN-01 sigue en curso hasta suite 6/6 Windows y demo manual nativa; versiones Python/PySide6/Qt/SQLite/Windows pendientes de registrar. No avanzar AIN-02 ni otros tickets; 1 iniciado, 0 cerrados, 31 sin iniciar; 49 aristas y 40/40 WF cerrados intactos. AT-14 integrado pendiente AIN-27/29/32.

## Adenda v1.79 — cierre AIN-01 (2026-12-09)
El usuario aportó suite corregida Windows 6/6 OK (0.182 s, sin ResourceWarning), arranque gráfico nativo y confirmación explícita de las ocho comprobaciones manuales de creación, edición y reapertura. Entorno reportado: Windows 10 build 19045 AMD64, Python 3.15.3, SQLite 3.53.4, PySide6 6.12.1, Qt 6.12.1. Los avisos Qt de fuentes y propagateSizeHints permanecen, sin fallo observado. Evidencia y alcance en `codigo/evidencia/v1.79-aceptacion.md`. AIN-01 cerrado; 1 iniciado acumulado, 1 cerrado, 0 en curso, 31 sin iniciar. AIN-02 es la única frontera técnicamente disponible, pero no está autorizado ni iniciado; no ejecutar hasta nueva orden expresa. Los 32 tickets, 49 aristas, 97 US, 24 AT, 36 P101 y 40/40 WF cerrados permanecen intactos. AT-14 local satisfecho; AT-14 integrado pendiente AIN-27/29/32; AT-12 y AT-24 no completos. No se modifica código, pruebas, esquema, dependencias instalables ni SPEC-001; no certificación CS1. Esta adenda prevalece sobre estados históricos anteriores.

## Adenda v1.80 — implementación exclusivamente AIN-02 (2026-12-09)
Autorización expresa del usuario recibida para AIN-02. AIN-01 cerrado; AIN-02 en curso; 2 iniciados acumulados, 1 cerrado, 1 en curso, 30 sin iniciar. Rama local `integration/ain-02` desde v1.79. Evidencia por revisión, conversión exacta y adaptación nominal, diagnóstico de submínimo/no conformidad exacta; GUI de medidas escrita. Núcleo y casos de uso: 8 pruebas aprobadas (5 regresión AIN-01 + 3 AIN-02), 2 omitidas por falta de Qt (regresión AIN-01 y AIN-02), 0 fallos. Ver `codigo/evidencia/v1.80-revision.md` y demo en `codigo/README.md`. DDL v2 intacto, extensión opcional de payload interno; no downgrade a v1.79 tras registrar evidencia. No datos regionales reales aprobados ni CS1 certificado. AT-01 local de dominio satisfecho, integrado pendiente AIN-03/32; AT-14 integrado pendiente AIN-27/29/32. No declarar AT-13/24 completos. SPEC-001, otros 31 tickets, 49 aristas y 40/40 WF cerrados intactos. No iniciar AIN-03 ni ningún otro ticket sin autorización expresa independiente; primero revalidar GUI Windows y aceptar AIN-02. Esta adenda prevalece sobre estados históricos.

## Adenda v1.81 — aceptación manual de AIN-02 (2026-12-14)
El usuario confirma expresamente que las seis comprobaciones manuales de AIN-02 son satisfactorias (6/6). Aceptación manual registrada, sin repetición independiente ni capturas adicionales. Revisados el paquete v1.80 y los registros disponibles: no se ha localizado la salida de la suite acumulada Windows de esta versión; el resultado 6/6 Windows v1.79 corresponde a AIN-01 y no sustituye la regresión v1.80. Reejecución Linux v1.81, sin cambios de código: 8 aprobadas, 2 omitidas por PySide6 ausente, 0 fallos/errores. Ver `codigo/evidencia/v1.81-aceptacion-manual.md` y `codigo/evidencia/v1.81-linux.txt`. Gate pendiente: recibir y verificar suite Windows 10/10 sin omisiones ni errores y sin ResourceWarning de SQLite; corregir cualquier defecto exclusivamente AIN-02 antes del cierre. AIN-01 cerrado; AIN-02 en curso (aceptación manual satisfecha, automatizada Windows pendiente); 1 cerrado, 1 en curso, 30 sin iniciar. AT-01 local de dominio satisfecho; integrado pendiente AIN-03/32. AT-14 integrado pendiente AIN-27/29/32; AT-13/24 no completos. No se modifican código, pruebas, DDL, SPEC-001, los otros 31 tickets ni 49 aristas. AIN-03 y demás no autorizados ni iniciados. No certificación CS1 ni conformidad normativa real. Esta adenda prevalece sobre estados históricos.

## Adenda v1.82 — cierre AIN-02
AIN-02 cerrado el 2026-12-15 por aceptación expresa: demo 6/6 y suite Windows 10/10 en 0.321 s, sin skips, fallos ni ResourceWarning. AT-01 local satisfecho; integrado pendiente AIN-03/32. AT-14 integrado pendiente AIN-27/29/32; AT-13/24 no completos. AIN-01 y AIN-02 cerrados; 30 sin iniciar. AIN-03 es la frontera siguiente; el usuario ha pedido continuar tras el cierre, pero todavía no se ha iniciado su implementación. No iniciar AIN-04 ni posteriores. Código y pruebas intactos. Evidencia Windows aportada por el usuario, no ejecución independiente.


## Adenda v1.83 — checkpoint TDD parcial
AIN-03 autorizado exclusivamente; cuatro fronteras TDD aprobadas. Primer ciclo de dominio geométrico RED/GREEN completado (test_exact_asymmetric_section). Regresión Linux: 9 aprobadas, 2 omitidas por ausencia de PySide6, 0 fallos. AIN-01/02 cerrados; AIN-03 en curso; 29 sin iniciar. Pendientes restantes ciclos de dominio, edición, catálogo SQLite, Qt, revisión y aceptación Windows. No iniciar AIN-04 ni posteriores. AT integrados pendientes. Este estado prevalece sobre notas históricas.


## Actualización v1.84 (prevalece sobre notas anteriores)
v1.84 parcial — AIN-03 en curso exclusivamente. Ciclos RED/GREEN 02 (partición y diagnósticos), 03 (edición por índice y serialización), 04 (revisión SQLite y evidencia) aprobados. Linux: 12 aprobadas, 2 omitidas Qt, 0 fallos. Pendientes inserción explícita por zona, diagnósticos completos, Qt, revisión y aceptación Windows. AT integrados pendientes. AIN-01/02 cerrados; 29 sin iniciar. No iniciar AIN-04 ni posteriores.


## Adenda documental WF-UX-08
El mapa histórico anterior permanece cerrado y distinto del [mapa de revisión UX](MAP_UX.md), abierto por fuentes pendientes. Consultar ese mapa para continuar UX, sin iniciar implementación.
