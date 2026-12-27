# Paquete de continuidad AIN v1.83 (ARN histórico)

> **Estado vigente:** WF-UX-08 cerrado exclusivamente en planificación por WF-UX-08-CIERRE. RI-14 y RI-11/13 cerrados documentalmente; RI-06/07 con reservas históricas ratificadas; M04 preservada. SPEC-001 v1.1 definitiva para planificación. 129 obligaciones funcionales vigentes, 0 aceptaciones funcionales de esas obligaciones. 73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos y 5 integraciones intactos. AIN-01/02 cerrados, AIN-03 protegido; ninguna nueva ejecución autorizada. Consultar `INICIO_SIGUIENTE_CHAT.md` (desde raíz). Los estados de fase anteriores son históricos; las obligaciones no sustituidas permanecen vigentes.

> RI-14: cerrado documentalmente por RI14-CIERRE; estado operativo exclusivamente en `INICIO_SIGUIENTE_CHAT.md` (ruta desde raíz). RI-11 y RI-13 cerrados documentalmente; WF-UX-08 abierto. Los estados de fase, próximos pasos y apuntadores anteriores que siguen son históricos; no reabren decisiones ni habilitan ejecución. Conservar los requisitos normativos no sustituidos.
> Para reanudar, validar hash y PQA-01; leer el apuntador antes de cualquier instrucción histórica. Las seis fuentes recuperadas están en `fuentes_ux/`, incluido addons.zip; no afirmar que faltan ni solicitar de nuevo.

1. Lee `CONTEXTO.md` primero: fuente de autoridad de las decisiones acordadas.
2. Lee `MAP.md` y el ticket que se vaya a tratar. `tickets/` es el tracker Markdown local, sin repositorio GitHub configurado.
3. `FUENTES.md` especifica cómo utilizar la fuente existente, sin incluirla.
4. `MODELO_DATOS.md` conserva propuestas históricas; contrato conceptual aprobado en `datos/CONTRATO_WF19.md` §9, no esquema físico ni implementación.
5. `INICIO_SIGUIENTE_CHAT.md` contiene el mensaje listo para copiar en una nueva conversación del mismo proyecto.

No contiene addons.zip, TSV originales, exportaciones derivadas de los prefabs ni Excel históricos (desactualizados). Incluye el primer incremento de la app y sus evidencias de pruebas en `codigo/`; no contiene archivos CRP ni catálogo definitivo. Si solo puedes adjuntar un archivo de texto, usa CONTEXTO.md; para conservar tickets y dependencias, adjunta además este ZIP. Si la nueva conversación no ve el ZIP original del proyecto, vuelve a adjuntar la fuente original separadamente; no reconstruirla ni inventar datos.

Procedimiento histórico (Wayfinder ya cerrado): usa /wayfinder con el mapa existente, no con una idea nueva. Elige un ticket abierto sin bloqueos, registra responsable y resolución, actualiza mapa/contexto y versiona los archivos. En investigación usa /research o consulta directa de fuentes dentro de la sesión, sin simular subagentes ni trabajo en segundo plano. No cerrar decisiones HITL sin confirmación. Cuando el diseño de una parte esté claro, realiza el trabajo con la herramienta adecuada en lugar de prolongar Wayfinder artificialmente. No se necesita /setup-matt-pocock-skills salvo que se quiera migrar del tracker local a un repositorio.

## Novedades v1.1
Investigación US y contraste vanilla en `perfiles/US/`; WF-21 resuelto como investigación inicial, WF-22 abierto para refinamientos. El mapa padre y decisiones HITL permanecen abiertos. CONTEXTO conserva texto original y adenda.

## Novedades v1.2
Correcciones vinculantes del usuario; perfil US v0.2, ejemplos, modelo y mapa sincronizados. P13/P14 aclaradas posteriormente en v1.3.

## Novedades v1.3
P13/P14 incorporadas al contexto, perfil US v0.3, contraste vanilla, modelo y tickets. Siguiente: España.


## Novedades v1.4
Investigación ES inicial en `perfiles/ES/`, WF-24 resuelto como investigación, WF-25 abierto. Próximo DE. Reglas vinculantes v1.3 sin cambios.


## Novedades v1.5
Investigación DE inicial en `perfiles/DE/`, WF-26 resuelto como investigación, WF-27 abierto. Próximo IT y después síntesis europea preliminar. Estándar vinculante sin cambios.


## Novedades v1.6
Investigación IT inicial WF-28, refinamiento WF-29 abierto; matriz europea preliminar WF-30. Próximo AU. Las reglas vinculantes se mantienen.


## Novedades v1.8
Investigación AU inicial WF-31 en `perfiles/AU/`, refinamiento WF-32 abierto. Siguiente JP. Se mantienen perfiles anteriores y matriz EU, sin cambios en reglas vinculantes.


## Actualización AU — v1.8
Consulta directa de AGRD03-26 ed.4.0 aportado por usuario; perfil AU v0.2, sección 11 prevalece sobre propuestas anteriores. WF-32 refinado parcialmente y permanece abierto para fuentes complementarias y comportamiento nativo. Estándar vinculante intacto. Siguiente JP.


## Novedades v1.9
JP y PE iniciales en `perfiles/JP/` y `perfiles/PE/`. WF-33 y WF-35 cerrados como investigaciones; WF-34/36 refinamientos y WF-37 síntesis comparativa abiertos. WF-02 abierto. Estándar v1.3 sin cambios. No se incluyen fuentes originales ni software.

## Novedades v1.10
`perfiles/COMPARATIVA/SINTESIS_REGIONAL.md` consolida comparación de siete perfiles y EU, 12 autopistas y 7 secciones residenciales, candidatos y brechas. WF-37 cerrado como investigación; padre WF-02 abierto con refinamientos focalizados; siguiente PE. No cambios vinculantes, no nuevas fuentes originales ni software. Consultar sección 8 para ruta y límites de evidencia.

## Novedades v1.11
PE v0.2 §9, síntesis §10, fuentes PE07–PE12; WF-36 parcial abierto, WF-02 abierto. GH.020 visual resuelto, ciclo textual y CE.030, COSAC sin cotas. Solicitud de adjuntos priorizada §9.6; avanzar AU si faltan. Reglas v1.3 intactas, sin CRP/app/Excel.

## Novedades v1.12
PE v0.3 §10 y síntesis §11, inventario IMP y muestra de 16 planos; manual 2024 original verificado, nuevo dato COSAC de proyecto, ATU caso turístico. WF-36 parcial, disposición HITL de estación exacta; padre abierto. Mantener fuentes y addons.zip separados. Sin implementación.

## Novedades v1.13
Decisiones expresas del usuario: PE cerrado focalizadamente, BRT genérico, ciclo preexistente documentado, exclusión de isla con desvío posterior; PW mínimo solo Ground/Slope. CONTEXTO prevalece, PE §11 y síntesis §12. WF-38 Piers Elevated/Bridge y WF-39 entradas/transiciones Slope abiertos, alimentan WF-09. Próximo AU; padre regional abierto, sin ratificación N/S/W. No fuentes, CRP, app ni Excel incluidos.

## Novedades v1.14
AU v0.3, §12: refinamiento estatal y rampas WA documentado, WF-32 abierto parcial; adjuntos necesarios en §12.3. Doubledecker incluido en WF-38 por usuario. WF-02 abierto, N/S/W provisionales y PW v1.13 intacto. JP puede avanzar mientras se esperan fuentes. Sin fuentes originales ni implementación.

## Novedades v1.15
AU v0.4 §13 y síntesis §14: cuatro manuales aportados cotejados, WF-32 cerrado como investigación focalizada; WF-02 abierto, siguiente JP. N/S/W provisionales y estándar vigente intacto. Fuentes fuera del ZIP.

## Novedades v1.16
JP v0.2 §9 y síntesis §15: refinamiento parcial, evidencia contextual de rampas ETC, clases/mediana y guía ciclo texto; faltan originales/capturas y manuales, WF-34 abierto. WF-02 abierto, IT independiente. Sin fuentes originales, N/S/W ratificados ni implementación.

## Novedades v1.17
JP v0.3 §10, síntesis §16: tres adjuntos consultados, original decreto y guía visual resueltos, nuevas secciones candidatas y referencia regional de rampa. WF-34 abierto avanzado por alcance de réplica exacta, IT siguiente independiente; no exigir adjuntos inaccesibles. WF-02 abierto, N/S/W no ratificados; sin fuentes originales, CRP ni aplicación.

## Novedades v1.18
IT v0.2 §11, síntesis §17: base normativa cotejada, reforma 2024, pista 2.6 adaptación deliberada recomendada, 2.50 fuente, Genova proyecto contextual. WF-29 avanzado abierto por alcance residual de corsie nuevas. Siguiente DE independiente. WF-02 abierto, JP residual, AU/PE cerrados, reglas intactas. Sin fuentes originales ni implementación.

## Novedades v1.19
Italia.zip (dos PDFs) cotejado, IT v0.3 §12 y síntesis §18: registro gubernamental IT19 no adopción del decreto art.15.2 y DD233/2025 IT20 distingue pistas tradicionales. No insistir en adjuntos. WF-29 abierto residual por alcance nuevas corsie, no por búsqueda del decreto. DE siguiente independiente. WF-02 abierto, JP residual, AU/PE cerrados; N/S/W no ratificados; reglas vinculantes intactas. Sin fuentes originales, CRP, app ni Excel.

## Novedades v1.20
DE v0.2 §12 y síntesis §19: siete RQ RAA, Q1–4, RAL rural, RASt/ERA/W2, refugios; WF-27 cerrado focalizado, US siguiente. PE/AU/DE cerrados, JP/IT residuales, US/ES pendientes. WF-02 abierto; reglas vinculantes intactas, N/S/W no ratificados. Sin fuentes originales, addons.zip, CRP, app ni Excel.

## Novedades v1.21
US v0.4 §8 y síntesis §20: medianas agregadas/netas, rampas/arcenes, NACTO protegido bidir, Portland/Seattle accesos estrechos; WF-22 cerrado focalizado. PE/AU/DE/US cerrados, JP/IT residuales, ES siguiente. WF-02 abierto y N/S/W no ratificados; reglas intactas. Sin fuentes originales, addons.zip, CRP, app ni Excel.

## Novedades v1.22
ES v0.2 §11, síntesis §21: urbano contrastado, ciclo con resguardos, rampas/medianas y contención. WF-25 cerrado focalizado. Cinco refinamientos cerrados; JP/IT residuales. Siguiente disposición explícita de alcance y evaluación WF-02. No ratificar N/S/W; reglas intactas. Sin fuentes originales ni addons.zip, CRP, app ni Excel.

## Novedades v1.23
JP e IT cerrados con disposición expresa del usuario; WF-02 cerrado como investigación focalizada. JP v0.4 §11, IT v0.4 §13 y síntesis §22 prevalecen para alcance actual. Siguiente recomendado WF-05, sin ratificar N/S/W. Fuente addons.zip separada, sin fuentes originales, CRP, app ni Excel. Historial anterior conservado.

## Novedades v1.24
Investigación nativa en `nativo/INVESTIGACION_WF05.md`; mapeo de lanes, donantes y límites de extracción cotejados. WF-05 abierto avanzado por aclaración concreta, no fase de pruebas; `addons.zip` separado. WF-02 cerrado, JP/IT alcance aprobado, N/S/W no ratificados. No TSV ni exportación completa de prefabs, solo análisis y referencias.

## Novedades v1.25
P15 resuelta con evidencia del editor, DLC de familia confirmado; P16 parcial (captura de vía no de andén). WF-05 abierto avanzado, solo resta aclarar Stop Offset/Center Platform de lanes 2/3 o diferirlos explícitamente; no repetir P15/DLC ni realizar pruebas. Ver investigación nativa v0.2 §10. No incluye capturas, addons.zip, originales, CRP, Excel ni app.

## Novedades v1.26
WF-05 cerrado como investigación focalizada: P15/P16 y DLC de familia resueltos. Parámetros consultados comunes por niveles salvo paradas; herencia propuesta, no esquema aprobado. WF-08/19 disponibles; próximo recomendado WF-08. 39 tickets, 25 cerrados y 14 abiertos. WF-02 cerrado, N/S/W sin ratificar, incertidumbres funcionales preservadas. No incluye fuentes originales, capturas, addons.zip, CRP, Excel ni app.

## Novedades v1.27
Biblioteca propuesta `componentes/BIBLIOTECA_WF08.md`, evidencia directa de addons.zip y perfiles ya investigados. WF-08 abierto avanzado, respuestas P17–P20 necesarias para cierre; WF-19 no ratificado, 39 tickets/25 cerrados/14 abiertos. Sin fuentes originales, capturas, addons.zip, CRP, Excel ni app.

## Novedades v1.28
WF-08 cerrado por P17–P20; biblioteca v0.2, auxiliares de nivel único y W<8 permitido; sustitución dinámica nativa de árboles, otros props mediante mods; huella y detalle por subtipo. 39 tickets, 26 cerrados, 13 abiertos (8 disponibles, 5 bloqueados). Siguiente recomendado WF-19; esquema y N/S/W no ratificados. WF-10 conserva otros bloqueos. Sin fuentes originales, capturas, addons.zip, CRP, Excel ni app.

## Novedades v1.29
`datos/CONTRATO_WF19.md` propuesta consolidada; WF-19 en curso, P21–P26 pendientes, sin ratificar esquema ni N/S/W. 39 tickets, 26 cerrados/13 abiertos. No cambios a reglas vinculantes, no originales, capturas, CRP, Excel o app.

## Novedades v1.30
WF-19 cerrado P21–P26; contrato conceptual aprobado, SQLite/JSON/Excel; no DDL ni N/S/W. WF-40 nuevo requisito visual thumbnail 109×100, tooltip 492×147 y snapshot mínimo 1×1; disponible, P27–P31 pendientes. Bloquea WF-20 (orden propuesto), no WF-10. 40 tickets, 27 cerrados, 13 abiertos (8 disponibles, 5 bloqueados). No fuentes originales, capturas, CRP, Excel, app ni imágenes finales.

## Novedades v1.31
WF-40 sigue abierto: P27–P31 respondidas con matices, thumbnail estética vanilla y tooltip esquemático con misma información, sin velocidad/elevaciones, auxiliares, props/decals, capacidad de muchos carriles. P32–P35 pendientes, comparación visual posterior; WF-20 bloqueado. 40 tickets, 27 cerrados, 13 abiertos (8 disponibles, 5 bloqueados; WF-40 en curso conversacional). Sin originales, capturas, CRP, Excel, app ni imágenes finales.

## Novedades v1.32
P32–P34 aceptadas con matices. WF-40 abierto; P35 y P36 pendientes, perspectiva del tooltip y gramática final por comparar. Referencias `referencias thumbnail.zip` inspeccionadas, no incluidas; adjuntar por separado para continuar. 40 tickets, 27 cerrados; sin cambios de dependencias, ni originales, imágenes finales, CRP, Excel o app.

## Novedades v1.33
P35/P36 resueltas, P37/P38 pendientes: tooltip frontal ilustrado inspirado en Streetmix y preset externo de Blender para props. Link concreto no renderizado; documentación general consultada. WF-40 abierto, 27/40 cerrados. Sin originales, capturas, CRP, Excel, app ni imágenes finales; referencias thumbnail.zip separado.

## Novedades v1.34
P38 aprobada con aclaración de origen funcional y encuadre por extensión proyectada. P37 pendiente: sección frontal con banda en planta alineada y plantilla auxiliar longitudinal con perfil cuando pertinente. Ver quinta ronda WF-40. Sin cambios de estado, 27/40 cerrados. No renders reales, imágenes finales, CRP ni app.

## Novedades v1.35
P37 aprobada, WF-40 cerrado por decisiones P27–P38. Comparación nativa separada, microcomposición por revisar en WF-20; no se incluyen imágenes. WF-20 disponible. 40 tickets, 28 cerrados, 12 abiertos (8 disponibles, 4 bloqueados). Sin originales, capturas, CRP, Excel, app ni ratificación N/S/W.


## Novedades v1.36
WF-20 en curso, prototipo HTML desechable entregado por separado y preguntas P39–P43 pendientes. 28/40 cerrados; ningún nuevo ticket. No aplicación final, CRP, Excel, imágenes originales ni tecnología ratificada. Adjuntar HTML por separado si se desea continuar la evaluación.


## Novedades v1.37
WF-20 sigue abierto; se registran P39–P43 aprobadas y ocho observaciones de v0.1, P44–P47 pendientes. Artefacto HTML v0.1 permanece separado y sin modificación.

## Novedades v1.38
Continuación documental de WF-20: preguntas P44–P47 precisadas, ocho mejoras trazadas a su plan de refinamiento, evidencia de lanes recontrastada. Sin respuestas nuevas ni aprobación de cotas, tecnología o N/S/W. HTML v0.1 separado no estaba disponible; se mantiene sin modificación y debe adjuntarse al retomar. 28/40 cerrados; sin fuentes originales, CRP, Excel, app final ni nueva fase de pruebas.

## Novedades v1.39
P44/P46/P47 ratificadas; P45 datum aprobado, altura fija pendiente de ratificación. Parámetros props contrastados con volcado nativo. Se mantienen ocho mejoras y HTML separado no accesible. No nueva fase de pruebas ni app final; 28/40 cerrados.

## Novedades v1.40
P45 ratificada: bordillo ordinario fijo ARN 0.15 m, acera 0, calzada urbana con bordillo −0.15 m, autopistas sin bordillos a 0. P39–P47 aprobadas; WF-20 abierto, pendiente refinamiento de las ocho observaciones del HTML v0.1 separado, revisión HITL y tecnología. 28/40 cerrados; WF-11 bloqueado. Actualización exclusivamente documental, sin HTML nuevo, originales, CRP, Excel, app final ni nueva fase de pruebas.

## Novedades v1.41
HTML `WF20_prototipo_v0.2.html` entregado por separado a partir de v0.1 recuperado. Ocho observaciones reflejadas con límites en flujo §11. WF-20 abierto y WF-11 bloqueado; 28/40 cerrados. P39–P47 ratificadas. Abrir HTML en navegador local; estado en memoria. No app final ni fase nueva de pruebas.

## Novedades v1.42
`WF20_prototipo_v0.3.html` separado, corregido a partir de v0.2 tras siete observaciones. [Flujo §12](prototipo/FLUJO_WF20.md) incluye cambios, comprobaciones puntuales y límites. `Referenciasmovilidad.zip` excluido y registrado en FUENTES.md; futuros SVG diferidos. WF-20 abierto, 28/40 cerrados, P39–P47 ratificadas. Abrir HTML localmente, memoria volátil. Sin app final, fuentes originales ni fase formal de pruebas.

## Novedades v1.43
HTML `WF20_prototipo_v0.4.html` separado, refinado desde v0.3. [Flujo §13](prototipo/FLUJO_WF20.md) registra las diez observaciones y las precisiones P45/P47: C automática y bloqueada fuera de Ground, PW local. Estado 28/40 cerrados, WF-20 abierto y WF-11 bloqueado. Abrir HTML autónomo; memoria volátil. SVG definitivos y tecnología pendientes; sin fuentes originales ni app final.

## Novedades v1.44
Actualización solo documental: P48–P53 aprobadas, P54–P57 propuestas, matriz inicial y referencias Road Builder/vanilla en [flujo §§14–15](prototipo/FLUJO_WF20.md). Mantener `WF20_prototipo_v0.4.html` separado y sin cambios hasta entendimiento mutuo; no confundir reglas aprobadas con comportamiento actual del HTML. WF-20 abierto, WF-11 bloqueado, 28/40 cerrados. Sin fuentes originales, nueva fase de pruebas, SVG definitivos, app final ni tecnología ratificada.

## Novedades v1.45
P54–P57 ratificadas, incluida la corrección de paradas exclusivas Ground; investigación focalizada de superficies alternativas, sin adoptar perfiles nuevos. [Flujo §16](prototipo/FLUJO_WF20.md) contiene matriz vigente y P58 pendiente (infraestructura física de paradas). HTML v0.4 separado congelado; no v0.5 hasta entendimiento mutuo. WF-20 abierto, WF-11 bloqueado, 28/40 cerrados. Sin fuentes originales, fase de pruebas, SVG definitivos, app final ni tecnología ratificada.

## Novedades v1.46
P58 ratificada: conservar huella física de infraestructura de parada y retirar función/props exclusivos en derivados. P39–P58 aprobadas con precisiones. Wiki Roads aportado y registrado, acceso directo fallido; inspección pendiente. [Flujo §17](prototipo/FLUJO_WF20.md). HTML v0.4 separado congelado; WF-20 abierto, WF-11 bloqueado, 28/40 cerrados. Sin nuevas imágenes, SVG, fuentes originales, pruebas formales, aplicación final ni tecnología ratificada.

## Novedades v1.47
[Flujo §18](prototipo/FLUJO_WF20.md): revisión integral P39–P58, arquitectura y tecnología candidata Python/Qt, comparación con WPF/Tauri/Electron; P59/P60 pendientes. Referencias gráficas solicitadas (muestra orientativa de 26 PNG + tooltips si disponibles), sin nuevos originales ni análisis visual del wiki. HTML v0.4 separado congelado. WF-20 abierto, WF-11 bloqueado, 28/40 cerrados. Sin nueva fase de pruebas, DDL ni app final.

## Novedades v1.48
WF-20 cerrado con P59/P60 aprobadas; P39–P60 ratificadas. Stack Python/PySide6/Qt Widgets + SQLite + openpyxl + render independiente, sin v0.5. HTML v0.4 histórico separado. [Flujo §19](prototipo/FLUJO_WF20.md) incluye análisis de 109 thumbnails PNG, recomendaciones de microcomposición para implementación y limitaciones; corpus `Thumbnails_Vanilla.zip` separado, no incluido. 29/40 cerrados (7 disponibles, 4 bloqueados); WF-11 continúa bloqueado por WF-10. Próximo recomendado WF-04. Sin app final, DDL, SVG definitivos, CRP ni nueva fase de pruebas.


## Novedades v1.49
WF-04 primera ronda P61–P65 pendiente. Propuestas y comprobación preliminar de nombres en ticket; no marca ni códigos ratificados. 29/40 cerrados; HTML v0.4 histórico congelado; ningún cambio en otros tickets, app ni fuentes originales incluidas.

## Novedades v1.50
AIN (Atlas Infrastructure Network) ratificada como marca única, ARN histórico; P61–P63 aprobadas. P64/P65 refinadas pendientes (conjunto explícito de perfiles y W condicional en título público). Ver WF-04 ronda 2. WF-04 abierto, 29/40 cerrados; sin cambios de aristas, HTML, otros tickets, app ni fuentes originales.

## Novedades v1.51
P64/P65 confirmadas y WF-04 cerrado; P61–P65 vigentes. AIN única, regiones explícitas con +, W condicional en título. 30/40 cerrados (6 disponibles, 4 bloqueados). WF-10 pendiente de WF-09/12; WF-11 bloqueado. Próximo WF-18. Sin cambios de geometría, HTML, IDs reales, DDL, CRP, originales ni app.


## Novedades v1.52
WF-18 investigación parcial: [informe](nativo/INVESTIGACION_WF18.md), auditoría de 761 prefabs y brecha de cuatro campos AI; solicita TSV complementario, mantiene abierta calibración. 30/40 cerrados, 6 disponibles (WF-18 espera evidencia), 4 bloqueados. Sin números internos imputados, fuentes originales ni implementación.

## Novedades v1.53
NetInfo_AI.tsv recibido y cruzado con addons.zip (originales externos), [cotejo](nativo/COTEJO_AI_WF18.md). Brecha de campos brutos resuelta; falta metadata y verificación de UI si se exige. WF-18 abierto, 30/40 cerrados; no otro volcado masivo ni fase de pruebas.

## Novedades v1.54
WF-18 cerrado por investigación suficiente y procedencia documentada; [cotejo §7](nativo/COTEJO_AI_WF18.md) y [resolución](tickets/WF-18.md). Conversión UI no verificada ni aplicable; no otro volcado para WF-18. 31/40 cerrados, 5 disponibles, 4 bloqueados. Próximo recomendado WF-38. Originales externos: addons.zip, NetInfo_AI.tsv, NetInfo_AI_metadata.txt y corpus de thumbnails; no implementación ni fases de pruebas.

## Novedades v1.55
WF-38 parcial: [informe](nativo/INVESTIGACION_WF38.md), 232 destinos nativos, referencias de pilares aún ausentes. Script WF38_Export_Piers.cs separado para extracción focalizada. 31/40 cerrados, 5 disponibles, 4 bloqueados. Continuar mismo ticket tras recibir tres archivos de salida; no repetir WF-18 ni pruebas.

## Novedades v1.56
WF-38 cerrado como investigación suficiente; [cotejo de apoyos](nativo/COTEJO_PIERS_WF38.md), 761/761, 41 BuildingInfo estructurales, 40 bounds principales; Doubledecker no ratificado. 32/40 cerrados, 4 disponibles, 4 bloqueados. Próximo WF-39. No repetir volcado de pilares; originales externos, sin pruebas, CRP, Excel, SVG finales o app.

## Novedades v1.57
WF-39 cerrado como investigación suficiente, [informe](nativo/INVESTIGACION_WF39.md) con 65 pares y límites; Doubledecker básico opcional para redes mediante mods por usuario. 33/40 cerrados, 3 disponibles, 4 bloqueados. Siguiente WF-06. No nuevos volcados imprescindibles, originales externos, sin pruebas ni implementación.

## Actualización v1.58 — WF-06 en curso
[WF-06](tickets/WF-06.md) en curso; [matriz y ronda P66–P71](secciones/PROPUESTA_WF06.md). Ninguna nueva ratificación; 33/40 cerrados, 1 en curso, 2 otros disponibles, 4 bloqueados.

## Actualización v1.59 — WF-06 cerrado
P66–P71 ratificadas con ampliación W8. [Resolución](tickets/WF-06.md) y [adenda §6](secciones/PROPUESTA_WF06.md). 34/40 cerrados, 2 disponibles (WF-03/07), 4 bloqueados. Siguiente WF-07; no iniciado. No nueva extracción, fuentes originales ni implementación.

## Actualización v1.60 — WF-07 en curso
[Secciones no zonables](tickets/WF-07.md) en curso HITL. [Propuesta](secciones/PROPUESTA_WF07.md) P72–P78 pendientes, no ratificadas. 34 cerrados, 1 en curso, 1 otro disponible (WF-03), 4 bloqueados. WF-09/12 esperan WF-07; no cambiar aristas. No iniciar otro ticket hasta resolver esta ronda.

## Actualización v1.61 — WF-07 cerrado
P72–P78 ratificadas, incluyendo asimétricas con barreras para entradas de rampa y variantes sin barrera integrada para IMT opcional. [Resolución](tickets/WF-07.md) y [adenda §6](secciones/PROPUESTA_WF07.md). 35/40 cerrados, 3 disponibles (WF-03/09/12), 2 bloqueados (WF-10/11). Siguiente recomendado WF-09; no iniciado. Sin nueva extracción, fuentes originales, pruebas, app ni catálogo definitivo.

## Actualización v1.62 — WF-09 en curso
WF-09 en curso, [propuesta P79–P86](secciones/PROPUESTA_WF09.md) no ratificada. 35/40 cerrados, 1 en curso, 2 otros disponibles, 2 bloqueados; continuar WF-09.

## Actualización v1.63 — WF-09 cerrado
P79–P86 ratificadas con precisiones P80/P82/P84; [resolución](tickets/WF-09.md). 36/40 cerrados, 2 disponibles (WF-03/12), 2 bloqueados (WF-10/11). Siguiente recomendado WF-12, P87. Sin nuevas fuentes, dimensiones definitivas, N/S/W, implementación ni pruebas.

## Actualización v1.64 — WF-12 en curso
[Propuesta](secciones/PROPUESTA_WF12.md) contiene matriz de aplicabilidad, referencias regionales y ronda P87–P94. 36/40 cerrados; no se inicia catálogo definitivo.

## Actualización v1.65 — WF-12 cerrado
[Resolución](tickets/WF-12.md) P87–P94 y [matriz corregida §6](secciones/PROPUESTA_WF12.md): N/S/W contextual, ancho vehicular uniforme, bus/trolebús/tranvía integrados con ancho ordinario o descarte de configuración incompatible. No ratificar valores regionales individuales ni perfiles mixtos. 37/40 cerrados, WF-03/10 disponibles, WF-11 bloqueado por WF-10. Siguiente WF-10, P95, no iniciado.


## Actualización v1.66 — WF-10 en curso
Matriz candidata en `catalogo/PROPUESTA_WF10.md`. 37/40 cerrados; P95–P102 pendientes. Catálogo histórico ausente. Sin fuente original, Excel, app o CRP.

## Novedades v1.67
WF-10 ratificación parcial P95–P100 y P102; DLC específicos por asset. P101 pendiente, inventario en catalogo/PENDIENTES_P101.md. No cerrar ni iniciar WF-11 hasta resolución.

## Novedades v1.68
WF-10 cerrado; P95–P102 ratificadas y resolución completa de P101 en `catalogo/RESOLUCION_P101.md`. 38/40 cerrados, WF-03 y WF-11 disponibles. Próximo recomendado WF-03. Sin fuentes originales ni implementación.


## Novedades v1.69
[Contrato visual mínimo](tickets/WF-03.md) cerrado por investigación suficiente; `nativo/INVESTIGACION_WF03.md` documenta método, datos, referencias y límites. 39/40 cerrados; WF-11 disponible, P103 en adelante. Sin app, Excel real, mallas, texturas originales ni pruebas.

## Novedades v1.70
Anexo geométrico de Slope.zip (fuente separada), actualización de referencias WF-03/09/39, sin nuevas ratificaciones. WF-11 sigue disponible.

## Aclaración v1.71 — Slope AAH
Modelo personalizado AAH (W8/HW4), Bézier de referencia 64 m × 12 m, transición Slope automática de un único segmento sin nodos intermedios según el autor; conservar registros de nodo de donantes y distinguirlos de nodos físicos internos. No universalizar cotas ni inferir PW/C de la malla. Ver anexo v1.71.
Sin reapertura de tickets ni modificación del contrato conceptual WF-19; 39/40 cerrados, WF-11 disponible.

## Novedades v1.72
WF-11 en curso: propuesta en `entrega/PROPUESTA_WF11.md`; P103–P110 pendientes. No hay implementación ni nuevas ratificaciones. 39/40 cerrados.

## Estado final v1.73
Wayfinder completado: 40/40 cerrados. P103–P110 ratificadas. Las instrucciones vigentes de continuidad son INICIO_SIGUIENTE_CHAT.md; el procedimiento Wayfinder anterior se conserva como historial. El siguiente paso recomendado es consolidar especificación, no iniciar otra ronda de planificación Wayfinder. No incluye fuentes originales, aplicación final, catálogo definitivo ni pruebas de juego.

## Novedades v1.74 — especificación de producto
Se preserva v1.73 íntegro salvo adendas de continuidad y nuevo inicio. SPEC-001, especificación v1.0 y trazabilidad incorporados. Tracker Markdown local, ready-for-agent documental; no repo externo ni permiso de ejecución. 40/40 WF cerrados. Próximo /to-tickets. No fuentes originales en ZIP, código, catálogo final, CRP ni pruebas CS1.

## Novedades v1.75 — descomposición /to-tickets
[Índice](.scratch/ain-vanilla-edition/INDICE.md), [trazabilidad](.scratch/ain-vanilla-edition/TRAZABILIDAD_TICKETS.md), [dependencias](.scratch/ain-vanilla-edition/DEPENDENCIAS.json), [fuentes/gates](.scratch/ain-vanilla-edition/FUENTES_Y_GATES.md) y [auditoría](.scratch/ain-vanilla-edition/AUDITORIA.md). 32 borradores Markdown, 49 aristas directas, 97 US/CA, 24 AT y 36 P101; no publicación activa hasta aprobación. Se conservan SPEC-001 y anexos v1.74, Wayfinder 40/40. La carpeta `.scratch` puede estar oculta al extraer; activar archivos ocultos. No repo, código, app, fuentes originales, catálogo final, CRP ni ensayos CS1 añadidos. INICIO_SIGUIENTE_CHAT.md contiene la continuidad vigente.

## Novedades v1.76 — publicación aprobada /to-tickets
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


## Revisión UX parcial
Ver [continuación WF-UX-08](INICIO_WF_UX_08_CONTINUACION.md). No es una nueva versión de código; v1.100 intacta.

## Auditoría CV/CP/RI — tramo actual
47 criterios cotejados en `especificacion/ux/COTEJO_CV_CP_RI_047.md`; 32 casos de producto propuestos y 15 controles documentales evaluados. Contratos visual y producción incorporan el registro por referencia. RI-08/09 incorporación documental, no aceptación de producto. Grafo: 73 registros, 64 ejecutables, 164 aristas, sin ciclos; 97 US, 24 AT y 36 P101 con propietario único.
Pendiente: auditoría semántica de los 64 tickets, necesidad de cada arista, incorporación RC/CV/CP a aceptación de tickets, SPEC v1.1 y ratificación de discrepancias materiales. No fijar HEX, umbrales de legibilidad ni reglas nativas sin evidencia; US-048 contextual pendiente. Propietarios y casos nuevos son propuestas analíticas; no alterar AIN-03 ni ejecutar implementación.

## Ratificación R1–R5 — tramo vigente
Leer especificacion/ux/RATIFICACION_GRAFO_R1_R5.md y revision_ux/DEPENDENCIAS.json. Grafo ratificado: 159 bloqueos, cinco integraciones obligatorias y gate AIN-32 de siete unidades. R3 conserva bloqueos gráficos. No iniciar implementación. Siguiente: consolidar SPEC-001 v1.1 como borrador, resolver equivalencias semánticas pendientes y discrepancias materiales, reevaluar RI y cerrar solo con evidencia. No volver a solicitar R1–R5.

## Consolidación normativa candidata — tramo vigente
Leer especificacion/AIN_SPEC_v1.1.md, PRECEDENCIA_NORMATIVA.md, DECISIONES_SUSTITUIDAS.md, MATRIZ_TRAZABILIDAD_v1.1.md, DISCREPANCIAS_MATERIALES.md y AUDITORIA_SPEC_v1.1.md. Validar equivalencias semánticas pendientes y criterios RI antes de cierre; no volver a solicitar fuentes ni RAT-01. No iniciar implementación.

## Bloque A — depuración textual US/AT
Registro especificacion/BLOQUE_A_US_AT.md: 97 US y 24 AT contrastados con baseline y cotejos; precisiones R incorporadas en texto, propuestas M/A separadas. No certifica equivalencia semántica integral. Siguiente: bloque B, 34 RC parciales, y después contraste con tickets/RI. No iniciar implementación ni cerrar WF-UX-08.

Bloque C parcial: RAT-03 incorporada y auditoría estructural de 64 unidades registrada en especificacion/ux/BLOQUE_C_AUDITORIA.md. WF-UX-08 abierto; no implementación.
