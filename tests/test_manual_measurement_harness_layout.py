import unittest
from pathlib import Path
import sys

from PySide6 import QtWidgets

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manual_measurement_harness import app
from rapidpy_common.glass import apply_glassmorphism_theme
from rapidpy_common.widgets import PathEdit


class LayoutTests(unittest.TestCase):
    def test_minimum_size(self):
        qt = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        apply_glassmorphism_theme(qt)
        window = app.MainWindow()
        self.addCleanup(window.deleteLater)
        self.addCleanup(window.hide)
        window.show()
        qt.processEvents()
        window.resize(window.minimumSize())
        qt.processEvents()
        self.assertTrue(window.log.parentWidget().rect().contains(window.log.geometry()))
        self.assertIsInstance(window.output_dir, PathEdit)
