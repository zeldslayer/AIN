"""R3: launch the actual AIN entry point and observe its application font."""
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


# Keep the real app alive for the remaining legacy widget tests.
_application = None


class TypographyTests(unittest.TestCase):
    def test_application_starts_with_proportional_noto_sans(self):
        global _application
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtGui import QFont, QFontInfo, QFontMetrics, QFontDatabase
        from PySide6.QtWidgets import QApplication
        from ain.__main__ import main

        def observe_app():
            global _application
            _application = QApplication.instance()
            font = _application.font()
            self.assertEqual(QFontInfo(font).family(), 'Noto Sans')
            self.assertIn('Regular', QFontDatabase.styles('Noto Sans'))
            self.assertIn('Bold', QFontDatabase.styles('Noto Sans'))
            probe = QFont(font)
            probe.setPixelSize(44)
            metrics = QFontMetrics(probe)
            self.assertGreater(metrics.horizontalAdvance('WWWW'), metrics.horizontalAdvance('iiii'))
            self.assertLess(metrics.horizontalAdvance('Nombre'), 264)
            return 0

        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(sys, 'argv', ['ain', '--db', str(Path(tmp) / 'test.sqlite3')]):
                with patch.object(QApplication, 'exec', side_effect=observe_app):
                    with self.assertRaises(SystemExit) as result:
                        main()
                    self.assertEqual(result.exception.code, 0)
