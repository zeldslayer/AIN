"""Bounded reader for the seven classic ZIP entries allowed by Z01 and Z06."""
from dataclasses import dataclass
import stat
import struct
import zlib


MAX_ZIP = 16 * 1024**2
MAX_DIRECTORY = 64 * 1024
MAX_MEMBER = 12 * 1024**2
MAX_TOTAL = 24 * 1024**2
MAX_RATIO = 100
_END = struct.Struct('<4s4H2IH')
_CENTRAL = struct.Struct('<4s6H3I5H2I')
_LOCAL = struct.Struct('<4s5H3I2H')


@dataclass(frozen=True)
class _Entry:
    name: str
    method: int
    crc: int
    packed: int
    size: int
    offset: int
    start: int


def _check(condition):
    if not condition:
        raise ValueError('Estructura o integridad ZIP inválida')


def _timestamps(extra):
    # Local and central time metadata need not coincide. Never accept path overrides.
    while extra:
        tag, length = struct.unpack_from('<HH', extra)
        _check(length + 4 <= len(extra))
        payload = extra[4:4+length]
        if tag == 0x000a:
            _check(length == 32 and payload[:8] == b'\0\0\0\0\1\0\x18\0')
        else:
            _check(tag == 0x5455 and length in (1, 5, 9, 13))
        extra = extra[4+length:]


def _entry(raw, pos, directory, remaining):
    (sig, made, needed, flags, method, _, _, crc, packed, size, n, x, comment,
     disk, _, attrs, offset) = _CENTRAL.unpack_from(raw, pos)
    _check(sig == b'PK\x01\x02' and disk == 0 and needed <= 20)
    _check(method in (0, 8) and not flags & ~(0x806 if method == 8 else 0x800))
    _check(not attrs & 0x418 and stat.S_IFMT(attrs >> 16) in (0, stat.S_IFREG))
    _check(0 < size <= MAX_MEMBER and packed > 0 and size <= MAX_RATIO * packed)
    _check(method != 0 or size == packed)
    pos += _CENTRAL.size
    name = raw[pos:pos+n]
    _check(name in remaining)
    remaining.remove(name)
    _timestamps(raw[pos+n:pos+n+x])
    local = _LOCAL.unpack_from(raw, offset)
    _check(local[0] == b'PK\x03\x04' and local[1:4] == (needed, flags, method))
    _check(local[6:10] == (crc, packed, size, n))
    base = offset + _LOCAL.size
    _check(raw[base:base+n] == name)
    start = base + n + local[-1]
    _check(start + packed <= directory)
    _timestamps(raw[base+n:start])
    entry = _Entry(name.decode('ascii'), method, crc, packed, size, offset, start)
    return entry, pos + n + x + comment


def _directory(raw, names):
    _check(_END.size <= len(raw) <= MAX_ZIP)
    end = raw.rfind(b'PK\x05\x06', max(0, len(raw)-65535-_END.size))
    _check(end >= 0)
    _, disk, origin, local_count, total, length, directory, comment = _END.unpack_from(raw, end)
    _check(disk == origin == 0 and local_count == total == len(names) == 7)
    _check(directory + length == end and length <= MAX_DIRECTORY and end + _END.size + comment == len(raw))
    remaining = {name.encode('ascii') for name in names}
    entries = []
    pos = directory
    for _ in range(total):
        entry, pos = _entry(raw, pos, directory, remaining)
        entries.append(entry)
    _check(pos == end and not remaining)
    cursor = 0
    for entry in sorted(entries, key=lambda member: member.offset):
        _check(entry.offset == cursor)
        cursor = entry.start + entry.packed
    _check(cursor == directory)
    size = sum(e.size for e in entries)
    _check(size <= MAX_TOTAL and size <= MAX_RATIO * sum(e.packed for e in entries))
    return entries


_BLOCK = 4096


def _payload(payload, entry):
    stream = zlib.decompressobj(-15) if entry.method else None
    count = crc = 0
    for pos in range(0, len(payload), _BLOCK):
        pending = payload[pos:pos+_BLOCK]
        # zlib may retain decoded bytes after consuming the last input byte.
        last = pos + _BLOCK >= len(payload)
        while pending or (last and stream is not None and not stream.eof):
            if stream is None:
                chunk, pending = bytes(pending), b''
            else:
                chunk = stream.decompress(pending, min(_BLOCK, entry.size-count+1))
                _check(not stream.unused_data)
                _check(chunk or stream.eof or len(stream.unconsumed_tail) < len(pending))
                pending = stream.unconsumed_tail
            count += len(chunk)
            _check(count <= entry.size)
            crc = zlib.crc32(chunk, crc)
            if chunk:
                yield chunk
    _check(stream is None or stream.eof)
    _check(count == entry.size and crc == entry.crc)


def read(raw, names):
    try:
        entries = _directory(raw, names)
    except struct.error as exc:
        raise ValueError('ZIP truncado') from exc
    for entry in entries:
        payload = memoryview(raw)[entry.start:entry.start+entry.packed]
        yield entry.name, _checked_blocks(payload, entry)


def _checked_blocks(payload, entry):
    try:
        yield from _payload(payload, entry)
    except zlib.error as exc:
        raise ValueError('Deflate inválido') from exc
