"""Domain values independent of SQLite and Qt. Candidate values and revision-scoped evidence."""
from dataclasses import dataclass, field
import json
from .evidence import Measure

DIVISIONS = ('Roads', 'Auxiliary Networks', 'Props', 'Decals')
STATES = ('conocido', 'desconocido', 'no aplicable', 'pendiente')


def json_text(value):
    # Exact decimal quantities are represented as strings, never binary floats.
    def check(item):
        if item is None or type(item) in (bool, int, str):
            return
        if isinstance(item, list):
            for child in item:
                check(child)
        elif isinstance(item, dict) and all(isinstance(k, str) for k in item):
            for child in item.values():
                check(child)
        else:
            raise ValueError('Use JSON values; represent exact decimals as strings.')
    check(value)
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


@dataclass(frozen=True)
class Datum:
    state: str
    value: object = None
    reason: str = ''
    candidate: object = None

    def __post_init__(self):
        if self.state not in STATES:
            raise ValueError('Estado de dato inválido')
        if self.state != 'conocido' and (self.value is not None or not self.reason.strip()):
            raise ValueError('Dato no conocido: valor nulo y motivo obligatorio')
        if self.state != 'pendiente' and self.candidate is not None:
            raise ValueError('Solo pendiente admite candidato separado')
        json_text(self.value)
        json_text(self.candidate)

    def to_dict(self):
        return dict(state=self.state, value=self.value, reason=self.reason, candidate=self.candidate)


@dataclass(frozen=True)
class Candidate:
    division: str
    name: str
    provenance: str
    code: str = ''
    regions: tuple[str, ...] = ()
    width: Datum = field(default_factory=lambda: Datum('desconocido', reason='Sin determinar'))
    original: Datum = field(default_factory=lambda: Datum('desconocido', reason='Sin fuente'))
    adaptation: Datum = field(default_factory=lambda: Datum('pendiente', reason='Sin decisión'))
    geometry: dict = field(default_factory=dict)
    references: tuple[str, ...] = ()
    evidence: tuple[Measure, ...] = ()

    def __post_init__(self):
        if self.division not in DIVISIONS or not self.name.strip() or not self.provenance.strip():
            raise ValueError('División, nombre y procedencia requeridos')
        if not all(isinstance(x, str) and x.strip() for x in (*self.regions, *self.references)):
            raise ValueError('Referencias y regiones no vacías')
        if len(set(self.regions)) != len(self.regions) or len(set(self.references)) != len(self.references):
            raise ValueError('Relación duplicada')
        json_text(self.geometry)
        if not isinstance(self.evidence, tuple) or not all(isinstance(x, Measure) for x in self.evidence):
            raise ValueError('Evidencia dimensional inválida')

    def ground(self):
        from .ground import Ground
        data = self.geometry.get('ground')
        return Ground.from_dict(data) if data is not None else None

    def with_ground(self, ground):
        from dataclasses import replace
        if self.division != 'Roads':
            raise ValueError('Ground vial requiere Roads')
        return replace(self, geometry={**self.geometry, 'ground': ground.to_dict()},
                       width=Datum('conocido', ground.dimensions()['W']))

    def payload(self):
        payload = dict(name=self.name, provenance=self.provenance, code=self.code,
                    regions=list(self.regions), width=self.width.to_dict(),
                    original=self.original.to_dict(), adaptation=self.adaptation.to_dict(),
                    geometry=self.geometry, references=list(self.references))
        if self.evidence:
            payload['evidence'] = [item.to_dict() for item in self.evidence]
        return payload

    @classmethod
    def from_payload(cls, division, payload):
        fields = dict(payload)
        for key in ('width', 'original', 'adaptation'):
            fields[key] = Datum(**fields[key])
        for key in ('regions', 'references'):
            fields[key] = tuple(fields[key])
        fields['evidence'] = tuple(Measure.from_dict(item) for item in fields.get('evidence', ()))
        return cls(division=division, **fields)


@dataclass(frozen=True)
class Revision:
    as_id: str
    revision: int
    candidate: Candidate
    production_state: str = 'Propuesto'
