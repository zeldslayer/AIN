"""Synthetic only. Timings, DB bytes and Python allocation peak, not process RSS."""
from pathlib import Path
import sys
import tempfile
from time import perf_counter
import tracemalloc
from unittest.mock import patch

CODE = Path(__file__).resolve().parents[2]/'codigo'
sys.path[:0] = [str(CODE), str(CODE/'tests')]
from test_dictionary_v43 import CatalogV3, dictionary_zip, HASHES, ZIP, sample


def measure(path, label, call, *args):
    tracemalloc.reset_peak()
    start = perf_counter()
    result = call(*args)
    elapsed = perf_counter()-start
    peak = tracemalloc.get_traced_memory()[1]
    print(f'E07 {label} seconds={elapsed:.5f} db_bytes={path.stat().st_size} python_peak_bytes={peak}',
          flush=True)
    return result


with tempfile.TemporaryDirectory() as tmp, patch.dict(dictionary_zip.HEADERS, HASHES):
    path = Path(tmp)/'synthetic.db'
    tracemalloc.start()
    with CatalogV3(path) as c:
        for i in range(2):
            sid = measure(path, f'import-{i+1}', c.import_source, sample(props=500+i), ZIP, i*2)['source_id']
            if not i:
                first = sid
            measure(path, f'publish-{i+1}', c.publish_donor_links, i*2+1, sid)
            view = measure(path, f'query-first-{i+1}', c.query_donor_links, 'latest', first)
            if view['linked'] != 1508 or view['revision'] != i*2+2:
                raise ValueError('E07 synthetic population')
            del view
    tracemalloc.stop()
