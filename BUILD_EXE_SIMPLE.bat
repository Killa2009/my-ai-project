@echo off
title Quadratic Solver EXE Builder
echo.
echo ============================================
echo   Building Quadratic Solver EXE
echo ============================================
echo.
echo This will create an EXE file that can run
echo without Python installed!
echo.
echo Press any key to start...
pause >nul

echo.
echo [1/4] Checking if files exist...
cd /d C:\Users\Student

if not exist quadratic_solver.py (
    echo ERROR: quadratic_solver.py not found!
    echo Please make sure the file is in C:\Users\Student
    pause
    exit /b 1
)
echo OK - File found

echo.
echo [2/4] Installing required packages...
echo (This may take a few minutes on first run)

pip install pyinstaller numpy matplotlib -q

if %ERRORLEVEL% NEQ 0 (
    echo WARNING: Some packages may not have installed correctly
    echo Continuing anyway...
)

echo.
echo [3/4] Building EXE file...
echo Please wait 2-5 minutes...
echo.

pyinstaller --name "QuadraticSolver" --windowed --onefile --noconsole --hidden-import numpy --hidden-import matplotlib --hidden-import matplotlib.backends.backend_tkagg quadratic_solver.py

echo.
if %ERRORLEVEL% EQU 0 (
    echo.
    echo ============================================
    echo    SUCCESS! EXE file created!
    echo ============================================
    echo.
    echo Location: C:\Users\Student\dist\QuadraticSolver.exe
    echo.
    echo You can now:
    echo 1. Copy QuadraticSolver.exe to any folder
    echo 2. Run it by double-clicking
    echo 3. No Python installation needed!
    echo.
    echo Would you like to open the folder now? (Y/N)
    choice /c YN /n
    if %ERRORLEVEL% EQU 1 (
        start explorer "C:\Users\Student\dist"
    )
) else (
    echo.
    echo ============================================
    echo    ERROR: Failed to create EXE
    echo ============================================
    echo.
    echo Please try:
    echo 1. Run this file as Administrator
    echo 2. Check your internet connection
    echo 3. Make sure you have enough disk space
    echo.
    echo Error code: %ERRORLEVEL%
)

echo.
echo Press any key to exit...
pause >nul
