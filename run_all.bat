@echo off
REM ======================================================================
REM  Unit 1 - In-place array reversal: run the whole project (Windows)
REM
REM  Double-click this file. It will:
REM    1. find Python on this computer
REM    2. create the .venv virtual environment (first time only)
REM    3. install matplotlib from requirements.txt (first time only)
REM    4. run Part 1, the tests, Part 2 and Part 3
REM    5. open the runtime graph
REM ======================================================================
setlocal
cd /d "%~dp0"
title Unit 1 - In-place reversal

REM ---- 1. Find Python ---------------------------------------------------
REM  "py" is the launcher the python.org installer adds; try it first.
REM  Plain "python" can be a Microsoft Store shortcut that does nothing.
set "PY="
py -3 --version >nul 2>nul && set "PY=py -3"
if not defined PY python --version >nul 2>nul && set "PY=python"
if not defined PY goto :nopython

echo Using:
%PY% --version
echo.

REM ---- 2. Virtual environment --------------------------------------------
if not exist ".venv\Scripts\python.exe" (
    echo First run: creating virtual environment in .venv ...
    %PY% -m venv .venv
    if errorlevel 1 goto :fail
)
set "VPY=.venv\Scripts\python.exe"

REM ---- 3. Install packages -----------------------------------------------
echo Checking packages - first run can take a minute ...
"%VPY%" -m pip install --disable-pip-version-check -q -r requirements.txt
if errorlevel 1 goto :fail

REM ---- 4. Run everything --------------------------------------------------
echo.
echo ======================================================================
echo  PART 1: reverse [1, 2, 3, 4, 5] in place
echo ======================================================================
"%VPY%" reverse.py
if errorlevel 1 goto :fail

echo.
echo ======================================================================
echo  TESTS
echo ======================================================================
"%VPY%" -m unittest -v
if errorlevel 1 goto :fail

echo.
echo ======================================================================
echo  PART 2: counted steps vs. the formula T(n) = 6*floor(n/2) + 4
echo ======================================================================
"%VPY%" count_steps.py
if errorlevel 1 goto :fail

echo.
echo ======================================================================
echo  PART 3: timing the algorithm - takes a few seconds
echo ======================================================================
"%VPY%" timer.py
if errorlevel 1 goto :fail

echo.
"%VPY%" plot_runtime.py
if errorlevel 1 goto :fail

REM ---- 5. Show the graph ---------------------------------------------------
start "" "runtime_plot.png"

echo.
echo ======================================================================
echo  All done. Your results are in runtime.csv and runtime_plot.png
echo  in this folder. Use them in your report.
echo ======================================================================
echo.
pause
exit /b 0

:nopython
echo.
echo  Python was not found on this computer.
echo.
echo  1. Go to https://www.python.org/downloads/ and download Python.
echo  2. On the FIRST installer screen, tick "Add python.exe to PATH".
echo  3. Finish the install, then double-click run_all.bat again.
echo.
pause
exit /b 1

:fail
echo.
echo  Something went wrong - see the message above.
echo  Copy the error text and send it to get help.
echo.
pause
exit /b 1
