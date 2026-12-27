"""Numeric Ground draft editor. Geometry is derived by Ground, not widgets."""
from uuid import uuid4
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QTableWidget, QTableWidgetItem, QPushButton, QAbstractItemView, QFormLayout, QComboBox, QHeaderView, QSizePolicy,
    QStyle, QStyleOptionComboBox, QLayout, QGridLayout, QStyledItemDelegate, QPlainTextEdit)
from PySide6.QtCore import QEvent, QSize, Signal, Qt, QRect
from PySide6.QtGui import QColor, QPainter, QPen, QPalette
from PySide6.QtWidgets import QWidget, QScrollArea
from .ground import Ground, Strip
from .evidence import _number
from .ground_view import scene, pick_component, project_positions


# Minimal dimensional vocabulary for Road/Ground, not a general asset dictionary.
_DIMENSIONS = {
    'W': ('Total Width (W)', 'Ancho total físico; derivado de las franjas.'),
    'HW': ('Half Width (HW)', 'Semiancho; valor nativo, calculado como W/2.'),
    'PW': ('Pavement Width (PW)', 'Ancho lateral por lado; valor nativo editable.'),
    'C': ('Central Width (C)', 'Ancho central derivado: W − 2PW.'),
}


_ZONES = {
    'PW izquierdo': _DIMENSIONS['PW'][0] + ' — izquierdo',
    'C': _DIMENSIONS['C'][0],
    'PW derecho': _DIMENSIONS['PW'][0] + ' — derecho',
}


def _contrast_ink(background):
    """Black or white, whichever maximizes relative-luminance contrast."""
    def linear(channel):
        return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4

    luminance = sum(weight * linear(channel) for weight, channel in
                    zip((0.2126, 0.7152, 0.0722), background.getRgbF()[:3]))
    return QColor('black' if (luminance + 0.05) / 0.05 >= 1.05 / (luminance + 0.05)
                  else 'white')


class GroundView(QWidget):
    component_selected = Signal(str)

    def __init__(self, title):
        super().__init__()
        self.title = title
        self.bounds = {}
        self.items = {}
        self.selected_id = None
        self.setMinimumHeight(100)
        self.coordinate_label = QLabel()
        self.coordinate_label.setWordWrap(True)
        self.coordinate_label.setTextFormat(Qt.TextFormat.PlainText)
        self.coordinate_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.coordinate_label.setToolTip('Coordenadas transversales exactas del perfil físico conocido; no son vértices de Mesh ni límites de Lane.')
        self.selected_center = None

    def set_section(self, ground, selected_id):
        self.items = {i.id: i for i in scene(ground)} if ground else {}
        self.bounds = {i.id: (i.left, i.right) for i in self.items.values()}
        self.selected_id = selected_id if selected_id in self.bounds else None
        self.selected_center = None
        self.coordinate_label.clear()
        if self.bounds:
            boundaries = sorted({x for pair in self.bounds.values() for x in pair}, key=_number)
            text = 'X Coordinate (m) · Límites físicos: ' + ' | '.join(x.replace('-', '−') for x in boundaries)
            if self.selected_id is not None:
                component = next(c for c in ground.components() if c['id'] == self.selected_id)
                self.selected_center = component['X']
                text += '\nCentro de selección: ' + self.selected_center.replace('-', '−') + ' m'
            self.coordinate_label.setText(text)
        self.update()

    def select_component(self, identity):
        if identity in self.bounds:
            self.component_selected.emit(identity)

    def positions(self):
        return project_positions(self.bounds, self.width())

    def paintEvent(self, event):
        painter = QPainter(self)
        background = self.palette().color(QPalette.ColorRole.Window)
        background.setAlpha(255)
        painter.setPen(_contrast_ink(background))
        painter.drawText(8, 16, self.title + ' · Ground (esquema)')
        frontal = self.title == 'Frontal'
        top = self.height() - 30 if frontal else 25
        bottom = self.height() - 12
        if frontal:
            painter.drawText(8, 33, 'Altura no determinada · perfil sin escala vertical')
        positions = self.positions()
        for key,a,b in positions:
            item = self.items[key]
            color = QColor('#3279ad' if key == self.selected_id else '#a9b4bd')
            painter.setPen(QPen(color, 3))
            if a == b:
                painter.setPen(QPen(QColor('#3279ad' if key == self.selected_id else '#303030'), 2,
                                    Qt.PenStyle.DashLine if item.kind == 'marking' else Qt.PenStyle.SolidLine))
                painter.drawLine(round(a), top, round(a), bottom)
            else:
                left, right = round(min(a,b)), round(max(a,b))
                painter.fillRect(left, top, max(1, right-left), bottom-top, color)
                painter.setPen(QColor('#303030'))
                painter.drawRect(left, top, right-left, bottom-top)
        if self.bounds:
            painter.setPen(QPen(QColor('#596570'), 1, Qt.PenStyle.DashDotLine))
            axis = round(self.width()/2)
            painter.drawLine(axis, top-5, axis, bottom)
            if self.selected_center is not None:
                _, left, right = next(p for p in positions if p[0] == self.selected_id)
                center = round((left+right)/2)
                if center != axis:
                    painter.setPen(QPen(QColor('#284d6a'), 1, Qt.PenStyle.DashLine))
                    painter.drawLine(center, top, center, bottom)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor('#374151'))
            for x in {round(value) for _, a, b in positions for value in (a, b)}:
                painter.drawEllipse(x-2, top-2, 5, 5)
            # Draw text last on an opaque palette-colored backing: the label can
            # cross a strip edge, center line or selection without losing contrast.
            label = 'X=0'
            metrics = painter.fontMetrics()
            ink = metrics.boundingRect(label)
            x = axis + 4
            baseline = bottom - 2
            backing = ink.translated(x, baseline).adjusted(-2, -2, 2, 2)
            painter.fillRect(backing, background)
            painter.setPen(_contrast_ink(background))
            painter.drawText(x, baseline, label)
        painter.end()

    def mousePressEvent(self, event):
        x = event.position().x()
        if not (self.height()-30 if self.title == 'Frontal' else 25) <= event.position().y() <= self.height()-12:
            return
        identity = pick_component(self.positions(), x, self.selected_id)
        if identity is not None:
            self.select_component(identity)



class _ZoneComboBox(QComboBox):
    """Reserve room for the longest zone name and the style's arrow."""
    def sizeHint(self):
        hint = super().sizeHint()
        if not self.count():
            return hint
        option = QStyleOptionComboBox()
        self.initStyleOption(option)
        option.rect = QRect(0, 0, hint.width(), hint.height())
        style = self.style()
        field = style.subControlRect(QStyle.ComplexControl.CC_ComboBox, option,
                                     QStyle.SubControl.SC_ComboBoxEditField, self)
        arrow = style.subControlRect(QStyle.ComplexControl.CC_ComboBox, option,
                                     QStyle.SubControl.SC_ComboBoxArrow, self)
        available = field.width()
        if arrow.isValid():
            if option.direction == Qt.LayoutDirection.RightToLeft:
                available = min(available, field.right() - arrow.right())
            else:
                available = min(available, arrow.left() - field.left())
        needed = max(self.fontMetrics().horizontalAdvance(self.itemText(i) + '  ')
                     for i in range(self.count()))
        hint.setWidth(hint.width() + max(0, needed - max(0, available)))
        return hint

    def minimumSizeHint(self):
        return self.sizeHint()


_DIAGNOSTIC_ROLE = Qt.ItemDataRole.UserRole + 1
_DIAGNOSTIC_COLORS = {'ERROR': '#842029', 'ADVERTENCIA': '#996515'}


class _DiagnosticDelegate(QStyledItemDelegate):
    def paint(self, painter, option, index):
        super().paint(painter, option, index)
        color = _DIAGNOSTIC_COLORS.get(index.data(_DIAGNOSTIC_ROLE))
        if color:
            painter.save()
            painter.setPen(QPen(QColor(color), 2))
            painter.drawRect(option.rect.adjusted(1, 1, -1, -1))
            painter.restore()

    def createEditor(self, parent, option, index):
        editor = super().createEditor(parent, option, index)
        if editor is not None:
            editor.setToolTip(index.data(Qt.ItemDataRole.ToolTipRole) or '')
            color = _DIAGNOSTIC_COLORS.get(index.data(_DIAGNOSTIC_ROLE))
            if color:
                editor.setStyleSheet(f'border: 2px solid {color};')
        return editor


# Presentation only: the domain owns diagnostic codes, conditions and order.
_DIAGNOSTIC_MESSAGES = {
    'W_NO_POSITIVO': 'El ancho total debe ser positivo.',
    'W_FUERA_RANGO': 'Ancho total fuera del rango de 8 a 64 m.',
    'PW_SUBMINIMO': 'PW inferior a 1,5 m.',
    'PW_INVALIDO': 'PW negativo o igual o superior al semiancho (HW).',
    'ANCHO_NEGATIVO': 'Hay dimensiones negativas.',
    'MARCA_CON_ANCHO': 'La marca debe tener ancho cero.',
    'BORDILLO_INTEGRADO_CON_ANCHO': 'El bordillo integrado debe tener ancho cero.',
    'ANCHO_UTIL_RESGUARDO': 'El ancho útil más el resguardo supera el ancho físico.',
}


def _diagnostic_messages(ground, issues):
    identities = {strip.id: (index, strip.name) for index, strip in enumerate(ground.strips, 1)}
    messages = []
    for issue in issues:
        code, separator, identity = issue.partition(':')
        message = _DIAGNOSTIC_MESSAGES.get(code, 'Diagnóstico adicional; consulte el detalle técnico.')
        if separator:
            component = identities.get(identity)
            if component is None:
                message = 'Franja no identificada: ' + message
            else:
                index, name = component
                message = f'Franja {index} — {" ".join(name.split())}: {message}'
        messages.append(message)
    return messages


class _DiagnosticPanel(QPlainTextEdit):
    """Fixed, selectable plain text with independent vertical scrolling."""

    def __init__(self):
        super().__init__()
        self.setReadOnly(True)
        self.setLineWrapMode(QPlainTextEdit.LineWrapMode.WidgetWidth)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setFixedHeight(120)

    def text(self):
        # Preserve the existing observable notice interface.
        return self.toPlainText()


class _NaturalButton(QPushButton):
    """Keep the style's full text width even during initial scroll layout."""

    def __init__(self, text):
        super().__init__(text)
        self.setAutoDefault(False)
        self.setMinimumWidth(self.sizeHint().width())

    def changeEvent(self, event):
        super().changeEvent(event)
        if event.type() in (QEvent.Type.FontChange, QEvent.Type.StyleChange):
            self.setMinimumWidth(self.sizeHint().width())


class _HorizontalSection(QScrollArea):
    """Keep wide controls accessible without lending their width to the editor.

    The main editor owns vertical scrolling; each wide row owns its horizontal
    overflow. Reserve the scrollbar height even when hidden, so resizing does
    not feed a changing vertical minimum back into the outer layout.
    """

    def __init__(self, row):
        super().__init__()
        self.setFrameShape(QScrollArea.Shape.NoFrame)
        self.setWidgetResizable(True)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        content = QWidget()
        row.setContentsMargins(0, 0, 0, 0)
        row.setSizeConstraint(QLayout.SizeConstraint.SetMinimumSize)
        content.setLayout(row)
        self.setWidget(content)
        content.installEventFilter(self)

    def sizeHint(self):
        hint = self.widget().sizeHint()
        return QSize(hint.width(), hint.height() + self.horizontalScrollBar().sizeHint().height())

    def minimumSizeHint(self):
        return QSize(0, self.sizeHint().height())

    def eventFilter(self, watched, event):
        if watched is self.widget() and event.type() in (
            QEvent.Type.LayoutRequest, QEvent.Type.FontChange, QEvent.Type.StyleChange
        ):
            self.updateGeometry()
        return super().eventFilter(watched, event)


class GroundDialog(QDialog):
    def __init__(self, parent, ground):
        super().__init__(parent)
        self.setWindowTitle('Ground — edición numérica')
        self.resize(950, 850)
        self.ground = ground or Ground('1.5')
        outer = QVBoxLayout(self)
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        content = QWidget()
        layout = QVBoxLayout(content)
        # Propagate changing child minima to the scroll area; scroll instead of clipping.
        layout.setSizeConstraint(QLayout.SizeConstraint.SetMinimumSize)
        self.scroll.setWidget(content)
        outer.addWidget(self.scroll)
        heading = QLabel('Ground · ' + _DIMENSIONS['PW'][0] + ' por lado (m)')
        heading.setWordWrap(True)
        layout.addWidget(heading)
        self.pw = QLineEdit(self.ground.pw)
        layout.addWidget(self.pw)
        self.table = QTableWidget(0, 6)
        self.table.setItemDelegate(_DiagnosticDelegate(self.table))
        self.table.setHorizontalHeaderLabels(['Nombre', 'Physical Width (m)', 'Useful Width (m)', 'Clearance (m)', 'Marca (0/1)', 'Bordillo integrado (0/1)'])
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        layout.addWidget(self.table)
        self.ids = []
        for strip in self.ground.strips:
            self.append_strip(strip)
        # Pair operations in two rows to avoid a global four-button minimum.
        buttons = QGridLayout()
        self.add_button = _NaturalButton('Añadir al final')
        self.add_button.clicked.connect(lambda: self.append_strip(Strip(uuid4().hex, 'Franja', '0')))
        buttons.addWidget(self.add_button, 0, 0)
        self.remove_button = _NaturalButton('Eliminar selección')
        self.remove_button.clicked.connect(self.remove_selected)
        buttons.addWidget(self.remove_button, 0, 1)
        self.up_button = _NaturalButton('Mover arriba')
        self.down_button = _NaturalButton('Mover abajo')
        self.up_button.clicked.connect(lambda: self.move_selected(-1))
        self.down_button.clicked.connect(lambda: self.move_selected(1))
        buttons.addWidget(self.up_button, 1, 0)
        buttons.addWidget(self.down_button, 1, 1)
        layout.addWidget(_HorizontalSection(buttons))
        insertion = QVBoxLayout()
        self.zone = _ZoneComboBox()
        self.zone.addItems(list(_ZONES))
        for i, name in enumerate(_ZONES.values()):
            self.zone.setItemData(i, name, Qt.ItemDataRole.ToolTipRole)
        self.zone.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToContents)
        self.zone.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.position = QComboBox()
        self.position.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        self.position.setMinimumContentsLength(12)
        self.position.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.position.view().setTextElideMode(Qt.TextElideMode.ElideNone)
        self.position.view().setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.position.currentIndexChanged.connect(
            lambda _: self.position.setToolTip(self.position.currentText()))
        self.insert_width = QLineEdit('0')
        self.insert_width.setFixedWidth(self.insert_width.fontMetrics().horizontalAdvance('-0000.0000') + 24)
        self.insert_button = _NaturalButton('Insertar en zona')
        self.insert_button.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.insert_button.clicked.connect(self.insert_selected_zone)
        self.zone.currentTextChanged.connect(self.refresh)
        # Separate the two groups so translated labels and large fonts cannot
        # force the position selector to a constant width in the scroll area.
        zone_row = QHBoxLayout()
        zone_row.addWidget(self.zone)
        zone_row.addStretch()
        insertion.addWidget(_HorizontalSection(zone_row))
        position_group = QVBoxLayout()
        position_label = QLabel('Posición válida')
        position_label.setWordWrap(True)
        position_group.addWidget(position_label)
        self.position.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
        position_group.addWidget(self.position)
        insertion.addLayout(position_group, 1)
        layout.addLayout(insertion)
        dimensions = QHBoxLayout()
        dimensions.addStretch()
        physical_label = QLabel('Physical Width (m)')
        for widget in (physical_label, self.insert_width, self.insert_button):
            dimensions.addWidget(widget)
        layout.addWidget(_HorizontalSection(dimensions))
        self.zone_context = QLabel()
        self.zone_context.setWordWrap(True)
        layout.addWidget(self.zone_context)
        form = QFormLayout()
        self.inspector = []
        for col in range(6):
            field = QLineEdit()
            field.textChanged.connect(lambda text, c=col: self.edit_selected(c, text))
            self.inspector.append(field)
            form.addRow(self.table.horizontalHeaderItem(col).text(), field)
        layout.addWidget(_HorizontalSection(form))
        self.front = GroundView('Frontal')
        self.plan = GroundView('Planta')
        for view in (self.front, self.plan):
            layout.addWidget(view)
            layout.addWidget(view.coordinate_label)
            view.component_selected.connect(self.select_component)
        self.center = QLabel()
        self.center.setWordWrap(True)
        layout.addWidget(self.center)
        self.partition = QLabel()
        self.partition.setWordWrap(True)
        self.partition.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        form.addRow("Desglose físico por zona", self.partition)
        self.table.currentCellChanged.connect(self.sync_inspector)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.detail = QLabel()
        self.detail.setWordWrap(True)
        self.detail.setTextFormat(Qt.TextFormat.PlainText)
        self.detail.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.detail.setToolTip('\n'.join(f'{name}: {hint}' for name, hint in _DIMENSIONS.values()))
        layout.insertWidget(2, self.detail)
        self.notice = _DiagnosticPanel()
        outer.addWidget(self.notice)
        self.ok_button = QPushButton('Aplicar al borrador')
        self.ok_button.clicked.connect(self.apply)
        outer.addWidget(self.ok_button)
        cancel = QPushButton('Cancelar')
        cancel.clicked.connect(self.reject)
        outer.addWidget(cancel)
        self.table.itemChanged.connect(self.refresh)
        self.pw.textChanged.connect(self.refresh)
        self.insert_width.textChanged.connect(self.refresh)
        self.refresh()

    def append_strip(self, strip):
        previous = self.table.blockSignals(True)
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.ids.append(strip.id)
        for col, value in enumerate((strip.name, strip.width, strip.useful, strip.clearance, int(strip.marking), int(strip.integrated_curb))):
            self.table.setItem(row, col, QTableWidgetItem(str(value)))
        self.table.blockSignals(previous)
        if not previous and hasattr(self, 'detail'):
            self.refresh()

    def remove_selected(self):
        row = self.table.currentRow()
        if row >= 0:
            previous = self.table.blockSignals(True)
            self.table.removeRow(row)
            self.ids.pop(row)
            self.table.blockSignals(previous)
            self.refresh()

    def select_component(self, identity):
        if identity in self.ids:
            self.table.setCurrentCell(self.ids.index(identity), 0)

    def sync_inspector(self, *_):
        row = self.table.currentRow()
        for col, field in enumerate(self.inspector):
            item = self.table.item(row, col) if row >= 0 else None
            field.blockSignals(True)
            field.setText(item.text() if item else '')
            field.setEnabled(item is not None)
            severity = item.data(_DIAGNOSTIC_ROLE) if item else ''
            tooltip = item.toolTip() if item else ''
            field.setToolTip(tooltip)
            color = _DIAGNOSTIC_COLORS.get(severity)
            field.setStyleSheet(f'border: 2px solid {color};' if color else '')
            field.blockSignals(False)
        self.up_button.setEnabled(row > 0)
        self.down_button.setEnabled(0 <= row < self.table.rowCount()-1)
        self.center.setText('')
        self.partition.setText('')
        try:
            ground = self.read()
        except (ValueError, ArithmeticError):
            ground = None
        identity = self.ids[row] if 0 <= row < len(self.ids) else None
        for view in (self.front, self.plan):
            view.set_section(ground, identity)
        if ground is not None and 0 <= row < len(self.ids):
            try:
                component = ground.components()[row]
                self.partition.setText("\n".join(
                    f"{p['zone']}: {p['width']} m"
                    for p in ground.parts() if p['id'] == identity))
                self.center.setText(f"Ground · X Coordinate (centro)={component['X']} m · límites {component['left']} / {component['right']} m")
            except (ValueError, ArithmeticError):
                pass

    def edit_selected(self, col, text):
        row = self.table.currentRow()
        item = self.table.item(row, col) if row >= 0 else None
        if item is not None and item.text() != text:
            item.setText(text)

    def move_selected(self, delta):
        row = self.table.currentRow()
        target = row + delta
        if row < 0 or not 0 <= target < len(self.ids):
            return
        try:
            edited = self.read().move(self.ids[row], target)
        except (ValueError, ArithmeticError) as error:
            self.show_notice("ERROR", str(error))
            return
        self.table.blockSignals(True)
        self.table.setRowCount(0)
        self.ids.clear()
        for strip in edited.strips:
            self.append_strip(strip)
        self.table.blockSignals(False)
        self.table.setCurrentCell(target, 0)
        self.refresh()

    def insert_selected_zone(self):
        try:
            strip = Strip(uuid4().hex, 'Franja', self.insert_width.text())
            ground = self.read()
            index = self.position.currentData()
            if index not in ground.valid_insertions(self.zone.currentText(), strip):
                raise ValueError("Seleccione una posición válida")
            edited = ground.insert(index, strip)
        except (ValueError, ArithmeticError, IndexError) as error:
            self.show_notice("ERROR", str(error))
            return
        previous = self.table.blockSignals(True)
        self.table.setRowCount(0)
        self.ids.clear()
        for item in edited.strips:
            self.append_strip(item)
        self.table.blockSignals(previous)
        self.table.setCurrentCell(self.ids.index(strip.id), 0)
        self.refresh()

    def read(self):
        strips = []
        for row, identity in enumerate(self.ids):
            values = [self.table.item(row, col).text() for col in range(6)]
            if any(v not in ('0', '1') for v in values[4:]):
                raise ValueError('Marca y bordillo: use 0 o 1')
            strips.append(Strip(identity, *values[:4], *(v == '1' for v in values[4:])))
        return Ground(self.pw.text(), tuple(strips))

    def show_notice(self, severity, message, technical=()):
        palette = {'ERROR': ('#fde8e7', '#842029'),
                   'ADVERTENCIA': ('#fff3cd', '#664d03'),
                   'INFO': ('#eef2f5', '#243746')}
        bg, fg = palette[severity]
        self.notice.setStyleSheet(f'background:{bg}; color:{fg}; padding:6px; border:1px solid {fg};')
        text = f'{severity}:\n{message}'
        if self.notice.text() != text:
            self.notice.setPlainText(text)
        self.notice.setToolTip('Detalle técnico:\n' + '\n'.join(technical) if technical else '')

    @staticmethod
    def _field_notice(field, severity, message):
        field.setToolTip(f'{severity}: {message}' if severity else message)
        color = _DIAGNOSTIC_COLORS.get(severity)
        field.setStyleSheet(f'border: 2px solid {color};' if color else '')

    def _pw_notice(self, ground):
        try:
            _number(self.pw.text())
        except ValueError:
            self._field_notice(self.pw, 'ERROR', 'Introduce un valor numérico válido en metros. Ejemplo: 3.25.')
            return
        issues = ground.diagnostics() if ground is not None else []
        messages = []
        if 'PW_SUBMINIMO' in issues:
            messages.append('Pavement Width (PW) debe ser de al menos 1,5 m.')
        if 'PW_INVALIDO' in issues:
            messages.append('Pavement Width debe ser no negativo e inferior a Half Width (HW).')
        self._field_notice(self.pw, 'ADVERTENCIA' if messages else '',
                           ' '.join(messages) or 'Pavement Width (PW): ancho por lado, en metros.')

    def _table_notices(self, ground):
        issues = set(ground.diagnostics()) if ground is not None else set()
        hints = ('Nombre de la franja.', 'Ancho físico (m).', 'Ancho útil (m).',
                 'Resguardo (m).', 'Marca: 0 para No, 1 para Sí.',
                 'Bordillo integrado: 0 para No, 1 para Sí.')
        previous = self.table.blockSignals(True)
        try:
            for row, identity in enumerate(self.ids):
                values = [self.table.item(row, col).text() for col in range(6)]
                messages = [[] for _ in values]
                errors = set()
                def warn(cols, message):
                    for col in cols:
                        messages[col].append(message)
                if not values[0]:
                    errors.add(0)
                    warn((0,), 'Introduce un nombre para la franja.')
                for col in (1, 2, 3):
                    try:
                        _number(values[col])
                    except ValueError:
                        errors.add(col)
                        warn((col,), 'Introduce un valor numérico válido en metros. Ejemplo: 3.25.')
                for col in (4, 5):
                    if values[col] not in ('0', '1'):
                        errors.add(col)
                        warn((col,), 'Introduce 0 para No o 1 para Sí.')
                if f'ANCHO_NEGATIVO:{identity}' in issues:
                    for col in (1, 2, 3):
                        if _number(values[col]) < 0:
                            warn((col,), 'El ancho o resguardo no puede ser negativo.')
                if f'MARCA_CON_ANCHO:{identity}' in issues:
                    warn((1, 4), 'Una marca debe tener ancho físico cero.')
                if f'BORDILLO_INTEGRADO_CON_ANCHO:{identity}' in issues:
                    warn((1, 5), 'Un bordillo integrado debe tener ancho físico cero.')
                if f'ANCHO_UTIL_RESGUARDO:{identity}' in issues:
                    warn((1, 2, 3), 'La suma del ancho útil y el resguardo supera el ancho físico.')
                for col, msgs in enumerate(messages):
                    item = self.table.item(row, col)
                    severity = 'ERROR' if col in errors else 'ADVERTENCIA' if msgs else ''
                    item.setData(_DIAGNOSTIC_ROLE, severity)
                    item.setToolTip(f'{severity}: {" ".join(msgs)}' if severity else hints[col])
        finally:
            self.table.blockSignals(previous)

    def _insertion_notice(self, ground):
        try:
            width = _number(self.insert_width.text())
        except ValueError:
            self._field_notice(self.insert_width, 'ERROR',
                               'Introduce un valor numérico válido en metros. Ejemplo: 3.25. '
                               'Corrige el ancho para insertar; no bloquea Aplicar al borrador.')
            return
        messages = []
        if width < 0:
            messages.append('El ancho físico no puede ser negativo.')
        if ground is not None and not self.position.count():
            message = 'El componente no ocuparía la zona solicitada después de recalcular la sección.'
            messages.append(message)
            self.position.setToolTip(message)
        self._field_notice(self.insert_width, 'ADVERTENCIA' if messages else '',
                           ' '.join(messages) or 'Ancho físico de la nueva franja, en metros.')

    def refresh(self, *_):
        ground = None
        zone_name = _ZONES[self.zone.currentText()]
        self.zone_context.setText('Zona: ' + zone_name)
        self.zone.setToolTip(zone_name)
        previous = self.position.currentData()
        self.position.clear()
        self.position.setToolTip('')
        self.insert_button.setEnabled(False)
        try:
            ground = self.read()
            self.detail.setText('\n'.join(f'{_DIMENSIONS[k][0]}: {v} m' for k,v in ground.dimensions().items()))
            issues = ground.diagnostics()
            self.ok_button.setEnabled(True)
            messages = _diagnostic_messages(ground, issues)
            severity = 'ADVERTENCIA' if issues else 'INFO'
            try:
                strip = Strip(uuid4().hex, 'Franja', self.insert_width.text())
                for index in ground.valid_insertions(self.zone.currentText(), strip):
                    if not ground.strips:
                        label = 'Insertar primera franja'
                    elif index == 0:
                        label = 'Antes de la primera franja'
                    elif index == len(ground.strips):
                        label = 'Después de la última franja'
                    else:
                        left = f'{index}: {ground.strips[index-1].name}'
                        right = f'{index+1}: {ground.strips[index].name}'
                        label = f'Entre {left} y {right}'
                    self.position.addItem(label, index)
                    self.position.setItemData(self.position.count()-1, label, Qt.ItemDataRole.ToolTipRole)
                if self.position.count():
                    old = self.position.findData(previous)
                    self.position.setCurrentIndex(max(0, old))
                    self.insert_button.setEnabled(True)
                else:
                    messages.append('Sin posiciones válidas: cambie zona o ancho.')
                    severity = 'ADVERTENCIA'
            except (ValueError, ArithmeticError) as error:
                messages.append(f'Ancho de inserción inválido: {error}')
                severity = 'ADVERTENCIA'
            self.show_notice(severity, "\n".join(messages) or "Geometría sin diagnósticos.", issues)
        except (ValueError, ArithmeticError) as error:
            self.detail.clear()
            self.show_notice('ERROR', str(error))
            self.ok_button.setEnabled(False)
        self._pw_notice(ground)
        self._table_notices(ground)
        self._insertion_notice(ground)
        # Keep the popup readable independently of the closed selector width.
        view = self.position.view()
        longest = max((self.position.fontMetrics().horizontalAdvance(self.position.itemText(i))
                       for i in range(self.position.count())), default=0)
        available = self.position.screen().availableGeometry().width()
        view.setMinimumWidth(min(longest + 40, max(1, available - 32)) if longest else 0)
        self.sync_inspector()

    def apply(self):
        self.ground = self.read()
        self.accept()
