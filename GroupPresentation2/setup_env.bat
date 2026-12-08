@echo off
REM PROG8431 Group Presentation 2 - creates .venv in this folder and installs the libraries
cd /d "%~dp0"
echo Setting up .venv ... > setup_log.txt
if not exist .venv (
  py -3.13 -m venv .venv >> setup_log.txt 2>&1 || py -3 -m venv .venv >> setup_log.txt 2>&1 || python -m venv .venv >> setup_log.txt 2>&1
)
.venv\Scripts\python.exe -m pip install --upgrade pip >> setup_log.txt 2>&1
.venv\Scripts\python.exe -m pip install -r requirements.txt >> setup_log.txt 2>&1
.venv\Scripts\python.exe -m ipykernel install --user --name prog8431-group-presentation-2 --display-name "Python (PROG8431 Group Presentation 2)" >> setup_log.txt 2>&1
.venv\Scripts\python.exe -c "import pandas, numpy, matplotlib, seaborn, sklearn; print('ALL LIBRARIES OK - sklearn', sklearn.__version__)" >> setup_log.txt 2>&1
type setup_log.txt | findstr /C:"ALL LIBRARIES OK" >nul && (echo. & echo DONE - environment ready. Select the kernel "Python (PROG8431 Group Presentation 2)" in VS Code.) || (echo. & echo Something failed - see setup_log.txt)
pause
