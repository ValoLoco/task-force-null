# PyInstaller spec for TFN binary - optimized (minimal ECC)
block_cipher = None

import os
import sys

REPO_ROOT = os.getcwd()

# Data files to embed: lean profile + missions + brain + scripts + just catalog
datas = [
    # Profiles
    (os.path.join(REPO_ROOT, "profiles"), "profiles"),
    # Missions
    (os.path.join(REPO_ROOT, "missions"), "missions"),
    # Brain (doctrine, playbooks, toc-config, models.md template)
    (os.path.join(REPO_ROOT, "brain"), "brain"),
    # Scripts (bash scripts called by Python CLI)
    (os.path.join(REPO_ROOT, "scripts"), "scripts"),
    # Armory catalog only (full ECC sync'd separately via tfn sync)
    (os.path.join(REPO_ROOT, "armory", "catalog.json"), "armory"),
    # VERSION file
    (os.path.join(REPO_ROOT, "VERSION"), "."),
    # AGENTS.md
    (os.path.join(REPO_ROOT, "AGENTS.md"), "."),
]

# Hidden imports for Python modules
hiddenimports = [
    "argparse",
    "json",
    "os",
    "re",
    "shutil",
    "subprocess",
    "sys",
    "tempfile",
    "textwrap",
    "urllib.request",
    "datetime",
    "pathlib",
    "typing",
    "hashlib",
    "enum",
    "operator",
    "collections",
    "collections.abc",
    "functools",
    "itertools",
    "contextlib",
    "abc",
    "copyreg",
    "warnings",
    "traceback",
    "logging",
    "io",
    "pickle",
    "shelve",
    "dbm",
    "gzip",
    "zipfile",
    "tarfile",
    "select",
    "signal",
    "stat",
    "string",
    "stringascii",
    "stringold",
    "repr",
    "reprlib",
    "units",
    "user",
    "getpass",
    "crypt",
    "binascii",
    "base64",
    "hmac",
    "itertools",
    "heapq",
    "math",
    "random",
    "datetime",
    "calendar",
]

# Exclude unnecessary modules
excludes = [
    "tkinter", "matplotlib", "numpy", "pandas", "PIL", "cv2", "torch",
    "tensorflow", "jupyter", "IPython", "pytest", "unittest", "doctest", "pdb",
    "smtplib", "mailbox",
]

a = Analysis(
    ["scripts/tfn.py"],
    pathex=[REPO_ROOT],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=excludes,
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="tfn",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
