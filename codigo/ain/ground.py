"""Ground section: exact physical partition, independent of rendering."""
from dataclasses import dataclass, asdict, replace
from .evidence import _number, _text

@dataclass(frozen=True)
class Strip:
    id: str
    name: str
    width: str
    useful: str = '0'
    clearance: str = '0'
    marking: bool = False
    integrated_curb: bool = False

    def physical_width(self):
        return _number("0") if self.marking or self.integrated_curb else _number(self.width)

    def __post_init__(self):
        if not self.id or not self.name:
            raise ValueError('Identidad y nombre requeridos')
        for value in (self.width, self.useful, self.clearance):
            _number(value)

@dataclass(frozen=True)
class Ground:
    pw: str
    strips: tuple[Strip, ...] = ()

    def __post_init__(self):
        _number(self.pw)
        if len({s.id for s in self.strips}) != len(self.strips):
            raise ValueError('ID de franja duplicado')

    def dimensions(self):
        w = sum((s.physical_width() for s in self.strips), 0)
        pw = _number(self.pw)
        return {k:_text(v) for k,v in dict(W=w, HW=w/2 if w else _number('0'), PW=pw, C=w-2*pw).items()}

    def components(self):
        """Full component bounds and center, independent of zone partitions."""
        x = -_number(self.dimensions()["HW"])
        result = []
        for s in self.strips:
            width = s.physical_width()
            end = x + width
            result.append(dict(id=s.id, left=_text(x), right=_text(end),
                               width=_text(width), X=_text((x+end)/2)))
            x = end
        return result

    def parts(self):
        d = self.dimensions()
        hw, pw = _number(d['HW']), _number(d['PW'])
        x = -hw
        result = []
        for s in self.strips:
            end = x + s.physical_width()
            cuts = [x] + sorted({b for b in (-hw+pw, hw-pw) if x < b < end}) + [end]
            for a,b in zip(cuts,cuts[1:]):
                center = (a+b)/2
                zone = 'PW izquierdo' if center < -hw+pw else 'PW derecho' if center > hw-pw else 'C'
                result.append(dict(id=s.id, zone=zone, left=_text(a), right=_text(b), width=_text(b-a), X=_text(center)))
            x = end
        return result

    def diagnostics(self):
        d = self.dimensions()
        pw, hw = _number(d['PW']), _number(d['HW'])
        issues = []
        if hw <= 0:
            issues.append('W_NO_POSITIVO')
        if not _number("8") <= _number(d["W"]) <= _number("64"):
            issues.append("W_FUERA_RANGO")
        if 0 <= pw < _number('1.5'):
            issues.append('PW_SUBMINIMO')
        if pw < 0 or pw >= hw:
            issues.append('PW_INVALIDO')
        for s in self.strips:
            width, useful, clearance = map(_number, (s.width, s.useful, s.clearance))
            if min(width, useful, clearance) < 0:
                issues.append(f'ANCHO_NEGATIVO:{s.id}')
            if s.marking and width != 0:
                issues.append(f'MARCA_CON_ANCHO:{s.id}')
            if s.integrated_curb and width != 0:
                issues.append(f"BORDILLO_INTEGRADO_CON_ANCHO:{s.id}")
            if useful + clearance > s.physical_width():
                issues.append(f'ANCHO_UTIL_RESGUARDO:{s.id}')
        return issues

    def insert(self, index, strip):
        if not 0 <= index <= len(self.strips):
            raise IndexError(index)
        return replace(self, strips=self.strips[:index]+(strip,)+self.strips[index:])

    def valid_insertions(self, zone, strip):
        """Physical boundaries whose resulting partition includes the requested zone."""
        return tuple(i for i in range(len(self.strips)+1)
                     if any(p['id'] == strip.id and p['zone'] == zone
                            for p in self.insert(i, strip).parts()))

    def insert_in_zone(self, zone, position, strip):
        """Insert at a physical boundary in the current zone, without resizing neighbours."""
        zones = ('PW izquierdo', 'C', 'PW derecho')
        if zone not in zones:
            raise ValueError('Zona desconocida')
        parts = self.parts()
        ids = {p['id'] for p in parts if p['zone'] == zone}
        indices = [i for i, s in enumerate(self.strips) if s.id in ids]
        if not 0 <= position <= len(indices):
            raise IndexError(position)
        if indices:
            index = indices[position] if position < len(indices) else indices[-1] + 1
        else:
            later = {p['id'] for p in parts if zones.index(p['zone']) > zones.index(zone)}
            index = next((i for i, s in enumerate(self.strips) if s.id in later), len(self.strips))
        edited = self.insert(index, strip)
        if not any(p["id"] == strip.id and p["zone"] == zone for p in edited.parts()):
            raise ValueError("La franja no ocupa la zona solicitada tras recalcular")
        return edited

    def remove(self, strip_id):
        self._index(strip_id)
        return replace(self, strips=tuple(s for s in self.strips if s.id != strip_id))

    def _index(self, strip_id):
        return next(i for i,s in enumerate(self.strips) if s.id == strip_id) if any(s.id == strip_id for s in self.strips) else self._missing(strip_id)

    @staticmethod
    def _missing(strip_id):
        raise KeyError(strip_id)

    def move(self, strip_id, index):
        strip = self.strips[self._index(strip_id)]
        return self.remove(strip_id).insert(index, strip)

    def modify(self, strip_id, **changes):
        i = self._index(strip_id)
        if 'id' in changes:
            raise ValueError('Identidad de franja inmutable')
        return replace(self, strips=self.strips[:i]+(replace(self.strips[i], **changes),)+self.strips[i+1:])

    def to_dict(self):
        return {'pw': self.pw, 'strips': [asdict(s) for s in self.strips]}

    @classmethod
    def from_dict(cls, data):
        return cls(data['pw'], tuple(Strip(**s) for s in data['strips']))
