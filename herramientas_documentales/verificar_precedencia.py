"""Segunda pasada: anclajes concretos y preservación de casos candidatos."""
import re
from extraer_r3 import ROOT,ID,main as extract_main,table
def main(root=ROOT,rows=None):
    rows=extract_main(root) if rows is None else rows
    ux=root/'especificacion/ux'
    expected={r['id']:r for r in rows if r['id'] and r['dictamen'].startswith('P:')}
    seen=set()
    for _,c in table(ux/'R4_4_PRECEDENCIA_CANDIDATOS.md',['ID / dueño','Fuente primaria localizada','Fundamento R3','Caso candidato','Disposición']):
        ident,owner=c[0].split(' / ')
        if ident not in expected or ident in seen: raise ValueError('Candidato ausente o duplicado')
        r=expected[ident]; seen.add(ident)
        disposition={'RC-026':'R7.1 vinculante exclusivamente para R7-C1–C5; resto candidato.','US-015':'Aclaración externa; AIN-03 protegido, sin cambio de aceptación.'}.get(ident,'Candidato no vinculante; aplicar solo obligación ya ratificada.')
        if owner!=r['owner'] or c[2]!=(r['source']+'; ' if r['source'] else '')+r['dictamen'] or c[3]!=r['caso'] or c[4]!=disposition: raise ValueError('Candidato alterado')
        file,n=c[1].rsplit(':',1)
        expected_file=next(f for prefix,f in [('RC-','REQUISITOS_COMPLEMENTARIOS_RC104.md'),('US-','COTEJO_US_097.md'),('AT-','COTEJO_AT_024.md'),('CP-','CRITERIOS_ORIGINALES.md'),('CV-','CRITERIOS_ORIGINALES.md'),('P101.','../../catalogo/RESOLUCION_P101.md')] if ident.startswith(prefix))
        if file!=expected_file: raise ValueError('Fuente primaria inesperada')
        lines=(ux/file).read_text(encoding='utf-8').splitlines()
        i=re.escape(ident)
        pattern=(r'^\|\s*'+i+r'\s*\|' if ident.startswith('P101.') else r'^- '+i+r':' if ident.startswith(('CP-','CV-')) else r'^## '+i+r'(?:\s|$)')
        matches=[j for j,line in enumerate(lines,1) if re.match(pattern,line)]
        if matches!=[int(n)]: raise ValueError(f'Anclaje incorrecto: {ident}: {n}, esperado {matches}')
    if seen!=set(expected): raise ValueError('Cobertura P incompleta')
    # Confirm actual ticket membership independent of residual index; protected cases are external.
    ticketdir=root/'.scratch/ain-vanilla-edition/revision_ux/issues'
    for r in rows:
        s=(ticketdir/f"AIN-{r['owner']}.md").read_text(encoding='utf-8')
        if r['id'] and not re.search(r'(?<![\w.-])'+re.escape(r['id'])+r'(?![\w.-])',s): raise ValueError('ID no está en ticket asignado')
        if r['owner'] not in ('01','02','03') and r['caso'] not in s: raise ValueError('Caso R3 no está en ticket asignado')
    return len(seen)
if __name__=='__main__':
    print(f'PASS: {main()} precisiones P y anclajes únicos; presencia de IDs y casos no protegidos en tickets')
