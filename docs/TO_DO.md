# 📋 PDF Duplicate Finder - To Do List

## ✅ Completed in v3.1.0 (December 2026)

### 🎉 Maintenance Release - Bug Fixes and Translation Coverage

- [x] **PyMuPDF Migration**
  - [x] Replace deprecated `fitz` API with `import pymupdf` throughout the codebase
  - [x] Update minimum requirement to `PyMuPDF>=1.24.3`
  - [x] Update Nuitka config to include `pymupdf` package

- [x] **Complete Translation Coverage**
  - [x] Add full `about.*` section to all 12 supported languages
  - [x] Add complete `sponsor.*` key set to all 12 supported languages
  - [x] Restore missing © symbol in `about.copyright` translations
  - [x] Add `sponsor.buttons.copied` to English and Italian

- [x] **Bug Fixes**
  - [x] Fix `NameError` crashes in `main.py` (`QDateTime`), `ui.py` (`logger`), `cache_manager.py` (`Path`)
  - [x] Remove dead code after `except` in `scan_folder` referencing undefined variables
  - [x] Remove shadowed duplicate method definitions (menu.py, settings.py, progress_dialog.py)
  - [x] Fix About dialog retranslation to use direct label reference

- [x] **Test Suite Repairs**
  - [x] Fix `sys.path` inserts pointing to nonexistent `tests/script` directory
  - [x] Rewrite `test_import.py` (was crashing pytest with `sys.exit`)
  - [x] Convert boolean returns to real assertions
  - [x] Add `conftest.py` to auto-accept dialogs and stub `send2trash`

- [x] **Build Improvements**
  - [x] Remove duplicate data file includes in Nuitka build script
  - [x] Include `.py` language files as individual data files
  - [x] Add `--low-memory` to prevent C compiler out-of-memory failures
  - [x] Make output filename dynamic based on version

- [x] **Code Cleanup**
  - [x] Remove dead modules: `gest_scan.py`, `advanced_scan.py`, `advanced_scanner.py`

## ✅ Completed in v3.0.0 (September 2025)

### 🎉 Major Release - Critical Bug Fixes and System Improvements

- [x] **Complete Codebase Refactoring and Reorganization**
  - [x] Restructure entire application with improved organization and separation of concerns
  - [x] Move all UI components to script/UI/ subdirectory for better modularity
  - [x] Consolidate utility scripts in script/utils/ directory
  - [x] Organize language management in script/lang/ directory
  - [x] Update all import statements throughout the codebase for better maintainability
  - [x] Resolve all ModuleNotFoundError issues after code reorganization
  - [x] Improve code structure for easier navigation and future development

- [x] **Complete Translation System Rewrite**
  - [x] Convert translations from JSON format to Python modules (script/lang/LANGUAGE-FILE.py)
  - [x] Create enhanced SimpleLanguageManager class (script/lang/lang_manager.py)
  - [x] Improve translation loading performance and maintainability
  - [x] Add backward compatibility method get_current_language()
  - [x] Implement proper fallback mechanisms for translation keys

- [x] **Critical Bug Fixes**
  - [x] Fix duplicates tree population issue where size, modified, and similarity columns were not being populated
  - [x] Fix double-click bug that opened 3 PDF viewers instead of 1
  - [x] Resolve duplicate signal connection conflicts in script/UI/main_window.py and script/UI/ui.py
  - [x] Fix toolbar shifting issue during language changes
  - [x] Improve UI stability and signal handling throughout the application
  - [x] Fix critical file deletion functionality issue
    - [x] Remove duplicate on_delete_selected method from main.py that was overriding the correct implementation
    - [x] Fix UI update logic to properly remove only files that were actually deleted from both file_list and duplicates_tree
    - [x] Add detailed logging for deletion operations and UI updates
    - [x] Resolve issue where only one selected file was being removed from UI even when multiple files were successfully deleted
  - [x] Add maintenance script for cleaning Python cache files
    - [x] Create script/clean_pycache.py with comprehensive cleanup functionality
    - [x] Include support for dry-run mode, verbose output, and selective cleaning
    - [x] Add command-line interface with multiple options and help documentation

- [x] **Translation System Fixes**
  - [x] Fix all "Translation key not found" errors by updating translation keys
  - [x] Remove "ui." prefix from translation keys to match direct calls in script/UI/menu.py
  - [x] Add comprehensive translations for English and Italian languages
  - [x] Fix language translation issue where UI elements weren't updating on language change
  - [x] Fix AttributeError for 'get_current_language' method in SimpleLanguageManager
  - [x] Fix ModuleNotFoundError for 'script.simple_lang_manager'
  - [x] Remove language selection from settings dialog as per requirements

- [x] **Enhanced Error Handling**
  - [x] Add comprehensive error handling for QPainter errors in icon rendering
  - [x] Improve error handling around Qt style operations
  - [x] Add fallback mechanisms for translation key lookups with proper error logging
  - [x] Gracefully handle system-level Qt issues without affecting user experience

- [x] **Help Dialog Improvements**
  - [x] Implement comprehensive multi-language support for the help dialog with 12 supported languages
  - [x] Add dynamically generated language buttons for all supported languages
  - [x] Enhance help dialog UI with proper language switching and state management
  - [x] Add centralized help text retrieval method with English fallback
  - [x] Style the close button with red background and white text for better visibility
  - [x] Improve error handling and logging for help dialog operations

- [x] **Performance Optimization**
  - [x] Implement caching for file hashes to speed up rescans
  - [x] Optimize memory usage for large PDF collections
  - [x] Add progress indicators for long-running operations (implemented in v2.8.0)
  - [x] Add quick filters for file size, date modified, etc. (implemented in v2.10.0)

- [x] **Enhanced Comparison**
  - [x] Add support for comparing PDFs by text content (implemented in v2.10.0)
  - [x] Implement image-based comparison for scanned PDFs
  - [x] Implement text diff for text-based PDFs

- [x] **UI/UX Improvements**
  - [x] Populate file list with scanned results on scan completion
  - [x] Improve main toolbar spacing and grouping
  - [x] Show localized status when backend falls back
  - [x] Add "Test backends" button and inline status in Settings
  - [x] Display which backend is in use during scans in status bar
  - [x] Fix toolbar shifting during language changes
  - [x] Improve overall UI stability and responsiveness

---

## 🔄 Planned for Future Versions

### 🚀 Version 3.2.0 (deferred from 3.1.0)

#### High Priority Features

- [ ] **Advanced PDF Analysis**
  - [ ] Add OCR support for scanned PDFs using Tesseract
  - [ ] Implement content-based similarity scoring beyond simple text comparison
  - [ ] Add support for password-protected PDFs (with user prompt)

#### Performance Enhancements

- [ ] **Multi-threading Improvements**
  - [ ] Implement parallel processing for large PDF collections
  - [ ] Add configurable thread pool size
  - [ ] Optimize memory usage during batch operations

#### User Interface Improvements

- [ ] **Enhanced File Management**
  - [ ] Add drag-and-drop support for folders and files
  - [ ] Implement file preview thumbnails in the file list
  - [ ] Implement file tagging and categorization system

### 🎯 Version 3.3.0

#### Reporting and Analytics

- [ ] **Detailed Reporting**
  - [ ] Generate comprehensive duplicate reports with statistics
  - [ ] Export reports in multiple formats (PDF, Excel, HTML)
  - [ ] Add visualization charts for duplicate analysis
  - [ ] Implement scheduled scanning and reporting

#### Automation

- [ ] **Automated Workflows**
  - [ ] Create rules-based automatic duplicate handling
  - [ ] Add scheduled scanning capabilities
  - [ ] Implement watch folders for automatic duplicate detection
  - [ ] Add command-line interface for batch operations

### 🔧 Version 3.4.0

#### Platform Enhancements

- [ ] **Cross-Platform Improvements**
  - [ ] Enhanced macOS support with native UI elements
  - [ ] Improved Linux packaging and distribution
  - [ ] Add Windows shell integration for right-click context menu
  - [ ] Implement system tray icon with quick actions

#### Advanced Comparison Algorithms

- [ ] **AI-Powered Comparison**
  - [ ] Implement machine learning-based similarity detection
  - [ ] Add support for semantic similarity analysis
  - [ ] Implement fuzzy matching for near-duplicate detection
  - [ ] Add customizable similarity thresholds per file type

---

## 🐛 Known Issues (To Address)

### Low Priority

- [ ] Minor UI glitches on high-DPI displays
- [ ] Occasional slow loading when processing very large PDF files (>100MB)
- [ ] Memory usage could be further optimized for extreme file collections
- [ ] Add more comprehensive error messages for failed PDF parsing

### Medium Priority

- [ ] Improve accessibility features (screen reader support, keyboard navigation)
- [ ] Add more comprehensive logging for debugging purposes
- [ ] Implement better error recovery mechanisms
- [ ] Add user preferences for default comparison settings

---

## 💡 Ideas for Future Consideration

### Nice-to-Have Features

- [ ] Integration with document management systems
- [ ] Advanced file metadata comparison
- [ ] Integration with version control systems for document tracking
- [ ] Machine learning-based document categorization
- [ ] Advanced search and filtering capabilities
- [ ] Collaboration features for team environments

### Technical Improvements

- [ ] Database backend for very large file collections
- [ ] Distributed processing for enterprise-scale deployments
- [ ] Advanced caching mechanisms
- [ ] Plugin system for extensibility
- [ ] API for third-party integrations
- [ ] Containerized deployment options

---

## 📝 Notes

- **Priority Levels**:
  - 🔴 High: Critical bugs and core functionality
  - 🟡 Medium: Important features and improvements

### 🟢 Low: Nice-to-have enhancements and optimizations

### Priority Definitions

- **Version Planning**:
  - Minor versions (3.x) focus on feature additions and improvements
  - Major versions (4.0) represent significant architectural changes
  - Patch versions (3.x.x) are for bug fixes and minor updates

- **Contributions Welcome**: If you'd like to work on any of these items, please check the [CONTRIBUTING.md](CONTRIBUTING.md) file for guidelines on how to contribute.
