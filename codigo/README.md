# AIN Vanilla Edition — AIN-01

Primer incremento de producción. **AIN-01 cerrado en v1.79; no es el MVP completo.** Suite corregida y arranque nativo validados por el usuario en Windows. Ver `evidencia/v1.79-aceptacion.md`.

## Windows (PowerShell)
Desde esta carpeta, con Python de 64 bits instalado (3.13 como referencia inicial; 3.15.3 validado por el usuario):

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\iniciar_ain.cmd --db .\demo-sintetica.sqlite3
```

La instalación inicial requiere acceso a los paquetes o ruedas compatibles; el uso posterior es offline. Para catálogo personal, ejecutar `iniciar_ain.cmd` sin argumentos; usa `%LOCALAPPDATA%\AIN\catalog.sqlite3`, fuera del código. No mezclar la demo con datos reales. No hay instalador EXE en este ticket. PySide6/Qt 6.12.1 fue probado por el usuario; el rango de instalación original no se modifica ni se afirma validación de otras versiones. No se requiere Git para operar.

## Demo manual ampliada reproducible (referencia; aceptación mínima completada)
1. Seleccionar Roads; nombre `SYNTHETIC A`, motivo `fixture AIN-01`. Confirmar. Debe mostrar AS-000001, revisión 1, Propuesto (en BD nueva).
2. Cambiar nombre/código/región y W conocido: escribir `"8.0"` (comillas JSON para decimal exacto). Dato original conocido `0`, adaptación conocida `false`. Confirmar: AS idéntico, revisión 2.
3. Cambiar adaptación a conocido `null` (None nativo); confirmar. Luego desconocido y motivo, no aplicable y motivo, pendiente y motivo/candidato separado; confirmar cada vez. No es aprobación dimensional.
4. Cerrar y reabrir con la misma ruta. Consultar AS; comprobar revisión y campos. Confirmar sin cambios: no se crea revisión. Crear candidato Prop: no simula geometría vial. Verificar las cuatro divisiones sembradas.
5. Ejecutar suite; esperar 6 casos sin skip en un entorno Qt instalado. Informar versión Python/Qt, SO, salida y cualquier fallo de GUI. La prueba offscreen no sustituye el arranque en Windows.

Migración: `iniciar_ain.cmd --db ruta.sqlite3 --migrate` solo acepta esquema sintético v1; genera copia `.bak` antes de alterar a v2. No abrir base de versión anterior mediante migración automática. La fixture v1 se fabrica en pruebas; no existía un catálogo anterior real.

## Límites y decisiones físicas
- AS secuencial global por catálogo maestro, retiro lógico, revisión confirmada inmutable desde API; sin historial de pulsaciones. No hay sincronización entre copias de la BD.
- SQL relacional mínimo para identidad/división/revisión y referencias de publicación históricas. Payload de revisión JSON interno, no formato de intercambio; decimales textuales. Geometría/referencias originales preservadas, aún sin editor, cálculo ni entidades de evidencia normalizadas. Referencias históricas de publicación solo se consultan, no se crea ni valida publicación. Códigos y regiones manuales de borrador, sin generar alias ni acreditar perfiles.
- Casos de uso `Catalog.create`, `confirm`, `get`, `retire`, `active`, `publication_references`, `migrate` y flujo GUI: fronteras de prueba de SPEC-001 §5. Sin servidor, Excel maestro, módulos de AIN-02 o siguientes, reglas dimensionales, catálogo real ni certificación CS1.
- Python 3.13.5 / SQLite 3.46.1 ejecutados en Linux. Qt no disponible; instalación falló. Dependencia de Qt `>=6.8,<7`; versión 6.12.1 validada en Windows según evidencia v1.79. El entorno de desarrollo no dispone de subagentes separados; revisión propia en dos ejes, no independiente. Los ciclos iniciales red/green y el lote de persistencia/migración están documentados (no TDD estrictamente de un caso por ciclo en el último lote).

## Revalidación v1.78 (procedimiento histórico, completado en v1.79)
Repetir los seis casos en Windows. Si ya existe un entorno con Qt que funciona, puede reutilizarse ejecutando su Python desde esta carpeta; no hace falta instalar otro para comprobar el arreglo. Registrar versiones con:

```powershell
.\.venv\Scripts\python.exe -c "import sys, sqlite3, platform, PySide6; from PySide6.QtCore import qVersion; print(sys.version); print(platform.platform()); print('SQLite', sqlite3.sqlite_version); print('PySide6', PySide6.__version__); print('Qt', qVersion())"
.\.venv\Scripts\python.exe -W always::ResourceWarning -m unittest discover -s tests -v
```

Python 3.13 sigue como referencia inicial; el entorno Windows efectivamente probado es Python 3.15.3 / PySide6 6.12.1. No se modifica el rango de dependencias en este cierre. Para la demo usar BD sintética nueva y conservar cualquier BD existente. Ver `evidencia/v1.78-windows.md`.

## Aceptación v1.79
La suite corregida obtuvo 6/6 OK en Windows, sin ResourceWarning; la aplicación arrancó y el usuario confirmó las ocho comprobaciones manuales del flujo mínimo. Véase [registro](evidencia/v1.79-aceptacion.md). El recorrido ampliado anterior sigue disponible como regresión opcional; no se afirma ejecución manual de sus variantes adicionales. No se inicia AIN-02.

## AIN-02 v1.80 — evidencia y medidas exactas (en curso)
La última adenda prevalece sobre las instrucciones históricas. AIN-01 cerrado. AIN-02 implementado en núcleo y GUI escrita, pendiente de ejecución Qt/Windows. No AIN-03. No se cambia DDL v2: se añade campo opcional `evidence` a cada revisión; las anteriores sin el campo siguen siendo legibles. No usar una versión antigua para abrir revisiones nuevas con evidencia. Antes de usar catálogo real, hacer copia con aplicación cerrada; usar BD sintética separada en esta demo. No es necesario reinstalar PySide6 si el entorno v1.79 funciona. Desde `codigo` de v1.80, usar el Python de ese entorno previo (ajustar ruta) o crear un venv e instalar requirements.txt:

```powershell
$py = '..\..\ARN_Traspaso_v1.77\codigo\.venv\Scripts\python.exe'
& $py -W always::ResourceWarning -m unittest discover -s tests -v
& $py -m ain --db .\demo-v180.sqlite3
```

El ejemplo supone carpetas v1.77 y v1.80 hermanas; si ya tienes `.venv` en la carpeta actual usa `$py = '.\.venv\Scripts\python.exe'`. Esperar 10/10 OK en Windows con Qt, sin skip ni ResourceWarning. La suite Linux v1.80 solo ejecutó 8/10. No ejecutar desde la carpeta antigua: los módulos nuevos no estarían en la ruta de importación.

### Demo manual AIN-02
1. Con BD nueva, Roads, nombre `SYNTHETIC AIN-02`, procedencia `fixture no normativa`. Abrir «Evidencia y medidas exactas (0)», añadir medida. Campos: referencia `fixture:IT-01`, documento `Fuente sintética IT (no normativa)`, edición `demo 1`, página/tabla `p. 2 / tabla A`, ámbito `IT hipotético`, fecha de consulta `2026-12-09`, original `3.750`, unidad m, significado ancho neto, contexto `Carril hipotético`, motivo `Fixture P13`, mínimo documentado `3.75` (solo hipotético). Activar ancho nominal positivo, seleccionar truncamiento, no donante. Aceptar medida. Ver original 3.750 m, exacto 3.75 m, AIN 3.7 m, diagnóstico submínimo y conformidad regional no acreditada.
2. Añadir medida `1.25` m con igual fuente sintética, contexto `Ancho lateral hipotético`, mínimo `1.25`, ancho nominal/truncamiento. Ver AIN 1.2 m. La prueba de dominio comprueba suma de dos anchos 2.4 m, X y derivados exactos; no hay editor Ground todavía.
3. Añadir observación `12.00` ft, contexto `Donante sintético`, sin mínimo ni manual, desmarcar ancho nominal, marcar donante, sin adaptación. Ver original 12.00 ft, exacto 3.6576 m, nominal No aplica. No truncar cota vertical ni donante.
4. Aplicar al borrador, confirmar revisión; comprobar AS y revisión 1 (BD nueva), Propuesto. Cerrar y reabrir misma BD, consultar AS; verificar medidas, fuente, motivo, diagnósticos y precisión original.
5. Editar medida 3.750: método deliberada, nominal manual `3.8`, motivo `alternativa sintética`; aplicar al borrador y confirmar. AS idéntico, revisión 2, original intacto, 3.8 m, no acreditar conformidad regional. Confirmar sin cambios: no aumenta revisión.
6. Abrir evidencia, quitar una medida y pulsar Cancelar; confirmar sin cambios. Comprobar que no se borró la medida ni se creó revisión adicional. Cerrar/reabrir y consultar AS de nuevo. Informar los 6 pasos, captura opcional y salida de pruebas. No usar estos valores como normativa IT real.

### Concreciones físicas y limitaciones
- Decimal textual de entrada (punto decimal, sin exponente), cálculo racional exacto con denominador de factores 2 y 5, salida decimal textual sin redondeo. Unidades m/cm/mm/ft/in. Se preserva la grafía original; nominal derivado de método explícito, el mínimo opcional se declara en la misma unidad/semántica/contexto de fuente. No se verifica automáticamente fuente ni norma. Para una medida desconocida no inventar cero: usar estados AIN-01 o dejar sin registro.
- Fuente embebida por medida y revisión (referencia estable manual), no biblioteca global ni normalización anticipada; edición crea revisión, cancelar no escribe. Los cálculos no son una segunda autoridad. `derive_widths` y `calculated_pw` son aritmética de AT-01/US-016, no editor ni validación geométrica AIN-03.
- No integración de las medidas con el editor Ground ni catálogo regional. No se modifican tablas SQLite, dependencias, migración v1, casos de uso ni reglas de promoción. Ver `evidencia/v1.80-revision.md`.

## v1.81 — aceptación manual AIN-02 registrada
El usuario confirmó las seis comprobaciones de la demo el 2026-12-14. No se requiere repetirla si no cambia el código. Falta acreditar la suite Windows 10/10; la suite Linux repetida obtuvo 8 OK, 2 omitidas por falta de Qt. El código y las pruebas son idénticos a v1.80. Desde `codigo` de v1.80 o v1.81, con el Python del entorno Qt funcional (ajustar ruta si es necesario):

```powershell
$py = '..\..\ARN_Traspaso_v1.77\codigo\.venv\Scripts\python.exe'
& $py -W always::ResourceWarning -m unittest discover -s tests -v 2>&1 | Tee-Object -FilePath .\AIN-02-Windows.txt
```

Si el entorno virtual reside en esta misma carpeta, usar `$py = '.\.venv\Scripts\python.exe'`. Adjuntar el TXT o pegar la salida íntegra: deben figurar los diez casos y `OK` sin skip ni ResourceWarning de SQLite. Los avisos Qt no se consideran errores por sí solos. Ver `evidencia/v1.81-aceptacion-manual.md`. AIN-02 permanece en curso y AIN-03 no se inicia.

## Adenda v1.82 — cierre AIN-02
AIN-02 cerrado el 2026-12-15 por aceptación expresa: demo 6/6 y suite Windows 10/10 en 0.321 s, sin skips, fallos ni ResourceWarning. AT-01 local satisfecho; integrado pendiente AIN-03/32. AT-14 integrado pendiente AIN-27/29/32; AT-13/24 no completos. AIN-01 y AIN-02 cerrados; 30 sin iniciar. AIN-03 es la frontera siguiente; el usuario ha pedido continuar tras el cierre, pero todavía no se ha iniciado su implementación. No iniciar AIN-04 ni posteriores. Código y pruebas intactos. Evidencia Windows aportada por el usuario, no ejecución independiente.


## Actualización v1.84 (prevalece sobre notas anteriores)
v1.84 parcial — AIN-03 en curso exclusivamente. Ciclos RED/GREEN 02 (partición y diagnósticos), 03 (edición por índice y serialización), 04 (revisión SQLite y evidencia) aprobados. Linux: 12 aprobadas, 2 omitidas Qt, 0 fallos. Pendientes inserción explícita por zona, diagnósticos completos, Qt, revisión y aceptación Windows. AT integrados pendientes. AIN-01/02 cerrados; 29 sin iniciar. No iniciar AIN-04 ni posteriores.


## Actualización v1.96 (prevalece sobre notas anteriores)
AIN-03 único autorizado. Windows v1.95: 25/25 OK, 0.609 s, evidencia aportada por usuario; ciclos 10–13 GREEN posterior sin RED histórico. Revisión estática parcial documentada en codigo/evidencia/v1.96-revision.md: falta consulta GUI del desglose por zona, clic real no cubierto, riesgos de representación extrema y accesibilidad. Protocolo preliminar en v1.96-demo.md. Código y pruebas intactos; próxima iteración corregir desglose y validar, luego aceptación expresa. AIN-01/02 cerrados, 29 sin iniciar, AT integrados pendientes. No iniciar AIN-04.
