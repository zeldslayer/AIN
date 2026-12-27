# CONTRATO MODELO DOMINIO — revisión documental parcial

Fuente: INICIO_WF_UX_08.md, síntesis de decisiones ratificadas según traspaso. No es transcripción. Si surge conflicto con originales, registrar corrección y no resolver silenciosamente.

Cinco editores especializados, no cinco catálogos. Las cuatro divisiones originales se conservan. Family, AI y Shader son dimensiones independientes; Candidate, Revision, Variant y Production Record no sustituyen AS ni GeometryRevision. Aplicar W/HW/PW/C exclusivamente a Roads donde corresponda. Para Quays, Canals, Flood Walls y Fences definir magnitudes propias con evidencia; Half Width nativo no autoriza interpretar PW. WF-04 sigue autoridad de identidad. Los contratos se añaden al MODELO_DATOS histórico, no imponen DDL. No inventar valores de familia ni fórmulas.

## P01–52 (recuperación textual pendiente)
Cinco familias de editores; investigación BRB/TM y redes auxiliares. P23–24 Asymmetric Road: desigualdad de carriles de circulación por sentido; P25 Design Region y estilos regionales; P28 marcas longitudinales integradas en _d, IMT no obligatorio. Quays: Half Width actúa como Corner Radius según observación del usuario. Canals se comportan como networks, depresión del terreno; Quays/Canals shader Bridge, Flood Walls Basic según observación previa. Fences requieren evidencia. No convertir hipótesis en hechos.

## P53–64
53 conservar SPEC como base; 54 cinco editores especializados Roads, Quays, Flood Walls, Canals, Fences con modelos/cálculos/validadores propios, evitar condicionales dispersos; 55 cuatro divisiones del catálogo, auxiliares como familias; 56 contratos familia/AI antes de geometría no vial; 57 conservar 104 propuestas sin duplicidades; 58 WF-04 autoridad identidad/nombres, asistencia sin sustituir gramática; 59 conservar 32 tickets base y subdividir justificadamente; 60 propietarios transversales; 61 proteger AIN-03; 62 producción manual sin CRP/modelador/editor texturas; 63 conservar 97 US y 24 AT; 64 no reabrir 01/02 sin incompatibilidad.


## Complemento documental de decisiones originales

Fuente y ratificaciones: [cotejo P23–P195](COTEJO_P23_P195.md). Las precisiones de vigencia prevalecen sobre la propuesta histórica; no implican verificación técnica.

- P23: Reservar Asymmetric Road para la distribución desigual de carriles de circulación por sentido. **Precisión:** Conforme: reservar Asymmetric Road a carriles de circulación.
- P24: Utilizar descriptores específicos para estacionamientos, aceras, ciclovías, medianas y otros componentes asimétricos. **Precisión:** Ampliar síntesis: otros componentes requieren descriptores específicos, no definición Asymmetric Road.
- P25: Mantener independientes Design Region, Signage Style, Marking Style, Driving Side y Measurement System, con las definiciones anteriores. **Precisión:** Ampliar: cinco dimensiones independientes, no solo región y estilos.
- P26: Clasificar los recursos auxiliares tanto por su función como por su tipo nativo, incluyendo Props y Trees. **Precisión:** Añadir clasificación dual función/tipo nativo, incluidos Props y Trees.
- P27: Definir la geometría y producción de Embedded Buildings independientemente de su posterior asignación a Networks. **Precisión:** Añadir independencia de diseño/producción de Embedded Buildings y asignación.
- P28: Mantener las Markings como elementos de diseño, especificando su integración en _d para Vanilla Edition y excluyendo IMT como dependencia. **Precisión:** Conforme; P146 precisa marcas longitudinales.
- P29: ¿Incorporar Quays como familia independiente de AIN? **Precisión:** Conforme: familia independiente.
- P30: ¿Contemplar también Quays utilizadas como muros de contención en tierra, sin contacto con agua? **Precisión:** Corrección expresa 03599: Flood Walls AI propia y Canals; no Quays terrestres como categoría equivalente.
- P31: ¿Separar perfil geométrico, función y equipamiento? **Precisión:** Añadir separación perfil, función y equipamiento.
- P32: ¿Contemplar circulación peatonal y ciclista integrada? **Precisión:** Añadir circulación peatonal/ciclista condicionada a evidencia Vanilla.
- P33: ¿Contemplar Quays industriales con equipamiento portuario? **Precisión:** Añadir Quays industriales con equipamiento portuario.
- P34: ¿Mantener Flood Walls como familia diferenciada de Quays? **Precisión:** Conforme: Flood Walls independiente.
- P35: ¿Definir parámetros dimensionales específicos, sin heredar las restricciones de Roads? **Precisión:** Conforme: dimensiones específicas.
- P36: ¿Mantener Land Side y Water Side como referencias de orientación? **Precisión:** Añadir Land Side / Water Side.
- P37: ¿Investigar la compatibilidad nativa con terreno y agua antes de fijar dimensiones y variantes? **Precisión:** Conforme: investigación nativa previa.
- P38: ¿Asignar provisionalmente la familia a AIN-18, sin modificar AIN-03? **Precisión:** Asignación histórica provisional AIN-18; P183 separa contrato temprano y curaduría; no ampliar AIN-03.
- P39: Mantener Quays, Flood Walls y Canals como familias con contratos geométricos específicos. **Precisión:** Conforme: contratos geométricos específicos.
- P40: Clasificar Canals por perfil geométrico, función y acabado. **Precisión:** Añadir clasificación Canals por perfil, función y acabado.
- P41: Incorporar Terrain & Water Compatibility como categoría transversal de validación. **Precisión:** Añadir Terrain & Water Compatibility transversal.
- P42: Diferir la investigación detallada de las tres familias sin bloquear AIN-03. **Precisión:** Conforme: diferir detalle sin bloquear AIN-03.
- P43: Interpretar las propiedades nativas según la AI de cada Network. **Precisión:** Conforme: interpretación contextual AI.
- P44: Separar ancho nominal, ancho físico del Mesh y ancho funcional. **Precisión:** Añadir distinción ancho nominal, físico y funcional.
- P45: Interpretar Half Width como Corner Radius en Quays y como semiancho en Flood Walls y Canals. **Precisión:** Precisar Half Width: Corner Radius Quays; semiancho Flood Walls y Canals según decisión ratificada, sin generalizar W/HW/PW/C.
- P46: Conservar Pavement Width sin utilizarlo en cálculos de estas tres familias, salvo nueva evidencia. **Precisión:** Precisar PW conservado sin cálculo en las tres familias salvo evidencia nueva.
- P47: Mantener independientes Min Height, Water Block Offset y profundidad física del Mesh. **Precisión:** Añadir independencia Min Height, Water Block Offset y profundidad mesh.
- P48: Utilizar la igualdad entre Min Height y Water Block Offset como configuración sugerida de Canals, no como restricción obligatoria. **Precisión:** Añadir igualdad sugerida, no obligatoria, en Canals.
- P49: Utilizar Medium Canal como referencia de las transiciones nativas verificadas. **Precisión:** Añadir Medium Canal como referencia de transiciones observadas, no certificación nueva.
- P50: Adoptar Bridge Shader para Quays y Canals, y Basic Shader para Flood Walls, como perfiles de producción de referencia. **Precisión:** Conforme: perfiles shader de referencia, no exclusividad universal.
- P51: Incorporar Lanes de tipo Ferry en el modelo funcional de Canals. **Precisión:** Añadir Ferry Lanes en Canals.
- P52: Representar terreno, depresión y bloqueo de agua sin implementar simulación hidráulica. **Precisión:** Añadir representación de terreno, depresión y bloqueo agua; no simulación hidráulica.
- P53: Conservar SPEC-001 como base y ampliarla mediante revisión trazable, sin sustituirla.
- P54: Restringir las fórmulas W/HW/PW/C de US-015 al dominio vial correspondiente. **Precisión:** Conservar restricción W/HW/PW/C original además de corrección expresa: cinco editores con cálculos/lógica propios, evitar condicionales dispersos.
- P55: Mantener las cuatro divisiones existentes e incorporar Quays, Flood Walls y Canals como familias de Auxiliary Networks. **Precisión:** Conservar cuatro divisiones; Quays/Flood Walls/Canals en Auxiliary Networks; Fences según P54.
- P56: Definir los contratos comunes de familia y AI antes de implementar geometría y biblioteca no vial.
- P57: Conservar las 104 propuestas históricas, consolidándolas en requisitos sin duplicidades.
- P58: Mantener WF-04 como autoridad de identidad y nomenclatura, incorporando asistencia de nombres sin sustituir su gramática.
- P59: Mantener los 32 tickets como base y permitir subdivisiones justificadas tras consolidar los contratos.
- P60: Asignar un propietario explícito a las capacidades transversales de interfaz, edición y preferencias.
- P61: Aprobar la delimitación de AIN-03 indicada en §9.
- P62: Mantener la producción manual en CS1, sin convertir AIN en generador de CRP, modelador 3D o editor de texturas.
- P63: Conservar las 97 historias y los 24 AT originales como base trazable, ampliando o refinando los necesarios sin renumerarlos arbitrariamente.
- P64: No reabrir AIN-01 ni AIN-02 salvo que se identifique una incompatibilidad concreta que lo justifique.

## RI-11/S1.2 — condiciones explícitas de aceptación

Las obligaciones P058 conservan autoridad ratificada y se incorporan a los criterios correspondientes mediante [RI11_S1_2_CRITERIOS.md](RI11_S1_2_CRITERIOS.md). Este complemento documenta aceptación futura, no cumplimiento ni nueva obligación. Mantener precedencias, alcance y gates.


## RI-11/S1.6 — aplicación normativa vigente

Aplicar exclusivamente en el ámbito indicado; las formulaciones históricas incompatibles no son criterios operativos. Registro individual: `especificacion/ux/RI11_S1_6_PROPAGACION_VIGENTE.md`. No sustituye la consolidación S1.7 ni acredita pruebas de producto.

- **S16-02 (P30 → 03599 y P34–39):** Flood Walls y Canals son familias independientes de Quays, no Quays terrestres. HW conserva semántica P45 donde aplique; no inferir PW ni evidencia AI. Fences sigue quinto editor por P54.
- **S16-03 (US-015/031/032 → P54, P35–46):** W/HW/PW/C, W=2HW=C+2PW y proyección vial se aplican solo a Roads donde corresponda. Los auxiliares tienen contratos propios; preservar CA histórico, AIN-03 protegido y referencias sin extender alcance.
- **S16-04 (P38 → P183 y RAT-01):** Contrato temprano de familia/AI en S01; curaduría posterior en AIN-18. S02/S05 dependen de S01; 07B/C/D/E de S02/S05. No reasignar CA, no agregar aristas ni ejecutar.
