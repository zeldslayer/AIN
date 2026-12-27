"""AIN-02: source observations and exact dimensional adaptation (no regional certification)."""
from dataclasses import asdict, dataclass
from datetime import date
from decimal import Decimal
from fractions import Fraction
import re

UNITS = {'m': Fraction(1), 'cm': Fraction(1, 100), 'mm': Fraction(1, 1000),
         'ft': Fraction(3048, 10000), 'in': Fraction(254, 10000)}
MEANINGS = ('ancho neto', 'ancho agregado', 'ancho útil', 'huella', 'resguardo',
            'entre-ejes', 'cota longitudinal', 'cota vertical', 'coordenada X')
WIDTH_MEANINGS = MEANINGS[:5]
METHODS = ('sin adaptación', 'truncamiento', 'deliberada')


def _number(text):
    if not isinstance(text, str) or not re.fullmatch(r'[+-]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)', text):
        raise ValueError('Decimal textual finito requerido (punto decimal, sin exponente)')
    return Fraction(Decimal(text))


def _text(value):
    """Serialize a terminating rational exactly, independent of Decimal context."""
    numerator, denominator = value.numerator, value.denominator
    twos = fives = 0
    while denominator % 2 == 0:
        denominator //= 2
        twos += 1
    while denominator % 5 == 0:
        denominator //= 5
        fives += 1
    if denominator != 1:
        raise ValueError('Resultado decimal no finito')
    scale = max(twos, fives)
    digits = str(abs(numerator) * 2 ** (scale - twos) * 5 ** (scale - fives)).zfill(scale + 1)
    if scale:
        digits = (digits[:-scale] + '.' + digits[-scale:]).rstrip('0').rstrip('.')
    return ('-' if numerator < 0 else '') + digits


def _required(*fields):
    if not all(isinstance(x, str) and x.strip() for x in fields):
        raise ValueError('Completar los campos de fuente, contexto y motivo')


@dataclass(frozen=True)
class Source:
    reference: str
    title: str
    edition: str
    locator: str
    scope: str
    consulted_on: str

    def __post_init__(self):
        _required(self.reference, self.title, self.edition, self.locator, self.scope, self.consulted_on)
        if not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', self.consulted_on):
            raise ValueError('Fecha de consulta AAAA-MM-DD')
        date.fromisoformat(self.consulted_on)


@dataclass(frozen=True)
class Measure:
    source: Source
    original: str
    unit: str
    meaning: str
    context: str
    nominal_width: bool
    method: str
    reason: str
    minimum: str | None = None  # explicitly documented, same unit/meaning/context
    manual_m: str | None = None
    donor: bool = False

    def __post_init__(self):
        if not isinstance(self.source, Source):
            raise ValueError('Fuente requerida')
        _required(self.context, self.reason)
        if self.unit not in UNITS or self.meaning not in MEANINGS or self.method not in METHODS:
            raise ValueError('Unidad, significado o método no admitido')
        if type(self.nominal_width) is not bool or type(self.donor) is not bool:
            raise ValueError('Clasificación explícita requerida')
        raw = _number(self.original)
        if self.nominal_width and (self.meaning not in WIDTH_MEANINGS or raw <= 0 or self.donor):
            raise ValueError('Solo ancho nominal positivo de diseño, no observación de donante')
        if not self.nominal_width and self.method != 'sin adaptación':
            raise ValueError('No truncar ni adaptar datos no nominales')
        if self.nominal_width and self.method == 'sin adaptación' and (raw * UNITS[self.unit] * 10).denominator != 1:
            raise ValueError('Ancho nominal fuera de décima: elegir truncamiento o adaptación deliberada')
        if self.method == 'deliberada':
            chosen = _number(self.manual_m)
            if chosen <= 0 or (chosen * 10).denominator != 1:
                raise ValueError('Nominal deliberado positivo a décima requerido')
        elif self.manual_m is not None:
            raise ValueError('Valor manual solo con adaptación deliberada')
        if self.minimum is not None and _number(self.minimum) < 0:
            raise ValueError('Mínimo documentado no negativo requerido')
        if self.method == 'truncamiento' and self._nominal <= 0:
            raise ValueError('Truncamiento produciría ancho nulo; revisar adaptación')

    @property
    def _exact(self):
        return _number(self.original) * UNITS[self.unit]

    @property
    def exact_m(self):
        return _text(self._exact)

    @property
    def _nominal(self):
        if self.method == 'truncamiento':
            return Fraction(self._exact * 10 // 1, 10)
        if self.method == 'deliberada':
            return _number(self.manual_m)
        return self._exact if self.nominal_width else None

    @property
    def nominal_m(self):
        return None if self._nominal is None else _text(self._nominal)

    @property
    def diagnostic(self):
        evaluated = self._exact if self._nominal is None else self._nominal
        if self.minimum is not None and evaluated < _number(self.minimum) * UNITS[self.unit]:
            return 'No conformidad exacta: submínimo documentado'
        if self._nominal is not None and self._nominal != self._exact:
            return 'Adaptación no exacta: desviación del valor de fuente'
        return 'Sin desviación dimensional observada; no acredita conformidad'

    @property
    def regional_status(self):
        return 'Conformidad regional no acreditada; sin certificación CS1'

    def to_dict(self):
        # Derived values are recalculated on read, not parallel writable authorities.
        return asdict(self)

    @classmethod
    def from_dict(cls, record):
        fields = dict(record)
        fields['source'] = Source(**fields['source'])
        return cls(**fields)


@dataclass(frozen=True)
class WidthDerivation:
    total_m: str
    half_m: str
    centers_m: tuple[str, ...]
    edges_m: tuple[str, ...]


def derive_widths(widths_m, left_edge_m='0'):
    """AT-01 arithmetic only: no Ground geometry rules or automatic adaptation."""
    widths = tuple(_number(w) for w in widths_m)
    if not widths or any(w <= 0 for w in widths):
        raise ValueError('Anchos positivos requeridos')
    edge = _number(left_edge_m)
    edges, centers = [edge], []
    for width in widths:
        centers.append(edge + width / 2)
        edge += width
        edges.append(edge)
    total = sum(widths, Fraction(0))
    return WidthDerivation(_text(total), _text(total / 2), tuple(map(_text, centers)), tuple(map(_text, edges)))


def calculated_pw(total_m, central_m):
    total, central = _number(total_m), _number(central_m)
    if not 0 <= central < total:
        raise ValueError('Diferencia positiva requerida')
    return _text((total - central) / 2)
