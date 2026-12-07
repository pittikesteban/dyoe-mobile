@echo off
chcp 65001 >nul
echo DYOE Masaustu Uygulamasi (.exe) olusturuluyor...
python -m pip install --upgrade pip
python -m pip install PySide6 google-genai opencv-python numpy Pillow requests pyinstaller
python -m PyInstaller --noconfirm --onefile --windowed --name "DYOE" main_pc.py
echo.
echo Tamamlandi! dist\DYOE.exe dosyasina cift tiklayarak acabilirsiniz.
pause
