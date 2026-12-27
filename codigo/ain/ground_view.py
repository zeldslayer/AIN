"""Rendering inputs; no inferred physical heights from free-text names."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ViewItem:
    id: str
    left: str
    right: str
    kind: str
    y: str | None = None


def scene(ground):
    return tuple(ViewItem(c['id'], c['left'], c['right'],
                          'marking' if s.marking else 'curb' if s.integrated_curb else 'surface')
                 for s, c in zip(ground.strips, ground.components()))


def pick_component(positions, x, selected_id=None, tolerance=3):
    """Cycle overlapping hit targets in physical order, marks first.

    Coordinates are display coordinates only; no geometry is changed.
    """
    points = [key for key, a, b in positions if a == b and abs(x-a) <= tolerance]
    # A drawn shared edge occupies a single integer pixel even when its
    # projected coordinate is fractional. Both adjacent surfaces own that pixel.
    pixel = round(x)
    surfaces = [key for key, a, b in positions
                if a != b and round(min(a,b)) <= pixel <= round(max(a,b))]
    hits = points + surfaces
    if not hits:
        return None
    if selected_id in hits:
        return hits[(hits.index(selected_id)+1) % len(hits)]
    return hits[0]


def project_positions(bounds, width):
    """Normalize exact coordinates before converting bounded ratios to pixels."""
    from .evidence import _number
    values = [(key, _number(a), _number(b)) for key, (a,b) in bounds.items()]
    extent = max((abs(x) for _, a,b in values for x in (a,b)), default=0) or 1
    half_span = max(1, width-24)/2
    center = width/2
    return [(key, center + float(a/extent)*half_span,
             center + float(b/extent)*half_span) for key,a,b in values]
