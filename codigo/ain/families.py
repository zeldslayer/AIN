"""Familias de Network: contrato temprano sin persistencia ni motor geométrico."""
from dataclasses import dataclass
from .domain import DIVISIONS


@dataclass(frozen=True)
class ParameterRule:
    applicability: str
    meaning: str | None
    reason: str


@dataclass(frozen=True)
class FamilyContract:
    name: str
    division: str
    road_geometry: bool = False
    parameters: tuple[tuple[str, ParameterRule], ...] = ()

    def parameter(self, field: str) -> ParameterRule:
        for name, rule in self.parameters:
            if name == field:
                return rule
        raise ValueError(f"Parámetro fuera del contrato: {field}")

    def require_applicable(self, field: str) -> ParameterRule:
        """Accept contextual parameters, not raw-only or unverified fields."""
        rule = self.parameter(field)
        if rule.applicability != "applicable":
            raise ValueError(f"{self.name}: {field} {rule.applicability} ({rule.reason})")
        return rule

    def require_road_geometry(self) -> None:
        """Guard access to road geometry; consumers must call this explicitly."""
        if not self.road_geometry:
            raise ValueError(f"{self.name}: geometría vial no aplicable")


_ROAD_RULES = (
    ("W", ParameterRule("applicable", "ancho total", "Contrato vial donde corresponde")),
    ("HW", ParameterRule("applicable", "semiancho", "Contrato vial donde corresponde")),
    ("PW", ParameterRule("applicable", "Pavement Width lateral", "Contrato vial donde corresponde")),
    ("C", ParameterRule("applicable", "ancho central", "Contrato vial donde corresponde")),
)
_QUAY_RULES = (
    ("W", ParameterRule("not_applicable", None, "Magnitud vial, no extrapolar")),
    ("HW", ParameterRule("applicable", "Corner Radius", "P45")),
    ("PW", ParameterRule("raw_only", None, "P46: conservar literal sin cálculo")),
    ("C", ParameterRule("not_applicable", None, "Magnitud vial, no extrapolar")),
)

_HALF_WIDTH_RULES = tuple(
    (field, ParameterRule("applicable", "semiancho", "P45") if field == "HW" else rule)
    for field, rule in _QUAY_RULES
)
_FENCE_RULES = tuple(
    (field, ParameterRule("unknown", None, "D01: falta evidencia dimensional"))
    for field in ("W", "HW", "PW", "C")
)

_CONTRACTS = {
    "Roads": FamilyContract("Roads", "Roads", True, _ROAD_RULES),
    "Quays": FamilyContract("Quays", "Auxiliary Networks", False, _QUAY_RULES),
    "Flood Walls": FamilyContract("Flood Walls", "Auxiliary Networks", False, _HALF_WIDTH_RULES),
    "Canals": FamilyContract("Canals", "Auxiliary Networks", False, _HALF_WIDTH_RULES),
    "Fences": FamilyContract("Fences", "Auxiliary Networks", False, _FENCE_RULES),
}


def contract_for(family: str) -> FamilyContract:
    try:
        return _CONTRACTS[family]
    except KeyError as exc:
        raise ValueError(f"Familia sin contrato: {family}") from exc


def catalog_divisions() -> tuple[str, ...]:
    return DIVISIONS


def families_for_division(division: str) -> tuple[str, ...]:
    if division not in DIVISIONS:
        raise ValueError(f"División desconocida: {division}")
    return tuple(c.name for c in _CONTRACTS.values() if c.division == division)
