"""Control documental de R3, independiente del código del producto."""
import re, json, sys, hashlib
from pathlib import Path
from collections import Counter
ID = re.compile(r'(?:US-\d{3}|AT-\d{2}|RC-\d{3}|CV-\d{2}|CP-\d{2}|P101\.\d{2})')
OWNER = re.compile(r'(?:S\d{2}|\d{2}[A-Z]?)')
HEADERS = {
'A': ['Propietario / ID','Fuente normativa','Dictamen y brecha real','Criterio de contraste propuesto'],
'B': ['Unidad','ID','Dictamen y contraste con la fuente','Caso observable / precisión'],
'C': ['Unidad','ID','Dictamen y fundamento','Comprobación observable propuesta'],
'D': ['Unidad','ID','Dictamen/fundamento','Comprobación observable propuesta']}
EXPECTED = {f'{p}-{i:0{w}d}' for p,n,w in [('US',97,3),('AT',24,2),('RC',104,3),('CV',14,2),('CP',18,2)] for i in range(1,n+1)} | {f'P101.{i:02d}' for i in range(1,37)}
ROOT=Path(__file__).resolve().parents[1]
GRAPH='.scratch/ain-vanilla-edition/revision_ux/DEPENDENCIAS.json'
def digest(x): return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def baseline(root): return json.loads((root/'herramientas_documentales/base_r44a.json').read_text(encoding='utf-8'))
def cells(line): return [x.strip() for x in line.strip().strip('|').split('|')]
def table(path,header,orphan=lambda c:False):
    """Scan the entire file; reject duplicate headers, malformed rows and orphan data."""
    result=[]; state=0; seen=0
    for n,line in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
        if not line.lstrip().startswith('|'):
            if state==1: raise ValueError(f'{path}:{n}: falta separador')
            state=0; continue
        c=cells(line)
        if c[0]==header[0]:
            if c!=header or seen: raise ValueError(f'{path}:{n}: cabecera alterada o duplicada')
            state=1; seen+=1; continue
        if state==1:
            if len(c)!=len(header) or not all(re.fullmatch(r':?-{3,}:?',x) for x in c): raise ValueError(f'{path}:{n}: separador inválido')
            state=2; continue
        if state==2:
            if len(c)!=len(header) or not all(c): raise ValueError(f'{path}:{n}: fila inválida')
            result.append((n,c))
        elif orphan(c): raise ValueError(f'{path}:{n}: fila fuera de tabla')
    if seen!=1 or not result or state==1: raise ValueError(f'{path}: tabla ausente o vacía')
    return result
def extract(path,block):
    rows=[]
    def orphan(c):
        return bool(re.match(r'S\d{2}(?: |$)',c[0]) and '→' not in c[0]) if block=='A' else bool(OWNER.fullmatch(c[0]) or (len(c)>1 and (ID.fullmatch(c[1]) or c[1]=='capacidad')))
    for n,c in table(path,HEADERS[block],orphan):
        if block=='A':
            m=re.fullmatch(r'(S\d{2}) ('+ID.pattern+r')',c[0])
            if m: owner,ident=m.groups()
            elif c[0]=='S01 — capacidad propia (sin ID nuevo)': owner,ident='S01',None
            else: raise ValueError(f'{path}:{n}: propietario/ID desconocido')
            source=c[1]
        else:
            owner,ident=c[:2]; source=None
            if ident=='capacidad': ident=None
        if not OWNER.fullmatch(owner) or (ident is not None and not ID.fullmatch(ident)) or not re.match(r'^[EPD]: .+',c[2]): raise ValueError(f'{path}:{n}: fila inválida')
        rows.append(dict(block=block,owner=owner,id=ident,source=source,dictamen=c[2],caso=c[3],file=path.name,line=n))
    return rows
def owners(root):
    g=json.loads((root/GRAPH).read_text(encoding='utf-8'))
    units={t['id'][4:]:t for t in g['tickets'] if t['status']!='aggregate_non_executable'}
    mapping={}; owner=None
    for line in (root/'especificacion/ux/RI07_RI11_CONTROL_RESIDUAL.md').read_text(encoding='utf-8').splitlines():
        m=re.match(r'^## AIN-('+OWNER.pattern+r') — ',line)
        if m: owner=m[1]
        m=re.match(r'^- ('+ID.pattern+r'): presente en ticket;',line)
        if m:
            if owner not in units or m[1] in mapping: raise ValueError('Propietario residual inválido o duplicado')
            mapping[m[1]]=owner
    if set(mapping)!=EXPECTED: raise ValueError('Mapa residual incompleto')
    for field in ('us','at_primary','p101'):
        pairs=[(i,owner) for owner,t in units.items() for i in t[field]]
        if len(pairs)!=len(dict(pairs)) or dict(pairs)!={i:o for i,o in mapping.items() if i.startswith({'us':'US-','at_primary':'AT-','p101':'P101.'}[field])}: raise ValueError('Propiedad de grafo no coincide')
    return units,mapping
def validate(rows,root=ROOT):
    units,mapping=owners(root); base=baseline(root)
    counts=Counter(r['id'] for r in rows if r['id'])
    if set(counts)!=EXPECTED or any(v!=1 for v in counts.values()): raise ValueError('IDs ausentes, extra o duplicados')
    if any(r['owner'] not in units or (r['id'] and mapping[r['id']]!=r['owner']) for r in rows): raise ValueError('Propietario incorrecto')
    if Counter(r['block'] for r in rows if r['id']) != {'A':31,'B':116,'C':73,'D':73}: raise ValueError('Cobertura por bloque')
    if [r for r in rows if not r['id']]!=base['capacity_rows']: raise ValueError('Capacidad distinta de base R4.4a')
    if Counter(r['dictamen'][0] for r in rows if r['id']) != {'E':169,'P':95,'D':29}: raise ValueError('Dictámenes inesperados')
    if digest(rows)!=base['rows_sha256']: raise ValueError('Contenido distinto de base R4.4a')
def main(root):
    ux=root/'especificacion/ux'; rows=[]
    for block in 'ABCD':
        paths=list(ux.glob(f'AIN_WF-UX-08_R3{block}_Contraste_*.md'))
        if len(paths)!=1: raise ValueError(f'Informe {block}: {len(paths)} archivos')
        rows.extend(extract(paths[0],block))
    validate(rows,root)
    old={}
    for _,c in table(ux/'R4_4_INDICE_COMPLETO.md',['ID','Unidad','Dictamen','Caso','Informe y línea'],lambda c: bool(ID.fullmatch(c[0]))):
        if not ID.fullmatch(c[0]) or c[0] in old: raise ValueError('Índice duplicado o inválido')
        old[c[0]]=c[1:]
    new={r['id']:[r['owner'],r['dictamen'],r['caso'],f"{r['file']}:{r['line']}"] for r in rows if r['id']}
    if old!=new: raise ValueError('Diferencias índice R4.4')
    if json.loads((ux/'R4_4_EXTRACCION_VERIFICADA.json').read_text(encoding='utf-8'))!=rows: raise ValueError('JSON no coincide con extracción literal')
    return rows
if __name__=='__main__':
    if len(sys.argv)!=1: raise SystemExit('Solo lectura: --write retirado para proteger la base verificada')
    main(ROOT)
    print('PASS: 293 IDs, 8 capacidades; propietarios, contenido, Markdown y JSON cotejados')
