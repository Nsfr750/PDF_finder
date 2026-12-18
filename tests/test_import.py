#!/usr/bin/env python3
"""Smoke test to check that key modules import correctly."""
import importlib

import pytest

MODULES = [
    "script.utils.settings",
    "script.lang.lang_manager",
    "script.UI.main_window",
]


def test_pyqt6_imports():
    """Check that PySide6 imports correctly."""
    from PySide6.QtCore import Qt  # noqa: F401
    from PySide6.QtWidgets import QApplication  # noqa: F401


@pytest.mark.parametrize("module_name", MODULES)
def test_module_imports(module_name):
    """Check that each project module imports without errors."""
    importlib.import_module(module_name)
