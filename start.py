"""Start the local demo when uv is unavailable."""

import os
import subprocess
import sys
import venv
from pathlib import Path


def main():
    if sys.version_info[:2] != (3, 10):
        raise SystemExit("Install Python 3.10 or uv and run the launcher again.")
    os.chdir(Path(__file__).resolve().parent)
    folder = Path(".venv")
    python = folder / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.exists():
        venv.create(folder, with_pip=True)
    requirements = Path("requirements.txt")
    installed = folder / ".requirements"
    if not installed.exists() or installed.read_bytes() != requirements.read_bytes():
        subprocess.run([python, "-m", "pip", "install", "-r", requirements], check=True)
        installed.write_bytes(requirements.read_bytes())
    return subprocess.call(
        [python, "-m", "streamlit", "run", "app.py", "--server.address=127.0.0.1"]
    )


if __name__ == "__main__":
    sys.exit(main())
