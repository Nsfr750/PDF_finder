"""
Menu implementation for the PDF Duplicate Finder application.
"""
from PySide6.QtWidgets import (
    QMenu, QMenuBar, QFileDialog, QMessageBox, QApplication, QStyle
)
from PySide6.QtGui import QAction, QActionGroup, QIcon, QPixmap, QColor
from PySide6.QtCore import Qt, QObject, QCoreApplication

import os
import webbrowser
import logging
from typing import Optional, Dict, Any, List, Callable
from script.utils.updates import check_for_updates

# Import translations
from ..lang.lang_manager import SimpleLanguageManager

# Set up logger
logger = logging.getLogger(__name__)

class MenuBar(QObject):
    """Menu bar for the PDF Duplicate Finder application."""
    
    def __init__(self, parent=None, language_manager: Optional[SimpleLanguageManager] = None):
        """Initialize the menu bar.
        
        Args:
            parent: Parent widget.
            language_manager: Optional SimpleLanguageManager instance for translations.
        """
        super().__init__(parent)
        self.parent = parent
        self.language_manager = language_manager or SimpleLanguageManager()
        self.menubar = QMenuBar()
        self.actions = {}
        self.menus = {}
        
        # Connect to language change signal
        self.language_manager.language_changed.connect(self.on_language_changed)
        
        # Set up the menu bar
        self.setup_menus()
    
    def setup_menus(self):
        """Set up the menu bar with all menus and actions."""
        # Clear existing menus
        self.menubar.clear()
        self.menus.clear()
        
        # File menu
        self.menus['file'] = self.create_file_menu()
        self.menubar.addMenu(self.menus['file'])
        
        # Edit menu
        self.menus['edit'] = self.create_edit_menu()
        self.menubar.addMenu(self.menus['edit'])
        
        # View menu
        self.menus['view'] = self.create_view_menu()
        self.menubar.addMenu(self.menus['view'])
        
        # Language menu (dedicated top-level menu)
        self.menus['language'] = self.create_language_menu()
        self.menubar.addMenu(self.menus['language'])
        
        # Tools menu
        self.menus['tools'] = self.create_tools_menu()
        self.menubar.addMenu(self.menus['tools'])
        
        # Help menu
        self.menus['help'] = self.create_help_menu()
        self.menubar.addMenu(self.menus['help'])
    
    def create_file_menu(self) -> QMenu:
        """Create the File menu.
        
        Returns:
            QMenu: The configured File menu.
        """
        menu = QMenu(self.tr("File"), self.parent)
        
        # Open Folder action with icon
        self.actions['open_folder'] = QAction(
            QApplication.style().standardIcon(QStyle.StandardPixmap.SP_DirOpenIcon),
            self.tr("Open Folder"),
            self.parent
        )
        self.actions['open_folder'].setShortcut("Ctrl+O")
        self.actions['open_folder'].setStatusTip(self.tr("Open a folder to scan for duplicate PDFs"))
        self.actions['open_folder'].triggered.connect(self.parent.on_open_folder)
        menu.addAction(self.actions['open_folder'])
        
        # Add separator
        menu.addSeparator()

        # PDF Viewer action with icon
        self.actions['pdf_viewer'] = QAction(
            QIcon.fromTheme("document-preview", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogDetailedView)),
            self.tr("PDF Viewer"),
            self.parent
        )
        self.actions['open_folder'].setShortcut("Ctrl+T")
        self.actions['pdf_viewer'].setStatusTip(self.tr("Open PDF Viewer"))
        self.actions['pdf_viewer'].triggered.connect(self.on_show_pdf_viewer)
        menu.addAction(self.actions['pdf_viewer'])
        
        # Export Results to CSV with icon
        self.actions['export_csv'] = QAction(
            QIcon.fromTheme("document-export", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_ArrowUp)),
            self.tr("Export Results to CSV"),
            self.parent
        )
        self.actions['export_csv'].setStatusTip(self.tr("Export last scan results to a CSV file"))
        if hasattr(self.parent, 'on_export_csv'):
            self.actions['export_csv'].triggered.connect(self.parent.on_export_csv)
        menu.addAction(self.actions['export_csv'])

        # Export Report (CSV/HTML/PDF/Excel)
        self.actions['export_report'] = QAction(
            QApplication.style().standardIcon(QStyle.StandardPixmap.SP_DialogSaveButton),
            self.tr("Export Report"),
            self.parent
        )
        self.actions['export_report'].setStatusTip(self.tr("Export last scan results to CSV, HTML, PDF or Excel"))
        if hasattr(self.parent, 'on_export_report'):
            self.actions['export_report'].triggered.connect(self.parent.on_export_report)
        menu.addAction(self.actions['export_report'])
        
        # Add separator
        menu.addSeparator()
        
        # Exit action with icon
        self.actions['exit'] = QAction(
            QIcon.fromTheme("application-exit", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_TitleBarCloseButton)),
            self.tr("Exit"),
            self.parent
        )
        self.actions['exit'].setShortcut("Ctrl+Q")
        self.actions['exit'].setStatusTip(self.tr("Exit the application"))
        self.actions['exit'].triggered.connect(QApplication.quit)
        menu.addAction(self.actions['exit'])
        
        return menu
    
    def create_edit_menu(self) -> QMenu:
        """Create the Edit menu.
        
        Returns:
            QMenu: The configured Edit menu.
        """
        menu = QMenu(self.tr("Edit"), self.parent)
        
        # Select All action with icon
        self.actions['select_all'] = QAction(
            QIcon.fromTheme("edit-select-all", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_ArrowDown)),
            self.tr("Select All"),
            self.parent
        )
        self.actions['select_all'].setShortcut("Ctrl+A")
        self.actions['select_all'].setStatusTip(self.tr("Select all items"))
        self.actions['select_all'].triggered.connect(self.parent.on_select_all)
        menu.addAction(self.actions['select_all'])
        
        # Deselect All action with icon
        self.actions['deselect_all'] = QAction(
            QIcon.fromTheme("edit-clear", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_DialogResetButton)),
            self.tr("Deselect All"),
            self.parent
        )
        self.actions['deselect_all'].setStatusTip(self.tr("Deselect all items"))
        self.actions['deselect_all'].triggered.connect(self.parent.on_deselect_all)
        menu.addAction(self.actions['deselect_all'])

        # Delete Selected (to Recycle Bin) action with icon
        self.actions['delete_selected'] = QAction(
            QIcon.fromTheme("edit-delete", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_TrashIcon)),
            self.tr("Delete Selected"),
            self.parent
        )
        self.actions['delete_selected'].setShortcut("Del")
        self.actions['delete_selected'].setStatusTip(self.tr("Move selected files to Recycle Bin"))
        if hasattr(self.parent, 'on_delete_selected'):
            print(f"DEBUG: on_delete_selected method found on parent: {self.parent}")
            # Add a wrapper function to debug when the action is triggered
            def debug_delete_selected():
                print(f"DEBUG: Delete action triggered!")
                try:
                    self.parent.on_delete_selected()
                    print(f"DEBUG: on_delete_selected completed successfully")
                except Exception as e:
                    print(f"DEBUG: Error in on_delete_selected: {e}")
                    import traceback
                    traceback.print_exc()
            self.actions['delete_selected'].triggered.connect(debug_delete_selected)
        else:
            print(f"DEBUG: on_delete_selected method NOT found on parent: {self.parent}")
            print(f"DEBUG: Parent attributes: {[attr for attr in dir(self.parent) if 'delete' in attr.lower()]}")
        menu.addAction(self.actions['delete_selected'])
        
        return menu
    
    def create_view_menu(self) -> QMenu:
        """Create the View menu.
        
        Returns:
            QMenu: The configured View menu.
        """
        menu = QMenu(self.tr("View"), self.parent)
        
        # Toolbar toggle action with icon
        self.actions['toggle_toolbar'] = QAction(
            QIcon.fromTheme("view-sort-ascending", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_ToolBarHorizontalExtensionButton)),
            self.tr("Show Toolbar"),
            self.parent
        )
        self.actions['toggle_toolbar'].setCheckable(True)
        self.actions['toggle_toolbar'].setChecked(True)
        self.actions['toggle_toolbar'].setStatusTip(self.tr("Show or hide the toolbar"))
        self.actions['toggle_toolbar'].triggered.connect(self.parent.on_toggle_toolbar)
        menu.addAction(self.actions['toggle_toolbar'])
        
        # Status bar toggle action with icon
        self.actions['toggle_statusbar'] = QAction(
            QIcon.fromTheme("view-sort-descending", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_ToolBarVerticalExtensionButton)),
            self.tr("Show Status Bar"),
            self.parent
        )
        self.actions['toggle_statusbar'].setCheckable(True)
        self.actions['toggle_statusbar'].setChecked(True)
        self.actions['toggle_statusbar'].setStatusTip(self.tr("Show or hide the status bar"))
        self.actions['toggle_statusbar'].triggered.connect(self.parent.on_toggle_statusbar)
        menu.addAction(self.actions['toggle_statusbar'])
        
        return menu
    
    def create_tools_menu(self) -> QMenu:
        """Create the Tools menu.
        
        Returns:
            QMenu: The configured Tools menu.
        """
        menu = QMenu(self.tr("Tools"), self.parent)
        
        # Filter Options action with icon
        self.actions['filter_options'] = QAction(
            QIcon.fromTheme("view-filter", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogListView)),
            self.tr("Filter Options"),
            self.parent
        )
        self.actions['filter_options'].setStatusTip(self.tr("Set PDF search filters"))
        if hasattr(self.parent, 'on_show_filter_dialog'):
            self.actions['filter_options'].triggered.connect(self.parent.on_show_filter_dialog)
        menu.addAction(self.actions['filter_options'])
        
        # Cache Manager action with icon
        self.actions['cache_manager'] = QAction(
            QIcon.fromTheme("system-run", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_BrowserStop)),
            self.tr("Cache Manager"),
            self.parent
        )
        self.actions['cache_manager'].setStatusTip(self.tr("Manage PDF hash cache settings and operations"))
        if hasattr(self.parent, 'on_show_cache_manager'):
            self.actions['cache_manager'].triggered.connect(self.parent.on_show_cache_manager)
        menu.addAction(self.actions['cache_manager'])

        # Statistics Report action
        self.actions['stats_report'] = QAction(
            QApplication.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogInfoView),
            self.tr("Statistics Report"),
            self.parent
        )
        self.actions['stats_report'].setStatusTip(self.tr("Show statistics and charts for the last scan"))
        if hasattr(self.parent, 'on_show_stats'):
            self.actions['stats_report'].triggered.connect(self.parent.on_show_stats)
        menu.addAction(self.actions['stats_report'])

        # Scheduled Scanning action
        self.actions['scheduler'] = QAction(
            QApplication.style().standardIcon(QStyle.StandardPixmap.SP_BrowserReload),
            self.tr("Scheduled Scanning"),
            self.parent
        )
        self.actions['scheduler'].setStatusTip(self.tr("Configure periodic scans and automatic reports"))
        if hasattr(self.parent, 'on_scheduler'):
            self.actions['scheduler'].triggered.connect(self.parent.on_scheduler)
        menu.addAction(self.actions['scheduler'])

        # Add separator
        menu.addSeparator()
        
        # Settings action with icon
        self.actions['settings'] = QAction(
            QIcon.fromTheme("preferences-system", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_ComputerIcon)),
            self.tr("Settings"),
            self.parent
        )
        self.actions['settings'].setStatusTip(self.tr("Configure application settings"))
        
        def on_settings_triggered():
            print("DEBUG: Settings menu action triggered")
            try:
                print("DEBUG: Accessing parent.on_show_settings")
                print(f"DEBUG: Parent type: {type(self.parent)}")
                print(f"DEBUG: Parent has on_show_settings: {hasattr(self.parent, 'on_show_settings')}")
                
                # Try to call the method directly with error handling
                if hasattr(self.parent, 'on_show_settings'):
                    print("DEBUG: Calling parent.on_show_settings()")
                    try:
                        self.parent.on_show_settings()
                        print("DEBUG: Returned from on_show_settings()")
                    except Exception as e:
                        print(f"ERROR in on_show_settings call: {e}")
                        import traceback
                        traceback.print_exc()
                        
                        # Try to show an error message if possible
                        try:
                            QMessageBox.critical(
                                self.parent,
                                "Error",
                                f"Failed to open settings: {e}"
                            )
                        except:
                            print("Could not show error message dialog")
                else:
                    print("ERROR: Parent does not have on_show_settings method")
                    print(f"DEBUG: Parent methods: {[m for m in dir(self.parent) if not m.startswith('_')]}")
                    
            except Exception as e:
                print(f"ERROR in settings menu handler: {e}")
                import traceback
                traceback.print_exc()
        
        self.actions['settings'].triggered.connect(on_settings_triggered)
        menu.addAction(self.actions['settings'])
        
        # Add separator
        menu.addSeparator()
        
        # Check for Updates action with icon
        self.actions['check_updates'] = QAction(
            QIcon.fromTheme("system-software-update", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_BrowserReload)),
            self.tr("Check for Updates"),
            self.parent
        )
        self.actions['check_updates'].setStatusTip(self.tr("Check for application updates"))
        
        # Get version information
        try:
            from script.utils.version import __version__
            current_version = __version__
        except ImportError:
            current_version = "0.0.0"
            
        # Connect the action to check for updates
        self.actions['check_updates'].triggered.connect(
            lambda: check_for_updates(
                parent=self.parent,
                current_version=current_version,
                force_check=True
            )
        )
        
        menu.addAction(self.actions['check_updates'])
        
        return menu
    
    def create_help_menu(self) -> QMenu:
        """Create the Help menu.
        
        Returns:
            QMenu: The configured Help menu.
        """
        menu = QMenu(self.tr("Help"), self.parent)
        
        # Help action with icon
        self.actions['help'] = QAction(
            QIcon.fromTheme("help-contents", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_TitleBarContextHelpButton)),
            self.tr("Help"),
            self.parent
        )
        self.actions['help'].setShortcut("F1")
        self.actions['help'].setStatusTip(self.tr("Open help documentation"))
        self.actions['help'].triggered.connect(self.on_show_help)
        menu.addAction(self.actions['help'])
        
        # Add separator
        menu.addSeparator()
        
        # About action with icon
        self.actions['about'] = QAction(
            QIcon.fromTheme("help-about", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxInformation)),
            self.tr("About"),
            self.parent
        )
        self.actions['about'].setStatusTip(self.tr("Show information about the application"))
        self.actions['about'].triggered.connect(self.parent.on_show_about)
        menu.addAction(self.actions['about'])
        
        # Add separator
        menu.addSeparator()

        # Documentation action with icon
        self.actions['documentation'] = QAction(
            QIcon.fromTheme("help-doc", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogInfoView)),
            self.tr("Documentation"),
            self.parent
        )
        self.actions['documentation'].setStatusTip(self.tr("Open the documentation"))
        self.actions['documentation'].triggered.connect(self.on_show_documentation)
        menu.addAction(self.actions['documentation'])
        
        # Add separator
        menu.addSeparator()
        
        # View Logs action with icon
        self.actions['view_logs'] = QAction(
            QIcon.fromTheme("text-x-log", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogDetailedView)),
            self.tr("View Logs"),
            self.parent
        )
        self.actions['view_logs'].setStatusTip(self.tr("View application logs"))
        if hasattr(self.parent, 'on_view_logs'):
            self.actions['view_logs'].triggered.connect(self.parent.on_view_logs)
        menu.addAction(self.actions['view_logs'])
        
        # Add separator
        menu.addSeparator()
        
        # Sponsor action with icon
        self.actions['sponsor'] = QAction(
            QIcon.fromTheme("emblem-favorite", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_DialogApplyButton)),
            self.tr("Sponsor"),
            self.parent
        )
        self.actions['sponsor'].setStatusTip(self.tr("Support the development of this application"))
        self.actions['sponsor'].triggered.connect(self.on_show_sponsor)
        menu.addAction(self.actions['sponsor'])
        
        return menu
    
    def create_language_menu(self) -> QMenu:
        """Create the Language menu.
        
        Returns:
            QMenu: The configured Language menu.
        """
        menu = QMenu(self.tr("Language"), self.parent)
        
        # Create action group for language selection
        self.language_group = QActionGroup(self)
        self.language_group.setExclusive(True)
        
        # Language data with flag emojis
        languages = [
            ('English', 'en', '🇬🇧'),
            ('Italiano', 'it', '🇮🇹'),
            ('Russian', 'ru', '🇷🇺'),
            ('Ukrainian', 'ua', '🇺🇦'),
            ('German', 'de', '🇩🇪'),
            ('French', 'fr', '🇫🇷'),
            ('Portuguese', 'pt', '🇵🇹'),
            ('Spanish', 'es', '🇪🇸'),
            ('Japanese', 'ja', '🇯🇵'),
            ('Chinese', 'zh', '🇨🇳'),
            ('Arabic', 'ar', '🇦🇪'),
            ('Hebrew', 'he', '🇮🇱'),
            # Add more languages as needed: ('Language Name', 'code', 'flag_emoji')
        ]
        
        for name, code, flag in languages:
            # Create action with flag and language name
            action = QAction(f"{flag} {name}", self.parent, checkable=True)
            action.setData(code)
            
            # Set tooltip
            action.setToolTip(f"Switch to {name}")
            
            # Connect to the language manager's set_language method
            action.triggered.connect(
                lambda checked, c=code: self.language_manager.set_language(c)
            )
            
            self.language_group.addAction(action)
            menu.addAction(action)
            
            # Check the current language
            if hasattr(self, 'language_manager') and code == self.language_manager.get_current_language():
                action.setChecked(True)
                
        # Add a separator
        menu.addSeparator()
        
        # Add a refresh action
        refresh_action = QAction(
            QIcon.fromTheme("view-refresh", QApplication.style().standardIcon(QStyle.StandardPixmap.SP_BrowserReload)),
            self.tr("Refresh Language"),
            self.parent
        )
        refresh_action.triggered.connect(self.retranslate_ui)
        menu.addAction(refresh_action)
        
        # Connect to language changed signal to update the menu
        if hasattr(self, 'language_manager'):
            self.language_manager.language_changed.connect(self.update_language_menu)
        
        return menu
    
    def update_language_menu(self, language_code: str):
        """Update the language menu to reflect the current language.
        
        Args:
            language_code: The code of the currently selected language.
        """
        if hasattr(self, 'language_group'):
            for action in self.language_group.actions():
                if action.data() == language_code:
                    action.setChecked(True)
                    break
    
    def on_language_changed(self, language_code: str):
        """Handle language change event."""
        logger.debug(f"Language changed to {language_code}, retranslating menu bar")
        self.retranslate_ui()
    
    def retranslate_ui(self):
        """Retranslate all menu items and actions with the current language."""
        try:
            logger.debug("Retranslating menu bar UI")
            
            # Update menu titles
            self.menus['file'].setTitle(self.tr("File"))
            self.menus['edit'].setTitle(self.tr("Edit"))
            self.menus['view'].setTitle(self.tr("View"))
            self.menus['tools'].setTitle(self.tr("Tools"))
            self.menus['help'].setTitle(self.tr("Help"))
            
            # Update file menu actions
            self.actions['open_folder'].setText(self.tr("Open Folder"))
            self.actions['open_folder'].setStatusTip(self.tr("Open a folder to scan for duplicate PDFs"))
            self.actions['pdf_viewer'].setText(self.tr("PDF Viewer"))
            self.actions['pdf_viewer'].setStatusTip(self.tr("Open PDF Viewer"))
            self.actions['export_csv'].setText(self.tr("Export Results to CSV"))
            self.actions['export_csv'].setStatusTip(self.tr("Export last scan results to a CSV file"))
            self.actions['exit'].setText(self.tr("Exit"))
            self.actions['exit'].setStatusTip(self.tr("Exit the application"))
            
            # Update edit menu actions
            self.actions['select_all'].setText(self.tr("Select All"))
            self.actions['select_all'].setStatusTip(self.tr("Select all items"))
            self.actions['deselect_all'].setText(self.tr("Deselect All"))
            self.actions['deselect_all'].setStatusTip(self.tr("Deselect all items"))
            self.actions['delete_selected'].setText(self.tr("Delete Selected"))
            self.actions['delete_selected'].setStatusTip(self.tr("Move selected files to Recycle Bin"))
            
            # Update tools menu actions
            self.actions['filter_options'].setText(self.tr("Filter Options"))
            self.actions['filter_options'].setStatusTip(self.tr("Set PDF search filters"))
            self.actions['cache_manager'].setText(self.tr("Cache Manager"))
            self.actions['cache_manager'].setStatusTip(self.tr("Manage PDF hash cache settings and operations"))
            self.actions['settings'].setText(self.tr("Settings"))
            self.actions['settings'].setStatusTip(self.tr("Configure application settings"))
            self.actions['check_updates'].setText(self.tr("Check for Updates"))
            self.actions['check_updates'].setStatusTip(self.tr("Check for application updates"))
            
            # Update help menu actions
            self.actions['help'].setText(self.tr("Help"))
            self.actions['help'].setStatusTip(self.tr("Open help documentation"))
            self.actions['documentation'].setText(self.tr("Documentation"))
            self.actions['documentation'].setStatusTip(self.tr("Open the documentation"))
            self.actions['view_logs'].setText(self.tr("View Logs"))
            self.actions['view_logs'].setStatusTip(self.tr("View application logs"))
            self.actions['about'].setText(self.tr("About"))
            self.actions['about'].setStatusTip(self.tr("Show information about the application"))
            self.actions['sponsor'].setText(self.tr("Sponsor"))
            self.actions['sponsor'].setStatusTip(self.tr("Support the development of this application"))
            
            # Update language menu
            if 'language' in self.menus:
                self.menus['language'].setTitle(self.tr("Language"))
                
            logger.debug("Menu bar retranslation completed")
            
        except Exception as e:
            logger.error(f"Error retranslating menu bar: {e}")
            import traceback
            logger.debug(traceback.format_exc())
    
    def on_show_documentation(self):
        """Open the GitHub wiki page in the default browser."""
        try:
            import webbrowser
            from PySide6.QtGui import QDesktopServices
            from PySide6.QtCore import QUrl
            
            wiki_url = "https://github.com/Nsfr750/PDF_finder/wiki"
            
            # Try to open with QDesktopServices (Qt way)
            try:
                QDesktopServices.openUrl(QUrl(wiki_url))
            except Exception:
                # Fallback to webbrowser module
                webbrowser.open(wiki_url)
                
        except Exception as e:
            QMessageBox.critical(
                self.parent,
                self.tr("Error"),
                self.tr(f"Could not open documentation: {e}")
            )
    
    def on_show_sponsor(self):
        """Open the sponsor dialog."""
        try:
            from .sponsor import SponsorDialog
            dialog = SponsorDialog(self.parent, language_manager=self.language_manager)
            dialog.exec()
        except Exception as e:
            QMessageBox.critical(
                self.parent,
                self.tr("Error"),
                self.tr(f"Could not open sponsor dialog: {e}")
            )
    
    def on_show_pdf_viewer(self):
        """Open the PDF Viewer."""
        try:
            from .PDF_viewer import PDFViewer
            viewer = PDFViewer(parent=self.parent, language_manager=self.language_manager)
            viewer.show()
        except Exception as e:
            QMessageBox.critical(
                self.parent,
                self.tr("Error"),
                self.tr(f"Could not open PDF Viewer: {e}")
            )
    
    def on_show_help(self):
        """Open the help dialog."""
        try:
            from .help import HelpDialog
            
            # Create and show the help dialog
            help_dialog = HelpDialog(
                parent=self.parent,
                current_lang=self.language_manager.get_current_language()
            )
            help_dialog.exec()
            
        except Exception as e:
            QMessageBox.critical(
                self.parent,
                self.tr("Error"),
                self.tr(f"Could not open help dialog: {e}")
            )
    
    def tr(self, text: str) -> str:
        """Translate text using the language manager.
        
        Args:
            text: Text to translate.
            
        Returns:
            str: Translated text.
        """
        return self.language_manager.tr(text)
