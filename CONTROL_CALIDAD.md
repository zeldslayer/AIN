# Puerta de calidad AIN (PQA-01)

Aplica a toda fase y traspaso de AIN. Este archivo define el procedimiento; AGENTS.md lo activa. El perfil automatizado presente cubre WF-UX-08/R4.4b; otras fases deben ampliar los controles pertinentes sin perder regresiones ni usar el resultado como autorización de implementación.

## 1. Entrada: fijar base

- Identificar el último ZIP válido y su SHA-256 recibido en la entrega anterior; conservar una copia fuera de la carpeta editable. Extraer en una carpeta limpia. Leer el estado operativo y el alcance autorizado.
- En la raíz del paquete ejecutar `python herramientas_documentales/validar_checkpoint.py entrada`. El comando coteja inventario exacto, manifiesto, huellas protegidas, extractores, grafo, precedencia y regresión. Debe salir con código 0 y PASS. Si falla, detener la fase; tratar el defecto según el paso 2.
- Para datos/criterios nuevos, declarar antes de extraerlos la población esperada (IDs, propietarios, formas de tabla, datos sin ID, fuentes, reglas y excepciones). La referencia debe obtenerse desde fuentes originales o ratificaciones y no de la salida del extractor que se quiere comprobar. Una discrepancia sin evidencia se registra como pendiente, no se rellena.

## 2. Cambios: feedback rojo → verde

Aplicar las skills mattpocock-skills en función del trabajo:
- **diagnosing-bugs**: reproducir primero con comando determinista, rápido y capaz de fallar ante el síntoma; minimizar, formular hipótesis falsables y probar una por vez. Registrar causa, corrección y evidencia red/green. Si no existe señal, no inventar causa.
- **tdd**: al crear un comportamiento o reparar un defecto, identificar la frontera pública observable y confirmar con el propietario las fronteras nuevas antes de escribir pruebas. Las fronteras aprobadas se reutilizan; una prueba nueva debe fallar por el defecto, no por un fallo incidental, antes de la corrección mínima. Repetir toda la regresión. La referencia de expectativa debe ser independiente. Si no hay frontera adecuada, documentar y mantener pendiente.
- **writing-for-agents**: mantener una entrada vigente, apuntadores explícitos y criterios observables de terminación. Toda instrucción sustituida queda como historia; actualizar el apuntador, no duplicar el estado.

Mantener cada modificación dentro de la autorización. Durante WF-UX-08, las huellas de fuentes R3, fuentes UX, producto, grafo ratificado, tickets 01/02/03 y referencias de regresión (incluida la suite R4.4b) quedan protegidas. Un cambio legítimo posterior de alguno de estos elementos exige autorización específica, nuevo perfil/base versionado, diff revisado y preservación de la versión anterior; nunca se arregla un fallo reescribiendo la referencia.

## 3. Revisión independiente del cambio

Fijar el diff contra el ZIP de entrada. Revisar **todos** los archivos nuevos, modificados y eliminados, incluyendo instrucciones, índices, scripts y pruebas.

- **Estándares** (primer eje, inspirado en code-review): consistencia de vocabulario, referencias únicas, autoridad vigente frente a historia, anclajes exactos y unicidad; comprobar que los tests observan el comportamiento y no replican el algoritmo. Revisar regresión, manejo de fallos, trazabilidad, legibilidad.
- **Especificación** (segundo eje, inspirado en code-review): contrastar contra la solicitud literal, fuente original, ratificaciones, restricciones y criterios de aceptación. Detectar omisiones, cambios de alcance, interpretaciones no demostradas, dependencias o estados alterados. Comparar pertenencia exacta y contenido, no solo recuentos.
- Si existe repositorio Git y se solicita /code-review, aplicar la skill con punto fijo Git y dos revisores paralelos; en un ZIP sin Git realizar las dos pasadas separadas sobre la base sellada. Registrar por eje evidencia, hallazgos, gravedad, disposición y pendientes. Si hubo fallo, corregir por el paso 2 y repetir ambos ejes. Un hallazgo material abierto bloquea avance; una reserva no bloqueante conserva justificación y condición explícitas. Los RI abiertos ya conocidos no se dan por resueltos por pasar pruebas.
- Antes de sellar, crear un registro JSON de revisión, referido al ZIP base con su SHA-256 externo; listar todos los cambios exactos y justificar cada uno, incluido el registro mismo. Formato: `base_sha256`, `cambios` (objeto ruta → {accion: nuevo|modificado|eliminado, justificacion}), `revision_estandares` y `revision_especificacion` (objetos con estado: PASS, evidencia: texto no vacío, hallazgos_materiales_abiertos: []), `fase_no_iniciada` o estado explícito en evidencia. El estado PASS se declara solo tras revisar, no por rellenar el formato.

## 4. Salida: sellar y verificar

- Tras la revisión, actualizar el manifiesto con todos los archivos reales excepto él mismo; no omitir archivos inesperados ni regenerar huellas protegidas. No incluir caches, archivos temporales ni resultados de ejecución fuera de alcance. Empaquetar el árbol en ZIP. El registro de pruebas se guarda como evidencia antes de calcular el manifiesto; la salida final de la puerta se conserva fuera del árbol o en el mensaje de entrega para evitar autorreferencia.
- Ejecutar desde raíz: `python herramientas_documentales/validar_checkpoint.py salida --base RUTA_ZIP_ANTERIOR --sha256-base SHA256_RECIBIDO --registro RUTA_RELATIVA_REGISTRO --zip RUTA_ZIP_NUEVO`. Las rutas a ZIP deben quedar fuera del árbol. El comando verifica de nuevo la base, el diff exacto, el registro de revisión, todos los controles de entrada y el CRC/contenido del ZIP final.
- Compleción: código 0 y PASS de salida, registro de revisión con ambos ejes conformes y ningún defecto material abierto, manifiesto íntegro, nuevo SHA-256 publicado junto al checkpoint y estado actualizado. Un FAIL/omisión significa checkpoint parcial bloqueado: conservar diagnóstico y no iniciar siguiente fase.
- Comunicar número de pruebas, fallos, reservas, cambios protegidos y SHA-256. El PASS certifica los controles ejecutados, no equivale a verdad semántica, prueba de juego, aceptación de producto ni aprobación del usuario.

## 5. Aprender de cada incidente

Añadir una ficha con ID estable, fase, síntoma, causa demostrada, fuente/autoridad, prueba roja, corrección mínima, resultado verde, revisión y riesgo residual. Incorporar la regresión en el perfil antes de habilitar la siguiente fase. Si el defecto no puede automatizarse, definir una comprobación manual reproducible, evidencia mínima y criterio de fallo. Mantener las nuevas pruebas acumuladas en archivos adicionales; no borrar ni reducir cobertura para obtener PASS. Al sellar una fase con nuevas regresiones, elevar el mínimo y preservar la nueva suite mediante un perfil versionado con justificación y revisión. En los cambios de fase, elegir las nuevas fronteras de prueba con el propietario.

La puerta solo opera al ejecutarse; no sustituye una protección de rama CI. En un repositorio futuro, conectar a CI y exigirla como comprobación de fusión, usando la base Git autorizada.

## Perfil adicional C01/V1 (recuperación RI-11)
PQA-01 ejecuta el control de continuidad en entrada y salida; salida compara el registro acumulado (fuentes, planes, cierres y perfil) con el ZIP anterior y rechaza modificación o pérdida de registros sellados. Se conservan las 139 huellas originales; se añaden huellas del perfil y diez regresiones (mínimo acumulado: 41). Ver continuidad/README.md. Un PASS con planes pendientes solo permite conservar evidencia, nunca cerrar automáticamente. El protocolo de persistencia antes de preguntar es obligatorio: las comprobaciones no pueden detectar un mensaje que jamás fue registrado. Perfil V1 es inmutable; una migración futura requiere autorización, perfil adicional y preservación de pruebas anteriores.
