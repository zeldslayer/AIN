# RI-14 — actualización y recuperación documental

> Informe histórico previo a ratificación. Estado definitivo: RI14_CIERRE.md.

RI-14 en curso: continuidad documental actualizada; ratificación RI14-CIERRE pendiente. RI-06/07 cerrados con sus reservas históricas, RI-11 y RI-13 cerrados documentalmente; WF-UX-08 abierto. 129/129 reservas levantadas para planificación, 129 obligaciones funcionales vigentes, 0 aceptaciones funcionales. Grafo y autorizaciones intactos (73 registros, 64 ejecutables, 9 agregadores, 159 bloqueos, 5 integraciones); AIN-01/02 cerrados y AIN-03 protegido. Sin nueva implementación.

## Autoridad
Criterio RI-14: actualizar los archivos de continuidad. P191/P194, manifiesto, mapa, ticket e instrucciones; conservar originales. Autorización literal en continuidad/fuentes/RI14_AUTORIZACION.md.

## Resultados
- Base RI-13 SHA-256 f90bc4650d2720e0b96e811598067476ac57011eaf07b041d461d666a261f49e cotejada con manifiesto externo del propietario; recuperación desde extracción limpia PASS.
- PQA-01 entrada y reproducción de salida RI-13 contra ESPERA PASS, 45/45 regresiones cada una, 139 huellas protegidas.
- 21/21 rutas esenciales presentes, seis fuentes recuperadas, addons.zip coincide byte a byte con fuente del proyecto; 129 obligaciones y 73 registros recuperados.
- RI14-H01: apuntadores de continuidad no sincronizados para nueva fase, incluidos estados obsoletos R4.4b y RI-11 abierto. Corrección por cabecera inequívoca y único apuntador; registro histórico preservado. Control complementario reproducible: python herramientas_documentales/verificar_recuperacion_ri14.py . (RED 0/7 nuevos encabezados, GREEN 7/7; no afirmar que todos eran contradictorios). El control verifica etiquetas y rutas, no semántica de la totalidad de documentos.
- Mapa UX activo, README, traspaso, ticket, estado RI, precedencia, continuación y referencias de SPEC/tracker sincronizados. MAP.md histórico sin reabrir.

## Limitaciones
No se acredita respaldo independiente en PC ni sincronización automática. Guardar ZIP y SHA fuera de ChatGPT; conservar última base y anterior. M04 histórica aceptada; no se inventan fuentes faltantes ni se ofrecen garantías de completitud del historial remoto. No se ejecutó CS1 ni nuevos trabajos de implementación. La prueba cubre el paquete y las referencias esenciales, no todos los enlaces históricos.

## Próxima decisión
RI14-CIERRE presellada; conservar checkpoint de espera antes de presentar pregunta. No cerrar WF-UX-08 ni ampliar alcance.
