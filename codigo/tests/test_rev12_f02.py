"""REV-12-F02: observe actual rendered contrast in GroundView, not its helper."""
import os
import unittest
from collections import Counter


def luminance(rgb):
    linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4
              for v in (c/255 for c in rgb)]
    return sum(v*w for v,w in zip(linear, (.2126,.7152,.0722)))


class Rev12F02Tests(unittest.TestCase):
    def test_axis_label_contrast_in_both_views_and_selection_states(self):
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6.QtWidgets import QApplication
        from PySide6.QtGui import QColor, QFont, QPalette
        from ain.ground import Ground, Strip
        from ain.ground_gui import GroundView
        app = QApplication.instance() or QApplication([])
        ground = Ground('1.5', (Strip('a','A','2'), Strip('b','B','6'), Strip('c','C','2')))
        for title in ('Planta', 'Frontal'):
            view = GroundView(title)
            self.addCleanup(view.close)
            view.resize(400, 130)
            font = QFont(view.font())
            font.setPixelSize(16)
            view.setFont(font)
            for background in ('#fafafa', '#202020'):
                palette = view.palette()
                palette.setColor(QPalette.ColorRole.Window, QColor(background))
                view.setPalette(palette)
                for selected in (None, 'b'):
                    with self.subTest(view=title, background=background, selected=selected):
                        view.set_section(ground, selected)
                        view.show()
                        app.processEvents()
                        image = view.grab().toImage()
                        dpr = image.devicePixelRatio()
                        def pixel(x,y):
                            return image.pixelColor(round(x*dpr), round(y*dpr)).getRgb()[:3]
                        x = round(view.width()/2)+4
                        baseline = view.height()-14
                        width = view.fontMetrics().horizontalAdvance('X=0')
                        colors = Counter(pixel(px,py) for px in range(x,x+width)
                                         for py in range(baseline-13,baseline+1))
                        bg = colors.most_common(1)[0][0]
                        # Non-antialiased cores of text must be present, at 4.5:1
                        # against their actual backing, not just a declared color.
                        light = luminance(bg)
                        strong = sum(n for color,n in colors.items()
                                     if (max(luminance(color),light)+.05) /
                                        (min(luminance(color),light)+.05) >= 4.5)
                        self.assertGreaterEqual(strong, 12, (bg, colors.most_common(5)))
                        # Selection and physical rendering outside the annotation are unchanged.
                        expected = '#3279ad' if selected else '#a9b4bd'
                        self.assertEqual(QColor(*pixel(x+width+10, baseline-5)).name(), expected)
