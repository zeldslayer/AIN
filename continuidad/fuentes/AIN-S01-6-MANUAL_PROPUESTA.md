# S01.6 — validación manual real (no acreditada)
Base funcional exacta: c1a053e28460d76258399a7b2ad83ac80bc8ccc1; candidato documental S01.6 contiene los mismos blobs de codigo. No abrir una base de producción ni migrarla. Usar la consola en Windows y un worktree aislado, con el Python de D:\APPS\AIN\codigo\.venv\Scripts\python.exe (PySide6 instalado). El lanzador crea siete candidatos sintéticos y una base temporal que elimina al finalizar; la evidencia queda aparte. No certifica CS1 ni declara PASS.

## T04-09 (obligatorio)
1. En la ventana abierta, F9 solicita 1100×650 del área cliente y captura. Revisar mediciones.jsonl: client y central, logical_dpi, dpr, fuente, commit y platform=windows. No confundir píxeles lógicos Qt con el marco externo; reportar escala Windows (Configuración > Pantalla).
2. En Contrato consultado elegir Roads, Quays, Flood Walls, Canals, Fences y Sin contrato seleccionado. F9 en cada uno (seis capturas); si falla el tamaño, registrar FAIL, no forzar el resultado. Revisar títulos, campos, botones, diagnóstico de aplicabilidad/editor y selector desplegado; no recortes ni controles inaccesibles. Capturar también menú desplegado con captura de pantalla Windows si F8 no funciona con el menú abierto.
3. En AS-000001, editar Nombre y Código sin confirmar; editar Ground (Calzada 8 → 9, aplicar al borrador). Alternar los seis contextos, volver a Roads; comprobar AS/revisión, nombre, código, W derivado y Ground persistentes en borrador, sin revisión nueva. Ampliar y reducir la ventana; F8 captura el tamaño real; repetir F9. Si una dimensión mínima impide 1100×650, FAIL aun si se lee todo. No es PASS si se usa 1100×711.
4. Criterio: 1100×650 efectivo por cada contexto, controles y etiquetas comprensibles/accesibles, menú identificable, redimensionado y estado conservado. Enviar mediciones.jsonl, seis capturas y capturas de redimensionado/menú, escala Windows, resultado PASS/FAIL y observaciones. Una captura o la mera presencia visual no certifican todas las condiciones.

## Validaciones candidatas VM-S01.01–08 (contrato aprobado; no nuevas prestaciones)
- VM-S01.01: en División distinguir Roads, Auxiliary Networks, Props, Decals y cinco contratos en selector, más neutral; consultar AS-000002–000007 sin reclasificar. PASS/FAIL.
- VM-S01.02: alternar contexto del AS-000001 con borrador sin confirmar; identidad/revisión intactas. PASS/FAIL.
- VM-S01.03: AI y shader independientes y desconocido explícito: consultar el registro sintético del lanzador; la comprobación completa de edición independiente es de API cubierta por CA03, no existe editor AI/shader autorizado en esta UI. Reportar lo que se puede observar, o NO_OBSERVABLE_UI (no inventar PASS visual).
- VM-S01.04: Quays HW Corner Radius, PW sólo dato original; Flood Walls/Canals semiancho; Fences desconocido; no fórmula vial en auxiliares. PASS/FAIL.
- VM-S01.05: volver a Roads y revisar Ground, W derivado, diagnóstico y conservación del borrador (no alterar reglas). PASS/FAIL.
- VM-S01.06: sólo en base temporal, confirmar AS-000001 explícitamente y reabrir; comprobar identidad y nueva revisión, geometría y referencias. La preservación de revisión anterior/evidencia se demuestra por API CA02/04/10; reportar NO_OBSERVABLE_UI para lo no visible, no fingir comprobación manual de historial.
- VM-S01.07: auxiliares indican editor no disponible, no muestran generación de variantes ni geometría ficticia; declaración de variantes corresponde al dominio (CA08). PASS/FAIL para lo visual, NO_OBSERVABLE_UI si se pide verificar declaraciones de dominio.
- VM-S01.08: reducir y ampliar; sin recortes ni pérdida de estado. Comparte evidencia con T04-09. PASS/FAIL.

Una limitación de observabilidad no es fallo de producto ni nueva autorización de editor; conservar distinción de alcance. Las ocho VM son candidatas de la matriz ratificada, pendientes hasta evidencia/disposición explícita. T04-09 no se sustituye por CI offscreen.
