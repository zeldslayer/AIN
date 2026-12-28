"""Domain values independent of SQLite and Qt. Candidate values and revision-scoped evidence."""
from dataclasses import asdict, dataclass, field
import json
from .evidence import Measure, Source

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
class AIObservation:
    """A source-specific observation, not a classification or compatibility claim."""
    prefab: str
    ai: Datum
    source: Source
    field_absent: bool = False

    def __post_init__(self):
        if not isinstance(self.prefab, str) or not self.prefab.strip() or not isinstance(self.source, Source):
            raise ValueError('Observación requiere prefab y fuente explícitos')
        if not isinstance(self.ai, Datum) or self.ai.state not in ('conocido', 'desconocido'):
            raise ValueError('Observación AI requiere dato literal o desconocido')
        if self.ai.state == 'conocido' and (not isinstance(self.ai.value, str) or not self.ai.value.strip()):
            raise ValueError('AI observada requiere literal no vacío')
        if type(self.field_absent) is not bool or self.field_absent != (self.ai.state == 'desconocido'):
            raise ValueError('Observación requiere AI literal o FIELD_ABSENT explícito')

    def to_dict(self):
        return dict(prefab=self.prefab, ai=self.ai.to_dict(), source=asdict(self.source),
                    field_absent=self.field_absent)

    @classmethod
    def from_dict(cls, value):
        fields = dict(value)
        fields['ai'] = Datum(**fields['ai'])
        fields['source'] = Source(**fields['source'])
        return cls(**fields)


# An omitted legacy field is not an explicitly persisted unknown Datum.
_CLASSIFICATION_FIELDS = ('family', 'ai', 'shader')
class _AbsentClassification(Datum):
    """Type marker survives copying; explicit Datum remains distinct."""


_ABSENT_CLASSIFICATION = _AbsentClassification('desconocido', reason='Campo ausente en la revisión histórica')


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
    family: Datum = _ABSENT_CLASSIFICATION
    ai: Datum = _ABSENT_CLASSIFICATION
    shader: Datum = _ABSENT_CLASSIFICATION
    family_reference: str = ''
    observations: tuple[AIObservation, ...] | None = None

    def classification_field_absent(self, field):
        if field not in _CLASSIFICATION_FIELDS:
            raise ValueError('Campo de clasificación desconocido')
        return isinstance(getattr(self, field), _AbsentClassification)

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
        from .families import contract_for
        for key in _CLASSIFICATION_FIELDS:
            datum = getattr(self, key)
            if not isinstance(datum, Datum):
                raise ValueError('Clasificación requiere Datum')
            # dataclasses.replace retains the marker's type. Only its unchanged
            # sentinel value denotes omission; an edited marker is an explicit Datum.
            if isinstance(datum, _AbsentClassification) and datum != _ABSENT_CLASSIFICATION:
                datum = Datum(datum.state, datum.value, datum.reason, datum.candidate)
                object.__setattr__(self, key, datum)
            values = (datum.value,) if datum.state == 'conocido' else (datum.candidate,) if datum.candidate is not None else ()
            for value in values:
                if not isinstance(value, str) or not value.strip():
                    raise ValueError('Clasificación requiere literal no vacío')
                if key == 'family' and contract_for(value).division != self.division:
                    raise ValueError('Familia incompatible con división')
        if not isinstance(self.family_reference, str):
            raise ValueError('Referencia de familia inválida')
        if self.family.state == 'conocido':
            if not self.family.reason.strip() or not self.family_reference.strip():
                raise ValueError('Familia conocida requiere motivo y referencia explícitos')
        elif self.family_reference:
            raise ValueError('Referencia de asignación requiere familia conocida')
        if self.observations is not None and (not isinstance(self.observations, tuple) or
                not all(isinstance(item, AIObservation) for item in self.observations)):
            raise ValueError('Observaciones AI inválidas')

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
        for key in _CLASSIFICATION_FIELDS:
            if not self.classification_field_absent(key):
                payload[key] = getattr(self, key).to_dict()
        if self.family_reference:
            payload['family_reference'] = self.family_reference
        if self.observations is not None:
            payload['observations'] = [item.to_dict() for item in self.observations]
        return payload

    @classmethod
    def from_payload(cls, division, payload):
        fields = dict(payload)
        for key in ('width', 'original', 'adaptation'):
            fields[key] = Datum(**fields[key])
        for key in ('regions', 'references'):
            fields[key] = tuple(fields[key])
        fields['evidence'] = tuple(Measure.from_dict(item) for item in fields.get('evidence', ()))
        for key in _CLASSIFICATION_FIELDS:
            if key in fields:
                fields[key] = Datum(**fields[key])
        if 'observations' in fields:
            fields['observations'] = tuple(AIObservation.from_dict(item) for item in fields['observations'])
        return cls(division=division, **fields)


@dataclass(frozen=True)
class Revision:
    as_id: str
    revision: int
    candidate: Candidate
    production_state: str = 'Propuesto'


@dataclass(frozen=True)
class VariantDescriptor:
    """Explicit variant label and elevation, neither is an AS or a generated ID."""
    variant: Datum
    elevation: Datum

    def __post_init__(self):
        for datum in (self.variant, self.elevation):
            if not isinstance(datum, Datum) or isinstance(datum, _AbsentClassification) or not isinstance(datum.reason, str):
                raise ValueError("La declaración requiere Datum explícito y motivo textual")
            if datum.state == "conocido" and (
                    not isinstance(datum.value, str) or not datum.value.strip()):
                raise ValueError("Una declaración conocida requiere literal no vacío")
            if datum.state == "pendiente" and datum.candidate is not None and (
                    not isinstance(datum.candidate, str) or not datum.candidate.strip()):
                raise ValueError("El valor candidato requiere literal no vacío")


@dataclass(frozen=True)
class VariantDeclarations:
    """Read-only declarations supplied for an existing revision; no discovery."""
    revision: Revision
    descriptors: tuple[VariantDescriptor, ...]

    def __post_init__(self):
        if not isinstance(self.revision, Revision):
            raise ValueError("Se requiere una revisión existente explícita")
        if not isinstance(self.descriptors, tuple) or not all(
                isinstance(item, VariantDescriptor) for item in self.descriptors):
            raise ValueError("Se requiere una tupla explícita de descriptores")
        if self.descriptors and self.revision.candidate.division not in ('Roads', 'Auxiliary Networks'):
            raise ValueError("Las variantes de red requieren una división de red")
        if self.revision.candidate.division == 'Auxiliary Networks':
            levels = {item.elevation.value for item in self.descriptors
                      if item.elevation.state == 'conocido'}
            if len(levels) > 1:
                raise ValueError("La red auxiliar admite un único nivel declarado")


@dataclass(frozen=True)
class NSWApplicability:
    """Explicit N/S/W assessment of a design revision against one context/rule."""
    revision: Revision
    context_reference: str
    applicability: str
    classification: Datum

    def __post_init__(self):
        if not isinstance(self.revision, Revision):
            raise ValueError('N/S/W requiere revisión explícita')
        if not isinstance(self.context_reference, str) or not self.context_reference.strip():
            raise ValueError('N/S/W requiere referencia de contexto o regla explícita')
        datum = self.classification
        if not isinstance(datum, Datum) or isinstance(datum, _AbsentClassification) or not isinstance(datum.reason, str):
            raise ValueError('N/S/W requiere Datum explícito y motivo textual')
        if datum.state == 'conocido' and datum.value not in ('N', 'S', 'W'):
            raise ValueError('Clase contextual N/S/W inválida')
        if datum.state == 'pendiente' and datum.candidate is not None and datum.candidate not in ('N', 'S', 'W'):
            raise ValueError('Candidato contextual N/S/W inválido')
        allowed_states = {
            'applicable': ('conocido', 'desconocido', 'pendiente'),
            'unknown': ('desconocido', 'pendiente'),
            'not_applicable': ('no aplicable',),
        }
        if not isinstance(self.applicability, str) or self.applicability not in allowed_states:
            raise ValueError('Aplicabilidad contextual inválida')
        if datum.state not in allowed_states[self.applicability]:
            raise ValueError('Aplicabilidad y estado de dato incompatibles')
        if self.revision.candidate.division != 'Roads' and (
                self.applicability == 'applicable' or datum.candidate is not None):
            raise ValueError('La clasificación N/S/W vehicular solo corresponde a diseños viales')
