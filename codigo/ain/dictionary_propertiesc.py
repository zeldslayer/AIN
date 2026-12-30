"""Literal records from the explicitly selected PropertiesC text dialect."""
import re


FORMAT = {'source_kind': 'property_document', 'format': 'text',
          'dialect': 'propertiesc-text-v1', 'encoding': 'utf-8'}

_HEADINGS = {
    '#ROAD PROPERTIES': ('property', 'Road'),
    '#LANES': ('property', 'Lane'),
    '#LANE PROPERTIES PROPS': ('property', 'LaneProp'),
    '#SEGMENT PROPERTIES': ('property', 'Segment'),
    '#NODE PROPERTIES': ('property', 'Node'),
    '##Lane flags can be used to control when lane props are visible.': ('flag_description', 'Lane'),
    '##Segment flags are used to determine when certain segments appear or how they appear.': ('flag_description', 'Segment'),
    '##Node flags are used to determine when certain nodes or lane props appear.': ('flag_description', 'Node'),
}
_MARKER = 'Tiene estas opciones:'


def parse_records(raw):
    if not isinstance(raw, bytes):
        raise ValueError('Se requieren bytes originales')
    try:
        text = raw.decode('utf-8', errors='strict')
    except UnicodeDecodeError as exc:
        raise ValueError(f'UTF-8 inválido en byte {exc.start + 1}') from exc
    if text.startswith('\ufeff'):
        raise ValueError('BOM no admitido en línea 1')
    lines = text.split('\n')
    if text.endswith('\n'):
        lines.pop()
    records = []
    scope = None
    has_entry = False
    for number, physical in enumerate(lines, 1):
        terminated = number < len(lines) or text.endswith('\n')
        line = physical[:-1] if terminated and physical.endswith('\r') else physical
        def invalid(reason):
            return ValueError(f'{reason} en línea {number}')
        if '\x00' in line or '\r' in line:
            raise invalid('NUL o CR aislado')
        if not line:
            records.append((number, 'blank', None, None, None, line, ()))
        elif line in _HEADINGS:
            scope = _HEADINGS[line]
            records.append((number, 'heading', None, line, None, line, ()))
        else:
            if scope is None or line.startswith('#') or ': ' not in line:
                raise invalid('Registro estructural inválido')
            kind, entity = scope
            literal, description = line.split(': ', 1)
            if not literal:
                raise invalid('Literal vacío')
            has_entry = True
            options = []
            if kind == 'property' and _MARKER in description:
                if description.count(_MARKER) != 1:
                    raise invalid('Marcador repetido')
                fragments = description.split(_MARKER, 1)[1].split(',')
                for i, fragment in enumerate(fragments):
                    token = fragment.removeprefix(' ')
                    if i == len(fragments) - 1:
                        token = token.removesuffix('.')
                    if re.fullmatch(r'[A-Za-z0-9]+', token) is None:
                        raise invalid('Opción inválida')
                    options.append((token, fragment))
            records.append((number, kind, entity, literal, description, line, tuple(options)))
    if not has_entry:
        raise ValueError(f'Documento sin entradas en línea {len(lines)}')
    return records
