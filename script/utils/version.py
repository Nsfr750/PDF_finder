"""
Version information for PDF Duplicate Finder.
"""

# Version as a tuple (major, minor, patch)
VERSION = (3, 1, 0)

# String version
__version__ = ".".join(map(str, VERSION))

# Detailed version information
__status__ = "stable"
__author__ = "Nsfr750"
__maintainer__ = "Nsfr750"
__email__ = "nsfr750@yandex.com"
__license__ = "GPL-3.0"

# Build information
__build__ = ""
__date__ = "2026-12-18"

# Version description
__description__ = "A tool to find and manage duplicate PDF files on your computer."

# Dependencies
__requires__ = [
    "PySide6>=6.6.0",
    "PyMuPDF>=1.24.3",
    "wand>=0.6.10",
    "numpy>=1.24.0",
    "opencv-python-headless>=4.9.0",
    "qrcode>=7.4.2",
    "requests>=2.31.0",
    "send2trash>=1.8.2",
    "openpyxl>=3.1.0",
    "psutil>=5.9.8",
    "tqdm>=4.64.0"
]

# Changelog
__changelog__ = """
## [3.1.0] - 2026-12-18
### Added
- Complete `about.*` translation section for all 12 supported languages (was only en/it)
- Complete `sponsor.*` translation keys for all 12 supported languages

### Fixed
- Migrated deprecated `fitz` imports to `pymupdf` (requires PyMuPDF>=1.24.3)
- Restored missing © symbol in `about.copyright` translations (en, it)
- Fixed NameError in main.py: missing `QDateTime` import and dead code after `except` in `scan_folder`
- Fixed undefined `logger` in ui.py and undefined `Path` in cache_manager.py
- Fixed stale `app_qt.pdf_utils` import in gest_scan.py
- Removed shadowed duplicate method definitions (menu.py, settings.py, progress_dialog.py)
- Fixed test suite: wrong `sys.path` inserts, modal dialogs blocking pytest, send2trash COM errors
- Fixed Nuitka build: removed duplicate data files, include .py language files as data, added --low-memory
- Removed dead code: gest_scan.py, advanced_scan.py, advanced_scanner.py

### Changed
- `AboutDialog.retranslate_ui` now uses a direct label reference instead of text matching

## [3.0.0] - 2025-09-25
### Added
- Complete codebase refactoring and reorganization with improved separation of concerns
- Completely rewritten translation system using Python modules for better performance
- Enhanced multi-language support with 12 supported languages
- Added comprehensive error handling and logging throughout the application
- Added maintenance script clean_pycache.py for cleaning Python cache files
- Improved help dialog with multi-language support and dynamic language buttons

### Fixed
- Fixed duplicates tree population issue where size, modified, and similarity columns were not being populated
- Fixed critical bug where double-clicking a result file opened 3 PDF viewers instead of 1
- Resolved duplicate signal connections that were triggering multiple handlers
- Fixed toolbar shifting issue during language changes
- Fixed all "Translation key not found" errors in translation system
- Fixed file deletion functionality - removed duplicate method overriding correct implementation
- Fixed UI update logic to properly remove only files that were actually deleted
- Fixed ModuleNotFoundError issues after code reorganization
- Improved UI stability and signal handling for better user experience

### Changed
- Improved translation loading performance by using Python modules instead of JSON files
- Enhanced code maintainability with better-structured translation data
- Updated version information and build metadata to September 25, 2025
- Improved overall application stability and error handling
- Enhanced code organization with better separation of concerns

## [2.12.0] - 2025-08-23
### Added
- Multi-selection support in file list (Shift+Click, Ctrl+Click)
- Context menu with Select All/Deselect All options
- Expand All/Collapse All buttons in Duplicates tab
- Improved keyboard navigation in file list
- Visual feedback for selection actions

### Fixed
- QAction import issue in PySide6
- Improved UI responsiveness during file operations

## [2.11.0] - 2025-08-23
### Added
- Integrated PDF viewer for previewing files
- Duplicate file list in the main tab
- Enhanced error handling for PDF operations
- Visual feedback when opening PDF files
- Improved file path handling

### Fixed
- CSV export functionality

## [2.10.0] - 2025-08-21
### Added
- Text-based PDF comparison
- Advanced filtering options
- Performance optimizations
- Keyboard shortcuts

## [2.9.0] - 2025-08-20
### Added
- Export scan results to CSV from Tools menu

### Fixed
- Stabilized PDF rendering to avoid QPainter/QImage invalid paint device errors

## [2.8.0] - 2025-08-17
### Added
- Added tqdm progress bar for better user feedback during file processing
- Enhanced logging with more detailed progress information

### Changed
- Updated dependencies in requirements.txt
- Improved error handling for file operations

### Fixed
- Fixed module import error by adding tqdm to requirements
- Improved error handling for missing dependencies

## [2.7.3] - 2025-07-09
### Added
- Migrated from PySide6 to PyQt6 for better compatibility and performance
- Added utility functions for consistent file path handling
- Improved error handling and logging

### Changed
- Updated all UI components to use PyQt6 APIs
- Refactored file info handling to be more robust
- Updated dependencies to latest stable versions

### Fixed
- Fixed QPainter warnings and rendering issues
- Resolved file path handling inconsistencies
- Fixed log viewer filtering
"""

def get_version():
    """Return the current version as a string."""
    return __version__

def get_version_info():
    """Return the version as a tuple for comparison."""
    return VERSION

def get_version_history():
    """Return the version history."""
    return [
        {
            "version": "3.1.0",
            "date": "2026-12-18",
            "changes": [
                "Migrated deprecated fitz imports to pymupdf (requires PyMuPDF>=1.24.3)",
                "Restored missing © symbol in about.copyright translations",
                "Added complete about.* and sponsor.* translation sections for all 12 languages",
                "Fixed NameError crashes in main.py, ui.py, cache_manager.py",
                "Removed shadowed duplicate method definitions",
                "Fixed test suite collection errors and modal dialog hangs",
                "Fixed Nuitka build script data file handling and added --low-memory",
                "Removed dead code modules (gest_scan, advanced_scan, advanced_scanner)"
            ]
        },
        {
            "version": "3.0.0",
            "date": "2025-09-21",
            "changes": [
                "Converted Italian translations from JSON format (it.json) to Python module (it.py)",
                "Enhanced translation system with improved structure and organization",
                "Updated build date to September 21, 2025",
                "Fixed duplicates tree population issue where size, modified, and similarity columns were not being populated",
                "Fixed critical bug where double-clicking a result file opened 3 PDF viewers instead of 1",
                "Resolved duplicate signal connections that were triggering multiple handlers",
                "Improved UI stability and signal handling for better user experience",
                "Improved translation loading performance by using Python modules instead of JSON files",
                "Enhanced code maintainability with better-structured translation data",
                "Updated version information and build metadata"
            ]
        },
        {
            "version": "2.12.0",
            "date": "2025-08-23",
            "changes": [
                "Added multi-selection support in file list (Shift+Click, Ctrl+Click)",
                "Added context menu with Select All/Deselect All options",
                "Added Expand All/Collapse All buttons in Duplicates tab",
                "Improved keyboard navigation in file list",
                "Added visual feedback for selection actions",
                "Fixed QAction import issue in PyQt6",
                "Improved UI responsiveness during file operations"
            ]
        },
        {
            "version": "2.11.0",
            "date": "2025-08-23",
            "changes": [
                "Integrated PDF viewer for previewing files",
                "Added duplicate file list in the main tab",
                "Enhanced error handling and logging for PDF operations",
                "Added visual feedback when opening PDF files",
                "Improved file path handling for cross-platform compatibility",
                "Fixed CSV export functionality"
            ]
        },
        {
            "version": "2.10.0",
            "date": "2025-08-21",
            "changes": [
                "Added text-based PDF comparison",
                "Added advanced filtering options",
                "Performance optimizations for large PDF collections",
                "Added keyboard shortcuts for common actions"
            ]
        },
        {
            "version": "2.9.0",
            "date": "2025-08-20",
            "changes": [
                "Export scan results to CSV from Tools menu",
                "Stabilized PDF rendering to avoid QPainter/QImage invalid paint device errors"
            ]
        },
        {
            "version": "2.7.3",
            "date": "2025-07-09",
            "changes": [
                "Migrated from PySide6 to PyQt6",
                "Improved file path handling",
                "Enhanced error handling and logging",
                "Updated UI components to PyQt6",
                "Fixed various rendering and performance issues"
            ]
        }
    ]

def get_latest_changes():
    """Get the changes in the latest version."""
    if get_version_history():
        return get_version_history()[0]['changes']
    return []

def is_development():
    """Check if this is a development version."""
    return "dev" in __version__ or "a" in __version__ or "b" in __version__

def get_codename():
    """Get the codename for this version."""
    # Simple codename based on version number
    major, minor, patch = VERSION
    codenames = ["Alpha", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot", "Golf", "Hotel"]
    return codenames[minor % len(codenames)]
