"""Manual Linux measurement. Run with PYTHONPATH=codigo:codigo/tests, outside CI."""
import resource
import tempfile
from pathlib import Path
from time import perf_counter
from unittest.mock import patch
from test_dictionary_v42 import CatalogV3, dictionary_zip, archive, HEAD, HASHES, LIST, ZIP, WIDTH


def measure():
    files = {}
    for (name, width), count in zip(WIDTH.items(), (761, 761, 4385, 31508, 2333, 1676), strict=True):
        files[name] = HEAD[name] + b'\r\n' + b''.join(
            (str(i) + '\tX123' * (width-1) + '\r\n').encode() for i in range(count))
    files[LIST] = b''.join(f'Synthetic{i}\n'.encode() for i in range(761))
    raw = archive(files, 0)
    with tempfile.TemporaryDirectory() as tmp, patch.dict(dictionary_zip.HEADERS, HASHES, clear=True):
        path = Path(tmp) / 'scale.db'
        with CatalogV3(path) as c:
            start = perf_counter()
            c.import_source(raw, ZIP, 0)
            elapsed = perf_counter() - start
        print('ZIP bytes', len(raw), 'DB bytes', path.stat().st_size, 'import seconds', round(elapsed, 3),
              'peak KiB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, flush=True)
        with CatalogV3(path) as c:
            start = perf_counter()
            snap = c.query_revision('latest')
            assert len(snap['occurrences']) == len(snap['bindings']) == 1115764
            print('query seconds', round(perf_counter()-start, 3), 'peak KiB',
                  resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, flush=True)


if __name__ == '__main__':
    measure()
