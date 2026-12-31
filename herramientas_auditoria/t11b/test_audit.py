"""Synthetic public audit seam: independent expected literals, no real input."""
import io, tempfile, unittest, zipfile, hashlib, csv
from pathlib import Path
from unittest.mock import patch
import AIN_T11B_AUDIT as a

class AuditTests(unittest.TestCase):
    def test_properties_literal_options_and_inventory(self):
        raw=b'#ROAD PROPERTIES\r\nWidth: Tiene estas opciones: A,B.\r\n\r\n#LANES\r\nWidth: exact'
        rows=list(a.properties_rows(raw))
        self.assertEqual(rows[2],(1,2,1,0,'option','Road','A',' A'))
        self.assertEqual(rows[3],(1,2,2,0,'option','Road','B','B.'))
        self.assertEqual(rows[-1],(1,5,0,None,'property','Lane','Width','Width: exact'))
        self.assertEqual(a.inventory_check(raw,b'linea_fuente\tlinea_original\n2\tWidth: Tiene estas opciones: A,B.\n5\tWidth: exact\n'),2)
        with self.assertRaises(ValueError): a.inventory_check(raw,b'linea_fuente\tlinea_original\n2\taltered\n5\tWidth: exact\n')
    def test_zip_and_actual_database(self):
        from ain import dictionary_zip
        from ain.catalog_v3 import CatalogV3
        payloads={}
        for name,w in a.WIDTH.items():
            payloads[name]=('\t'.join('X'+str(i) for i in range(w))+'\r\n'+'\t'.join(['']*(w-1)+['Ñ'])+'\r\n').encode()
        payloads[a.LIST]=b' A \n A \n'
        f=io.BytesIO()
        with zipfile.ZipFile(f,'w',zipfile.ZIP_STORED) as z:
            for n,b in payloads.items(): z.writestr(n,b)
        raw=f.getvalue()
        self.assertEqual(sum(1 for _ in a.zip_rows(raw)),350)
        heads={n:hashlib.sha256(payloads[n].split(b'\r\n')[0]).hexdigest() for n in a.WIDTH}
        with tempfile.TemporaryDirectory() as tmp, patch.dict(dictionary_zip.HEADERS,heads,clear=True):
            p=Path(tmp)/'fixture.sqlite3'
            props=b'#ROAD PROPERTIES\nWidth: Tiene estas opciones: A,B.\n'
            pv=a.provenance()
            result=a.reconcile(CatalogV3,p,props,raw,pv)
            self.assertEqual(result['total'],354)
            self.assertEqual(result['revision_counts'],[4,354])
            self.assertEqual(result['discrepancy_codes'],{'RAW_WITHOUT_CLAIM':1})
            self.assertEqual(result['documentary_no_claim'],1)
            with self.assertRaises(ValueError): a.reconcile(CatalogV3,p,props,raw,pv)
    def test_bad_zip_and_bad_text(self):
        with self.assertRaises(ValueError): list(a.properties_rows(b'#ROAD PROPERTIES\nX: Tiene estas opciones: A,,B'))
        b=io.BytesIO()
        with zipfile.ZipFile(b,'w') as z:z.writestr('../escape','x')
        with self.assertRaises(ValueError): list(a.zip_rows(b.getvalue()))
    def test_equal_count_mismatch(self):
        with self.assertRaises(ValueError): a.compare_rows([(1,2,'x')],[(1,2,'y')])
    def test_bad_hash_and_protected_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'fixture';p.write_bytes(b'synthetic')
            with self.assertRaises(ValueError): a.checked_read(p,'0'*64,100)
            self.assertEqual(a.checked_read(p,hashlib.sha256(b'synthetic').hexdigest(),100),b'synthetic')
            with self.assertRaises(ValueError): a.checked_read(p,hashlib.sha256(b'synthetic').hexdigest(),2)
if __name__=='__main__': unittest.main()
