from PyInstaller.utils.hooks import (
    collect_submodules,
    collect_data_files,
    copy_metadata,
)


backend = "CareerReadAI-backend"
frontend = "CareerReadAI-frontend"


# ============================================================
# HIDDEN IMPORTS
# ============================================================

hiddenimports = []

hiddenimports += collect_submodules("streamlit")
hiddenimports += collect_submodules("sentence_transformers")
hiddenimports += collect_submodules("pdfplumber")

# spaCy
hiddenimports += collect_submodules("spacy")
hiddenimports += collect_submodules("thinc")
hiddenimports += collect_submodules("blis")
hiddenimports += collect_submodules("srsly")
hiddenimports += collect_submodules("catalogue")
hiddenimports += collect_submodules("murmurhash")
hiddenimports += collect_submodules("cymem")
hiddenimports += collect_submodules("preshed")
hiddenimports += collect_submodules("wasabi")
hiddenimports += collect_submodules("typer")

# spaCy model
hiddenimports += collect_submodules("en_core_web_sm")


# ============================================================
# DATA FILES
# ============================================================

datas = []

# Streamlit
datas += collect_data_files("streamlit")
datas += copy_metadata("streamlit")

# Sentence Transformers
datas += collect_data_files("sentence_transformers")

# Transformers
datas += collect_data_files("transformers")

# pdfplumber
datas += collect_data_files("pdfplumber")
datas += copy_metadata("pdfplumber")

# spaCy
datas += collect_data_files("spacy")
datas += copy_metadata("spacy")

# spaCy dependencies
datas += collect_data_files("thinc")
datas += collect_data_files("blis")
datas += collect_data_files("srsly")
datas += collect_data_files("catalogue")

# Complete spaCy model
datas += collect_data_files(
    "en_core_web_sm",
    include_py_files=True,
)


# ============================================================
# PROJECT FILES
# ============================================================

datas += [
    (
        f"{backend}/data",
        "CareerReadAI-backend/data",
    ),

    (
        f"{backend}/skills",
        "CareerReadAI-backend/skills",
    ),

    (
        f"{backend}/src",
        "CareerReadAI-backend/src",
    ),

    (
        frontend,
        "CareerReadAI-frontend",
    ),
]


# ============================================================
# COMMON ANALYSIS SETTINGS
# ============================================================

common_excludes = [
    "torchvision",
    "torchvision.*",
]


# ============================================================
# DESKTOP LAUNCHER
# ============================================================

launcher_analysis = Analysis(
    ["desktop/launcher.py"],

    pathex=["."],

    binaries=[],

    datas=datas,

    hiddenimports=hiddenimports,

    hookspath=[],

    hooksconfig={},

    runtime_hooks=[],

    excludes=common_excludes,

    noarchive=False,
)


launcher_pyz = PYZ(
    launcher_analysis.pure
)


launcher_exe = EXE(
    launcher_pyz,

    launcher_analysis.scripts,

    [],

    exclude_binaries=True,

    name="CareerReadAI",

    debug=False,

    bootloader_ignore_signals=False,

    strip=False,

    upx=False,

    console=False,
)


# ============================================================
# STREAMLIT SERVER
# ============================================================

server_analysis = Analysis(
    ["desktop/streamlit_server.py"],

    pathex=["."],

    binaries=[],

    datas=datas,

    hiddenimports=hiddenimports,

    hookspath=[],

    hooksconfig={},

    runtime_hooks=[],

    excludes=common_excludes,

    noarchive=False,
)


server_pyz = PYZ(
    server_analysis.pure
)


server_exe = EXE(
    server_pyz,

    server_analysis.scripts,

    [],

    exclude_binaries=True,

    name="CareerReadAI_Server",

    debug=False,

    bootloader_ignore_signals=False,

    strip=False,

    upx=False,

    console=True,
)


# ============================================================
# MACOS APP
# ============================================================

app = BUNDLE(
    launcher_exe,

    launcher_analysis.binaries,

    launcher_analysis.datas,

    server_exe,

    server_analysis.binaries,

    server_analysis.datas,

    name="CareerReadAI.app",

    icon=None,

    bundle_identifier="com.careerreadai.app",
)