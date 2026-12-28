# PQA-01 Git V3 DOC PR — preparación del PR AIN-S01
Base aprobada del overlay: f4e013ba0104d309c8e1e661ca2812ff278c54b7 / b22718d2975222c2d564a5e55d21cce1f7ac8fe8; main fijo 4b14d4bc2229e8568bd3cdb4ca4641c985d33415. El perfil V3 DOC anterior y sus pruebas permanecen exactamente iguales. Este complemento no autoriza una fase funcional ni una fusión. Fuente literal: continuidad/fuentes/AIN-S01-PREPARACION-CIERRE_RESPUESTA.md. C01 esperado: 62 lotes, 346 registros, 0 pendientes.

La CI conserva los pasos V2 para los demás eventos; únicamente enruta el PR del repositorio privado, rama ain-s01/preparacion-cierre hacia main, a este complemento, con base PR exacta. Un cambio de main invalida este candidato. Los demás PR no reciben un PASS por omitir V2. Se verifica HEAD del PR, no el merge artificial. El flujo histórico V3 push queda intacto. Regresiones V1, V2 y V3 DOC se ejecutan en respectivos worktrees sellados. Entrada y salida delegan al gate V3 sobre el árbol intacto (que ejecuta V2/V1), salida añade inventario, modos, CRC, bytes Git, SHA-256, C01 y revisión del overlay PR. No se alteran ni normalizan bytes; configuración Git conserva solución F01.

Comandos desde candidato:
```
git worktree add --detach ../ain-s01-main 4b14d4bc2229e8568bd3cdb4ca4641c985d33415
git worktree add --detach ../ain-s01-doc f4e013ba0104d309c8e1e661ca2812ff278c54b7
python -B .github/ain-s01-pr/gate.py entrada --pr-base 4b14d4bc2229e8568bd3cdb4ca4641c985d33415 --doc-worktree ../ain-s01-doc --main-worktree ../ain-s01-main
python -B -m unittest discover -s .github/ain-s01-pr -p test_gate.py -v
python -B .github/ain-s01-pr/gate.py salida --pr-base 4b14d4bc2229e8568bd3cdb4ca4641c985d33415 --doc-worktree ../ain-s01-doc --main-worktree ../ain-s01-main
```
La salida --integrity-only no es PQA completa. La CI añade pruebas negativas del inventario y base PR. Sin aceptación funcional, sin mover main, sin versión nueva ni iniciar AIN-S01 o AIN-04. Si base, suite o control falla, mantener PR abierto sin fusión. Debe verificarse manualmente SHA revisado, estado de checks, main y autorización expresa antes de integrar, pues no se acredita protección de rama automática. Respaldo PC independiente no verificado. El C01 del plan se indexa retrospectivamente (propuesta y siguiente puerta existentes antes de respuesta, no se asegura presellado JSON).
