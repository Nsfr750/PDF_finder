"""Scheduled scanning for PDF Duplicate Finder.

Uses a QTimer owned by the main window; on each tick the scan is started
on the configured directory and the results are optionally auto-exported.
"""
import logging
import os
from datetime import datetime
from typing import Optional

from PySide6.QtCore import QObject, QTimer

logger = logging.getLogger(__name__)


class ScanScheduler(QObject):
    """Periodically triggers scans of a configured directory."""

    def __init__(self, main_window, parent: Optional[QObject] = None):
        """Initialize the scheduler.

        Args:
            main_window: Window providing ``scan_folder`` and
                ``last_scan_duplicates``.
            parent: Qt parent object.
        """
        super().__init__(parent or main_window)
        self.main_window = main_window
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._on_tick)
        self.directory: Optional[str] = None
        self.interval_minutes: int = 60
        self.auto_export_dir: Optional[str] = None
        self.enabled = False

    def configure(self, directory: str, interval_minutes: int,
                  auto_export_dir: Optional[str] = None) -> None:
        """Set schedule parameters.

        Args:
            directory: Folder to scan on each run.
            interval_minutes: Interval between scans.
            auto_export_dir: Optional folder where HTML reports are saved.
        """
        self.directory = directory
        self.interval_minutes = max(1, int(interval_minutes))
        self.auto_export_dir = auto_export_dir or None

    def start(self) -> None:
        """Start the scheduled scanning."""
        if not self.directory:
            raise ValueError("No directory configured for scheduled scans")
        self.timer.start(self.interval_minutes * 60 * 1000)
        self.enabled = True
        logger.info(
            f"Scheduled scan enabled: {self.directory} "
            f"every {self.interval_minutes} minutes"
        )

    def stop(self) -> None:
        """Stop the scheduled scanning."""
        self.timer.stop()
        self.enabled = False
        logger.info("Scheduled scan disabled")

    def _on_tick(self) -> None:
        """Run a scheduled scan and optionally export a report."""
        if not self.directory:
            self.stop()
            return
        logger.info(f"Scheduled scan starting: {self.directory}")
        try:
            # Hook the next scan completion for the export
            if self.auto_export_dir and hasattr(self.main_window, 'scan_finished'):
                self._pending_export = True
            self.main_window.scan_folder(self.directory)
        except Exception as e:
            logger.error(f"Scheduled scan failed: {e}", exc_info=True)

    def on_scan_finished(self) -> None:
        """Called after a scan completes; exports the report if configured."""
        if not getattr(self, '_pending_export', False):
            return
        self._pending_export = False
        try:
            from .report_generator import export_report
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            dest = os.path.join(self.auto_export_dir,
                                f"scheduled_report_{stamp}.html")
            export_report(
                getattr(self.main_window, 'last_scan_duplicates', []), dest
            )
            logger.info(f"Scheduled report exported to {dest}")
        except Exception as e:
            logger.error(f"Scheduled report export failed: {e}", exc_info=True)
