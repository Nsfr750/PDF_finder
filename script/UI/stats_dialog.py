"""Statistics dialog with charts (QPainter-based, no external deps)."""
import logging
from typing import Any, Dict

from PySide6.QtCore import Qt, QRect
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFileDialog,
    QMessageBox, QGroupBox, QFormLayout, QWidget
)

logger = logging.getLogger(__name__)


def format_size(size_bytes: int) -> str:
    """Human-readable file size."""
    for unit in ('B', 'KB', 'MB', 'GB', 'TB'):
        if size_bytes < 1024 or unit == 'TB':
            return f"{size_bytes:.1f} {unit}" if unit != 'B' else f"{size_bytes} B"
        size_bytes /= 1024
    return f"{size_bytes} B"


class BarChartWidget(QWidget):
    """Simple bar chart painted with QPainter."""

    def __init__(self, data: Dict[str, int], parent=None):
        super().__init__(parent)
        self.data = data or {}
        self.setMinimumHeight(180)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = self.rect().adjusted(10, 10, -10, -30)
        painter.fillRect(self.rect(), self.palette().base())

        if not self.data:
            painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, "No data")
            return

        labels = list(self.data.keys())
        values = list(self.data.values())
        max_v = max(values) or 1
        n = len(labels)
        bar_w = rect.width() / max(n, 1)

        painter.setPen(QPen(QColor(40, 40, 40)))
        painter.drawLine(rect.bottomLeft(), rect.bottomRight())

        for i, (label, value) in enumerate(zip(labels, values)):
            h = int((value / max_v) * (rect.height() - 20))
            x = int(rect.left() + i * bar_w + bar_w * 0.15)
            w = int(bar_w * 0.7)
            y = rect.bottom() - h
            bar = QRect(x, y, w, h)
            painter.fillRect(bar, QColor(183, 28, 28))
            painter.drawRect(bar)
            painter.drawText(
                QRect(x, y - 18, w, 16),
                Qt.AlignmentFlag.AlignCenter, str(value)
            )
            painter.drawText(
                QRect(x, rect.bottom() + 4, w, 22),
                Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.TextWordWrap, label
            )
        painter.end()


class StatsDialog(QDialog):
    """Dialog showing duplicate statistics, charts and export buttons."""

    def __init__(self, stats: Dict[str, Any], duplicate_groups, parent=None,
                 language_manager=None):
        """Initialize the statistics dialog.

        Args:
            stats: Statistics dict from collect_statistics().
            duplicate_groups: Raw scan results (for export).
            parent: Parent widget.
            language_manager: Optional language manager for translations.
        """
        super().__init__(parent)
        self.language_manager = language_manager
        self.stats = stats
        self.duplicate_groups = duplicate_groups
        self.setWindowTitle(self.tr("Statistics Report"))
        self.setMinimumSize(560, 520)
        self._build_ui()

    def tr(self, key: str, default: str = None) -> str:
        if self.language_manager and hasattr(self.language_manager, 'tr'):
            return self.language_manager.tr(key, default or key)
        return default or key

    def _build_ui(self):
        layout = QVBoxLayout(self)

        info = QGroupBox(self.tr("Summary"))
        form = QFormLayout(info)
        s = self.stats
        form.addRow(QLabel(self.tr("Duplicate groups:")),
                    QLabel(str(s['group_count'])))
        form.addRow(QLabel(self.tr("Files involved:")),
                    QLabel(str(s['total_files'])))
        form.addRow(QLabel(self.tr("Redundant files:")),
                    QLabel(str(s['redundant_files'])))
        form.addRow(QLabel(self.tr("Estimated wasted space:")),
                    QLabel(format_size(s['wasted_bytes'])))
        form.addRow(QLabel(self.tr("Largest group:")),
                    QLabel(f"{s['largest_group']} files"))
        form.addRow(QLabel(self.tr("Average group size:")),
                    QLabel(f"{s['avg_group_size']:.1f}"))
        layout.addWidget(info)

        chart_box = QGroupBox(self.tr("File size distribution"))
        chart_layout = QVBoxLayout(chart_box)
        chart_layout.addWidget(BarChartWidget(s['size_distribution']))
        layout.addWidget(chart_box)

        export_box = QGroupBox(self.tr("Export Report"))
        export_layout = QHBoxLayout(export_box)
        for label, ext in (("CSV", ".csv"), ("HTML", ".html"),
                           ("PDF", ".pdf"), ("Excel", ".xlsx")):
            btn = QPushButton(label)
            btn.clicked.connect(lambda checked, e=ext: self._export(e))
            export_layout.addWidget(btn)
        layout.addWidget(export_box)

        close_btn = QPushButton(self.tr("Close"))
        close_btn.setStyleSheet("background-color: #d32f2f; color: white;")
        close_btn.clicked.connect(self.accept)
        btn_row = QHBoxLayout()
        btn_row.addStretch(1)
        btn_row.addWidget(close_btn)
        layout.addLayout(btn_row)

    def _export(self, ext: str):
        filters = {
            '.csv': "CSV (*.csv)", '.html': "HTML (*.html)",
            '.pdf': "PDF (*.pdf)", '.xlsx': "Excel (*.xlsx)"
        }
        dest, _ = QFileDialog.getSaveFileName(
            self, self.tr("Export Report"), f"duplicate_report{ext}",
            filters[ext]
        )
        if not dest:
            return
        try:
            from script.utils.report_generator import export_report
            export_report(self.duplicate_groups, dest)
            QMessageBox.information(
                self, self.tr("Export Report"),
                self.tr("Report saved to:\n{}").format(dest)
            )
        except ImportError:
            QMessageBox.warning(
                self, self.tr("Export Report"),
                self.tr("Excel export requires the 'openpyxl' package.")
            )
        except Exception as e:
            logger.error(f"Report export failed: {e}", exc_info=True)
            QMessageBox.critical(
                self, self.tr("Export Report"),
                self.tr("Export failed: {}").format(e)
            )
