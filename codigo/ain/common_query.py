"""Read-only composition of SC01 and SC02 (Roads and Quays)."""
from dataclasses import dataclass

from .catalog import Catalog
from .domain import Revision
from .families import FamilyContract, contract_for
from .ground import Ground


@dataclass(frozen=True)
class NetworkQuery:
    """Selected context, authoritative revision and contextual Ground (if any)."""
    contract: FamilyContract | None
    revision: Revision | None = None
    ground: Ground | None = None


def query_network(catalog: Catalog, *, family_context: str | None = None,
                  as_id: str | None = None, revision: int | None = None) -> NetworkQuery:
    """Read a contract and/or an exact stored revision, never the implicit latest.

    The context does not assign a family or change the real division. A missing
    context is neutral; Ground is exposed only for real Roads in Roads context.
    Other network contracts are deferred to S01.5.3. No write or inference.
    """
    if family_context is not None and family_context not in ("Roads", "Quays"):
        raise ValueError("Contexto no disponible en S01.5.2")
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
    ground = (selected.candidate.ground()
              if selected is not None and contract is not None
              and contract.road_geometry and selected.candidate.division == "Roads"
              else None)
    return NetworkQuery(contract, selected, ground)
