# Cotejo individual AT-01–24 — propuesta de aceptación consolidada

Base literal: ../AIN_SPEC_v1.0.md; propietarios: TRAZABILIDAD_IMPLEMENTACION.md; contraste: COTEJO_US_097.md, MATRIZ_UX_104.md y COTEJO_P01_P22.md / COTEJO_P23_P195.md. M mantiene, R restringe, A amplía. Los enlaces son propuestas semánticas, no pruebas ejecutadas. Los casos históricos se conservan; ampliaciones posteriores no reabren AIN-01/02 ni amplían AIN-03.

## AT-01 — M

- Caso original: Dominio: nominal 3.75, dos 1.25, posición resultante

- Resultado original: 3.7 y 2×1.2=2.4 si se trunca; original intacto; X exacta, adaptación no conformidad.

- Propietario primario: AIN-02.

- Decisiones de contraste: P108.

- UX relacionadas (no equivalencia total): UX-92.

- US candidatas de matriz: US-019, US-020, US-024, US-025.

- Criterio consolidado: Conservar el caso numérico exacto; el incremento de interfaz no altera precisión ni dato original.

- Estado: propuesto; sin ejecución.

## AT-02 — R

- Caso original: Ground W16 zonable, PW1.5, C13, asimetría

- Resultado original: HW8, límites C±6.5; partición exacta, parking íntegro C. W15 zonable ordinario error.

- Propietario primario: AIN-04.

- Decisiones de contraste: P44,P54,P74.

- UX relacionadas (no equivalencia total): UX-12, UX-42.

- US candidatas de matriz: US-019, US-020, US-024, US-025.

- Criterio consolidado: Aplicar exclusivamente a Roads zonables; no extrapolar W/HW/PW/C a otras familias.

- Estado: propuesto; sin ejecución.

## AT-03 — A

- Caso original: Gravel W10/zoning12 y otra pareja no acreditada

- Resultado original: Caso 10/12 admitido, otro sin evidencia no definitivo; auxiliar W0.8 ilustrativo no error vial.

- Propietario primario: AIN-04.

- Decisiones de contraste: P44–P52,P54.

- UX relacionadas (no equivalencia total): UX-69.

- US candidatas de matriz: US-062.

- Criterio consolidado: Conservar 10/12; probar un auxiliar con su contrato dimensional propio, sin exigir zonificación vial.

- Estado: propuesto; sin ejecución.

## AT-04 — R

- Caso original: PW E/B/T=0 y PW E/B/T positivo inferior a 1.5

- Resultado original: Cero error; positivo no error por mínimo de G/S, sin afirmar conexión.

- Propietario primario: AIN-09.

- Decisiones de contraste: P46,P54,P75.

- UX relacionadas (no equivalencia total): UX-43, UX-84.

- US candidatas de matriz: US-031, US-032, US-033, US-064.

- Criterio consolidado: Limitar PW a Roads y elevaciones aplicables; no imponer mínimo G/S ni inferir conexión.

- Estado: propuesto; sin ejecución.

## AT-05 — M

- Caso original: Ancho mixto car 3.0 y bus/tram 3.5 integrados

- Resultado original: Error uniformidad, sin corrección automática; donante crudo conservado.

- Propietario primario: AIN-05.

- Decisiones de contraste: P74.

- UX relacionadas (no equivalencia total): UX-12, UX-42.

- US candidatas de matriz: US-019, US-020, US-024, US-025.

- Criterio consolidado: Conservar error de uniformidad en su ámbito vial; Free Width no lo elimina.

- Estado: propuesto; sin ejecución.

## AT-06 — A

- Caso original: Cambio C Ground con E/B existentes, PW local diferente

- Resultado original: C y X coherentes; W local recalculado; no crear S/T ni tocar otro AS; diff PW explícito.

- Propietario primario: AIN-09.

- Decisiones de contraste: P75,P115.

- UX relacionadas (no equivalencia total): UX-13, UX-32, UX-43, UX-56, UX-84.

- US candidatas de matriz: US-031, US-032, US-033, US-064.

- Criterio consolidado: Comparar cotas y excepciones locales entre elevaciones; no crear niveles ni propagar a otro AS.

- Estado: propuesto; sin ejecución.

## AT-07 — M

- Caso original: Ground con árboles, césped, andén y bahía a E/B/S/T

- Resultado original: Huellas conservadas, adaptación dura, stop retirado, no crear lane; conflicto si sin transformación.

- Propietario primario: AIN-10.

- Decisiones de contraste: P75,P97.

- UX relacionadas (no equivalencia total): UX-43, UX-84.

- US candidatas de matriz: US-031, US-032, US-033, US-064.

- Criterio consolidado: Conservar transformación vial y retirada de stops; no inferir equivalencia de superficies no acreditadas.

- Estado: propuesto; sin ejecución.

## AT-08 — A

- Caso original: Lane de props y overlay tram+car

- Resultado original: Sin aumento W, huella y anfitrión; huérfano retenido y bloquea ficha afectada.

- Propietario primario: AIN-08B.

- Decisiones de contraste: P103,P105,P122,P152.

- UX relacionadas (no equivalencia total): UX-40, UX-50, UX-52.

- US candidatas de matriz: US-046, US-047, US-063, US-068.

- Criterio consolidado: Conservar huella y anfitrión; anclajes coincidentes mantienen identidad y referencia de coordenadas.

- Estado: propuesto; sin ejecución.

## AT-09 — M

- Caso original: Tabla P101 parametrizada (36 filas)

- Resultado original: Estado/condición exactos, exclusiones y mod no nativo; caso ciclovía curva sin serpentear permitido y Bicycle Both excluido.

- Propietario primario: AIN-18.

- Decisiones de contraste: P92,P97,P164.

- UX relacionadas (no equivalencia total): UX-41, UX-58.

- US candidatas de matriz: US-090.

- Criterio consolidado: Conservar las 36 filas P101 sin añadir compatibilidad nativa no acreditada.

- Estado: propuesto; sin ejecución.

## AT-10 — A

- Caso original: Slope AAH y soporte Doubledecker como referencia

- Resultado original: Sin imponer 64×12 universal, sin nodos físicos internos; Double Length no dos tableros; no prueba juego.

- Propietario primario: AIN-12C.

- Decisiones de contraste: P150,P151.

- UX relacionadas (no equivalencia total): UX-82.

- US candidatas de matriz: sin enlace histórico.

- Criterio consolidado: Distinguir soporte físico de Pillar/Middle Pillar; Double Length y Double Decker independientes.

- Estado: propuesto; sin ejecución.

## AT-11 — A

- Caso original: D/E/G/F/V iguales solo en G, distinto prop fijo

- Resultado original: Compartir GeometryRevision, evaluar AS distinto; desconocido no igual; cambio no propaga.

- Propietario primario: AIN-20.

- Decisiones de contraste: P135,P154–P156.

- UX relacionadas (no equivalencia total): UX-57, UX-103.

- US candidatas de matriz: US-085.

- Criterio consolidado: Compartir solo revisión geométrica acreditada; recursos compartidos referencian versión específica, sin propagación implícita.

- Estado: propuesto; sin ejecución.

## AT-12 — A

- Caso original: Identidad/código y regiones

- Resultado original: AS inmutable, alias/colisión, PE+US explícito, no publicación renombrada automáticamente.

- Propietario primario: AIN-17.

- Decisiones de contraste: P23–P25,P58.

- UX relacionadas (no equivalencia total): UX-02, UX-03, UX-47, UX-48, UX-89, UX-101.

- US candidatas de matriz: US-001, US-004, US-005, US-006.

- Criterio consolidado: Distinguir asimetría de carriles de otros componentes; cinco perfiles independientes, AS inmutable.

- Estado: propuesto; sin ejecución.

## AT-13 — A

- Caso original: Donante con None nativo y campo ausente, AI cero

- Resultado original: Estados distintos; DLC no inferido; escala UI hipotética no aplicada.

- Propietario primario: AIN-16.

- Decisiones de contraste: P68,P85–P99.

- UX relacionadas (no equivalencia total): UX-01, UX-23, UX-38, UX-41, UX-51, UX-54, UX-61, UX-62, UX-96.

- US candidatas de matriz: US-063, US-089, US-090.

- Criterio consolidado: Distinguir ausente, None, cero y desconocido; mostrar procedencia y disponibilidad contextual sin inventar conversiones.

- Estado: propuesto; sin ejecución.

## AT-14 — M

- Caso original: Transacciones y reinicio SQLite

- Resultado original: Datos e historial íntegros; operación fallida no aplica parcialmente; copia previa a migración.

- Propietario primario: AIN-01.

- Decisiones de contraste: P73,P79,P167–P168.

- UX relacionadas (no equivalencia total): UX-11, UX-26, UX-27.

- US candidatas de matriz: sin enlace histórico.

- Criterio consolidado: Conservar atomicidad y backup históricos; Undo/Redo y borradores se verifican aparte, sin reabrir AIN-01.

- Estado: propuesto; sin ejecución.

## AT-15 — A

- Caso original: JSON ida/vuelta y esquema no soportado

- Resultado original: Conserva precisión, revisiones, relaciones/faltantes; versión incompatible diagnosticada sin destruir maestro.

- Propietario primario: AIN-27.

- Decisiones de contraste: P135,P154–P156.

- UX relacionadas (no equivalencia total): UX-44, UX-57.

- US candidatas de matriz: US-085.

- Criterio consolidado: Ida/vuelta conserva referencias versionadas y desconocidos; esquema incompatible no altera maestro.

- Estado: propuesto; sin ejecución.

## AT-16 — M

- Caso original: XLSX autorizado y lote con revisión antigua o campo prohibido

- Resultado original: Diff previo, lote válido atómico; conflicto obsoleto/derivado no autoridad, no modificación parcial.

- Propietario primario: AIN-29.

- Decisiones de contraste: P73,P187.

- UX relacionadas (no equivalencia total): UX-45, UX-46.

- US candidatas de matriz: US-090.

- Criterio consolidado: Conservar diff, atomicidad y autoridad de campos; no confundir importación con Undo/Redo.

- Estado: propuesto; sin ejecución.

## AT-17 — A

- Caso original: Salidas de lote de dos revisiones

- Resultado original: Manifiesto coherente, archivos relativos, formato real y diagnóstico; PNG/SVG técnico, XLSX/CSV/JSON; sin CRP.

- Propietario primario: AIN-31.

- Decisiones de contraste: P148,P157–P159.

- UX relacionadas (no equivalencia total): UX-34, UX-88, UX-103.

- US candidatas de matriz: US-067.

- Criterio consolidado: Manifiesto identifica revisión y recursos esperados, presentes y faltantes; sin CRP automático.

- Estado: propuesto; sin ejecución.

## AT-18 — A

- Caso original: Render misma revisión con zoom/selección distintos

- Resultado original: Misma semántica, tamaño nativo 109×100/492×147, transparencia thumbnail, sin overlays/velocidad/nivel; snapshot válido 1×1.

- Propietario primario: AIN-24.

- Decisiones de contraste: P106,P116–P119.

- UX relacionadas (no equivalencia total): UX-05, UX-33, UX-59, UX-60, UX-94, UX-95, UX-97.

- US candidatas de matriz: US-073, US-074, US-075, US-077, US-080, US-081.

- Criterio consolidado: Conservar dimensiones y semántica histórica; capas y perfiles no alteran modelo ni introducen geometría ficticia.

- Estado: propuesto; sin ejecución.

## AT-19 — A

- Caso original: Comparar 2+3/3+2, césped/árbol, tram compartido/reservado, 6+6

- Resultado original: Función, orden, dirección y distintivos reconocibles; conflicto reportado si no cabe; no modificar medidas.

- Propietario primario: AIN-24.

- Decisiones de contraste: P72,P105,P106.

- UX relacionadas (no equivalencia total): UX-36, UX-50, UX-55, UX-90, UX-99, UX-100.

- US candidatas de matriz: US-046, US-047, US-068.

- Criterio consolidado: Distinguir simetría física/funcional y límite entre sentidos; no modificar dimensiones para encajar.

- Estado: propuesto; sin ejecución.

## AT-20 — A

- Caso original: Auxiliar, señal/decal, brazo largo de semáforo

- Resultado original: Plantilla pertinente, fuente conocida o pendiente, encuadre sin recorte/deformación/origen alterado; no W vial inventado.

- Propietario primario: AIN-25E.

- Decisiones de contraste: P29–P54,P116–P119.

- UX relacionadas (no equivalencia total): UX-69, UX-80, UX-94.

- US candidatas de matriz: US-062, US-075, US-077.

- Criterio consolidado: Seleccionar plantilla por familia; conservar encuadre, origen y desconocidos sin inventar W vial.

- Estado: propuesto; sin ejecución.

## AT-21 — A

- Caso original: Editar título sin efecto geométrico y cambiar geometría/plantilla

- Resultado original: Invalidar solo salidas/criterios afectados, conservar revisión publicada y overrides trazables.

- Propietario primario: AIN-26C.

- Decisiones de contraste: P119,P135,P160–P161.

- UX relacionadas (no equivalencia total): UX-18, UX-98, UX-102.

- US candidatas de matriz: US-082, US-097.

- Criterio consolidado: Invalidar solo recursos/verificaciones dependientes; conservar revisión publicada y comparar revisiones identificadas.

- Estado: propuesto; sin ejecución.

## AT-22 — A

- Caso original: Borrador con geometría errónea, economía pendiente o dato no aplicable

- Resultado original: Guardable/export diagnóstico; promoción afectada bloqueada; no aplica no error; geometría válida no certificar CS1.

- Propietario primario: AIN-30A.

- Decisiones de contraste: P69,P76,P92,P114,P159.

- UX relacionadas (no equivalencia total): UX-14, UX-41, UX-46, UX-58, UX-76, UX-104.

- US candidatas de matriz: US-090.

- Criterio consolidado: Separar preparación, disponibilidad y verificación; diagnóstico navegable, no depender solo de color; desconocido no es fallo nativo probado.

- Estado: propuesto; sin ejecución.

## AT-23 — A

- Caso original: Promoción a Asset creado/Validado/Publicado sin evidencia

- Resultado original: Rechazada según requisitos; evidencia real de revisión exacta permite registro manual, sin subida automática.

- Propietario primario: AIN-30C.

- Decisiones de contraste: P134,P158–P161.

- UX relacionadas (no equivalencia total): UX-22, UX-34, UX-103.

- US candidatas de matriz: US-067.

- Criterio consolidado: Evidencia vinculada a revisión exacta; cambio relevante detecta obsolescencia; transferencia y publicación manuales.

- Estado: propuesto; sin ejecución.

## AT-24 — A

- Caso original: Flujo GUI Windows de catálogo a exportación

- Resultado original: Edición numérica y sincronía frontal/planta, flechas/modos/inspector, diff PW/Excel, selección/lote, reapertura sin servidor.

- Propietario primario: AIN-32.

- Decisiones de contraste: P54,P65–P81,P163,P184.

- UX relacionadas (no equivalencia total): UX-04, UX-07, UX-08, UX-13, UX-17, UX-24, UX-29, UX-34, UX-56.

- US candidatas de matriz: US-002, US-009, US-012, US-013, US-031, US-032, US-033, US-046, US-047, US-064, US-067, US-068, US-073, US-074.

- Criterio consolidado: Conservar flujo Windows histórico; añadir flujos especializados por familia en aceptación final, no en AIN-03.

- Estado: propuesto; sin ejecución.
