import sys
import time
import socket
import subprocess
import os
from pathlib import Path

import webview


# ============================================================
# PATHS
# ============================================================

if getattr(sys, "frozen", False):

    RESOURCES_DIR = (
        Path(sys.executable)
        .resolve()
        .parent
        .parent
        / "Resources"
    )

    SERVER_EXECUTABLE = (
        Path(sys.executable)
        .resolve()
        .parent
        / "CareerReadAI_Server"
    )

else:

    RESOURCES_DIR = (
        Path(__file__)
        .resolve()
        .parent
        .parent
    )

    SERVER_EXECUTABLE = (
        Path(__file__)
        .resolve()
        .parent
        / "streamlit_server.py"
    )


# ============================================================
# PORT
# ============================================================

DEFAULT_PORT = 8501


def find_free_port(start_port=8501):

    port = start_port

    while True:

        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as sock:

            sock.settimeout(0.2)

            if sock.connect_ex(
                ("127.0.0.1", port)
            ) != 0:

                return port

        port += 1


# ============================================================
# WAIT FOR STREAMLIT
# ============================================================

def wait_for_server(port, timeout=90):

    start_time = time.time()

    while time.time() - start_time < timeout:

        try:

            with socket.create_connection(
                ("127.0.0.1", port),
                timeout=1
            ):

                return True

        except OSError:

            time.sleep(0.5)

    return False


# ============================================================
# MAIN DESKTOP APP
# ============================================================

def main():

    print("======================================")
    print("          CareerReadAI")
    print("======================================")

    print(
        f"Resources directory: {RESOURCES_DIR}"
    )

    print(
        f"Server executable: {SERVER_EXECUTABLE}"
    )

    port = find_free_port(
        DEFAULT_PORT
    )

    print(
        f"Starting Streamlit server on port {port}..."
    )

    # --------------------------------------------------------
    # Start the SERVER-ONLY executable
    # --------------------------------------------------------

    if getattr(sys, "frozen", False):

        server_process = subprocess.Popen(
            [
                str(SERVER_EXECUTABLE),
                str(port),
            ],
            cwd=str(RESOURCES_DIR),
            env={
                **os.environ,
                "CAREERREADAI_SERVER_PROCESS": "1",
            },
        )

    else:

        server_process = subprocess.Popen(
            [
                sys.executable,
                str(SERVER_EXECUTABLE),
                str(port),
            ],
            cwd=str(RESOURCES_DIR),
            env={
                **os.environ,
                "CAREERREADAI_SERVER_PROCESS": "1",
            },
        )

    print("Waiting for Streamlit...")

    # --------------------------------------------------------
    # Wait until server is ready
    # --------------------------------------------------------

    if not wait_for_server(port):

        print(
            "ERROR: Streamlit failed to start."
        )

        if server_process.poll() is None:

            server_process.terminate()

        sys.exit(1)

    print("CareerReadAI is ready.")

    # --------------------------------------------------------
    # Create ONE native window
    # --------------------------------------------------------

    webview.create_window(
        "CareerReadAI",
        f"http://127.0.0.1:{port}",
        width=1400,
        height=900,
        min_size=(1000, 700),
        resizable=True,
        background_color="#08070C",
    )

    try:

        webview.start(
            debug=False
        )

    finally:

        print(
            "Closing CareerReadAI..."
        )

        if server_process.poll() is None:

            server_process.terminate()

            try:

                server_process.wait(
                    timeout=5
                )

            except subprocess.TimeoutExpired:

                server_process.kill()


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()