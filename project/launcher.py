"""Prepare a local environment and open the dashboard after it is ready."""

import os
import socket
import subprocess
import sys
import time
import venv
import webbrowser
from importlib import metadata
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen


REQUIREMENTS = "requirements-313.txt" if sys.version_info[:2] == (3, 13) else "requirements.txt"


def dependencies_ready():
    for requirement in Path(REQUIREMENTS).read_text().splitlines():
        if not requirement.strip():
            continue
        name, version = requirement.split("==")
        try:
            if metadata.version(name) != version:
                return False
        except metadata.PackageNotFoundError:
            return False
    return True


def environment():
    major, minor = sys.version_info[:2]
    if (major, minor) not in {(3, 10), (3, 13)}:
        raise SystemExit("Use the Mac or Windows launcher, or Python 3.13 or 3.10.")
    print(f"Outreach | Python {major}.{minor}", flush=True)
    if dependencies_ready():
        return sys.executable

    folder = Path(f".runtime/venv{major}{minor}").resolve()
    python = folder / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if python.is_file():
        check = subprocess.run(
            [python, "-c", "from launcher import dependencies_ready; "
             "raise SystemExit(not dependencies_ready())"]
        )
        if check.returncode == 0:
            return str(python)

    print("Setting up the project packages. The first launch needs internet.", flush=True)
    venv.create(folder, with_pip=True)
    subprocess.run(
        [python, "-m", "pip", "install", "--disable-pip-version-check",
         "--only-binary=:all:", "-r", REQUIREMENTS], check=True
    )
    return str(python)


def available_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def serve():
    os.chdir(Path(__file__).resolve().parent)
    python = environment()
    port = available_port()
    url = f"http://127.0.0.1:{port}/"
    command = [
        python,
        "-m",
        "streamlit",
        "run",
        "dashboard.py",
        "--server.address=127.0.0.1",
        f"--server.port={port}",
        "--server.headless=true",
        "--server.fileWatcherType=none",
        "--browser.gatherUsageStats=false",
    ]
    server = subprocess.Popen(command)
    try:
        deadline = time.monotonic() + 90
        while server.poll() is None:
            if time.monotonic() > deadline:
                raise SystemExit(
                    "Server did not respond within 90 seconds. Please restart Outreach."
                )
            try:
                with urlopen(url + "_stcore/health", timeout=1) as response:
                    if response.read().strip() == b"ok":
                        break
            except (URLError, OSError):
                pass
            time.sleep(0.25)
        if server.poll() is not None:
            raise SystemExit("Dashboard could not start. See the error above.")
        print(f"Dashboard ready at {url}\nKeep this window open. Press Ctrl+C to stop.", flush=True)
        if os.environ.get("OUTREACH_NO_BROWSER") != "1":
            if sys.platform == "darwin":
                subprocess.run(["open", url], check=False)
            else:
                webbrowser.open(url)
        return server.wait()
    except KeyboardInterrupt:
        return 0
    finally:
        if server.poll() is None:
            server.terminate()
            server.wait(timeout=10)


if __name__ == "__main__":
    sys.exit(serve())
