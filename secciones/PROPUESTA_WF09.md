# Secciones por elevación — WF-09 (propuesta HITL v1.62)

## 1. Autoridad y alcance
Base v1.61, CONTEXTO, WF-05/06/07/08/19/20/38/39, FLUJO_WF20 §§14–18. P1–P78 no se reabren. C Ground autoritativa, proyección automática a niveles existentes; PW simétrico local, preview opcional; C=2(HW−PW), W=C+2PW, W8–64 para carreteras. Ground/Slope PW≥1.5, autopista Ground/Slope PW1.5 grava; no mínimo 1.5 E/B/T, PW=0 no acreditado. Parking C, TWLTL visual, ciclovía Y=0, bordillo ordinario h=.15, carretera sin bordillo Y=0. Árboles/césped suprimidos dentro de network en derivados; conservar huella C. Paradas solo G; andenes/bahías conservan huella y función de circulación no se inventa. Monorail X=0, E/B condicionados, no S/T; gravel G, E/B madera candidata de baja capacidad u otras superficies documentadas, S/T excepcionales. Auxiliares independientes un nivel. No nuevo volcado imprescindible ni pruebas.

## 2. Cotejo directo (addons.zip, NetInfo_Master_v2.tsv)
761 registros. Orígenes con EnableZoning True/False y referencia de nivel resoluble por PrefabName; no contar como assets únicos. Diferencia C calculada de W−2PW, tolerancia 1e−5 m. E: 169 referencias/104 destinos/37 cambios C; B: 160/96/29; S: 112/59/37; T: 112/59/37. Distinto universo de WF-38/39 (todas las redes). PW<1.5: Industry Highway Elevated y Industry Highway 01 Bridge (.6), Asymmetric Highway Slope y Tunnel (1.4); Slope no cumple regla AIN, no cambiar dato fuente. Sin prueba PW=0.

| Origen | G W/PW | E | B | S | T |
|---|---|---|---|---|---|
| Basic Road | 16/3 | 12/3 | 12/3 | 16/5 | 16/5 |
| Basic Road Bicycle | 16/3 | 16/3 | 16/3 | 16/5 | 16/5 |
| Medium Road | 32/4.8 | 28/5.8 | 28/5.8 | 32/6.8 | 32/5.8 |
| Large Road | 32/5 | 28/5.8 | 28/5.8 | 32/7 | 32/5 |
| Highway | 22/2 | 22/2 | 22/2 | 22/2 | 22/2 |
| HighwayRamp | 12/2 | 12/2 | 12/2 | 12/2 | 12/2 |
| Asymmetric Highway | 20.8/1.4 | 22/2 | 22/2 | 20.8/1.4 | 20.8/1.4 |
| Gravel Road | 10/1.875 | 10/1.875 | 10/1.875 | — | — |
| Medium Road Tram | 32/4.8 | 32/4.8 | 32/4.8 | 32/4.8 | 32/4.8 |

## 3. Matriz de composición candidata
| Nivel | PW y laterales | Estructura |
|---|---|---|
| G | modular si zonable, grava autopista; composición autoritativa | terreno; paradas donde proceda |
| E | PW local; superficie dura, aceras/ciclo compatibles, protección lateral cuando corresponde | tablero, canto, cabezal, pilares; no imponer un tipo |
| B | PW local, borde/protección, continuidad de funciones | viga/losa, arco, pórtico o suspensión según evidencia/utilidad, sin geometría aprobada |
| S | PW≥1.5; autopista PW1.5; trinchera/talud/muro según caso | transición, nodo/segmento, portal, drenaje visual candidato |
| T | PW local; resguardos, acera funcional o pasillo técnico según caso, sin equivalencia automática | envolvente, muro, techo, gálibo independiente de campos brutos |

Dimensionamiento: PW≥max(0,(8−C)/2) y ≤(64−C)/2, PW<HW, más mínimos locales y cabida física/funcional. PW=0 matemáticamente posible solo si demás condiciones, no certificado. Ejemplos aritméticos, no medidas aprobadas: C10 G PW3 W16; E/B PW2 W14; S PW3 W16; T PW2 W14; autopista ES 2+2 C24 G/S PW1.5 W27, E/B PW.8 W25.6, T PW1.2 W26.4. W8 C5 exige PW≥1.5 incluso E/B/T por límite W8. No sacrificar aceras/ciclovías por cumplir ejemplo. Piers y portal: ver WF-38/39; bounds y offsets brutos no son dimensiones libres. Double Length no Doubledecker.

## 4. Ronda P79–P86 (pendiente; sí acepta la recomendación)
- P79: modularidad de zoning solo G zonable, derivados W=C+2PW local sin redondear a múltiplos de 8; W8–64 todos los niveles viales y conexión condicionada. Distinguir W efectivo gravel, no trasladarlo a derivados. Sí recomendado.
- P80: confirmar interpretación pendiente del PW autopista: grava fija PW1.5 solo G/S; E/B/T PW según función/material/protección, no forzar grava ni mínimo 1.5 ni asumir cero. Sí recomendado.
- P81: adaptar PW conservando funciones de circulación compatibles (peatón/ciclo, también transporte), reservar ancho útil y protección, reemplazar mobiliario/vegetación no funcional según nivel; si no cabe o no acreditado, diagnóstico/no habilitar nivel, no borrar lane ni moverlo a C automáticamente. Parking C se conserva según regla; no certificar su comportamiento en derivados. Sí recomendado.
- P82: Elevated y Bridge pueden compartir sección útil, pero cada uno admite estructura/material y protecciones propios; no exigir puente de suspensión ni modelo distinto si reutilización justificada. Bordes expuestos requieren solución de protección compatible, no sustituir por IMT como garantía funcional. Canto/gálibo bajo tablero separados de W. Sí recomendado.
- P83: biblioteca de apoyos: central, pareados/laterales, pórtico, cabezal, estribo como candidatos; apoyo según espacio y nivel, con/sin middle/alternativas solo si acreditado. Mantener pilar Doubledecker básico opcional, separado del monorail y de Double Length; no aprobar cotas ni colisión. Sí recomendado.
- P84: Slope: trinchera abierta con talud/muro, portal simple/doble o separado según topología, distinguir parte de red/nodo/segmento de auxiliar; registrar geometría longitudinal y transversal independientemente, sin pendiente ni gálibo universal. Sí recomendado.
- P85: Tunnel: distinguir resguardo/pasillo técnico de lane peatonal funcional, mantener modos compatibles, techo/espesor/paredes/equipamiento y gálibo libre por familia, sin deducirlo de m_maxHeight ni forzar carril adicional. Sí recomendado.
- P86: matriz de aplicabilidad por nivel y transición explícita: G-E/B, G-S-T cuando proceda, E/B entre sí solo con compatibilidad; registrar extremos, diferencias W/PW, continuidad de carriles, barrera y soporte, no presuponer transición por C igual. Si no hay solución, nivel no habilitado o pendiente; no generar cinco por defecto. Sí recomendado.

No ratificar variantes, medidas, N/S/W, nueva fase de pruebas, catálogo ni DDL. WF-09 abierto HITL. Pendiente respuesta usuario.

## 5. Ratificación v1.63 (prevalece sobre §§1, 3 y 4)
Fuente: respuesta expresa del usuario (sí a P79–P86, precisiones P80/P82/P84). Prevalece sobre propuestas y reglas históricas incompatibles.
- P79: modularidad de 8 m exclusivamente Ground zonable, excepción gravel vigente. Derivados con W exacto, W8–64 en todos los niveles viales; C Ground autoritativa, PW local simétrico, W=C+2PW.
- P80: separar ancho de superficie. PW de autopista fijo 1.5 m por lado en Ground y Slope; grava predeterminada solo Ground. En Elevated, Bridge y Slope, PW predeterminado `pavement` (textura del Map Theme), no textura de hormigón fija. E/B/T sin mínimo universal 1.5; Tunnel material según diseño; PW=0 no acreditado. No cambiar datos nativos ni superficies específicas justificadas de otros componentes.
- P81: conservar funciones compatibles de aceras/ciclovías y demás circulación, adaptar laterales, protecciones y anchos útiles; si no cabe, diagnóstico/no habilitar. Parking en C; paradas exclusivamente Ground, huella conservada. No validar comportamiento por geometría.
- P82: E/B pueden compartir sección útil; considerar cables, arcos o similares dependiendo del ancho. Complemento recomendado no ratificado como umbral: luz longitudinal, apoyos y espacio libre. No fijar cotas ni seleccionar por ancho exclusivamente; protección de borde y gálibos independientes.
- P83: biblioteca de apoyos centrales, pareados, pórticos, cabezal y estribos; pilar Doubledecker básico opcional, superposición funcional mediante mods; no confundir Double Length. Sin medidas ni colisiones validadas.
- P84: Slope debe ser trinchera con muros laterales debido al comportamiento del juego; los demás elementos se adaptan a esta base. No admitir talud como sustitución de muros; portales simples/dobles/separados condicionados a compatibilidad, distinguir auxiliares de elementos integrados. Sin pendiente, longitud o gálibo universal.
- P85: distinguir pasillo técnico de acera funcional en Tunnel, preservar modos compatibles; paredes, techo, altura libre e instalaciones independientes de campos brutos.
- P86: matriz de aplicabilidad y continuidad por familia y nivel; no exigir cinco niveles. Registrar extremos, W/PW, continuidad funcional, barreras, apoyos y conexiones; C igual no garantiza nodo compatible.
Cierre de decisión HITL, no validación CS1, no cotas estructurales, N/S/W, catálogo, DDL ni implementación. WF-10 conserva WF-12 como único bloqueo abierto; WF-11 espera WF-10.
