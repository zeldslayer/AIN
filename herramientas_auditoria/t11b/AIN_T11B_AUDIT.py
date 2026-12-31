"""Private, local T11-B audit. Only stdlib plus certified AIN code."""
import argparse
from collections import Counter
from contextlib import closing
import csv
import ctypes
import hashlib
import io
import json
from itertools import zip_longest
import os
from pathlib import Path
import platform
import re
import shutil
import sqlite3
import subprocess
import sys
import time
import zipfile

BASE='c630e1992f3cf2aebd7d93d0888117a63b7ee437'
TREE='53f2109eace3e364e257f702b62f59932b0e591f'
WIDTH={'NetInfo_Master.tsv':17,'NetInfo_Master_v2.tsv':51,'NetInfo_Lanes.tsv':11,
       'NetInfo_LaneProps.tsv':27,'NetInfo_Nodes.tsv':30,'NetInfo_Segments.tsv':31}
LIST='NetInfo_List.txt'
EXPECTED=dict(zip(WIDTH,(13716,39624,52632,882252,72354,53664)))
EXPECTED[LIST]=1522
HASHES=('b688a8d7ae654050d8e29007f633576c7c06e000b9efb4c90efec0d4834a563c',
        '1beb357fa91c0ad791089eb58c9bad4ba10f399f61bb90d7d956dd8724dbddc7',
        'b82af61882d7170c25383b51cd99ce4ddebfd5e7cf485484fb41529448b7918f')
SCOPE={'#ROAD PROPERTIES':('property','Road'),'#LANES':('property','Lane'),
 '#LANE PROPERTIES PROPS':('property','LaneProp'),'#SEGMENT PROPERTIES':('property','Segment'),
 '#NODE PROPERTIES':('property','Node'),'##Lane flags can be used to control when lane props are visible.':('flag_description','Lane'),
 '##Segment flags are used to determine when certain segments appear or how they appear.':('flag_description','Segment'),
 '##Node flags are used to determine when certain nodes or lane props appear.':('flag_description','Node')}
def require(ok,message):
    if not ok: raise ValueError(message)
def digest(b): return hashlib.sha256(b).hexdigest()
def canonical(p): return json.dumps(p,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def provenance():
    common=dict(version=1,encoding='utf-8',tool_version=None,origin_date=None)
    return [dict(common,name='PropertiesC.txt',source_kind='property_document',format='text',dialect='propertiesc-text-v1',
                 edition='tercera versión',tool=None,method='documento aportado por propietario; elaboración no documentada'),
            dict(common,name='addons.zip',source_kind='donor_export',format='zip',dialect='netinfo-zip-v1',
                 edition=None,tool='ModTools y Harmony',method='exportación NetInfo extraída por propietario con ModTools y Harmony; método exacto de extracción no documentado')]
def checked_read(path,expected,limit):
    with path.open('rb') as f: b=f.read(limit+1)
    require(len(b)<=limit and digest(b)==expected,'Identidad o límite de fuente incorrecto')
    return b
def properties_rows(raw):
    require(not raw.startswith(b'\xef\xbb\xbf'),'BOM')
    context=None
    for n,physical in enumerate(io.BytesIO(raw),1):
        line=physical.removesuffix(b'\n')
        if physical.endswith(b'\n'): line=line.removesuffix(b'\r')
        s=line.decode('utf-8')
        require('\r' not in s and '\0' not in s,'Separador inválido')
        if not s:
            yield (1,n,0,None,'blank',None,None,s); continue
        if s in SCOPE:
            context=SCOPE[s]; yield (1,n,0,None,'heading',None,s,s); continue
        require(context is not None and not s.startswith('#'),'Contexto inválido')
        literal,sep,description=s.partition(': ')
        require(bool(sep and literal),'Entrada inválida')
        kind,entity=context
        yield (1,n,0,None,kind,entity,literal,s)
        marker='Tiene estas opciones:'
        if kind=='property' and marker in description:
            require(description.count(marker)==1,'Marcador repetido')
            parts=description.partition(marker)[2].split(',')
            for k,part in enumerate(parts,1):
                token=part[1:] if part.startswith(' ') else part
                if k==len(parts) and token.endswith('.'): token=token[:-1]
                require(bool(re.fullmatch('[A-Za-z0-9]+',token)),'Opción inválida')
                yield (1,n,k,0,'option',entity,token,part)
def inventory_check(raw,inventory):
    roots={r[1]:r[-1] for r in properties_rows(raw) if r[2]==0 and r[4] in ('property','flag_description')}
    entries=list(csv.DictReader(io.StringIO(inventory.decode('utf-8-sig')),delimiter='\t'))
    actual=[(int(e['linea_fuente']),e['linea_original']) for e in entries]
    require(actual==list(roots.items()),'Inventario histórico no coincide por línea literal')
    return len(actual)
def zip_members(raw):
    require(len(raw)<=16*1024**2,'Límite ZIP')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        infos=z.infolist()
        require(len(infos)==7 and {i.filename for i in infos}==set(WIDTH)|{LIST},'Nombres o duplicados ZIP')
        require(0<=len(raw)-z.start_dir-22-len(z.comment)<=64*1024,'Directorio ZIP fuera de límite')
        require(sum(i.file_size for i in infos)<=24*1024**2,'Tamaño total')
        for i in infos:
            require(0<i.file_size<=12*1024**2 and i.compress_size>0 and i.file_size<=100*i.compress_size and not i.flag_bits&1,'Miembro fuera de límites')
        for k,info in enumerate(infos,1):
            with z.open(info) as stream: data=stream.read(12*1024**2+1)
            require(len(data)==info.file_size,'Longitud miembro')
            yield k,info.filename,data
def zip_rows(raw):
    total=0; lines=0
    for m,name,data in zip_members(raw):
        width=WIDTH.get(name,1)
        for n,physical in enumerate(io.BytesIO(data),1):
            end=b'\n' if name==LIST else b'\r\n'
            require(physical.endswith(end),'Terminador de fila')
            line=physical[:-len(end)]
            cells=line.split(b'\t')
            require(0<len(line)<=16384 and len(cells)==width and all(len(c)<=4096 for c in cells) and b'\0' not in line and b'\r' not in line and not(n==1 and line.startswith(b'\xef\xbb\xbf')),'Gramática o límites')
            lines+=1;total+=width+1
            require(n<=50000 and lines<=80000 and total<=2000000,'Población fuera de límite')
            yield (m,n,0,None,'donor_header' if n==1 and name!=LIST else 'donor_row',None,None,line.decode('utf-8'))
            for i,cell in enumerate(cells,1):
                v=cell.decode('utf-8');yield (m,n,i,0,'donor_field',None,v,v)
        require(n>=(1 if name==LIST else 2),'Miembro vacío')
def compare_rows(expected,actual):
    missing=object(); count=0
    for x,y in zip_longest(expected,actual,fillvalue=missing):
        require(x==y,'Diferencia física en localizador ordinal '+str(count+1))
        count+=1
    return count
def counts_for(raw, iszip):
    rows=zip_rows(raw) if iszip else properties_rows(raw)
    return Counter((r[0],r[4]) for r in rows)
def reconcile(catalog,path,props,raw,pv):
    require(not path.exists(),'BD debe ser nueva')
    stage=time.perf_counter()
    with catalog(path) as c:
        a=c.import_source(props,pv[0],0)
        require((a['state'],a['revision'])==('new',1),'Primera importación')
        first=c.query_reconciliation(1)
        first_seconds=time.perf_counter()-stage; stage=time.perf_counter()
        b=c.import_source(raw,pv[1],1)
        require((b['state'],b['revision'])==('new',2),'Segunda importación')
    second_seconds=time.perf_counter()-stage;stage=time.perf_counter()
    with catalog(path) as c:
        one=c.query_reconciliation(1); two=c.query_reconciliation(2)
        require(first==one,'Revisión 1 alterada')
    require(set(one['sources'])=={a['source_id']} and set(two['sources'])=={a['source_id'],b['source_id']},'Población revisiones')
    require(not any(two['totals']['claims'].values()) and not any(two['totals']['edges'].values()),'Claims/edges no autorizados')
    counts=[]; details=[]
    with closing(sqlite3.connect(path.as_uri()+'?mode=ro',uri=True)) as db:
        db.execute('PRAGMA query_only=ON')
        require(db.execute('PRAGMA query_only').fetchone()==(1,), 'query_only')
        require(db.execute('PRAGMA integrity_check').fetchone()==('ok',),'Integridad SQLite')
        require(not db.execute('PRAGMA foreign_key_check').fetchone(),'FK')
        for k,(sid,source,metadata) in enumerate(((a['source_id'],props,pv[0]),(b['source_id'],raw,pv[1]))):
            stored=db.execute('SELECT content_sha256,provenance_sha256,provenance_json,raw_bytes FROM dict_source WHERE source_id=?',(sid,)).fetchone()
            require(stored==(digest(source),digest(canonical(metadata).encode()),canonical(metadata),source),'Identidad almacenada')
            members=[(m,n,digest(x)) for m,n,x in zip_members(source)] if k else [(1,metadata['name'],digest(source))]
            require(db.execute('SELECT member_no,member_name,member_sha256 FROM dict_member WHERE source_id=? ORDER BY member_no',(sid,)).fetchall()==members,'Inventario miembros')
            expected=zip_rows(source) if k else properties_rows(source)
            actual=db.execute('SELECT member_no,record_no,ordinal,parent_ordinal,kind,entity_literal,literal,raw_text FROM dict_occurrence WHERE source_id=? ORDER BY member_no,record_no,ordinal',(sid,))
            counts.append(compare_rows(expected,actual))
            cm=counts_for(source,bool(k))
            details.extend(dict(member=n,sha256=h,types={t:v for (i,t),v in cm.items() if i==m},expected=sum(v for (i,t),v in cm.items() if i==m),observed=sum(v for (i,t),v in cm.items() if i==m),delta=0) for m,n,h in members)
        require(db.execute('SELECT rev,source_id FROM dict_revision_source ORDER BY rev,source_id').fetchall()==[(1,a['source_id'])]+sorted([(2,a['source_id']),(2,b['source_id'])]),'Revisiones SQL')
    require([one['totals']['occurrences'],two['totals']['occurrences']]==[counts[0],sum(counts)],'Totales revisión')
    return dict(stage_seconds=dict(first_import_and_check=first_seconds,second_import=second_seconds,reopen_and_compare=time.perf_counter()-stage),total=sum(counts),revision_counts=[counts[0],sum(counts)],members=details,
                discrepancy_count=len(two['discrepancies']),
                documentary_no_claim=sum(d['code']=='RAW_WITHOUT_CLAIM' for d in two['discrepancies']),
                discrepancy_codes=dict(Counter(d['code'] for d in two['discrepancies'])),discrepancies=two['discrepancies'],
                revisions=[a,b])
def git(repo,*args):
    return subprocess.check_output(['git','-C',str(repo),*args],stderr=subprocess.DEVNULL)
def private_code(repo,target):
    require(git(repo,'rev-parse',BASE+'^{tree}').decode().strip()==TREE,'Árbol de código')
    # Copy only Python modules from the sealed tree, not any sources/data.
    for entry in git(repo,'ls-tree','-rz',BASE,'codigo/ain').split(b'\0'):
        if not entry: continue
        info,name=entry.split(b'\t',1)
        if not name.endswith(b'.py'): continue
        require(info.startswith(b'100644 blob '),'Modo código')
        dest=target/Path(name.decode()).relative_to('codigo')
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(git(repo,'cat-file','blob',info.split()[-1].decode()))
def metrics():
    class Mem(ctypes.Structure):
        _fields_=[('length',ctypes.c_ulong),('load',ctypes.c_ulong)]+[(x,ctypes.c_ulonglong) for x in ('total','available','page_total','page_available','virtual_total','virtual_available','extended')]
    class PMC(ctypes.Structure):
        _fields_=[('cb',ctypes.c_ulong),('PageFaultCount',ctypes.c_ulong)]+[(x,ctypes.c_size_t) for x in ('PeakWorkingSetSize','WorkingSetSize','QuotaPeakPagedPoolUsage','QuotaPagedPoolUsage','QuotaPeakNonPagedPoolUsage','QuotaNonPagedPoolUsage','PagefileUsage','PeakPagefileUsage')]
    m=Mem();m.length=ctypes.sizeof(m);require(ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)),'Métrica RAM')
    p=PMC();p.cb=ctypes.sizeof(p)
    get=ctypes.windll.kernel32.GetCurrentProcess;get.restype=ctypes.c_void_p
    require(ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(get()),ctypes.byref(p),p.cb),'Métrica RSS')
    return dict(ram_available=m.available,ram_total=m.total,peak_rss_bytes=p.PeakWorkingSetSize,method='Windows GetProcessMemoryInfo PeakWorkingSetSize bytes')
def main():
    ap=argparse.ArgumentParser()
    for arg in ('repo','properties','addons','inventory','work'):ap.add_argument('--'+arg,type=Path,required=True)
    ap.add_argument('--confirm-private',action='store_true')
    ap.add_argument('--provenance',type=Path,required=True)
    args=ap.parse_args()
    require(sys.platform=='win32' and not os.getenv('CI') and not os.getenv('GITHUB_ACTIONS') and args.confirm_private,'Solo Windows local privado confirmado')
    require(sys.version_info[:3]==(3,15,3),'Python 3.15.3 requerido')
    repo,prop,addon,inv,work=(getattr(args,k).resolve() for k in ('repo','properties','addons','inventory','work'))
    require(Path(git(repo,'rev-parse','--show-toplevel').decode().strip()).resolve()==repo,'Indicar raíz del repositorio')
    require(not work.exists() and work.parent.is_dir() and not work.is_relative_to(repo) and not repo.is_relative_to(work),'Directorio nuevo fuera del repositorio')
    require(not any(p.is_relative_to(work) or p.is_relative_to(repo) for p in (prop,addon,inv)),'Fuentes privadas fuera del repositorio y salida')
    require(ctypes.windll.kernel32.GetDriveTypeW(str(work.anchor))==3,'Unidad local fija requerida')
    require(all(not work.is_relative_to(Path(v).resolve()) for k,v in os.environ.items() if k.lower().startswith('onedrive') and v),'Directorio sincronizado')
    require(json.loads(args.provenance.read_text(encoding='utf-8'))==provenance(),'Procedencia aprobada alterada')
    pre=metrics(); free=shutil.disk_usage(work.parent).free
    require(pre['ram_available']>=4*1024**3 and free>=8*1024**3,'Recursos insuficientes: guardia operativa 4 GiB RAM y 8 GiB disco')
    work.mkdir()
    report=dict(commit=BASE,platform=platform.system(),python=platform.python_version(),sqlite=sqlite3.sqlite_version,preflight=pre,free_disk_bytes=free,expected=1116520,status='no_evaluado',CB={f'CB{i:02}':'no_evaluado' for i in range(1,8)})
    tick=time.perf_counter()
    try:
        private_code(repo,work/'code')
        props,z,inventory=(checked_read(p,h,limit) for p,h,limit in zip((prop,addon,inv),HASHES,(1024**2,16*1024**2,1024**2)))
        require(inventory_check(props,inventory)==188,'Población inventario')
        pc=counts_for(props,False); expected_pc={'property':108,'flag_description':80,'heading':8,'blank':17,'option':543}
        require({t:v for (_,t),v in pc.items()}==expected_pc,'Población PropertiesC')
        members=list((m,n) for m,n,_ in zip_members(z));zc=counts_for(z,True)
        require({n:sum(v for (i,t),v in zc.items() if i==m) for m,n in members}==EXPECTED,'Población ZIP histórica')
        for m,n in members:
            width=WIDTH.get(n,1);roots=EXPECTED[n]//(width+1)
            require(zc[m,'donor_header']==(0 if n==LIST else 1) and zc[m,'donor_row']==roots-(0 if n==LIST else 1) and zc[m,'donor_field']==roots*width,'Población de raíces/hijos')
        report['CB']['CB01']='PASS';report['inventory_seconds']=time.perf_counter()-tick
        sys.path.insert(0,str(work/'code'))
        from ain.catalog_v3 import CatalogV3
        p=work/'temporary.sqlite3'; tick2=time.perf_counter()
        require(Path(sys.modules['ain.catalog_v3'].__file__).resolve().is_relative_to(work/'code'),'Código no certificado')
        report['result']=reconcile(CatalogV3,p,props,z,provenance())
        report['reconcile_seconds']=time.perf_counter()-tick2
        require(report['result']['total']==1116520,'Total combinado')
        for i in (2,3,4,5):report['CB'][f'CB{i:02}']='PASS'
        for x,h,limit in zip((prop,addon,inv),HASHES,(1024**2,16*1024**2,1024**2)): checked_read(x,h,limit)
        report['resources']=metrics();report['database_bytes']=p.stat().st_size
        report['CB']['CB06']='PASS';report['CB']['CB07']='pendiente_revision_documental' if report['result']['discrepancy_count']!=report['result']['documentary_no_claim'] else 'PASS'
        report['status']='PASS' if report['CB']['CB07']=='PASS' else 'pendiente_revision_documental'
    except Exception as exc:
        report['error_private']=str(exc);report['status']='no_evaluado'
    finally:
        report['seconds_after_preflight']=time.perf_counter()-tick
        (work/'PRIVATE_REPORT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        aggregate={k:report[k] for k in ('commit','platform','python','sqlite','expected','status','CB')}
        if 'result' in report: aggregate.update(observed=report['result']['total'],member_counts=[{k:m[k] for k in ('member','expected','observed','delta')} for m in report['result']['members']],discrepancy_count=report['result']['discrepancy_count'],discrepancy_codes=report['result']['discrepancy_codes'],stage_seconds=report['result']['stage_seconds'])
        for k in ('inventory_seconds','reconcile_seconds','database_bytes','seconds_after_preflight'):
            if k in report:aggregate[k]=report[k]
        if 'resources' in report:aggregate['resources']=report['resources']
        (work/'AGGREGATE_REVIEW_BEFORE_SHARING.json').write_text(json.dumps(aggregate,ensure_ascii=False,indent=2),encoding='utf-8')
        print('T11-B',report['status'],'— revisar informe privado y agregado antes de compartir')
    return 0 if report['status']=='PASS' else 2
if __name__=='__main__':
    try: sys.exit(main())
    except Exception: print('T11-B BLOCKED preflight; no ejecutar con entradas distintas o aislamiento insuficiente');sys.exit(2)
