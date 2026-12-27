"""S1.8 documentary cross-check against frozen S1.7. Does not certify product."""
from pathlib import Path
from collections import Counter
import re,json,hashlib,zipfile,sys
r=Path(__file__).resolve().parents[1]; u=r/'especificacion/ux'; t=r/'.scratch/ain-vanilla-edition/revision_ux'
def require(x,m):
 if not x:raise AssertionError(m)
def read(p):return p.read_text(encoding='utf-8')
def rows(p,pat):
 out={}
 for l in read(p).splitlines():
  if re.match(pat,l):
   a=[x.strip() for x in l.strip('|').split('|')]
   require(a[0] not in out,(p,a[0]))
   out[a[0]]=a
 return out
base=Path(sys.argv[1]); prior=Path(sys.argv[2])
z=zipfile.ZipFile(base); z0=zipfile.ZipFile(prior)
require(hashlib.sha256(base.read_bytes()).hexdigest()=='b981b9ef66c58874901578ef60293eacbf8f08f4c2b05dbb664197418e2291ed','base S17')
# Normative corpus and product/tracker exact bytes from S17; original protection vs S16.
for n in z.namelist():
 if n.startswith(('.scratch/','codigo/','fuentes_ux/','catalogo/','nativo/','perfiles/','continuidad/','especificacion/','tickets/')):
  if n=='especificacion/ux/RI11_S1_ESTADO.md':continue
  require((r/n).read_bytes()==z.read(n),('base normative/protected',n))
require(z.read('especificacion/AIN_SPEC_v1.0.md')==z0.read('especificacion/AIN_SPEC_v1.0.md'),'SPEC v1.0')
print('PASS estándares: corpus normativo S1.7, tracker completo, código y C01 histórico intactos; SPEC v1.0 idéntica S1.6.')
# All literal P records, original independently located in source rows/blocks.
spec=read(r/'especificacion/AIN_SPEC_v1.1.md'); sl=spec.splitlines()
a=rows(u/'RI11_CONTRASTE_P195.md',r'^\| P\d+ \|')
require(set(a)=={f'P{i:02}' for i in range(1,196)},'195 ids')
require(read(u/'COTEJO_P01_P22.md').strip() in spec,'P01-22 full source')
corrected=[]
for k,v in a.items():
 f,n=v[1].split(':'); original=read(u/f).splitlines()[int(n)-1]; target=sl[int(v[2])-1]
 if int(k[1:])<=22:require(original==target,(k,'block'));continue
 cols=[x.strip() for x in original.strip('|').split('|')]
 require(cols[0]==k,(k,'source id'))
 if cols[1] not in target:
  require(cols[2] in target,(k,'source/correction'));corrected.append(k)
require(corrected==['P30','P102'],corrected)
print('PASS P195: 22 bloques literales completos, 171 enunciados exactos y 2 correcciones expresas P30/P102.')
# 135 residuals: 49 governance + six direct + 47/29/4, exact partition, anchors at source and contracts.
b=rows(u/'RI11_RECONSTRUCCION_SEMANTICA.md',r'^\| P\d{3} \|')
d=rows(u/'RI11_DICTAMEN_SUFICIENCIA.md',r'^\| P\d{3} \|')
trace=json.loads(read(u/'RI11_S1_7_TRAZABILIDAD.json'))
govern={k for k,v in b.items() if v[4].startswith('Gobernanza')}
direct={k for k,v in d.items() if 'Correspondencia normativa directa:' in v[-1]}
stage={k:v['stage'] for k,v in trace['obligaciones'].items()}
part=[govern,direct,*[{k for k,v in stage.items() if v==s} for s in ('S1.2','S1.3','S1.4')]]
require([len(x) for x in part]==[49,6,47,29,4] and set.union(*part)==set(b),'partition 135')
# For every residual P, verify original and contract literal anchor, considering source prefixes.
for k,v in b.items():
 m=re.search(r'\(COTEJO_P23_P195.md:(\d+)\)$',v[2]); require(m,(k,'source'))
 line=read(u/'COTEJO_P23_P195.md').splitlines()[int(m[1])-1]
 p=[x.strip() for x in line.strip('|').split('|')]
 require(int(p[0][1:])==int(k[1:]) and p[1]==v[2][:m.start()].strip(),(k,'literal'))
 f,n=v[3].split(':'); line=read(u/f).splitlines()[int(n)-1]
 require(re.search(r'\bP0*'+str(int(k[1:]))+r'\b',line),(k,'contract id',line))
# direct normative existing owners and criteria, not proof of execution.
index=rows(u/'R4_4_INDICE_COMPLETO.md',r'^\| (?:US|AT|RC|CV|CP|RI)-\d+ \|')
direct_pairs=[]
for k in sorted(direct):
 m=re.search(r'Correspondencia normativa directa: ((?:CV|CP)-\d+)',d[k][-1]); require(m,(k,'direct'))
 c=m[1]; owner='AIN-'+index[c][1]
 require(c in read(t/'issues'/f'{owner}.md'),(k,owner,c))
 direct_pairs.append(f'{k}→{c}/{owner}')
print('PASS 135: 49 gobernanza/alcance; 6 directas; 47 precisiones; 29 condiciones; 4 reservas técnicas. Partición exacta y fuente/contrato por cada ID.')
print('Correspondencias directas: '+', '.join(direct_pairs))
# All 120 rule/document pairs, verify observed historical anchors. Three changed exact lines permitted by S1.7.
s6=json.loads(read(u/'RI11_S1_6_VERIFICACION_INDIVIDUAL.json'))
verify=s6['verificaciones']; require(len(verify)==120 and len({(v['id'],v['ruta']) for v in verify})==120,'120 pairs')
rulemap={v['id']:v['disposicion'] for v in s6['reglas']}
require(len(rulemap)==8 and all(v in spec for v in rulemap.values()),'8 rules')
missing=[]; count=0
for v in verify:
 content=read(r/v['ruta']).splitlines()
 for anchor in v['anclas']:
  count+=1
  if anchor['texto'] not in content:missing.append((v['id'],v['ruta'],anchor['linea']))
require(set(missing)=={('S16-03','.scratch/ain-vanilla-edition/revision_ux/issues/AIN-09.md',19),('S16-03','.scratch/ain-vanilla-edition/revision_ux/issues/AIN-09.md',20),('S16-08','.scratch/ain-vanilla-edition/revision_ux/issues/AIN-10.md',24)},missing)
for file,terms in [('AIN-09.md',['**CA:** En Roads aplicables, cambio de C','**CA:** En Roads aplicables, PW>0']),('AIN-10.md',['CS08 confirmación textual','CS07 captura','no equivale a false'])]:
 content=read(t/'issues'/file); require(all(x in content for x in terms),(file,terms))
print(f'PASS S1.6: 120 pares únicos, {count} anclas; {count-3} literales y 3 sustituciones activas comprobadas, ocho reglas en SPEC.')
# reservation exact owner and class; R9 primary identity and trace; no functional discharge inferred.
rr=trace['reservas']; require(len(rr)==129 and Counter(x['type'] for x in rr.values())=={'P':96,'D':33},'R9')
require({k for k,v in stage.items() if v=='S1.4'}=={'P132','P147','P151','P164'},'technical')
d33=[(k,v['owner']) for k,v in rr.items() if v['type']=='D']
print('PASS reservas: 96 P + 33 D, cuatro P técnicas delimitadas, sin sumarlas como D adicionales ni certificarlas.')
print('D por identidad: '+', '.join(f'{k}/{o}' for k,o in d33))
# R8 graph, state and gate immutable; DO mapping/count verified through C01 by PQA.
g=json.loads(read(t/'DEPENDENCIAS.json')); require(sum(len(x['blocked_by']) for x in g['tickets'])==159 and len(g['integration_dependencies'])==5 and len(g['integration_gate_AIN_32'])==7,'graph')
print('PASS grafo: 159 bloqueos, 5 integraciones y gate de 7; 73 registros/64 ejecutables. Sin nueva autorización.')
print('Límite: comprobación documental y de anclajes; no autenticación de transcripción ni pruebas de producto.')
