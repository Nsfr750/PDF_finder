# 🧪 PDF Duplicate Finder - Test Suite

Automated tests for PDF Duplicate Finder, built with [pytest](https://pytest.org/).

## Requirements

- Python 3.8 or higher
- All application dependencies installed (`pip install -r requirements.txt`)
- `pytest` installed (`pip install pytest`)

## Running the Tests

From the project root directory:

```bash
pytest tests/ -v
```

Run a single test file:

```bash
pytest tests/test_import.py -v
```

## Test Files

| File                        | Description                                                                  |
|-----------------------------|------------------------------------------------------------------------------|
| `test_import.py`            | Verifies that PySide6 and all core application modules import correctly        |
| `test_settings.py`          | Checks settings/configuration paths and constants                            |
| `test_logger.py`            | Validates the logging system configuration                                   |
| `test_updates.py`           | Tests the update-check configuration                                         |
| `test_hash_cache.py`        | Tests the hash cache configuration                                           |
| `test_cache_manager_fix.py` | Verifies translation keys referenced by the cache manager exist in `en`/`it` |
| `test_deletion.py`          | Tests file deletion logic and file list item data                            |
| `test_ui_deletion.py`       | Tests the UI deletion workflow and edge cases                                |

## Shared Fixtures (conftest.py)

The `conftest.py` file provides autouse fixtures that make the tests non-interactive and safe:

- **`auto_accept_delete_dialog`** — automatically accepts the `DeleteConfirmationDialog` so tests don't block on a modal window
- **`fake_recycle_bin`** — stubs `send2trash` with `os.remove`, avoiding Windows COM errors (`RPC_E_CANTCALLOUT_ININPUTEXCALL`) and real Recycle Bin side effects

## Notes

- Tests that open dialogs or delete files rely on the `conftest.py` fixtures — do not bypass them
- Running the tests may update runtime files under `config/` and `.data/`; these are side effects, not failures
- Current status: **13 tests passing**
