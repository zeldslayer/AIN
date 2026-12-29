# WF-INFRA-01-F02 — plan candidato de actualización de dependencias CI

2026-12-29 Lima. Propietario autoriza planificar sin ejecutar y acepta reserva técnica Node.js, [fuente literal](../../continuidad/fuentes/AIN-S02-2-V2-PLAN-R1_RESPUESTA.md). Estado: PLANIFICADO / EJECUCIÓN NO AUTORIZADA.

## Diagnóstico documental y restricción

Evidencia: [CI 52566729545](https://github.com/zeldslayer/AIN/actions/runs/52566729545), jobs Windows 162647884150 y Ubuntu 162647884769, ambos PASS completo 544, advertencia de deprecación al final. Las acciones checkout@11d5960a326750d5838078e36cf38b85af677262 y setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 declaran Node 20 y el runner las ejecuta en Node 24. No es fallo Python ni invalida PQA. No se ha aplicado una corrección ni reproducido un fallo funcional. El aviso se mantiene como reserva técnica no bloqueante para el checkpoint certificado, no B01–B05.

Autoridad externa consultada el 2026-12-29:
- [GitHub: deprecación Node 20](https://github.blog/changelog/2025-09-19-deprecation-of-node-20-on-github-actions-runners/): Node 24 predeterminado desde 16 de junio de 2026, retirada de Node 20 el 23 de septiembre de 2026.
- [Metadatos GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/metadata-syntax#runsusing-for-javascript-actions): runtime soportado declarado por acción en runs.using; documentación vigente describe node24, no node26. Instalar Node vía PATH o setup-node no cambia el runtime interno de checkout/setup-python.
- [Node 26.15.1 LTS (Lithium, 17 de diciembre de 2026)](https://nodejs.org/en/blog/release/v26.15.1); [aviso JSON.parse](https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability): 26.15.1 corrige vulnerabilidad de las versiones previas de 26.x; las líneas 22/24 no están afectadas por ese defecto concreto. [Ciclo LTS](https://nodejs.org/en/about/previous-releases): tanto 24 como 26 son LTS.
- [checkout changelog](https://github.com/actions/checkout/blob/main/CHANGELOG.md): soporte Node 24 desde v5; [setup-python README](https://github.com/actions/setup-python): soporte desde v6. Seleccionar las versiones oficiales estables y verificar action.yml, release, SHA y runners en la fecha de ejecución; no se fijan aún versiones/SHAs nuevos.

Preferencia del propietario: Node 26.15.1 como referencia objetivo futura (o parche LTS de seguridad posterior cuando corresponda), para procesos que realmente requieran Node. No imponer 26 a acciones externas que solo declaran node24, no instalar Node en el pipeline Python sin necesidad, no falsear runs.using, no usar bypass de seguridad ni modificar acciones de terceros. Migración a runtime node26 condicionada a soporte oficial de GitHub y de ambas acciones; entretanto, recomendación de actualizar a acciones mantenidas que declaren node24 de forma nativa. Se diferencia propuesta de ejecución: no hay ratificación de una versión concreta para checkout o setup-python.

## Plan futuro (candidato; ninguna fila ejecutada)

| ID | Trabajo | Criterio observable |
|---|---|---|
| F02.1 | Fijar base autorizada y enumerar workflows/pines, versiones y avisos | Inventario exacto; logs preexistentes, 544 controles como mínimo (o sucesor vigente), main y PR protegidos |
| F02.2 | Consultar versiones oficiales, seguridad, action.yml, SHA completo y matriz runner/OS | Selección compatible con runtime soportado; registrar preferencia 26.15.1 y condición de migración node26; excluir referencias mutables |
| F02.3 | Diseñar comprobaciones de regresión de rutas, permisos, aislamiento y pines | No relajar branch protection, no usar Node 20/bypass, no eliminar tests históricos; verificar detección del aviso sin falsos positivos |
| F02.4 | Actualizar exclusivamente referencias autorizadas en workflow activo con perfil sucesor | Diff mínimo de infraestructura, preservar gates históricos, Python, Qt, checkout aislado, permisos y rutas; si protección/diff necesita excepción, detener y solicitar aprobación |
| F02.5 | Ejecutar PQA-01 bilateral y revisar logs | PASS 544 (o sucesor vigente) en Windows y Ubuntu, cero avisos Node 20 en acciones activas actualizadas; distinguir avisos de otros orígenes |
| F02.6 | Code Review, C01, test de regresión y evidencia del cambio | Ambos ejes PASS; registrar versiones/SHAs exactos, resultados y riesgos; historial y B01–B05 intactos |
| F02.7 | Cierre documental tras confirmación bilateral | Reserva CI cerrada solo si criterio F02.5 probado; si runner aún solo node24, registrar condición futura node26 sin fingir resolución de todo ciclo; ninguna fusión automática |

Dependencias: autorización expresa de ejecución F02 sobre base certificada y selección de compatibilidad oficial. No ejecutar plan, no crear rama de implementación F02, no modificar referencias ni protecciones ahora. No sustituye los cortes V2, no inicia V2.1, no fusiona PR #9 ni inicia S02.3/AIN-S04/AIN-04.
