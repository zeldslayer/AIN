"""Report and check the effective CI runtime, not just requested versions."""
import importlib.metadata
import json
import platform
import sqlite3
import struct

EXPECTED = {"python": "3.15.3", "pip": "26.3.1", "pyside6_essentials": "6.12.1",
            "shiboken6": "6.12.1", "qt": "6.12.1", "architecture_bits": 64,
            "qt_platform": "offscreen"}


def validate_versions(record):
    for key, expected in EXPECTED.items():
        if record.get(key) != expected:
            raise ValueError(f"{key}: esperado {expected}, observado {record.get(key)}")
    if str(record.get("architecture")).lower() not in {"amd64", "x86_64"}:
        raise ValueError("Arquitectura no x64")
    if not record.get("sqlite"):
        raise ValueError("SQLite sin versión observada")


def emit_report(data):
    print("AIN F03 runtime: " + json.dumps(data, sort_keys=True), flush=True)
    validate_versions(data)


def report():
    from PySide6.QtCore import qVersion
    from PySide6.QtWidgets import QApplication
    app = QApplication.instance() or QApplication([])
    data = {"python": platform.python_version(), "pip": importlib.metadata.version("pip"),
            "pyside6_essentials": importlib.metadata.version("PySide6-Essentials"),
            "shiboken6": importlib.metadata.version("shiboken6"), "qt": qVersion(),
            "sqlite": sqlite3.sqlite_version, "architecture_bits": struct.calcsize("P") * 8,
            "architecture": platform.machine(), "qt_platform": app.platformName(), "os": platform.platform()}
    emit_report(data)
    return data
