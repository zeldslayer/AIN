"""Minimal source/measure editor; acceptance does not write until candidate confirmation."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QLineEdit, QComboBox, QCheckBox, QPushButton, QListWidget, QPlainTextEdit)
from .evidence import Source, Measure, UNITS, MEANINGS, METHODS

SOURCE_FIELDS = {'reference': 'Referencia estable / URL', 'title': 'Documento / fuente',
                 'edition': 'Edición', 'locator': 'Página / tabla', 'scope': 'Ámbito / condiciones',
                 'consulted_on': 'Fecha de consulta (AAAA-MM-DD)'}
MEASURE_FIELDS = {'original': 'Valor original (texto decimal)', 'context': 'Contexto de medida',
                  'reason': 'Motivo / evidencia de adaptación', 'minimum': 'Mínimo documentado (opcional, unidad original)',
                  'manual_m': 'Nominal deliberado (m, opcional)'}


class MeasureDialog(QDialog):
    def __init__(self, parent, measure=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.setWindowTitle('Fuente y medida · AIN-02')
        self.resize(680, 600)
        self.measure = None
        layout = QVBoxLayout(self)
        form = QFormLayout()
        self.fields = {}
        for key, label in (SOURCE_FIELDS | MEASURE_FIELDS).items():
            field = QLineEdit()
            self.fields[key] = field
            form.addRow(label, field)
        self.fields['minimum'].setPlaceholderText('Solo si la misma fuente acredita el mínimo para ese contexto')
        self.unit, self.meaning, self.method = QComboBox(), QComboBox(), QComboBox()
        for widget, options, label in ((self.unit, UNITS, 'Unidad original'),
                                       (self.meaning, MEANINGS, 'Significado'),
                                       (self.method, METHODS, 'Método de adaptación')):
            widget.addItems(list(options))
            form.addRow(label, widget)
        self.nominal_width = QCheckBox('Ancho nominal positivo de diseño AIN')
        self.donor = QCheckBox('Observación de donante (no normalizar)')
        form.addRow(self.nominal_width)
        form.addRow(self.donor)
        layout.addLayout(form)
        self.status = QLabel('Registrar solo datos acreditados o fixtures identificadas; no implica conformidad.')
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        buttons = QHBoxLayout()
        self.ok_button, self.cancel_button = QPushButton('Aceptar medida'), QPushButton('Cancelar')
        buttons.addWidget(self.ok_button)
        buttons.addWidget(self.cancel_button)
        layout.addLayout(buttons)
        self.ok_button.clicked.connect(self._accept_measure)
        self.cancel_button.clicked.connect(self.reject)
        if measure:
            for key in SOURCE_FIELDS:
                self.fields[key].setText(getattr(measure.source, key))
            for key in MEASURE_FIELDS:
                self.fields[key].setText(getattr(measure, key) or '')
            self.unit.setCurrentText(measure.unit)
            self.meaning.setCurrentText(measure.meaning)
            self.method.setCurrentText(measure.method)
            self.nominal_width.setChecked(measure.nominal_width)
            self.donor.setChecked(measure.donor)

    def _accept_measure(self):
        fields = {key: field.text() for key, field in self.fields.items()}
        try:
            source = Source(**{key: fields.pop(key) for key in SOURCE_FIELDS})
            for key in ('minimum', 'manual_m'):
                fields[key] = fields[key] or None
            self.measure = Measure(source=source, unit=self.unit.currentText(), meaning=self.meaning.currentText(),
                                   nominal_width=self.nominal_width.isChecked(), donor=self.donor.isChecked(),
                                   method=self.method.currentText(), **fields)
        except ValueError as error:
            self.status.setText(str(error))
            return
        self.accept()


class EvidenceDialog(QDialog):
    def __init__(self, parent, measures):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.setWindowTitle('Evidencia y medidas exactas · AIN-02')
        self.resize(780, 580)
        self.measures = list(measures)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel('Evidencia de la revisión · sin acreditación regional automática'))
        self.items = QListWidget()
        layout.addWidget(self.items)
        actions = QHBoxLayout()
        self.add_button = QPushButton('Añadir medida')
        self.edit_button = QPushButton('Editar medida')
        self.remove_button = QPushButton('Quitar del borrador')
        for button in (self.add_button, self.edit_button, self.remove_button):
            actions.addWidget(button)
        layout.addLayout(actions)
        self.detail = QPlainTextEdit()
        self.detail.setReadOnly(True)
        layout.addWidget(self.detail)
        buttons = QHBoxLayout()
        self.ok_button, self.cancel_button = QPushButton('Aplicar al borrador'), QPushButton('Cancelar')
        buttons.addWidget(self.ok_button)
        buttons.addWidget(self.cancel_button)
        layout.addLayout(buttons)
        self.add_button.clicked.connect(lambda: self._edit(None))
        self.edit_button.clicked.connect(lambda: self._edit(self.items.currentRow()))
        self.remove_button.clicked.connect(self._remove)
        self.items.currentRowChanged.connect(self._show)
        self.ok_button.clicked.connect(self.accept)
        self.cancel_button.clicked.connect(self.reject)
        self._refresh(0)

    def _refresh(self, index):
        self.items.clear()
        for item in self.measures:
            self.items.addItem(f'{item.meaning} · {item.original} {item.unit} · {item.source.reference}')
        self.items.setCurrentRow(min(index, len(self.measures) - 1))
        self._show(self.items.currentRow())

    def _show(self, index):
        selected = 0 <= index < len(self.measures)
        self.edit_button.setEnabled(selected)
        self.remove_button.setEnabled(selected)
        if not selected:
            self.detail.setPlainText('Sin medidas registradas. No inferir valores por ausencia de evidencia.')
            return
        item = self.measures[index]
        lines = [f'{label}: {getattr(item.source, key)}' for key, label in SOURCE_FIELDS.items()]
        lines += [f'Significado: {item.meaning}', f'Contexto: {item.context}',
                  f'Original: {item.original} {item.unit}', f'Conversión exacta: {item.exact_m} m',
                  f'Nominal AIN: {item.nominal_m + " m" if item.nominal_m is not None else "No aplica"}',
                  f'Donante: {"sí" if item.donor else "no"}', f'Método: {item.method}',
                  f'Motivo: {item.reason}', f'Mínimo documentado: {item.minimum + " " + item.unit if item.minimum is not None else "No acreditado"}',
                  item.diagnostic, item.regional_status]
        self.detail.setPlainText('\n'.join(lines))

    def _edit(self, index):
        if index is not None and not 0 <= index < len(self.measures):
            return
        editor = MeasureDialog(self, self.measures[index] if index is not None else None)
        def apply():
            if index is None:
                self.measures.append(editor.measure)
                self._refresh(len(self.measures) - 1)
            else:
                self.measures[index] = editor.measure
                self._refresh(index)
        editor.accepted.connect(apply)
        editor.open()

    def _remove(self):
        index = self.items.currentRow()
        if 0 <= index < len(self.measures):
            del self.measures[index]
            self._refresh(index)
