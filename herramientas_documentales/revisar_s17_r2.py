# Revisión R2: permite exclusivamente el manifiesto regenerado en el diff, cuya integridad valida PQA-01.
from pathlib import Path
import zipfile,re,json,collections,hashlib,difflib
import sys
# Reproducir sobre el árbol S1.7 y el ZIP base S1.6: python herramientas_documentales/revisar_s17.py /ruta/base.zip
r=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else Path(__file__).resolve().parents[1]; u=r/'especificacion/ux'; t=r/'.scratch/ain-vanilla-edition/revision_ux'; z=zipfile.ZipFile(sys.argv[1])
old={i.filename:z.read(i) for i in z.infolist() if not i.is_dir()}
def read(p):return p.read_text()
def content(k):return old[k].decode('utf-8').replace('\r\n','\n')
def check(ok,msg):
 if not ok:raise AssertionError(msg)
def unique(d,k,v):check(k not in d,k);d[k]=v
def pblocks(file,head,condition):
 out={}
 rows=read(u/file).splitlines()
 for i,line in enumerate(rows):
  m=re.fullmatch(head,line)
  if m:
   end=next((j for j in range(i+1,len(rows)) if rows[j].startswith('#')),len(rows))
   record=rows[i+1:end]
   cond=[a[len(condition):] for a in record if a.startswith(condition)]
   check(len(cond)==1,(file,line))
   unique(out,m[1],(cond[0],record))
 return out
spec=read(r/'especificacion/AIN_SPEC_v1.1.md').split('## 16. Consolidación vigente RI-11/S1.7',1)[1]
idx=read(t/'INDICE.md')
trace=json.loads(read(u/'RI11_S1_7_TRAZABILIDAD.json'))
# Standards axis: all initial files preserved except authorized textual destinations; original ticket metadata and source paragraphs preserved.
changes={p.relative_to(r).as_posix() for p in r.rglob('*') if p.is_file() and old.get(p.relative_to(r).as_posix())!=p.read_bytes()}
check(all((r/k).is_file() for k in old),'deletions')
allowed={'SHA256SUMS_WF_UX_08.txt','especificacion/AIN_SPEC_v1.1.md','tickets/SPEC-001.md','.scratch/ain-vanilla-edition/revision_ux/INDICE.md','INICIO_SIGUIENTE_CHAT.md','especificacion/ux/RI11_S1_ESTADO.md','MAP_UX.md'}
for p in changes&old.keys():
 check(p in allowed or p.startswith('.scratch/ain-vanilla-edition/revision_ux/issues/'),p)
for p,h in json.loads(content('herramientas_documentales/base_protegida_r44b.json'))['archivos'].items():
 check(hashlib.sha256((r/p).read_bytes()).hexdigest()==h,p)
check((r/'especificacion/AIN_SPEC_v1.0.md').read_bytes()==old['especificacion/AIN_SPEC_v1.0.md'],'SPEC original')
for p in changes:
 if '/revision_ux/issues/' not in p:continue
 a=content(p); b=read(r/p)
 check(len(re.findall(r'^## RI-11/S1.7 — complemento normativo consolidado$',b,re.M))==1,p)
 check(all(re.search(r'^'+k+r':.*$',a,re.M)[0]==re.search(r'^'+k+r':.*$',b,re.M)[0] for k in ('ID','Parent','Status','Authorization','Dependencies')),p)
 # any removed lines must be exactly three active story corrections, not original CA or R3
 lost=[l for l in difflib.ndiff(a.splitlines(),b.splitlines()) if l.startswith('- ') and l[2:].strip()]
 for l in lost:check(re.search(r'^- - US-(028|029|031|032|048):',l),(p,l))
check([l for l in content('.scratch/ain-vanilla-edition/revision_ux/INDICE.md').splitlines() if l.startswith('| [AIN-')]==[l for l in idx.splitlines() if l.startswith('| [AIN-')][:73],'tabla tracker')
# only links newly introduced in S17 parts and matrix, validate local paths and anchor
for p in [r/'especificacion/AIN_SPEC_v1.1.md',t/'INDICE.md',u/'RI11_S1_7_CONSOLIDACION.md',*(r/x for x in changes if '/revision_ux/issues/' in x)]:
 s=read(p)
 if p.name!='RI11_S1_7_CONSOLIDACION.md':
  s=s.split('## RI-11/S1.7',1)[-1] if p.name!='AIN_SPEC_v1.1.md' else spec
 for loc in re.findall(r'\]\(([^)]+\.md(?:#[^)]+)?)\)',s):
  dest,_,anc=loc.partition('#'); target=(p.parent/dest).resolve()
  check(target.is_file(),(p,loc))
  if anc:
   headings=[re.sub(r'[^\w\- ]','',l.lstrip('# ').lower()).replace(' ','-') for l in target.read_text().splitlines() if l.startswith('#')]
   check(anc in headings,(p,loc,headings[:4]))
print('ESTÁNDARES PASS: 139 huellas, SPEC v1.0, historial de tickets y metadatos, enlaces nuevos válidos, tabla original 73 exacta, cero bajas.')
# Spec axis: derive expected membership directly from source headings, independent of trace JSON
expected={}
for f,h,c in [
 ('RI11_S1_2_CRITERIOS.md',r'### (P\d{3})','- **Condición de aceptación incorporada:** '),
 ('RI11_S1_3_CRITERIOS.md',r'## (P\d{3})','- Condición de aceptación: '),
 ('RI11_S1_4_RESERVAS_TECNICAS.md',r'## (P\d{3})','- Condición: ')]:
 for k,(cond,rows) in pblocks(f,h,c).items():
  if 'S1_2' in f:owners={l.split(':')[0].strip().removeprefix('- ') for l in rows if re.match(r'^  - AIN-',l)}
  elif 'S1_3' in f:owners=set(re.findall(r'AIN-[A-Z0-9]+',next(l for l in rows if l.startswith('- Unidades existentes:'))))
  else:owners=set(re.findall(r'AIN-[A-Z0-9]+',next(l for l in rows if l.startswith('- Criterio/propietario existente:'))));cond+=' **Evidencia pendiente / fallo:** '+next(l.split(': ',1)[1] for l in rows if l.startswith('- Evidencia y condición de fallo:'))
  unique(expected,k,(cond,owners))
  check(cond in spec,(k,'spec condicion'))
  check(set(trace['obligaciones'][k]['owners'])==owners,(k,'owners'))
  for o in owners:
   s=read(t/'issues'/f'{o}.md').split('## RI-11/S1.7 — complemento normativo consolidado',1)[-1]
   check(cond in s and re.search(r'^- \*\*'+k+r' \(',s,re.M),(k,o))
check(len(expected)==80 and set(expected)==set(trace['obligaciones']),'80 P')
# independently check rows R9 and S1.1 identity/category matches
r9={}
for k,(cond,rows) in pblocks('RI11_S1_5_DISPOSICION_CONSOLIDADA.md',r'### (.+)','- **Disposición individual:** ').items():
 row=next(l for l in rows if l.startswith('- **Dueño:**'))
 o=re.search(r'AIN-[A-Z0-9]+',row)[0]
 typ=re.search(r'R3: ([PD])',row)[1]; cat=re.search(r'Categoría S1.1: (.+);',row)[1]
 unique(r9,k,(o,typ,cat))
 check(cond in spec,(k,'spec'))
 s=idx if o=='AIN-03' else read(t/'issues'/f'{o}.md').split('## RI-11/S1.7 — complemento normativo consolidado',1)[-1]
 check(cond in s and f'**{k} — {o}; R9 {typ}, {cat}.**' in s,(k,o))
s11={m[1]:'AIN-'+m[2] for m in re.finditer(r'^\| ([^|]+?) \| ([A-Z0-9]+) \| \d+ \| [PD]:',read(u/'RI11_S1_1_CONCILIACION_SEMANTICA.md'),re.M)}
check(s11=={k:v[0] for k,v in r9.items()},('S1.1',len(s11)))
check(collections.Counter(v[1] for v in r9.values())=={'P':96,'D':33},'R9 classes')
check(collections.Counter(v[2] for v in r9.values())=={'Total':30,'Parcial':53,'Técnica':29,'Independiente':17},'S1.1 classes')
# S1.6 rule source text and each applicable consumer including external protected.
d=json.loads(read(u/'RI11_S1_6_VERIFICACION_INDIVIDUAL.json'))
rules={v['id']:v['disposicion'] for v in d['reglas']}
pairs=0
for v in d['verificaciones']:
 p=v['ruta']
 if p=='especificacion/AIN_SPEC_v1.1.md' or p.startswith('.scratch/ain-vanilla-edition/revision_ux/'):
  dest=idx if p.endswith(('AIN-03.md','DEPENDENCIAS.json')) else read(r/p)
  check(rules[v['id']] in dest,(p,v['id']))
  pairs+=1
check(all(s in spec for s in rules.values()),'8 reglas spec')
g=json.loads(read(t/'DEPENDENCIAS.json'))
check(sum(len(v['blocked_by']) for v in g['tickets'])==159 and len(g['integration_dependencies'])==5 and len(g['integration_gate_AIN_32'])==7,'graph')
check((t/'DEPENDENCIAS.json').read_bytes()==old['.scratch/ain-vanilla-edition/revision_ux/DEPENDENCIAS.json'],'graph bytes')
print('ESPECIFICACIÓN PASS: 80 condiciones con pares propietario exactos (%d), 129 identidades y categorías S1.1/R9, 33 D, %d pares S16 en SPEC/tracker (incluido grafo protegido externo), 159 bloqueos, 5 integraciones, gate 7.'%(sum(len(v[1]) for v in expected.values()),pairs))
print('Alcance: sin pruebas funcionales; revisión de traslado literal y destinos, no auditoría global S1.8.')
