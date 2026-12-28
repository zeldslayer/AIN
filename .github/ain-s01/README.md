# PQA-01 Git V3 DOC — candidato de ratificación AIN-S01
Base fija main 4b14d4bc2229e8568bd3cdb4ca4641c985d33415; árbol e82cc0a06282a688fdc149a124d3c08b62a0c15f. Perfil V1/V2 y workflow anterior conservados sin modificación. Este perfil se limita al overlay documental; no habilita ejecución ni fusión. El perfil de ejecución de S01 requiere autorización separada y fijar nueva base, lista de cambios, invariantes y fronteras ratificadas; véase contrato/plan.

Desde la rama:
```
git worktree add --detach ../ain-s01-base 4b14d4bc2229e8568bd3cdb4ca4641c985d33415
python -B .github/ain-s01/gate.py entrada --base-worktree ../ain-s01-base
python -B -m unittest discover -s .github/ain-s01 -p test_gate.py -v
python -B .github/ain-s01/gate.py salida --base-worktree ../ain-s01-base
```
Salida comprueba ascendencia, inventario exacto, modos, CRC, bytes Git y SHA-256 del overlay, revisión, 13 IDs de respuesta y C01 original completo (61 lotes/343 registros/0 pendientes); repite V2 histórico. --integrity-only no equivale a salida. CI de rama ejecuta también suites históricas V1/V2 en worktrees exactos. Baseline 49 producto / 45 documental / 8 V1 / 10 V2; se añaden 7 controles V3 DOC, no sustituyen suites previas. No se declaran resultados de CI hasta consultarlos. 
La aprobación previa quedó preservada en Issue #4 antes de respuesta; JSON C01 indexado retrospectivamente, sin afirmar presellado formal. Git conserva árbol y fuentes; respaldo independiente en PC no verificado. No retocar manifiesto ZIP histórico. No abrir PR a main con workflow V2 exclusivo sin plan de enrutamiento de CI revisado; no confundir candidato de planificación con producto.

Incidente V3-DOC-F01: Windows run 52296402674 falló al exportar .github/ain-cierre/README.md; Ubuntu pasó. Reproducción local con core.autocrlf=true: el ZIP devolvió bytes distintos al blob Git; nueva regresión falla antes de corregir. Se fija core.autocrlf=false y core.eol=lf en el comando Git, como en V2, sin normalizar los bytes ni rebajar el cotejo SHA. 7/7 local tras corrección. Nueva CI requerida.
