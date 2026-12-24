@echo off
setlocal
python -m pip install -r requirements.txt
python -m PyInstaller --noconfirm --onefile --windowed --name GuruhMurabbiyiAdmin app.py
echo.
echo EXE: dist\GuruhMurabbiyiAdmin.exe
pause
