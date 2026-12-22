@echo off
chcp 65001 >nul
title Quran_Search - build exe
cd /d "%~dp0"
if not exist "venv\Scripts\python.exe" (
    echo venv not found: venv\Scripts\python.exe
    pause
    exit /b 1
)
"venv\Scripts\python.exe" -m pip show pyinstaller >nul 2>&1 || "venv\Scripts\python.exe" -m pip install pyinstaller
"venv\Scripts\python.exe" build_exe.py
echo.
pause
