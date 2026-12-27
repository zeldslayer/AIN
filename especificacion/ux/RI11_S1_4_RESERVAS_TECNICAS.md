# RI-11/S1.4 — disposición documental de cuatro reservas técnicas

Población exacta: P132, P147, P151, P164, según RI11_DISPOSICION_80.md. Disposición: obligación incorporada al criterio existente; evidencia técnica pendiente en unidad responsable. No se certifica cumplimiento funcional ni se elimina gate. La aceptación definitiva de la disposición global corresponde a S1.8.

## P132

- Fuente: COTEJO_P23_P195.md:185; CONTRATO_VISUAL.md:48.
- Obligación: Evaluar la paleta definitiva y la legibilidad mediante prototipos gráficos reales.
- Criterio/propietario existente: AIN-S05: Scope; AIN-23: CV-11; AIN-24: CV-12, AT-18/19.
- Condición: Evaluar prototipos reales de interfaz y representación según contexto; comprobar pareja gráfica a tamaño nativo 109×100/492×147, semántica y casos densos según AT existentes. No fijar paleta definitiva sin evaluación.
- Evidencia y condición de fallo: Prototipos identificados por revisión y contexto, resultados de legibilidad y conflictos documentados; no declarar validación visual sin evidencia.
- Estado: delimitada documentalmente; verificación técnica no ejecutada.

## P147

- Fuente: COTEJO_P23_P195.md:208; CONTRATO_PRODUCCION_CS1.md:30.
- Obligación: Incorporar Vertex Paint Profiles específicos por shader.
- Criterio/propietario existente: AIN-19E: CP-07, RC-072, RC-081; AIN-19D: Scope proveedor.
- Condición: Asociar perfil al shader aplicable; separar comportamiento acreditado de desconocido. No extrapolar canales o valores entre shaders.
- Evidencia y condición de fallo: Donante o ensayo contextual identificado, shader, Main/LOD cuando aplique, valores observados y resultado; sin evidencia mantener desconocido y no certificar perfil técnico.
- Estado: delimitada documentalmente; verificación técnica no ejecutada.

## P151

- Fuente: COTEJO_P23_P195.md:212; CONTRATO_PRODUCCION_CS1.md:34.
- Obligación: Mantener Double Decker como configuración estructural independiente.
- Criterio/propietario existente: AIN-12C: CP-09, US-043, AT-10.
- Condición: Distinguir Double Length nativo de soporte Double Decker básico opcional; no generar segunda red automática ni exigir mods. Mantener dimensiones pendientes hasta evidencia aplicable.
- Evidencia y condición de fallo: Documentación/observación de donante y configuración, dimensiones aplicables y contraste AT-10; no presentar prueba de juego como ejecutada ni certificar configuración sin evidencia.
- Estado: delimitada documentalmente; verificación técnica no ejecutada.

## P164

- Fuente: COTEJO_P23_P195.md:225; CONTRATO_PRODUCCION_CS1.md:47.
- Obligación: Diferir las reglas técnicas de shaders, canales y Vertex Paint que carezcan de evidencia suficiente.
- Criterio/propietario existente: AIN-19D y AIN-19E: Scope existente.
- Condición: Registrar reglas por shader/canal/Vertex Paint solo con evidencia contextual; conservar desconocidos y diferir reglas no acreditadas. Corrección 05490: no exigir _c/_i ni diagnosticar su ausencia en meshes Networks; no extrapolar a Props/Buildings.
- Evidencia y condición de fallo: Matriz contextual con fuente, aplicabilidad, resultado y desconocidos; verificar que reglas no acreditadas no se convierten en validaciones bloqueantes. Evidencia compartible con P147 sin fusionar obligaciones.
- Estado: delimitada documentalmente; verificación técnica no ejecutada.
