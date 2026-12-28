# R2 — infraestructura del cierre
Candidato inicial a71c750b5a8d3719853470067b0ada70f1418365, run 52402965688, job Windows 162095805558.
RED real: PQA entrada PASS, C01 86 lotes/386 registros/9 pendientes. Durante replay anidado el checkout de S01.5-plan falla:
```
error: unable to create file especificacion/ux/AIN_WF-UX-08_R3C_Contraste_Auxiliares_Recursos_Catalogo_Fichas.md: Filename too long
fatal: Could not reset index file to revision 'HEAD'.
```
Causa: acumulación de prefijos temporales de los worktrees históricos en Windows; no fallo de producto ni de legitimidad del registro. Corrección mínima: habilitar y verificar core.longpaths de Git en configuración local del runner Windows antes del replay. Worktrees comparten configuración Git; no editar ningún blob sellado ni acortar el conjunto de pruebas. GREEN exige CI exacta R2 en Windows y Ubuntu, no se atribuye anticipadamente. El candidato inicial y su CI conservados en rama separada. Esta corrección instrumental forma parte de PQA-01 de cierre autorizada; sin nueva decisión de producto.

## R3 — bytes Git
R2 dd2159e664b450be99f1d40867ea6850f3fd838a, run 52403547455, job Windows 162097797456: replay 371 y 110 pruebas PASS; F01 salida PASS. De los diez controles de cierre, test_exact_acceptance ERROR: fuente de autoridad, matriz revisada o evidencia alterada. Entrada PQA del mismo SHA validó las huellas Git correctas. La prueba leía bytes del checkout, potencialmente CRLF; se reproduce con checkout autocrlf=true y se cambia la lectura de fixture a git show HEAD:ruta, misma fuente cruda que la puerta. No normalizar, no relajar ninguna huella, no cambiar documentos de aceptación ni expectativas. R3 queda condicionado a CI exacta en ambos sistemas.

RED local reproducido en clon temporal con core.autocrlf=true: test_exact_acceptance ERROR, ValueError: fuente de autoridad, matriz revisada o evidencia alterada; 9 restantes ok. GREEN en el mismo clon con fixture leído de Git: 10/10 OK. Se modificó sólo el arnés; bytes del commit fuente intactos.
