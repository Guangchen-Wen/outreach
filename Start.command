#!/bin/sh
set -e
export PATH="$PATH:$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/Library/Frameworks/Python.framework/Versions/3.10/bin"
cd "$(dirname "$0")"
if command -v uv >/dev/null 2>&1; then
  exec uv run --no-project --python 3.10 --with-requirements requirements.txt python -m streamlit run app.py --server.address=127.0.0.1
fi
if command -v python3.10 >/dev/null 2>&1; then
  exec python3.10 start.py
fi
echo 'Install Python 3.10 or uv, then reopen Start.command.'
exit 1
