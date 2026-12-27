"""Bundled application typography; no global installation or style override."""
import os
from pathlib import Path


_FONT_DIR = Path(__file__).resolve().parent / 'resources' / 'fonts'
_FONT_FILES = ('NotoSans-Regular.ttf', 'NotoSans-Bold.ttf')


def create_application():
    """Create the Qt application with the bundled proportional font.

    Offscreen Qt's basic font database must see a real directory before
    initialization. Native Qt uses the normal platform database; both paths
    explicitly register the bundled faces. Retain the platform font size.
    """
    if os.environ.get('QT_QPA_PLATFORM', '').split(':', 1)[0] == 'offscreen':
        os.environ.setdefault('QT_QPA_FONTDIR', str(_FONT_DIR))
    from PySide6.QtGui import QFontDatabase, QFontInfo
    from PySide6.QtWidgets import QApplication

    app = QApplication([])
    for name in _FONT_FILES:
        path = _FONT_DIR / name
        font_id = QFontDatabase.addApplicationFont(str(path))
        if font_id < 0 or 'Noto Sans' not in QFontDatabase.applicationFontFamilies(font_id):
            raise RuntimeError(f'AIN: no se pudo registrar la fuente Noto Sans: {path}')
    font = app.font()
    font.setFamily('Noto Sans')
    app.setFont(font)
    if QFontInfo(app.font()).family() != 'Noto Sans':
        raise RuntimeError('AIN: Qt no resolvió la familia Noto Sans registrada.')
    return app
