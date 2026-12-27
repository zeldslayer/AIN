"""Contraste de aristas, condiciones y evidencia documental; sin ejecución de producto."""
import json,re
from collections import Counter
from extraer_r3 import ROOT,GRAPH,table,baseline,digest,OWNER
def validate_graph(g,root=ROOT):
    ux=root/'especificacion/ux'
    tickets={t['id']:t for t in g['tickets']}
    if len(tickets)!=len(g['tickets']) or len(tickets)!=73: raise ValueError('Tickets duplicados o ausentes')
    exe={k for k,t in tickets.items() if t['status']!='aggregate_non_executable'}
    if len(exe)!=64: raise ValueError('Unidades ejecutables')
    edges=[]
    for k,t in tickets.items():
        if k not in exe:
            if t['blocked_by'] or not t['children'] or any(c not in exe or tickets[c]['parent']!=k for c in t['children']): raise ValueError('Agregador inválido')
        elif any(p not in exe or p==k for p in t['blocked_by']): raise ValueError('Extremo inválido')
        edges.extend((p,k,'B') for p in t['blocked_by'])
    if len(edges)!=159 or len(set(edges))!=159: raise ValueError('Bloqueos inválidos')
    order=g['topological_order']
    if len(order)!=64 or set(order)!=exe or any(order.index(p)>=order.index(c) for p,c,_ in edges): raise ValueError('Orden topológico inválido')
    integrations=g['integration_dependencies']
    if len(integrations)!=5: raise ValueError('Integraciones incompletas')
    for a in integrations:
        if a['provider'] not in exe or a['consumer'] not in exe or a['blocks_start'] is not False or a['required_before']!='acceptance_AIN-32': raise ValueError('Integración inválida')
        edges.append((a['provider'],a['consumer'],'I'))
    if len(set(edges))!=164 or any((p,c,'B') in edges and (p,c,'I') in edges for p,c,_ in edges): raise ValueError('Integraciones duplicadas o contradictorias')
    gate=g['integration_gate_AIN_32']
    if len(gate)!=7 or set(gate)!={f'AIN-{x}' for x in ('04','10','11','12C','13','14','15')}: raise ValueError('Gate 32 incorrecto')
    conditions={k:t['blocked_by_conditions'] for k,t in tickets.items() if 'blocked_by_conditions' in t}
    if conditions!={'AIN-26A':{'AIN-S06':{'type':'minimum_contract','ratification':'R7/R7.1','cases':[f'R7-C{i}' for i in range(1,6)],'evidence_status':'not_executed','source':'especificacion/ux/RATIFICACION_R7_R7_1.md'}}}: raise ValueError('R7.1 alterado')
    if set(tickets['AIN-26A']['blocked_by'])!={'AIN-S06','AIN-S03','AIN-19A'} or 'AIN-S06' not in tickets['AIN-32']['blocked_by']: raise ValueError('Dependencias protegidas')
    for k,t in tickets.items():
        expected=('closed','historical-completed') if k in ('AIN-01','AIN-02') else ('in-progress','existing-authorization-only-no-execution-this-session') if k=='AIN-03' else ('not-started' if k in exe else 'aggregate_non_executable','not-authorized')
        if (t['status'],t['authorization'])!=expected: raise ValueError('Autorización/estado alterado')
    source={}
    pattern=re.compile(r'('+OWNER.pattern+r') → ('+OWNER.pattern+r')')
    for block in 'ABCD':
        paths=list(ux.glob(f'AIN_WF-UX-08_R3{block}_Contraste_*.md'))
        if len(paths)!=1: raise ValueError('Informe ausente o duplicado')
        path=paths[0]
        header=['Proveedor → consumidor','Tipo','Entrega / prueba contractual individual','Alcance de bloqueo'] if block=='A' else ['Proveedor → consumidor','Tipo','Entrega mínima verificable / uso','Límite']
        for n,c in table(path,header,lambda c: bool(pattern.fullmatch(c[0]))):
            m=pattern.fullmatch(c[0])
            if not m or c[1] not in ('B','I'): raise ValueError('Interfaz no válida')
            key=('AIN-'+m[1],'AIN-'+m[2],c[1])
            if key in source: raise ValueError('Interfaz duplicada en R3')
            source[key]=[c[2],c[3],f'{path.name}:{n}']
    if set(edges)!=set(source): raise ValueError('Grafo y R3 no coinciden')
    seen={}
    for _,c in table(ux/'R4_4_INTERFACES.md',['Interfaz','Tipo','Entrega R3','Límite R3','Disposición vigente','Evidencia'],lambda c: bool(pattern.fullmatch(c[0]))):
        m=pattern.fullmatch(c[0])
        if not m: raise ValueError('Interfaz R4 incorrecta')
        key=('AIN-'+m[1],'AIN-'+m[2],c[1])
        if key in seen or source.get(key)!=[c[2],c[3],c[5]]: raise ValueError('Índice de interfaces alterado')
        expected=('Contrato mínimo R7-C1–C5 ratificado; evidencia futura.' if key==('AIN-S06','AIN-26A','B')
                  else 'Integración obligatoria antes de aceptación global (R1/R2).' if key[2]=='I'
                  else 'Gate de aceptación integral R5; evidencia futura de capacidad completa.' if key[1]=='AIN-32'
                  else 'Precedencia histórica protegida; no reabrir.' if key in {('AIN-01','AIN-02','B'),('AIN-02','AIN-03','B')}
                  else 'Bloqueo completo ratificado; necesidad independiente no certificada.')
        if c[4]!=expected: raise ValueError('Disposición de interfaz alterada')
        seen[key]=c[4]
    if set(seen)!=set(source): raise ValueError('Índice de interfaces incompleto')
    if digest(g)!=baseline(root)['graph_sha256']: raise ValueError('Grafo distinto de base ratificada R4.4a')
    return len(exe),len(edges)
def main(root=ROOT): return validate_graph(json.loads((root/GRAPH).read_text(encoding='utf-8')),root)
if __name__=='__main__':
    main()
    print('PASS: 64 ejecutables, 9 agregadores, 159 bloqueos, 5 integraciones, gate 32, R7/R7.1 y autorizaciones')
