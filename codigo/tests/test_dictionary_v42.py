"""V4.2: only fabricated ZIP fixtures through CatalogV3."""
from fractions import Fraction
import hashlib
import io
from pathlib import Path
import sqlite3
import struct
import tempfile
import unittest
from unittest.mock import patch
import warnings
from contextlib import chdir
import zipfile

from ain import dictionary_zip, netinfo_container
from ain.catalog_v3 import CatalogV3
from test_dictionary_v11 import RAW, PROVENANCE

ZIP = dict(PROVENANCE, source_kind='donor_export', format='zip',
           dialect='netinfo-zip-v1', name='fixture.zip')
WIDTH = {'NetInfo_Master_v2.tsv': 51, 'NetInfo_Master.tsv': 17,
         'NetInfo_Lanes.tsv': 11, 'NetInfo_LaneProps.tsv': 27,
         'NetInfo_Nodes.tsv': 30, 'NetInfo_Segments.tsv': 31}
HEAD = {n: '\t'.join(f'F{i}' for i in range(w)).encode() for n, w in WIDTH.items()}
HASHES = {n: hashlib.sha256(h).hexdigest() for n, h in HEAD.items()}
LIST = 'NetInfo_List.txt'


def fixture():
    files = {}
    for name, width in WIDTH.items():
        line = '\t'.join(['', ' 01 ', '', 'Ñ', '"A,B"', '0xF'] + [''] * (width-6))
        files[name] = HEAD[name] + b'\r\n' + (line.encode() + b'\r\n') * 2
    files[LIST] = b' Entry \n Entry \n'
    return files


def archive(files=None, method=8):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', method) as z:
        for name, data in (fixture() if files is None else files).items():
            z.writestr(zipfile.ZipInfo(name), data, compress_type=method)
    return buf.getvalue()


class DictionaryV42Tests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / 'test.db'
        here = chdir(tmp.name)
        here.__enter__()
        self.addCleanup(here.__exit__, None, None, None)
        self.headers = patch.dict(dictionary_zip.HEADERS, HASHES, clear=True)
        self.headers.start()
        self.addCleanup(self.headers.stop)

    def test_t03_round_trip(self):
        raw = archive()
        with CatalogV3(self.path) as c:
            result = c.import_source(raw, ZIP, 0)
            self.assertEqual((result['state'], result['revision']), ('new', 1))
            snap = c.query_revision(1)
            sid = result['source_id']
            self.assertEqual(snap['sources'], (dict(source_id=sid, raw_bytes=raw, provenance=ZIP),))
            self.assertEqual(snap['members'], tuple(dict(source_id=sid, member_no=i, member_name=n)
                                                    for i, n in enumerate(fixture(), 1)))
            rows = snap['occurrences']
            self.assertEqual(len(rows), 523)
            self.assertEqual(sum(r['kind'] == 'donor_header' for r in rows), 6)
            self.assertEqual(sum(r['kind'] == 'donor_row' for r in rows), 14)
            self.assertEqual(len(snap['bindings']), 523)
            self.assertFalse(snap['definitions'])
            self.assertTrue(all(b['binding_state'] == 'not_applicable' and b['property_id'] is None
                                for b in snap['bindings']))
            for i, data in enumerate(fixture().values(), 1):
                for j, line in enumerate(data.decode().splitlines(), 1):
                    group = [r for r in rows if (r['member_no'], r['record_no']) == (i, j)]
                    self.assertEqual(group[0]['raw_text'], line)
                    self.assertEqual([(r['ordinal'], r['parent_ordinal'], r['literal'], r['raw_text'])
                                      for r in group[1:]],
                                     [(k, 0, v, v) for k, v in enumerate(line.split('\t'), 1)])
            for r, b in zip(rows, snap['bindings'], strict=True):
                self.assertEqual(r['source_id'], sid)
                self.assertIsNone(r['entity_literal'])
                if r['ordinal'] == 0:
                    self.assertIsNone(r['literal'])
                    self.assertIsNone(r['parent_ordinal'])
                    header = r['member_no'] < 7 and r['record_no'] == 1
                    self.assertEqual(r['kind'], 'donor_header' if header else 'donor_row')
                else:
                    self.assertEqual(r['kind'], 'donor_field')
                self.assertEqual(b, {**{key: r[key] for key in
                                        ('source_id', 'member_no', 'record_no', 'ordinal')},
                                     'property_id': None, 'binding_state': 'not_applicable',
                                     'reason': 'documentary donor'})
            self.assertEqual(c.import_source(raw, ZIP, 1), dict(result, state='unchanged'))
        with CatalogV3(self.path) as c:
            self.assertEqual(c.query_revision('latest'), snap)
            self.assertEqual(c.query_semantic_revision(1)['members'], snap['members'])

    def state(self, catalog):
        return tuple(catalog.db.iterdump()), set(self.path.parent.rglob('*'))

    def rejected(self, raw, provenance=ZIP):
        with CatalogV3(self.path) as c:
            before = self.state(c)
            with self.assertRaises(ValueError):
                c.import_source(raw, provenance, 0)
        with CatalogV3(self.path) as c:
            self.assertEqual(self.state(c), before)
            with self.assertRaises(KeyError):
                c.query_revision('latest')

    def test_t04_text_contract(self):
        name = 'NetInfo_Lanes.tsv'
        data = fixture()[name]
        for bad in (b'', HEAD[name] + b'\r\n', b'\xef\xbb\xbf' + data,
                    data.replace(b'F0\tF1', b'F1\tF0'), data[:-2],
                    data.replace(b'\r\n', b'\n'), data + b'\r\n',
                    data.replace(b' 01 ', b'\xff'), data.replace(b' 01 ', b'\x00'),
                    data.replace(b' 01 ', b'\t'), data[:-3] + b'\r\n'):
            self.rejected(archive({**fixture(), name: bad}))
        for bad in (b'', b'\n', b'one\r\n', b'two', b'a\tb\n', b'a\n\nb\n', b'\xef\xbb\xbfx\n'):
            self.rejected(archive({**fixture(), LIST: bad}))

    def test_t04_no_synthetic_fallback(self):
        self.headers.stop()
        try:
            self.rejected(archive())
        finally:
            self.headers.start()
        self.rejected(archive(), dict(ZIP, dialect='unknown'))
        self.rejected(archive(), PROVENANCE)

    def test_t04_inclusive_record_budgets(self):
        for key, limit in [('MAX_LINES', 20), ('MAX_MEMBER_LINES', 3), ('MAX_OCCURRENCES', 523)]:
            with patch.object(dictionary_zip, key, limit - 1):
                self.rejected(archive())
            with patch.object(dictionary_zip, key, limit), CatalogV3(self.path) as c:
                self.assertEqual(c.import_source(archive(), ZIP, 0)['state'], 'new')
            self.path.unlink()
        self.rejected(archive({**fixture(), LIST: b'a' * 4097 + b'\n'}, 0))
        fields = [b'a' * 4096] * 4 + [b''] * 7
        name = 'NetInfo_Lanes.tsv'
        self.rejected(archive({**fixture(), name: HEAD[name] + b'\r\n' + b'\t'.join(fields) + b'\r\n'}, 0))

    def test_t04_inventory(self):
        files = fixture()
        files.pop(LIST)
        self.rejected(archive(files))
        self.rejected(archive({**fixture(), 'unknown': b'x'}))
        for alias in ('../a', '/a', 'C:\\a', 'NetInfo_list.txt', 'NetInfo_Master.tsv'):
            with warnings.catch_warnings(), io.BytesIO() as buf:
                warnings.simplefilter('ignore', UserWarning)
                with zipfile.ZipFile(buf, 'w') as z:
                    for name, data in files.items():
                        z.writestr(name, data)
                    z.writestr(alias, b'x\n')
                self.rejected(buf.getvalue())

    def test_t04_structure(self):
        raw = archive()
        cd = raw.index(b'PK\x01\x02')
        for bad in (raw[:-1], raw + b'x', b'x' + raw, b'', raw.replace(b'List.', b'List\0'),
                    raw.replace(b'Master', b'MASTER', 1), archive(method=12)):
            self.rejected(bad)
        for hits in ([(6, 1), (cd+8, 1)], [(6, 8), (cd+8, 8)], [(8, 0)],
                     [(14, 0), (cd+16, 0)], [(cd+38, 0xa1ff0000)], [(cd+42, 2)],
                     [(18, 0xffffffff)], [(22, 0)], [(cd+34, 1)], [(cd+42, 0xffffffff)]):
            buf = bytearray(raw)
            for offset, value in hits:
                struct.pack_into('<H' if offset in (6, 8, cd+8, cd+34) else '<I', buf, offset, value)
            self.rejected(bytes(buf))
        buf = bytearray(raw)
        buf[30 + len('NetInfo_Master_v2.tsv')] ^= 0x04
        self.rejected(bytes(buf))

    def test_t03_dos_metadata_and_reordered_directory(self):
        raw = archive(method=0)
        cd = raw.index(b'PK\x01\x02')
        entries = raw[cd:-22].split(b'PK\x01\x02')[1:]
        item = bytearray(entries[0])
        item[1] = 0
        struct.pack_into('<I', item, 34, 32)
        struct.pack_into('<H', item, 26, 36)
        extra = struct.pack('<HHIHHQQQ', 10, 32, 0, 1, 24, 0, 0, 0)
        entries[0] = bytes(item) + extra
        central = b''.join(b'PK\x01\x02' + e for e in reversed(entries))
        end = bytearray(raw[-22:])
        struct.pack_into('<I', end, 12, len(central))
        with CatalogV3(self.path) as c:
            c.import_source(raw[:cd] + central + end, ZIP, 0)
            self.assertEqual([r['member_name'] for r in c.query_revision(1)['members']],
                             list(reversed(fixture())))

    def test_t04_byte_limits(self):
        # First block must fail on the cell budget before a late bad CRC.
        line = b''.join(hashlib.sha256(str(i).encode()).hexdigest().encode() for i in range(4096))
        files = fixture()
        files.pop(LIST)
        buf = bytearray(archive({LIST: line + b'\n', **files}))
        buf[14] ^= 1
        buf[buf.index(b'PK\x01\x02')+16] ^= 1
        with CatalogV3(self.path) as c:
            with self.assertRaisesRegex(ValueError, 'Celda'):
                c.import_source(bytes(buf), ZIP, 0)

        raw = archive(method=0)
        for key, limit in [('MAX_ZIP', len(raw)), ('MAX_DIRECTORY', len(raw)-22-raw.index(b'PK\x01\x02')),
                           ('MAX_MEMBER', max(map(len, fixture().values()))),
                           ('MAX_TOTAL', sum(map(len, fixture().values()))), ('MAX_RATIO', 1)]:
            with patch.object(netinfo_container, key, limit-1):
                self.rejected(raw)
            with patch.object(netinfo_container, key, limit), CatalogV3(self.path) as c:
                c.import_source(raw, ZIP, 0)
            self.path.unlink()
        self.rejected(archive({**fixture(), LIST: b'a' * 4096 + b'\n'}))
        # Exact synthetic Deflate budget, then one byte less at identical compressed size.
        compressed = archive({**fixture(), LIST: b'a' * 1024 + b'\n'})
        with zipfile.ZipFile(io.BytesIO(compressed)) as z:
            size = z.getinfo(LIST).compress_size
        with patch.object(netinfo_container, 'MAX_RATIO', Fraction(1024, size)):
            self.rejected(compressed)
        with patch.object(netinfo_container, 'MAX_RATIO', Fraction(1025, size)), CatalogV3(self.path) as c:
            c.import_source(compressed, ZIP, 0)
            with patch.object(netinfo_container, 'MAX_ZIP', len(compressed)-1):
                with self.assertRaises(ValueError):
                    c.query_revision(1)

    def test_t04_identity_and_history(self):
        raw = archive()
        with CatalogV3(self.path) as c:
            original = c.import_source(raw, ZIP, 0)
            first = c.query_revision(1)
            with self.assertRaises(ValueError):
                c.import_source(raw, dict(ZIP, edition='other'), 1)
            with self.assertRaises(ValueError):
                c.import_source(raw, ZIP, 0)
            c.import_source(RAW, PROVENANCE, 1)
            self.assertEqual(c.import_source(raw, ZIP, 2),
                             dict(original, state='unchanged', revision=2))
            other = c.import_source(archive(method=0), ZIP, 2)
            self.assertNotEqual(original['source_id'], other['source_id'])
        with CatalogV3(self.path) as c:
            self.assertEqual(c.query_revision(1), first)
            self.assertEqual(len(c.query_revision('latest')['sources']), 3)

    def test_t04_rollback_after_writes(self):
        with CatalogV3(self.path) as c:
            c.import_source(RAW, PROVENANCE, 0)
            before = c.query_revision(1)
            full = self.state(c)
            c.db.execute("""CREATE TEMP TRIGGER stop_write BEFORE INSERT ON dict_occurrence
                WHEN NEW.member_no=7 BEGIN SELECT RAISE(ABORT,'late failure'); END""")
            with self.assertRaisesRegex(sqlite3.IntegrityError, 'late failure'):
                c.import_source(archive(), ZIP, 1)
        with CatalogV3(self.path) as c:
            self.assertEqual(self.state(c), full)
            self.assertEqual(c.query_revision('latest'), before)
            self.assertEqual(c.import_source(archive(), ZIP, 1)['state'], 'new')

    def test_t04_read_integrity(self):
        with CatalogV3(self.path) as c:
            c.import_source(archive(), ZIP, 0)
            for column, bad in [('member_sha256', '0'*64), ('member_name', 'another')]:
                with c.transaction():
                    c.db.execute(f'UPDATE dict_member SET {column}=? WHERE member_no=1', (bad,))
                with self.assertRaises(ValueError):
                    c.query_revision(1)
                with c.transaction():
                    c.db.execute(f'UPDATE dict_member SET {column}=? WHERE member_no=1',
                                 (hashlib.sha256(next(iter(fixture().values()))).hexdigest()
                                  if column == 'member_sha256' else next(iter(WIDTH)),))
            self.assertEqual(len(c.query_revision(1)['members']), 7)

    def test_t04_source_collision(self):
        with CatalogV3(self.path) as c:
            raw = archive()
            c.import_source(raw, ZIP, 0)
            with c.transaction():
                c.db.execute("UPDATE dict_source SET raw_bytes=?", (archive(method=0),))
            with self.assertRaises(ValueError):
                c.import_source(raw, ZIP, 1)
            with self.assertRaises(ValueError):
                c.query_revision(1)

    def test_t04_boundaries_and_large_stream(self):
        name = 'NetInfo_Lanes.tsv'
        fields = [b'a' * 4096] * 3 + [b'b' * 4086] + [b''] * 7
        row = b'\t'.join(fields)
        self.assertEqual(len(row), 16384)
        self.rejected(archive({**fixture(), name: HEAD[name] + b'\r\n' + row + b'x\r\n'}, 0))
        raw = archive({**fixture(), name: HEAD[name] + b'\r\n' + row + b'\r\n'}, 0)
        with CatalogV3(self.path) as c:
            c.import_source(raw, ZIP, 0)
            self.assertEqual(len(c.query_revision(1)['members']), 7)
            data = b''.join(hashlib.sha256(str(i).encode()).hexdigest().encode() + b'\n'
                            for i in range(3000))
            c.import_source(archive({**fixture(), LIST: data}), ZIP, 1)
            self.assertEqual(c.query_revision(2)['revision'], 2)

    def test_t04_crc_flags_and_undeclared_bytes(self):
        raw = archive(method=0)
        cd = raw.index(b'PK\x01\x02')
        for offset, mask in ((6, 1), (6, 8), (14, 1), (22, 1)):
            buf = bytearray(raw)
            buf[offset] ^= mask
            buf[cd+offset+2] ^= mask
            self.rejected(bytes(buf))
        buf = bytearray(raw[:cd] + b'gap' + raw[cd:])
        struct.pack_into('<I', buf, len(buf)-6, cd+3)
        self.rejected(bytes(buf))
        for bad in (None, memoryview(raw), bytearray(raw), 'file.zip'):
            self.rejected(bad)

    def test_t03_pending_deflate_output_at_block_boundary(self):
        # Some zlib versions consume all input before emitting the final LF.
        data = (b'b17ef6d19c7a5b1e' + b'abcde'*830)[:4096] + b'\n'
        with CatalogV3(self.path) as c:
            c.import_source(archive({**fixture(), LIST: data}), ZIP, 0)
            self.assertEqual(c.query_revision(1)['occurrences'][-1]['raw_text'], data[:-1].decode())
