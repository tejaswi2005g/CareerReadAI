import sys
from pathlib import Path


# ============================================================
# PATHS
# ============================================================

if getattr(sys, "frozen", False):

    BASE_DIR = (
        Path(sys.executable)
        .resolve()
        .parent
        .parent
        / "Resources"
    )

else:

    BASE_DIR = (
        Path(__file__)
        .resolve()
        .parent
        .parent
    )


FRONTEND_APP = (
    BASE_DIR
    / "CareerReadAI-frontend"
    / "app.py"
)

BACKEND_DIR = (
    BASE_DIR
    / "CareerReadAI-backend"
)

BACKEND_SRC = (
    BACKEND_DIR
    / "src"
)


# ============================================================
# PYTHON PATH
# ============================================================

sys.path.insert(0, str(BASE_DIR))
sys.path.insert(0, str(BACKEND_DIR))
sys.path.insert(0, str(BACKEND_SRC))


# ============================================================
# PORT
# ============================================================

def get_port():

    # Normal launch:
    # CareerReadAI_Server 8501

    if len(sys.argv) > 1:

        try:
            return int(sys.argv[1])

        except ValueError:
            pass

    # Fallback
    return 8501


# ============================================================
# RUN STREAMLIT
# ============================================================

def main():

    from streamlit.web import bootstrap

    port = get_port()

    print("======================================")
    print("      CareerReadAI Streamlit Server")
    print("======================================")

    print(
        f"Frontend: {FRONTEND_APP}"
    )

    print(
        f"Backend: {BACKEND_DIR}"
    )

    print(
        f"Port: {port}"
    )

    flag_options = {

        "server.port": port,

        "server.address": "127.0.0.1",

        "server.headless": True,

        "browser.gatherUsageStats": False,

        "server.fileWatcherType": "none",

        "global.developmentMode": False,
    }

    bootstrap.load_config_options(
        flag_options
    )

    bootstrap.run(
        str(FRONTEND_APP),
        False,
        [],
        flag_options,
    )


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()