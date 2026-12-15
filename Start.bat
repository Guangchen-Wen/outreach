@echo off
setlocal
pushd "%~dp0" || exit /b 1
where uv >nul 2>&1
if not errorlevel 1 (
    uv run --no-project --python 3.10 --with-requirements requirements.txt python -m streamlit run app.py --server.address=127.0.0.1
) else (
    py -3.10 -V >nul 2>&1
    if not errorlevel 1 (py -3.10 start.py) else (python start.py)
)
if errorlevel 1 (
    echo Check the error above. Install Python 3.10 or uv if missing.
    pause
    exit /b 1
)
popd
