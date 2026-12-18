"""Shared pytest fixtures for the test suite."""
import os

import pytest
from PySide6.QtWidgets import QDialog


@pytest.fixture(autouse=True)
def auto_accept_delete_dialog(monkeypatch):
    """Auto-accept the delete confirmation dialog so tests don't block on a modal window."""
    from script.utils.delete import DeleteConfirmationDialog

    monkeypatch.setattr(
        DeleteConfirmationDialog, "exec", lambda self: QDialog.DialogCode.Accepted
    )
    monkeypatch.setattr(DeleteConfirmationDialog, "move_to_trash", lambda self: True)


@pytest.fixture(autouse=True)
def fake_recycle_bin(monkeypatch):
    """Replace send2trash with a direct delete (avoids COM errors and real Recycle Bin use)."""
    monkeypatch.setattr("send2trash.send2trash", os.remove)
