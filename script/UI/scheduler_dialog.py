"""Dialog to configure scheduled scanning."""
import logging
import os

from PySide6.QtWidgets import (
    QCheckBox, QDialog, QDialogButtonBox, QFileDialog, QFormLayout,
    QHBoxLayout, QLineEdit, QMessageBox, QPushButton, QSpinBox, QVBoxLayout
)

logger = logging.getLogger(__name__)


class SchedulerDialog(QDialog):
    """Configure and toggle scheduled scans."""

    def __init__(self, scheduler, parent=None, language_manager=None):
        """Initialize the scheduler dialog.

        Args:
            scheduler: ScanScheduler instance.
            parent: Parent widget.
            language_manager: Optional language manager for translations.
        """
        super().__init__(parent)
        self.scheduler = scheduler
        self.language_manager = language_manager
        self.setWindowTitle(self.tr("Scheduled Scanning"))
        self.setMinimumWidth(480)
        self._build_ui()
        self._load_state()

    def tr(self, key: str, default: str = None) -> str:
        if self.language_manager and hasattr(self.language_manager, 'tr'):
            return self.language_manager.tr(key, default or key)
        return default or key

    def _build_ui(self):
        layout = QVBoxLayout(self)
        form = QFormLayout()

        dir_row = QHBoxLayout()
        self.dir_edit = QLineEdit()
        browse = QPushButton("...")
        browse.setMaximumWidth(30)
        browse.clicked.connect(self._browse_dir)
        dir_row.addWidget(self.dir_edit)
        dir_row.addWidget(browse)
        form.addRow(self.tr("Folder to scan:"), dir_row)

        self.interval_spin = QSpinBox()
        self.interval_spin.setRange(1, 10080)  # up to one week
        self.interval_spin.setValue(60)
        self.interval_spin.setSuffix(" " + self.tr("minutes"))
        form.addRow(self.tr("Scan every:"), self.interval_spin)

        self.export_check = QCheckBox(
            self.tr("Save HTML report after each scan")
        )
        form.addRow(self.export_check)

        export_row = QHBoxLayout()
        self.export_edit = QLineEdit()
        export_browse = QPushButton("...")
        export_browse.setMaximumWidth(30)
        export_browse.clicked.connect(self._browse_export)
        export_row.addWidget(self.export_edit)
        export_row.addWidget(export_browse)
        form.addRow(self.tr("Report folder:"), export_row)

        self.enable_check = QCheckBox(self.tr("Enable scheduled scanning"))
        form.addRow(self.enable_check)

        layout.addLayout(form)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok |
            QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self._on_accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def _load_state(self):
        s = self.scheduler
        if s.directory:
            self.dir_edit.setText(s.directory)
        self.interval_spin.setValue(s.interval_minutes)
        if s.auto_export_dir:
            self.export_edit.setText(s.auto_export_dir)
            self.export_check.setChecked(True)
        self.enable_check.setChecked(s.enabled)

    def _browse_dir(self):
        d = QFileDialog.getExistingDirectory(self, self.tr("Folder to scan:"))
        if d:
            self.dir_edit.setText(d)

    def _browse_export(self):
        d = QFileDialog.getExistingDirectory(self, self.tr("Report folder:"))
        if d:
            self.export_edit.setText(d)

    def _on_accept(self):
        directory = self.dir_edit.text().strip()
        if self.enable_check.isChecked():
            if not directory or not os.path.isdir(directory):
                QMessageBox.warning(
                    self, self.tr("Scheduled Scanning"),
                    self.tr("Please choose a valid folder to scan.")
                )
                return
            export_dir = None
            if self.export_check.isChecked():
                export_dir = self.export_edit.text().strip()
                if not export_dir:
                    QMessageBox.warning(
                        self, self.tr("Scheduled Scanning"),
                        self.tr("Please choose a folder for reports.")
                    )
                    return
            self.scheduler.configure(
                directory, self.interval_spin.value(), export_dir
            )
            self.scheduler.start()
        else:
            self.scheduler.stop()
        self.accept()
