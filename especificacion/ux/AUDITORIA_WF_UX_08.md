# Auditoría de consolidación parcial — 2026-12-19

## Comprobaciones ejecutadas
- SHA256 de las cinco entradas del manifiesto exterior coinciden. Base anidada 227 entradas, CRC sin error. Se conserva base original en el ZIP exterior de entrada (no se reemplaza).
- 111 archivos bajo codigo/ comparados byte a byte por SHA256; iguales. No se ejecutó suite, no hubo cambio de código, tests, DDL ni requisitos.
- 73 registros, 64 ejecutables, 9 padres. 32 IDs originales conservados. 97 US y 24 AT con un propietario primario cada uno; contribuciones explícitas cuando aplicable. 36/36 filas P101 con propietario único también verificadas por comparación de conjuntos; condiciones originales preservadas. Reparto nuevo no es revisión de alcance.
- 164 aristas propuestas, referencias existentes, sin ciclos; 63 ancestros de AIN-32. El orden topológico se generó con graphlib.
- 21 aprobadas, 9 omitidas de 30 pruebas Linux v1.100 según registro histórico; 0 fallos. Windows v1.99 28/28 reportado, v1.100 pendiente. La síntesis de REV10–12 del traspaso no coincide en numeración con el estado v1.100 REV07–09; no hay implementación posterior acreditada. Validar la versión real y no dar por hechas REV10–12.

## Bloqueos y límites
- Búsqueda de archivos de proyecto y Library por WF-UX y propuestas: no devolvió fuentes AIN pertinentes. No hay herramienta disponible para recuperar transcripciones completas de chats anteriores; el resumen de continuidad no sustituye la fuente. Solicitar exportación de conversaciones WF-UX-01 a 07, incluidas propuestas 104 originales, CV y CP, respuestas P01–195, correcciones y anexos. No se pide volver a decidir.
- P01–52 solo síntesis puntual; P53–195 resumen disponible, sin cita literal. Registro explicita los huecos. CV/CP recuperados únicamente por síntesis. Los contratos y v1.1 son revisión parcial, no canon cerrado.
- PropertiesC se conserva literal e indexado por líneas; no se validaron comportamientos nativos ni se auditó íntegramente código BRB/TM. Fuentes aportadas conservadas; no dependencia de producción. Sin evidencia nueva de Fences, shaders/canales, Vertex Paint/LOD, signos y orígenes concretos, ni prototipos.
- Discrepancia posible US-048: Center Platform figura en PropertiesC; la disponibilidad/valor por lane y prefab debe cotejarse con conversación/capturas originales. No cambiar silenciosamente la observación de SPEC.
- La distribución detallada de US/AT, nuevas dependencias y criterios de capacidad son propuestas documentales, no ratificación de cada arista. El tracker histórico aprobado sigue disponible. La cobertura completa de propuestas y el mapeo P→US/AT/CV/CP están pendientes.

## Estado
WF-UX-08 abierto, resolución parcial; RI-07/10/11 abiertos. No implementar AIN-04 ni nueva unidad. AIN-03 único autorizado históricamente, no trabajado en esta sesión.
