@echo off
setlocal
pushd "%~dp0project" || (echo Extract the entire ZIP first. & pause & exit /b 1)
echo Outreach - Preparing the local dashboard...
if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe launcher.py
    goto finish
)
where uv >nul 2>&1
if not errorlevel 1 (
    uv run --no-project --python 3.10 --with-requirements requirements.txt python launcher.py
    goto finish
)
py -3.10 -V >nul 2>&1
if not errorlevel 1 (
    py -3.10 launcher.py
) else (
    python launcher.py
)
:finish
if errorlevel 1 (
    echo Install uv or Python 3.10 if missing. Results.html also works offline.
    pause
    exit /b 1
)
popd
