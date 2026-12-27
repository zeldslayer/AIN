# WF-INFRA-01-CI — perfil Git V1
Estado: candidato de infraestructura. AIN-03 abierto. AIN-04 no iniciado. No integrar main ni etiquetar hasta aprobación expresa del propietario.

Punto fijo: commit 58f386cacf07464d3ae6057db85c3256a1298756, árbol cad784b66cd0f933dd127a47324781cefcb65b93, SHA-256 ZIP 6ddde47bcfeea12b372d74c038a0ba19ebb70807d3247e3061948848ae1769a9. El árbol original de 1051 archivos, el manifiesto y las pruebas permanecen byte a byte idénticos. El perfil adicional admite diez rutas nuevas, no un prefijo libre.

## Puerta
- GitHub Actions ejecuta Linux y Windows con Python 3.12, PySide6 Essentials 6.12.1 (versión de regresión local; Windows CI no equivale a la validación manual nativa). Acciones oficiales fijadas por SHA; token de solo lectura, sin persistencia de credenciales ni secretos añadidos.
- Cada job comprueba la ascendencia de base y ejecuta las ocho regresiones del gate. El gate compara el **candidato**, no solo la base, contra el árbol fijo; rechaza alteraciones, faltantes, extras y modos distintos. Verifica la exportación Git contra hashes Git y SHA-256.
- PQA-01 entrada histórica ejecutada en copia limpia que contiene exclusivamente los 1051 archivos comprobados; después el nuevo C01 se incorpora a esa copia y se ejecuta el verificador acumulativo original, 59 lotes/328 IDs/0 pendientes. Los archivos nuevos no se pasan por el manifiesto histórico; quedan en el perfil Git y el registro de cambios. El gate es la salida del perfil Git, no una afirmación de ejecución de PQA-01 salida ZIP en GitHub: los bytes del ZIP F02 anterior no están en GitHub y no se pueden regenerar con su hash original. La salida ZIP histórica se vuelve a ejecutar localmente con ambos originales.
- V1 es específico del bootstrap: cualquier cambio de producto posterior falla de forma deliberada. Para AIN-03 u otros tickets se requiere perfil sucesor autorizado con diff, C01, pruebas y manifestación explícita de cambios. No modificar V1 para evitar un FAIL.
- El modo --integrity-only se reserva a pruebas del gate, no a aceptación.
- Advertencias Qt F03 preservadas. No se suprimen.

## Fusión controlada (CI05–CI07)
No hacer público el repositorio. main no está protegida en la auditoría; la API de rulesets rechazó la consulta por plan. No se declara protección automática. Si es factible, configurar branch protection con PQA (ubuntu-latest) y PQA (windows-latest) requeridos, sin bypass. Si no, propuesta de control manual: solicitar aprobación literal del propietario para el SHA exacto; revisar que main conserve 3d9641d1e1cf1e54cf1c89fb4f16b9a1a57cee61, el PR no haya divergido y los dos jobs del mismo head sean exitosos, revisar diff del overlay, usar merge commit para preservar el checkpoint importado (no squash/rebase), verificar árbol post-merge y solo entonces etiquetar v1.103.4 en el commit de importación original. Si cambia una precondición, detener. La aprobación CI01–CI07 NO autoriza la integración final. No se inicia AIN-04.

## Incidente CI-F01 (primer commit d4efb1f)
Linux: job 161361484978, imports Qt fallaron por libEGL.so.1 ausente; 28 errores, no fallo de aserciones de producto. Corrección: bibliotecas Qt/GL del sistema y preflight QApplication offscreen.
Windows: job 161361485227, dos pruebas del gate fallaron por conversión CRLF durante git archive. Reproducido localmente con core.autocrlf=true; prueba nueva falla por bytes de README de infraestructura. Corrección: imponer core.autocrlf=false y core.eol=lf solo en procesos Git del gate, sin tocar configuración del usuario ni desactivar la validación de bytes. No se modifica el producto ni se omiten pruebas. Las primeras ejecuciones fallidas quedan disponibles en Actions.
