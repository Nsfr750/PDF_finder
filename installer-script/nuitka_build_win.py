import subprocess
import os
import sys

def main():
    print("Building PDF Duplicate Finder with Nuitka...")
    
    # Get the script directory for proper path resolution
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    
    # Clean previous builds
    if os.path.exists("../dist-nuitka"):
        print("Cleaning previous build...")
        import shutil
        shutil.rmtree("../dist-nuitka")
    
    # Get version from version.py
    try:
        # Import the version module directly
        import sys
        sys.path.insert(0, os.path.join(project_root, 'script', 'utils'))
        from version import VERSION, __version__
        
        # Create version strings in the required format (X.Y.Z.W)
        version_tuple = list(VERSION)
        while len(version_tuple) < 4:
            version_tuple.append(0)
        version_str = '.'.join(map(str, version_tuple[:4]))
        display_version = __version__
        
    except Exception as e:
        print(f"Warning: Could not read version: {e}")
        # Fallback to default version
        version_str = "3.1.0"
        display_version = "3.1.0"
    
    print(f"Building version: {display_version} (using build version: {version_str})")
    
    # Build command
    cmd = [
        sys.executable,
        "-m", "nuitka",
        "--standalone",
        "--onefile",
        f"--output-dir={os.path.join(project_root, 'dist')}",
        f"--output-filename=PDF-Finder_{display_version}",
        f"--windows-icon-from-ico={os.path.join(project_root, 'assets', 'icon.ico')}",
        "--company-name=Tuxxle",
        "--product-name=PDF Duplicate Finder",
        "--file-description=Find and manage duplicate PDF files.",
        f"--file-version={version_str}",
        f"--product-version={version_str}",
        "--copyright=© 2025 Nsfr750 - All rights reserved",
        "--enable-plugin=pyside6",
        "--follow-imports",
        "--follow-stdlib",
        "--include-package=tqdm",
        "--include-package=send2trash",
        "--include-package=psutil",
        "--include-package=PySide6",
        "--include-package=PySide6.QtPrintSupport",
        "--include-package=PySide6.QtSvg",
        "--include-package=PySide6.QtWidgets",
        f"--include-data-files={os.path.join(project_root, '.data', 'pdf_cache.db')}=.data/pdf_cache.db",
        f"--include-data-dir={os.path.join(project_root, 'assets')}=assets",
        f"--include-data-dir={os.path.join(project_root, 'config')}=config"
    ]

    # Include each language file as a data file. They are loaded via exec() at
    # runtime, and --include-data-dir silently skips .py files, so they must be
    # listed individually.
    lang_dir = os.path.join(project_root, 'script', 'lang')
    if os.path.exists(lang_dir):
        for lang_file in sorted(os.listdir(lang_dir)):
            if lang_file.endswith('.py') and lang_file != '__init__.py':
                cmd.append(
                    f"--include-data-files={os.path.join(lang_dir, lang_file)}=script/lang/{lang_file}"
                )
    
    # pymupdf/mupdf.py is a ~70k-line SWIG wrapper; the C file Nuitka generates
    # from it makes cc1 run out of memory. Exclude it from compilation and ship
    # the source file instead (standard FileFinder imports it at runtime), and
    # force-include its native dependencies that were previously discovered by
    # following that import.
    import importlib.util
    pymupdf_spec = importlib.util.find_spec("pymupdf")
    if pymupdf_spec and pymupdf_spec.submodule_search_locations:
        pymupdf_dir = pymupdf_spec.submodule_search_locations[0]
        cmd.extend([
            "--nofollow-import-to=pymupdf.mupdf",
            # Shipped at dist root: pymupdf/__init__.py falls back to
            # "import mupdf", and mupdf.py then falls back to "import _mupdf",
            # both resolved as top-level modules from the dist directory.
            f"--include-data-files={os.path.join(pymupdf_dir, 'mupdf.py')}=mupdf.py",
            f"--include-data-files={os.path.join(pymupdf_dir, '_mupdf.pyd')}=_mupdf.pyd",
            # For pymupdf.* submodule imports; mupdfcpp64.dll is auto-included
            # at the dist root as its detected DLL dependency.
            "--include-module=pymupdf._mupdf",
        ])

    # Add remaining command options
    cmd.extend([
        "--nofollow-import-to=*.tests,*.test,*.unittest,*.setuptools,*.distutils,*.pkg_resources",
        "--nofollow-import-to=*.pytest,*.setuptools_rust",
        "--nofollow-import-to=scipy",
        "--nofollow-import-to=skimage",
        "--nofollow-import-to=PIL",
        "--low-memory",
        "--remove-output",
        "--assume-yes-for-downloads",
        "--windows-console-mode=disable",
        os.path.join(project_root, 'main.py')
    ])
    
    # Run the command
    print("Starting build...")
    print("Full command to run:")
    print(" ".join(cmd))
    print()
    try:
        subprocess.run(cmd, check=True)
        print("\nBuild completed successfully!")
        print(f"Output directory: {os.path.abspath('../dist')}")
    except subprocess.CalledProcessError as e:
        print(f"\nBuild failed with exit code {e.returncode}")
        sys.exit(1)
    except Exception as e:
        print(f"\nError during build: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
