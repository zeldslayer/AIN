import unittest, json, copy, shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from extraer_r3 import main, extract, validate, HEADERS, ROOT, GRAPH
from verificar_grafo import main as verify_graph, validate_graph
from verificar_precedencia import main as verify_precedence
class Regression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=main(ROOT)
        cls.graph=json.loads((ROOT/GRAPH).read_text(encoding='utf-8'))
    def test_original(self): self.assertEqual(len(self.rows),301)
    def test_missing_A(self):
        with self.assertRaises(ValueError): validate([r for r in self.rows if r['block']!='A'])
    def test_duplicate(self):
        with self.assertRaises(ValueError): validate(self.rows+[self.rows[1]])
    def test_missing_capacity(self):
        with self.assertRaises(ValueError): validate(self.rows[1:])
    def mutate_row(self, predicate, field, value):
        rows=copy.deepcopy(self.rows); next(r for r in rows if predicate(r))[field]=value
        with self.assertRaises(ValueError): validate(rows)
    def test_unknown_owner(self): self.mutate_row(lambda r:r['id']=='RC-001','owner','99')
    def test_wrong_existing_owner(self): self.mutate_row(lambda r:r['id']=='RC-001','owner','S03')
    def test_capacity_identity(self): self.mutate_row(lambda r:not r['id'],'owner','S99')
    def test_capacity_dictamen(self): self.mutate_row(lambda r:not r['id'],'dictamen','E: texto cambiado')
    def test_capacity_case(self): self.mutate_row(lambda r:not r['id'],'caso','texto cambiado')
    def test_primary_content(self): self.mutate_row(lambda r:r['id']=='RC-001','caso','texto cambiado')
    def test_primary_source(self): self.mutate_row(lambda r:r['id']=='RC-001','source','otra fuente')
    def test_duplicate_table(self):
        with TemporaryDirectory() as d:
            p=Path(d)/'a.md'; a=next((ROOT/'especificacion/ux').glob('AIN_*R3A*')).read_text(encoding='utf-8'); p.write_text(a+'\n'+a,encoding='utf-8')
            with self.assertRaises(ValueError): extract(p,'A')
    def test_orphan(self):
        with TemporaryDirectory() as d:
            p=Path(d)/'a.md'; a=next((ROOT/'especificacion/ux').glob('AIN_*R3A*')).read_text(encoding='utf-8'); p.write_text(a+'\n| S02 RC-001 | P68 | P: texto | caso |\n',encoding='utf-8')
            with self.assertRaises(ValueError): extract(p,'A')
    def test_unknown_row(self):
        with TemporaryDirectory() as d:
            p=Path(d)/'a.md'; p.write_text('| '+' | '.join(HEADERS['A'])+' |\n|---|---|---|---|\n| S02 RC-XXX | P68 | P: texto | caso |\n')
            with self.assertRaises(ValueError): extract(p,'A')
    def test_missing_table(self):
        with TemporaryDirectory() as d:
            p=Path(d)/'a.md'; p.write_text('sin tabla')
            with self.assertRaises(ValueError): extract(p,'A')
    def test_header(self):
        with TemporaryDirectory() as d:
            p=Path(d)/'a.md'; p.write_text('| Propietario / ID | Fuente | Dictamen | Caso |\n|---|---|---|---|\n| S02 RC-001 | P68 | P: texto | caso |\n')
            with self.assertRaises(ValueError): extract(p,'A')
    def root_mutation(self, fn):
        with TemporaryDirectory() as d:
            p=Path(d)
            shutil.copytree(ROOT/'especificacion/ux',p/'especificacion/ux')
            shutil.copytree(ROOT/'herramientas_documentales',p/'herramientas_documentales')
            (p/GRAPH).parent.mkdir(parents=True); shutil.copyfile(ROOT/GRAPH,p/GRAPH)
            fn(p)
            with self.assertRaises(ValueError): main(p)
    def test_json_corruption(self):
        def change(p):
            f=p/'especificacion/ux/R4_4_EXTRACCION_VERIFICADA.json'; a=json.loads(f.read_text()); a[0]['caso']='alterado'; f.write_text(json.dumps(a))
        self.root_mutation(change)
    def test_md_corruption(self):
        def change(p):
            f=p/'especificacion/ux/R4_4_INDICE_COMPLETO.md'; f.write_text(f.read_text().replace('RC-001 | S02','RC-001 | S03'))
        self.root_mutation(change)
    def test_graph_original(self): self.assertEqual(verify_graph(),(64,164))
    def mutate_graph(self,fn):
        g=copy.deepcopy(self.graph); fn(g)
        with self.assertRaises(ValueError): validate_graph(g)
    def ticket(self,g,k): return next(t for t in g['tickets'] if t['id']==k)
    def test_edge_swap(self): self.mutate_graph(lambda g:self.ticket(g,'AIN-26A')['blocked_by'].__setitem__(0,'AIN-02'))
    def test_cycle(self): self.mutate_graph(lambda g:self.ticket(g,'AIN-02')['blocked_by'].__setitem__(0,'AIN-32'))
    def test_topology(self): self.mutate_graph(lambda g:g['topological_order'].reverse())
    def test_gate(self): self.mutate_graph(lambda g:g['integration_gate_AIN_32'].__setitem__(0,'AIN-01'))
    def test_integration(self): self.mutate_graph(lambda g:g['integration_dependencies'][0].__setitem__('blocks_start',True))
    def test_r71(self): self.mutate_graph(lambda g:self.ticket(g,'AIN-26A')['blocked_by_conditions']['AIN-S06']['cases'].pop())
    def test_evidence(self): self.mutate_graph(lambda g:self.ticket(g,'AIN-26A')['blocked_by_conditions']['AIN-S06'].__setitem__('evidence_status','passed'))
    def test_authorization(self): self.mutate_graph(lambda g:self.ticket(g,'AIN-03').__setitem__('authorization','not-authorized'))
    def test_precedence_original(self): self.assertEqual(verify_precedence(),95)
    def copy_docs(self,p):
        shutil.copytree(ROOT/'especificacion/ux',p/'especificacion/ux')
        shutil.copytree(ROOT/'catalogo',p/'catalogo')
        shutil.copytree(ROOT/'herramientas_documentales',p/'herramientas_documentales')
        shutil.copytree((ROOT/GRAPH).parent,(p/GRAPH).parent)
    def test_precedence_title_anchor(self):
        with TemporaryDirectory() as d:
            p=Path(d); self.copy_docs(p)
            f=p/'especificacion/ux/R4_4_PRECEDENCIA_CANDIDATOS.md'
            f.write_text(f.read_text().replace('RC-001 / S02 | REQUISITOS_COMPLEMENTARIOS_RC104.md:5 |','RC-001 / S02 | REQUISITOS_COMPLEMENTARIOS_RC104.md:1 |'))
            with self.assertRaises(ValueError): verify_precedence(p)
    def test_precedence_disposition(self):
        with TemporaryDirectory() as d:
            p=Path(d); self.copy_docs(p)
            f=p/'especificacion/ux/R4_4_PRECEDENCIA_CANDIDATOS.md'
            f.write_text(f.read_text().replace('Candidato no vinculante; aplicar solo obligación ya ratificada.','Vinculante.',1))
            with self.assertRaises(ValueError): verify_precedence(p)
    def test_interface_disposition(self):
        with TemporaryDirectory() as d:
            p=Path(d); self.copy_docs(p)
            f=p/'especificacion/ux/R4_4_INTERFACES.md'
            f.write_text(f.read_text().replace('Bloqueo completo ratificado; necesidad independiente no certificada.','Sin bloqueo.',1))
            with self.assertRaises(ValueError): verify_graph(p)
if __name__=='__main__': unittest.main()
