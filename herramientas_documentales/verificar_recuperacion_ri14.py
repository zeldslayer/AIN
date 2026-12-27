from pathlib import Path
import sys,json,hashlib,re
r=Path(sys.argv[1]); ux=r/'especificacion/ux'; t=r/'.scratch/ain-vanilla-edition/revision_ux'
errors=[]
for n in ['README.md','MAP_UX.md','HANDOFF_AIN_WF_UX_08.md','tickets/WF-UX-08.md','especificacion/PRECEDENCIA_NORMATIVA.md','especificacion/ux/ESTADO_RI.md','INICIO_WF_UX_08_CONTINUACION.md']:
 s=(r/n).read_text(); top='\n'.join(s.splitlines()[:6])
 if 'RI-14' not in top or 'INICIO_SIGUIENTE_CHAT.md' not in top:errors.append(n)
print('Apuntadores coherentes:',7-len(errors),'/7; faltantes:',errors)
print('Fuentes originales:',len(list((r/'fuentes_ux').iterdir())))
g=json.loads((t/'DEPENDENCIAS.json').read_text()); c=json.loads((ux/'RI11_G6_01_VIGENTE.json').read_text())
assert len(g['tickets'])==73 and len(c['casos'])==129 and all(x['obligacion_vigente'] and not x['aceptacion_funcional'] and not x['reserva_vigente'] for x in c['casos'])
paths=['AGENTS.md','PROTOCOLO_CONTINUIDAD.md','CONTROL_CALIDAD.md','continuidad/README.md','continuidad/PERFIL_V1.json','MAP.md','MAP_UX.md','CONTEXTO.md','FUENTES.md','especificacion/AIN_SPEC_v1.0.md','especificacion/AIN_SPEC_v1.1.md','especificacion/PRECEDENCIA_NORMATIVA.md','especificacion/ux/RI11_CIERRE_DEFINITIVO.md','especificacion/ux/RI13_CIERRE.md','especificacion/ux/RI11_G6_01_VIGENTE.json','especificacion/ux/RI11_PROPAGACION_FINAL_G2_G6.md','especificacion/ux/ESTADO_RI.md','tickets/WF-UX-08.md','.scratch/ain-vanilla-edition/revision_ux/INDICE.md','.scratch/ain-vanilla-edition/revision_ux/DEPENDENCIAS.json','herramientas_documentales/validar_checkpoint.py']
assert all((r/p).is_file() for p in paths)
print('Rutas esenciales:',len(paths),'/',len(paths))
print('129 obligaciones y 73 registros recuperados')
sys.exit(bool(errors))
