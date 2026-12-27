# Secciones urbanas zonables — propuesta HITL WF-06 (v1.58)
Estado v1.59: P66–P71 ratificadas con ampliación W8 (adenda §6 prevalece). Ground; ejemplos y dimensiones concretas siguen candidatos, no catálogo, IDs permanentes, N/S/W ni validación de juego.

## 1. Evidencia y autoridad
CONTEXTO §§ geometría/regiones y adendas P45, P49–P58; MODELO_DATOS y contrato WF-19; síntesis regional §§2–3,5,7,22 y perfiles asociados; investigación WF-05 y cotejo AI WF-18. Se consultó addons.zip separado: Master_v2, 761 filas, 149 EnableZoning=True: RoadAI 122 (1 W10,51 W16,69 W32,1 W56.0002); PedestrianZoneRoadAI 24 (12 W16,12 W32); RaceRoadAI 3 W32. Conteo de prefabs, no catálogo publicable; W56.0002 Large Cargo Airport Road especial; no redondear dato bruto. No se han reabierto fuentes regionales originales ni verificado motor.

Donantes cotejados con Lanes: Basic Road W16 PW3, 2×3 Car, 2×2 Parking, 2×2 Pedestrian; Basic Road Bicycle W16 PW3 sustituye parking por 2×2 Bicycle; Asymmetrical Three Lane Road W16 PW3.5, 1+2 Car 3; Small 4 Lane Road with Bus Lanes W16 PW2.4, 2×2.8 Car y 2×2.8 TransportVehicle Car; Small 4 Lane Road with Shared Tram W16 PW2.4, 2×2.8 Car,Tram y 2×2.8 Car; Medium Road W32 PW4.8, 4×3 Car, 2×2 Parking, None central 6; Large Road W32 PW5, 6×3 Car, 2×2 Parking; Small Pedestrian Street 01 W16 PW1.8, lanes superpuestas y AI especializado; Small Pedestrian Street 01 with Bus Only Lanes W16 PW5, 2×3 Vehicle Car, categorías del editor en WF-05. Gravel Road W10 PW1.875, parking/pedestrian fuera de límites AIN; no copiar. Industry Road Small 01 W16 PW2, peatones se extienden fuera de W; no copiar. Monorail donante con lanes ±1.5 y Y según WF-05, no sustituye regla AIN centrado X=0 del conjunto. m_dlcRequired None no acredita ausencia de DLC. No extrapolar lane widths ni PW bruto a diseño regional.

## 2. Matriz de familias y extensiones (propuesta)
| Familia | Distribuciones habituales candidatas (izq+der; no sentido de mapa) | W orientativo inicial | Extensiones condicionadas |
|---|---|---|---|
| Residential/Local | 0+1, 0+2, 1+1, 1+2 | 8 excepcional, 16,24 | parking 0/1/2 lados, bici, aceras y franjas |
| Collector | 1+1, 1+2, 2+2, 0+2/3 | 16,24,32 | parking, mediana, bici, bus |
| Arterial | 2+2, 2+3, 3+3, 4+4, unidireccionales justificados | 16 compacta,24,32,40+ | mediana, TWLTL visual, transporte, bici |
| Avenue/Boulevard | 1+1,2+2,3+3,4+4 según función | 24,32,40+ | mediana física y/o laterales arbolados según subtipo; no sinónimo de arterial |
| Industrial/Service | 0+1,1+1,2+2, otros justificados | 8 excepcional,16,24,32 | vehículos pesados, acceso/maniobra no acreditados por ancho, arcén C |
| Rural zonable | 1+1, acceso de baja intensidad condicionado | 16,24; gravel físico10/efectivo12 | sin bordillo si corresponde, arcén C; no autopista |
| Shared Street/Alley | acceso restringido/compartido, sentido único como candidato W8 | 8,16 | bidir compartido no confirmado, no simular dos lanes solapadas |
| Pedestrian / zona peatonal | especial según AI | 16,32; otros condicionados | bus/tram/trolleybus según donante; no presumir acceso cero |
| Transporte | bus/taxi/BRT/tram/trolleybus/monorail, bici | módulo resultante | exclusivo/compartido, central/lateral, parada, DLC y evidencia separados |

No producto cartesiano. RHT/LHT según evidencia; 0+N significa una dirección, no lado absoluto; mediana/carriles de transporte no cuentan como carriles ordinarios. Zoning bilateral; unilateral solo opcional/mods; no duplicar solo por zoning. Máximo habitual 4 por sentido, especial 6, superiores justificados, según WF-15. 48/56/64 reservados a necesidad, sin cuotas ni prohibición de módulo.

## 3. Ejercicios aritméticos (m; no N/S/W ni conformidad regional)
| Referencia local de discusión | Desglose C | C | W | PW/lado | Condición |
|---|---|---:|---:|---:|---:|---|
| Z1 | 1×3.0 | 3 | 8 | 2.5 | sentido único; acceso compacto candidato, sin parking |
| Z2 | 2×3.0 | 6 | 16 | 5 | local sin parking; síntesis §5.1 |
| Z3 | 2×3.0+2×2.0 parking | 10 | 16 | 3 | R16-EU genérico; no IT F estricta ni Berlín |
| Z4 | 2×3.0+2×2.4 parking | 10.8 | 16 | 2.6 | R16-USPE candidato, no identidad G/F/V ni vereda útil PE acreditada |
| Z5 | 3×3.0 | 9 | 16 | 3.5 | 1+2, X carriles −3,0,+3 |
| Z6 | 4×3.0 | 12 | 16 | 2 | 2+2 compacto sin parking ni mediana; contexto acera útil |
| Z7 | 4×3.2+2×2.2 parking | 17.2 | 24 | 3.4 | colectora, adaptación contextual, no tripleta |
| Z8 | 6×3.2+2.0 mediana+2×2.2 parking | 25.6 | 32 | 3.2 | arterial/avenida, mediana ilustrativa no norma |
| Z9 | 8×3.2+2.0 mediana+2×2.2 parking | 32 | 40 | 4 | 4+4, justificar demanda, mediana ilustrativa |
| Z10 | 2×3.0 | 6 | 10 | 2 | gravel físico10/efectivo12, adaptación AIN no copia vanilla |
| Z11 | 2×3.0+2×1.8 bici C | 9.6 | 16 | 3.2 | banda no protegida; contexto regional y separación de pintura |
| Z12 | 2×3.0+2×2.0 parking | 10 | 24 | 7 | bici protegida en PW: ejemplo acera 2.5+bici 2+buffer 0.8+franja 1.7; cotas ilustrativas, validar interfaces y región; buffer 0.8 no universal |

PW se calcula (W−C)/2; si se requiere mínimo lateral distinto por lado, elegir PW común >= mayor requerimiento, asignar remanente con función justificada o franja libre explícita. C definida por Ground, laterales se detallan en cada lado. C máximo W8=5: 2×2.7 no cabe; 2×2.5 cabe justo pero no generalizable; W8 compartida bidir depende de evidencia (WF-05). W8 no prohíbe editor ni caso documentado. Todos los anchos de componentes nominales truncados 0.1 sin ajustar carril para llenar; posiciones y sumas no truncadas. P45 cotas locales (ciclo siempre Y0 según adenda posterior). No utilizar área residual como mobiliario sin huella, ancho útil y resguardo.

## 4. Combinaciones y casos especiales
Parking unilateral en C: eje puede atravesar una lane, calcular X, sin romper PW simétrico. En PW distinguir acera útil, franja libre, mobiliario/vegetación, bici y separación; C incluye calzada, parking, mediana, TWLTL visual, separadores, islas, bahías. Bici C/PW; mediana solo rectas; no sumar pintura ni repetir buffer incluido. Pistas convencionales IT sí, nuevas corsie diferidas; PE desvío posterior excluido funcionalmente. No confundir bus+bici con dos lanes coincidentes; requiere evidencia. Tranvía compartido Car,Tram observado, no suma ancho dos veces; BRT inter-estación, estación con/sin sobrepaso y plataforma diferentes; no generalizar puertas ni geometría. Paradas solo Ground, huella conservada derivados. Monorail X=0 conjunto, soporte según espacio, sin Slope/Tunnel, Doubledecker pilar opcional para mods. Superficie alternativa según familia/función; no duplicar solo por estética sin criterio WF-10. No aplicar coeficiente económico universal; WF-18 donante por nivel.

## 5. Ronda HITL (histórico v1.58; resuelta en §6)
- P66. ¿Aprobar W8 como módulo excepcional para acceso lento de sentido único y casos compartidos/peatonales documentados, sin generar 1+1 ordinaria? Recomendación sí; 2×2.5 excepcional solo evidencia contextual.
- P67. ¿Aprobar matriz funcional §2 como base de generación de candidatos, 16–40 ordinarios según necesidad y 48–64 condicionados, sin cuotas por módulo y sin limitar el editor? Recomendación sí. No fijar N/S/W ni IDs.
- P68. ¿Tratar parking bilateral/unilateral/sin parking, mediana y franjas laterales como variantes seleccionables con utilidad real, no cruzar todas con todas, y priorizar una variante base más alternativas funcionales justificadas por contexto? Recomendación sí; variantes visuales solo cuando distingan contenido útil, selección final WF-10.
- P69. ¿Distinguir en matriz Avenue/Boulevard por composición física (mediana o franjas paisajísticas relevantes) de jerarquía Arterial/Collector, permitiendo superposición de clasificación, sin exigir una mediana a toda avenida? Recomendación sí; evitar duplicar misma red por etiqueta.
- P70. ¿Incluir familias especializadas de transporte y acceso (bici, bus/taxi, BRT, tram, trolleybus, monorail, shared/peatonal) como filas condicionadas por evidencia y no como producto cartesiano con cada calle, con casos sin acreditación conservados como candidatos pendientes? Recomendación sí; no declarar rutas o permisos no demostrados.
- P71. ¿Aceptar el procedimiento de dimensionado y los ejercicios §3 como plantillas de cálculo, no como assets aprobados, dejando N/S/W para WF-12 y matriz/curación para WF-10? Recomendación sí; cada combinación debe justificar zona útil, módulo y perfil específico.

No se necesita otro volcado para esta ronda; si un candidato depende de capacidad nativa ausente, mantener pendiente en vez de inventar. WF-06 abierto, ninguna P66–P71 ratificada. No iniciar WF-07,09,12,10,11.

## 6. Resolución v1.59 (prevalece sobre estado histórico)
Usuario: P66 sí, contemplar uso con ciclovía o un sentido más estacionamiento a un lado; P67–P71 sí. Ver [resolución WF-06](../tickets/WF-06.md). La matriz y el procedimiento quedan ratificados, no los anchos concretos de carril ni los assets.

| Ejercicio adicional W8 | Desglose C (m) | C (m) | PW por lado (m) | Estado |
|---|---|---:|---:|---|
| Z13 | 3.0 motor + 1.8 bici unilateral | 4.8 | 1.6 | candidato aritmético, resguardos y acera útil según contexto |
| Z14 | 3.0 motor + 2.0 parking unilateral | 5.0 | 1.5 | candidato aritmético, parking según contexto |
| Contraste | 3.0 motor + 1.8 bici + 2.0 parking | 6.8 | 0.6 | incompatible con PW mínimo |

Ciclovía en C ilustrada; cualquier alternativa dentro de PW exige demostrar reparto lateral y espacio peatonal útil, conservando PW simétrico total. Estacionamiento en C. No se ratifica sentido de bici, ancho regional, protección, ni simultaneidad bici/parking. Elegir W16 si no cabe en W8 con requisitos aplicables; no reducir PW. Mantener excepción 1+1 contextual documentada y acceso compartido sin inventar lanes. No nueva extracción ni validación de juego. WF-06 cerrado.
