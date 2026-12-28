"""Read-only composition of SC01–SC05 across the five network families."""
from dataclasses import dataclass

from .catalog import Catalog
from .domain import AIObservation, Candidate, Datum, Revision, VariantDeclarations, NSWApplicability, json_text
from .families import FamilyContract, contract_for
from .ground import Ground


@dataclass(frozen=True)
class ClassificationEvidence:
    family: Datum
    ai: Datum
    shader: Datum
    family_state: str
    ai_state: str
    shader_state: str
    family_reference: str
    observations: tuple[AIObservation, ...] | None
    observation_states: tuple[str, ...]
    ai_gate: str
    family_matches_context: bool
    certified: bool = False


def _classification(candidate: Candidate, context: FamilyContract | None) -> ClassificationEvidence:
    def state(field):
        return ('historical_absent' if candidate.classification_field_absent(field)
                else getattr(candidate, field).state)
    states = tuple(
        'field_absent' if item.field_absent else
        'unclassified' if candidate.ai.state != 'conocido' else
        'concordant' if item.ai.value == candidate.ai.value else 'discrepant'
        for item in candidate.observations or ()
    )
    gate = state('ai')
    if gate == 'conocido':
        gate = ('discrepant' if 'discrepant' in states else
                'concordant' if 'concordant' in states else 'declared_unconfirmed')
    return ClassificationEvidence(candidate.family, candidate.ai, candidate.shader,
                                  state('family'), state('ai'), state('shader'),
                                  candidate.family_reference, candidate.observations,
                                  states, gate, context is not None
                                  and candidate.family.state == 'conocido'
                                  and candidate.family.value == context.name)


@dataclass(frozen=True)
class ServiceAvailability:
    road_editor_available: bool
    production_state: str | None
    production_mode: str | None
    destinations: tuple[tuple[str, str], ...]
    certified: bool = False


_COMMON_DESTINATIONS = (
    ('AIN-18', 'curaduría de familias y N/S/W en su ámbito'),
    ('AIN-26A', 'revisiones, dependencias y producción en su ámbito'),
    ('S02', 'diccionario y evidencia de propiedades/AI'),
    ('S05', 'infraestructura visual específica'),
)
_AUXILIARY_DESTINATIONS = {
    'Quays': ('07B', 'AI y Bridge'),
    'Flood Walls': ('07C', 'colisión, bloqueo de agua, Basic no generalizable'),
    'Canals': ('07D', 'terreno, agua, AI y donante'),
    'Fences': ('07E', 'evidencia nativa pendiente'),
}


def _availability(contract: FamilyContract | None, selected: Revision | None):
    if contract is None and selected is None:
        return None
    destinations = _COMMON_DESTINATIONS if contract is not None else ()
    if contract is not None and contract.name in _AUXILIARY_DESTINATIONS:
        destinations += (_AUXILIARY_DESTINATIONS[contract.name],)
    return ServiceAvailability(
        contract is not None and contract.road_geometry
        and (selected is None or selected.candidate.division == 'Roads'),
        selected.production_state if selected is not None else None,
        'manual_future' if contract is not None else None,
        destinations,
    )


@dataclass(frozen=True)
class NetworkQuery:
    """Selected context, authoritative revision and contextual Ground (if any)."""
    contract: FamilyContract | None
    revision: Revision | None = None
    ground: Ground | None = None
    classification: ClassificationEvidence | None = None
    variants: VariantDeclarations | None = None
    nsw: NSWApplicability | None = None
    availability: ServiceAvailability | None = None


def query_network(catalog: Catalog, *, family_context: str | None = None,
                  as_id: str | None = None, revision: int | None = None,
                  variants: VariantDeclarations | None = None,
                  nsw: NSWApplicability | None = None) -> NetworkQuery:
    """Read a contract and/or an exact stored revision, never the implicit latest.

    The context does not assign a family or change the real division. A missing
    context is neutral; Ground is exposed only for real Roads in Roads context.
    All five network contracts are supported. No write or inference.
    """
    contract = contract_for(family_context) if family_context is not None else None
    if as_id is None:
        if revision is not None:
            raise ValueError("Revisión sin AS")
    elif type(revision) is not int or revision < 1:
        raise ValueError("Se requiere número de revisión explícito y positivo")
    try:
        selected = catalog.get(as_id, revision) if as_id is not None else None
    except OverflowError as exc:
        raise ValueError("Identidad o revisión fuera del rango del catálogo") from exc
    for declaration, expected in ((variants, VariantDeclarations), (nsw, NSWApplicability)):
        if declaration is not None:
            if (selected is None or not isinstance(declaration, expected)
                    or type(declaration.revision.revision) is not int
                    or declaration.revision != selected
                    or json_text(declaration.revision.candidate.payload())
                    != json_text(selected.candidate.payload())):
                raise ValueError("Declaración requiere la revisión real completa")
    if (nsw is not None and contract is not None and not contract.road_geometry
            and (nsw.applicability == 'applicable' or nsw.classification.candidate is not None)):
        raise ValueError("N/S/W vial fuera del contexto Roads")
    ground = (selected.candidate.ground()
              if selected is not None and contract is not None
              and contract.road_geometry and selected.candidate.division == "Roads"
              else None)
    return NetworkQuery(contract, selected, ground,
                        _classification(selected.candidate, contract) if selected is not None else None,
                        variants, nsw, _availability(contract, selected))
