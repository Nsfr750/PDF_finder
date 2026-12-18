# PDF Duplicate Finder

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Version: 3.1.0](https://img.shields.io/badge/version-3.1.0-brightgreen.svg)](https://github.com/Nsfr750/PDF_finder/releases)

A powerful tool to find and manage duplicate PDF files on your computer. PDF Duplicate Finder helps you identify and remove duplicate PDF documents, saving disk space and organizing your files more efficiently.

![screenshot](assets/screenshot.png)

## ✨ Features

- 🔍 **Smart PDF Comparison**: Find duplicate PDFs based on content, not just file names or sizes
- 📝 **Text-based Comparison**: Identify duplicates even with minor visual differences using advanced text analysis
- 👁 **Built-in PDF Viewer**: Preview PDFs directly within the application
- 📋 **Dual-View Interface**: View both file list and duplicates groups in separate tabs
- 🎯 **Advanced Filtering**: Filter by file size, modification date, and name patterns
- 🚀 **Fast Scanning**: Optimized algorithms for quick scanning of large PDF collections
- 🎨 **Intuitive UI**: Clean and user-friendly interface with light/dark theme support
- 🔄 **Batch Processing**: Process multiple files or entire folders at once
- 📊 **Detailed Analysis**: View file details, previews, and comparison results
- 🛠 **Advanced Tools**: Multiple selection modes, filtering, and sorting options
- 🌍 **Enhanced Multi-language Support**: Completely rewritten translation system using Python modules for better performance and maintainability with 12 supported languages
- 📊 **Progress Tracking**: Real-time progress bar for file processing operations
- ⏱ **Recent Files**: Quick access to recently opened files with context menu options
- 🐛 **Enhanced Stability**: Major bug fixes including duplicate tree population, PDF viewer issues, signal handling improvements, and file deletion functionality
- 🗂️ **Improved Code Organization**: Restructured codebase with better separation of concerns (UI, utils, lang modules)
- 🛡️ **Better Error Handling**: Comprehensive error handling and graceful degradation
- 🧹 **Maintenance Tools**: Built-in script for cleaning Python cache files (`__pycache__` directories and .pyc files)

## 🆕 What's New in Version 3.1.0

### Major Improvements

- **PyMuPDF Migration**: Replaced the deprecated `fitz` API with `import pymupdf` throughout the codebase (requires PyMuPDF >= 1.24.3)
- **Complete Translation Coverage**: The About and Sponsor dialogs are now fully translated in all 12 supported languages (previously only English and Italian had these strings)
- **Fixed Copyright Symbol**: Restored the missing © sign in the copyright text

### Key Bug Fixes

- **Fixed Crashes**: Resolved `NameError` bugs in `main.py` (missing `QDateTime`, dead code in `scan_folder`), `ui.py` (missing `logger`) and `cache_manager.py` (missing `Path`)
- **Fixed Shadowed Methods**: Removed duplicated method definitions in `menu.py`, `settings.py` and `progress_dialog.py`
- **Fixed Test Suite**: Tests now run correctly under pytest (13 passing) — fixed broken `sys.path` inserts, modal dialog hangs, and `send2trash` COM errors
- **Fixed Nuitka Build**: Removed duplicate data file warnings, language `.py` files are now bundled correctly, added `--low-memory` to prevent compiler out-of-memory failures
- **Removed Dead Code**: Deleted unused modules `gest_scan.py`, `advanced_scan.py`, `advanced_scanner.py`

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Optional backends for PDF rendering (Auto falls back safely):
  - PyMuPDF (pymupdf) — default and bundled via requirements
  - Ghostscript (for Wand) — install Ghostscript and set its executable path in Settings

See [PREREQUISITES.md](PREREQUISITES.md) for platform-specific setup.

### Install from source

1. Clone the repository:

   ```bash
   git clone https://github.com/Nsfr750/PDF_finder.git
   cd PDF_finder
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   source venv/bin/activate  # Linux/Mac
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Launch the application:

   ```bash
   python main.py
   ```

2. Click "Scan Folder" to select a directory to scan for duplicate PDFs.

3. Review the results in the main window. After a scan completes, the file list is automatically populated with the scanned PDFs and duplicate groups.

4. Use the tools to manage duplicates:
   - Mark files to keep
   - Delete unwanted duplicates
   - Preview files before taking action

## Key Features in Detail

### Smart PDF Comparison

The application uses advanced text extraction and comparison algorithms to identify duplicate PDFs based on their content rather than just metadata. This means it can find duplicates even if:

- Files have different names
- Files have different creation/modification dates
- Files have slightly different visual formatting but identical text content

### Multi-language Support

Version 3.x provides comprehensive multi-language support with:

- **12 Supported Languages**: English, Italian, German, French, Spanish, Portuguese, Russian, Ukrainian, Hebrew, Arabic, Japanese, Chinese
- **Instant Language Switching**: Change languages without restarting the application
- **Professional Translations**: High-quality translations by native speakers
- **Automatic Detection**: Detects system language and defaults to it when available

### Enhanced User Interface

The completely redesigned interface offers:

- **Dual-View Layout**: Separate tabs for file list and duplicate groups
- **Advanced Filtering**: Filter by size, date, name patterns, and similarity thresholds
- **Context Menus**: Right-click actions for quick file operations
- **Progress Indicators**: Real-time feedback during scanning and processing
- **Theme Support**: Light and dark themes with system integration

### Performance Optimizations

Significant performance improvements since version 3.0.0:

- **Faster Scanning**: Optimized algorithms for quicker duplicate detection
- **Memory Efficiency**: Better memory management for large PDF collections
- **Caching**: Intelligent caching to speed up repeated operations
- **Background Processing**: Non-blocking operations for better responsiveness

## 📚 Documentation

- [User Guide](USER_GUIDE.md) - Comprehensive user documentation
- [Changelog](CHANGELOG.md) - Version history and changes
- [Contributing](CONTRIBUTING.md) - How to contribute to the project
- [Security Policy](SECURITY.md) - Security guidelines and vulnerability reporting
- [Project Structure](STRUCT.md) - Detailed project structure explanation
- [Prerequisites](PREREQUISITES.md) - System requirements and setup
- [To Do List](TO_DO.md) - Development roadmap and planned features

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## 🐛 Reporting Issues

Found a bug? Please report it on our [GitHub Issues](https://github.com/Nsfr750/PDF_finder/issues) page.

## 📄 License

This project is licensed under the GNU General Public License v3.0. See the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Thanks to all the contributors who have helped improve this project
- The open-source libraries that make this project possible: PySide6, PyMuPDF, Wand, and many others
- Our users for their valuable feedback and bug reports

## 📞 Support

- **GitHub Issues**: [Report bugs or request features](https://github.com/Nsfr750/PDF_finder/issues)
- **Discussions**: [Join our community discussions](https://github.com/Nsfr750/PDF_finder/discussions)
- **Email**: [nsfr750@yandex.com](mailto:nsfr750@yandex.com)

---

© Copyright 2025 Nsfr750 - All rights reserved
