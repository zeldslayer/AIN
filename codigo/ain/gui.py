"""Qt Widgets adapter for AIN-01/02. No domain calculations or promotion."""
import json
import sqlite3
from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QFormLayout, QLineEdit, QComboBox, QPushButton, QLabel, QMessageBox, QTextEdit)
from .domain import Candidate, Datum, STATES
from .evidence_gui import EvidenceDialog
from .ground_gui import GroundDialog


class DatumEditor(QWidget):
    def __init__(self):
        super().__init__()
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self.state = QComboBox()
        self.state.addItems(STATES)
        self.value = QLineEdit()
        self.value.setPlaceholderText('Valor JSON; null, false, 0, "8.0"')
        self.reason = QLineEdit()
        self.reason.setPlaceholderText('Motivo')
        self.candidate = QLineEdit()
        self.candidate.setPlaceholderText('Candidato JSON opcional')
        for widget in (self.state, self.value, self.reason, self.candidate):
            layout.addWidget(widget)
        self.state.currentTextChanged.connect(self._enabled)
        self._enabled(self.state.currentText())

    def _enabled(self, state):
        self.value.setEnabled(state == 'conocido')
        self.candidate.setEnabled(state == 'pendiente')

    def load(self, datum):
        self.state.setCurrentText(datum.state)
        self.value.setText(json.dumps(datum.value, ensure_ascii=False))
        self.reason.setText(datum.reason)
        self.candidate.setText('' if datum.candidate is None else json.dumps(datum.candidate, ensure_ascii=False))

    def read(self):
        state = self.state.currentText()
        return Datum(state, json.loads(self.value.text()) if state == 'conocido' else None,
                     self.reason.text(), json.loads(self.candidate.text()) if state == 'pendiente' and self.candidate.text().strip() else None)


class MainWindow(QMainWindow):
    def __init__(self, catalog):
        super().__init__()
        self.catalog = catalog
        self.current = None
        self.setWindowTitle('AIN — Vanilla Edition | AIN-03')
        self.resize(1100, 650)
        root = QWidget()
        self.setCentralWidget(root)
        layout = QVBoxLayout(root)
        layout.addWidget(QLabel('Primer candidato · SQLite local · sin certificación CS1'))
        toolbar = QHBoxLayout()
        self.lookup = QLineEdit()
        self.lookup.setPlaceholderText('AS-000001')
        toolbar.addWidget(self.lookup)
        self.open_button = QPushButton('Consultar AS')
        self.open_button.clicked.connect(self.open_asset)
        toolbar.addWidget(self.open_button)
        self.new_button = QPushButton('Nuevo candidato')
        self.new_button.clicked.connect(self.new_asset)
        toolbar.addWidget(self.new_button)
        layout.addLayout(toolbar)
        self.identity = QLabel()
        layout.addWidget(self.identity)
        form = QFormLayout()
        self.division = QComboBox()
        self.division.addItems(catalog.divisions())
        form.addRow('División', self.division)
        self.name, self.provenance, self.code, self.regions = (QLineEdit() for _ in range(4))
        for label, widget in [('Nombre', self.name), ('Motivo / procedencia', self.provenance), ('Código (manual)', self.code), ('Regiones (separadas por coma)', self.regions)]:
            form.addRow(label, widget)
        self.width = DatumEditor()
        self.original = DatumEditor()
        self.adaptation = DatumEditor()
        form.addRow('W vial (m, decimal como texto)', self.width)
        self.division.currentTextChanged.connect(lambda division: self.width.setEnabled(division == 'Roads'))
        form.addRow('Dato original', self.original)
        form.addRow('Adaptación', self.adaptation)
        self.references = QLineEdit()
        form.addRow('Referencias (lista JSON)', self.references)
        self.evidence_button = QPushButton('Evidencia y medidas exactas (0)')
        self.evidence_button.clicked.connect(self.edit_evidence)
        form.addRow('Evidencia de revisión', self.evidence_button)
        self.geometry = QTextEdit()
        self.geometry.setReadOnly(True)
        form.addRow('Geometría del borrador', self.geometry)
        self.ground_button = QPushButton('Editar Ground')
        self.ground_button.clicked.connect(self.edit_ground)
        form.addRow('Sección vial', self.ground_button)
        self.division.currentTextChanged.connect(self.update_ground_controls)
        layout.addLayout(form)
        self.save_button = QPushButton('Confirmar revisión')
        self.save_button.clicked.connect(self.confirm)
        layout.addWidget(self.save_button)
        self.status = QLabel()
        layout.addWidget(self.status)
        self.new_asset()

    def _load(self, candidate):
        self.division.setCurrentText(candidate.division)
        self.division.setEnabled(self.current is None)
        self.name.setText(candidate.name)
        self.provenance.setText(candidate.provenance)
        self.code.setText(candidate.code)
        self.regions.setText(', '.join(candidate.regions))
        self.references.setText(json.dumps(list(candidate.references), ensure_ascii=False))
        self.width.setEnabled(candidate.division == 'Roads')
        for widget, datum in ((self.width, candidate.width), (self.original, candidate.original), (self.adaptation, candidate.adaptation)):
            widget.load(datum)
        self.ground_draft = candidate.ground()
        self.update_ground_controls()
        self.evidence = candidate.evidence
        self.evidence_button.setText(f'Evidencia y medidas exactas ({len(self.evidence)})')
        self.refresh_geometry()
        self.identity.setText(f'{self.current.as_id} · revisión {self.current.revision} · {self.current.production_state}' if self.current else 'Sin AS · borrador no guardado')

    def refresh_geometry(self):
        geometry = dict(self.current.candidate.geometry) if self.current else {}
        if self.division.currentText() == 'Roads' and self.ground_draft is not None:
            geometry['ground'] = self.ground_draft.to_dict()
        self.geometry.setPlainText(json.dumps(geometry, ensure_ascii=False, indent=2))

    def update_ground_controls(self, *_):
        roads = self.division.currentText() == "Roads"
        self.ground_button.setEnabled(roads)
        self.width.setEnabled(roads and getattr(self, "ground_draft", None) is None)
        if hasattr(self, "ground_draft"):
            self.refresh_geometry()

    def edit_ground(self):
        dialog = GroundDialog(self, self.ground_draft)
        def apply():
            self.ground_draft = dialog.ground
            self.width.load(Datum("conocido", dialog.ground.dimensions()["W"]))
            self.update_ground_controls()
            self.status.setText("Ground en borrador; confirmar revisión para guardar.")
        dialog.accepted.connect(apply)
        dialog.open()

    def edit_evidence(self):
        dialog = EvidenceDialog(self, self.evidence)
        def apply():
            self.evidence = tuple(dialog.measures)
            self.evidence_button.setText(f'Evidencia y medidas exactas ({len(self.evidence)})')
            self.status.setText('Evidencia en borrador; confirmar revisión para guardar.')
        dialog.accepted.connect(apply)
        dialog.open()

    def new_asset(self):
        self.current = None
        self._load(Candidate(self.division.currentText(), 'Nuevo candidato', 'Por documentar'))
        self.name.clear()
        self.provenance.clear()
        self.status.setText('Sin escritura hasta confirmar.')

    def open_asset(self):
        try:
            self.current = self.catalog.get(self.lookup.text().strip())
            self._load(self.current.candidate)
            self.status.setText('Revisión recuperada de SQLite.')
        except (ValueError, KeyError, sqlite3.Error) as error:
            QMessageBox.warning(self, 'No se pudo consultar', str(error))

    def confirm(self):
        def split(text):
            return tuple(item.strip() for item in text.split(',') if item.strip())
        try:
            references = json.loads(self.references.text())
            if not isinstance(references, list):
                raise ValueError('Referencias: lista JSON requerida')
            division = self.division.currentText()
            width = self.width.read() if division == 'Roads' else (self.current.candidate.width if self.current else Datum('no aplicable', reason='W vial no aplica a esta división'))
            candidate = Candidate(self.division.currentText(), self.name.text(), self.provenance.text(),
                self.code.text(), split(self.regions.text()), width, self.original.read(),
                self.adaptation.read(), self.current.candidate.geometry if self.current else {}, tuple(references), self.evidence)
            if division == "Roads" and self.ground_draft is not None:
                candidate = candidate.with_ground(self.ground_draft)
            if self.current:
                self.current = self.catalog.confirm(self.current.as_id, self.current.revision, candidate)
            else:
                self.current = self.catalog.create(candidate)
            self.lookup.setText(self.current.as_id)
            self._load(self.current.candidate)
            self.status.setText('Confirmado en SQLite; sin promoción automática.')
        except (ValueError, KeyError, sqlite3.Error) as error:
            QMessageBox.warning(self, 'No se pudo confirmar', str(error))
