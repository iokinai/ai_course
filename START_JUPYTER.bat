@echo off
setlocal EnableExtensions
chcp 65001 >nul

rem 1) Явный путь, если уже задан
rem 2) Файл course_root.txt рядом с BAT
rem 3) F:\AI_COURSE, затем D:\AI_COURSE, затем C:\AI_COURSE

if not defined COURSE_ROOT (
  if exist "%~dp0course_root.txt" (
    set /p COURSE_ROOT=<"%~dp0course_root.txt"
  )
)

if not defined COURSE_ROOT (
  if exist "F:\AI_COURSE\.venv\Scripts\python.exe" (
    set "COURSE_ROOT=F:\AI_COURSE"
  ) else if exist "D:\AI_COURSE\.venv\Scripts\python.exe" (
    set "COURSE_ROOT=D:\AI_COURSE"
  ) else if exist "C:\AI_COURSE\.venv\Scripts\python.exe" (
    set "COURSE_ROOT=C:\AI_COURSE"
  ) else (
    set "COURSE_ROOT=F:\AI_COURSE"
  )
)

for /f "tokens=* delims= " %%A in ("%COURSE_ROOT%") do set "COURSE_ROOT=%%A"
if "%COURSE_ROOT:~-1%"=="\" set "COURSE_ROOT=%COURSE_ROOT:~0,-1%"

set "PY=%COURSE_ROOT%\.venv\Scripts\python.exe"

echo Course root: %COURSE_ROOT%
echo Python:      %PY%

if not exist "%PY%" (
  echo.
  echo ERROR: Course Python is missing.
  echo Expected: %PY%
  echo.
  echo If the environment is on another disk, create course_root.txt
  echo next to this BAT with one line, for example:
  echo F:\AI_COURSE
  echo.
  pause
  exit /b 1
)

cd /d "%~dp0"
if errorlevel 1 exit /b 1

set "HF_HOME=%COURSE_ROOT%\cache\huggingface"
set "TORCH_HOME=%COURSE_ROOT%\cache\torch"
set "HF_HUB_OFFLINE=1"
set "TRANSFORMERS_OFFLINE=1"
set "PYTHONNOUSERSITE=1"
set "PYTHONPATH="
set "PYTHONHOME="
set "USER_WORK=%LOCALAPPDATA%\AI_COURSE"
set "JUPYTER_CONFIG_DIR=%USER_WORK%\jupyter"
set "JUPYTER_RUNTIME_DIR=%USER_WORK%\runtime"
set "IPYTHONDIR=%USER_WORK%\ipython"
set "MPLCONFIGDIR=%USER_WORK%\matplotlib"

for %%D in ("%JUPYTER_CONFIG_DIR%" "%JUPYTER_RUNTIME_DIR%" "%IPYTHONDIR%" "%MPLCONFIGDIR%") do (
  if not exist "%%~D" mkdir "%%~D"
)

echo Jupyter root: %CD%
echo.
"%PY%" -m jupyterlab --ServerApp.ip=127.0.0.1 --ServerApp.root_dir="%CD%"
set "RC=%ERRORLEVEL%"
if not "%RC%"=="0" pause
exit /b %RC%