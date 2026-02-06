@echo off
title Creating Quadratic Solver EXE
echo ============================================
echo   Creating EXE for Quadratic Inequality Solver
echo ============================================
echo.

cd /d C:\Users\Student

echo [Step 1] Checking Python file...
if not exist quadratic_solver.py (
    echo ERROR: quadratic_solver.py not found!
    pause
    exit /b 1
)
echo quadratic_solver.py found
echo.

echo [Step 2] Creating EXE file...
echo This may take 2-5 minutes...
echo.

pyinstaller --name "QuadraticSolver" --windowed --onefile --noconsole --hidden-import numpy --hidden-import matplotlib --hidden-import matplotlib.backends.backend_tkagg quadratic_solver.py

echo.
if %ERRORLEVEL% EQU 0 (
    echo ============================================
    echo   SUCCESS! EXE file created
    echo ============================================
    echo.
    echo Location: C:\Users\Student\dist\QuadraticSolver.exe
    echo.
    echo You can now run the EXE file directly!
    echo.
) else (
    echo ============================================
    echo   ERROR creating EXE file
    echo ============================================
    echo.
    echo Possible reasons:
    echo 1. PyInstaller not installed
    echo 2. Missing dependencies
    echo 3. Permission issues
    echo.
    echo To install PyInstaller:
    echo   pip install pyinstaller
    echo.
)

pause
